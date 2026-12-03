//! Exchange-correlation functionals: what a density functional adds to an
//! SCF step.
//!
//! The functionals themselves are libxc's. This module calls it, and does the
//! sums over the integration grid that turn its values into an energy and a
//! matrix. Everything is for closed shells: one density, not one per spin.

use std::os::raw::c_int;

use ndarray::{Array1, Array2, ArrayView1, ArrayView2, Axis, s};

use super::basis::Basis;
use super::error::{Error, Result};
use super::grid::Grid;
use super::method::Method;

/// libxc's `xc_func_type`. We only ever hold a pointer to one.
#[repr(C)]
struct LibxcFunctional {
    opaque: [u8; 0],
}

// From libxc's xc.h.
const XC_UNPOLARIZED: c_int = 1;
const XC_FAMILY_LDA: c_int = 1;
const XC_FAMILY_GGA: c_int = 2;
const XC_FAMILY_HYB_GGA: c_int = 32;

unsafe extern "C" {
    fn xc_func_alloc() -> *mut LibxcFunctional;
    fn xc_func_init(functional: *mut LibxcFunctional, number: c_int, spin: c_int) -> c_int;
    fn xc_func_end(functional: *mut LibxcFunctional);
    fn xc_func_free(functional: *mut LibxcFunctional);
    fn xc_family_from_id(number: c_int, family: *mut c_int, index: *mut c_int) -> c_int;
    fn xc_hyb_exx_coef(functional: *const LibxcFunctional) -> f64;
    fn xc_lda_exc_vxc(
        functional: *const LibxcFunctional,
        points: usize,
        rho: *const f64,
        zk: *mut f64,
        vrho: *mut f64,
    );
    fn xc_gga_exc_vxc(
        functional: *const LibxcFunctional,
        points: usize,
        rho: *const f64,
        sigma: *const f64,
        zk: *mut f64,
        vrho: *mut f64,
        vsigma: *mut f64,
    );
}

/// One libxc functional, set up for closed shells.
struct Part {
    handle: *mut LibxcFunctional,
    uses_gradient: bool,
}

impl Drop for Part {
    fn drop(&mut self) {
        // SAFETY: `handle` came from `xc_func_alloc` and `xc_func_init`
        // succeeded on it, and nothing else frees it.
        unsafe {
            xc_func_end(self.handle);
            xc_func_free(self.handle);
        }
    }
}

/// A method's exchange-correlation functional: one or more libxc functionals,
/// added up.
pub struct Functional {
    parts: Vec<Part>,
    /// The fraction of exact exchange that goes with it: 0.2 for B3LYP, 0 for
    /// a functional that isn't a hybrid.
    pub exact_exchange: f64,
    /// Whether it needs the density's gradient as well as the density.
    pub uses_gradient: bool,
}

/// A functional's values at some points.
#[derive(Debug, Clone, PartialEq)]
pub struct FunctionalValues {
    /// The energy per electron. The energy is the integral of this times the
    /// density.
    pub energy_per_electron: Array1<f64>,
    /// The derivative of the energy density with respect to the density.
    pub d_density: Array1<f64>,
    /// Its derivative with respect to the squared length of the density's
    /// gradient. None for a functional that doesn't use the gradient.
    pub d_gradient_squared: Option<Array1<f64>>,
}

impl Functional {
    /// Set up the functional of a method. Hartree-Fock has none.
    pub fn new(method: Method) -> Result<Functional> {
        let numbers = method.libxc_functionals();
        if numbers.is_empty() {
            return Err(Error::Input(format!(
                "method {:?} has no exchange-correlation functional",
                method.name()
            )));
        }
        let mut parts = Vec::new();
        let mut exact_exchange = 0.0;
        for &number in numbers {
            let mut family = 0;
            let mut index = 0;
            // SAFETY: the two pointers are to our own integers.
            unsafe { xc_family_from_id(number, &mut family, &mut index) };
            let (uses_gradient, hybrid) = match family {
                XC_FAMILY_LDA => (false, false),
                XC_FAMILY_GGA => (true, false),
                XC_FAMILY_HYB_GGA => (true, true),
                _ => {
                    return Err(Error::NotImplemented(format!(
                        "libxc functional {number} (libxc family {family})"
                    )));
                }
            };
            // SAFETY: `xc_func_alloc` returns memory for one functional, which
            // `xc_func_init` fills in. If it fails, we free the memory here;
            // otherwise `Part` owns it.
            let handle = unsafe {
                let handle = xc_func_alloc();
                if handle.is_null() || xc_func_init(handle, number, XC_UNPOLARIZED) != 0 {
                    if !handle.is_null() {
                        xc_func_free(handle);
                    }
                    return Err(Error::Numerical(format!(
                        "libxc can't set up functional {number}"
                    )));
                }
                handle
            };
            if hybrid {
                // SAFETY: `handle` is an initialized hybrid functional.
                exact_exchange += unsafe { xc_hyb_exx_coef(handle) };
            }
            parts.push(Part {
                handle,
                uses_gradient,
            });
        }
        let uses_gradient = parts.iter().any(|part| part.uses_gradient);
        Ok(Functional {
            parts,
            exact_exchange,
            uses_gradient,
        })
    }

    /// Evaluate the functional at points where the density is `density` and
    /// the squared length of its gradient is `gradient_squared`. The gradient
    /// is needed only if `uses_gradient`.
    pub fn evaluate(
        &self,
        density: ArrayView1<'_, f64>,
        gradient_squared: Option<ArrayView1<'_, f64>>,
    ) -> Result<FunctionalValues> {
        let points = density.len();
        let density = density.to_vec();
        let gradient_squared = match (self.uses_gradient, gradient_squared) {
            (false, _) => None,
            (true, Some(values)) if values.len() == points => Some(values.to_vec()),
            (true, Some(values)) => {
                return Err(Error::Input(format!(
                    "{points} densities need {points} gradients, got {}",
                    values.len()
                )));
            }
            (true, None) => {
                return Err(Error::Input(
                    "this functional needs the density's gradient".into(),
                ));
            }
        };

        let mut energy_per_electron = Array1::zeros(points);
        let mut d_density = Array1::zeros(points);
        let mut d_gradient_squared = gradient_squared.as_ref().map(|_| Array1::zeros(points));
        let mut zk = vec![0.0; points];
        let mut vrho = vec![0.0; points];
        let mut vsigma = vec![0.0; points];
        for part in &self.parts {
            match (&gradient_squared, part.uses_gradient) {
                (Some(sigma), true) => {
                    // SAFETY: every array holds `points` values, which is what
                    // libxc reads and writes for a closed-shell functional.
                    unsafe {
                        xc_gga_exc_vxc(
                            part.handle,
                            points,
                            density.as_ptr(),
                            sigma.as_ptr(),
                            zk.as_mut_ptr(),
                            vrho.as_mut_ptr(),
                            vsigma.as_mut_ptr(),
                        );
                    }
                    if let Some(total) = &mut d_gradient_squared {
                        *total += &ArrayView1::from(&vsigma);
                    }
                }
                _ => {
                    // SAFETY: as above.
                    unsafe {
                        xc_lda_exc_vxc(
                            part.handle,
                            points,
                            density.as_ptr(),
                            zk.as_mut_ptr(),
                            vrho.as_mut_ptr(),
                        );
                    }
                }
            }
            energy_per_electron += &ArrayView1::from(&zk);
            d_density += &ArrayView1::from(&vrho);
        }
        Ok(FunctionalValues {
            energy_per_electron,
            d_density,
            d_gradient_squared,
        })
    }
}

/// What a functional adds to an SCF step.
#[derive(Debug, Clone)]
pub struct ExchangeCorrelation {
    /// The exchange-correlation energy, in Hartree.
    pub energy: f64,
    /// The matrix V_xc to add to the Fock matrix.
    pub potential: Array2<f64>,
    /// The density summed over the grid. It should be the number of
    /// electrons; how far off it is shows how good the grid is.
    pub electrons: f64,
}

/// How many grid points to work on at a time. It only sets how much memory
/// is used: a batch holds four values per point and basis function.
const BATCH: usize = 4096;

/// Evaluate a method's exchange-correlation energy and matrix for a density
/// matrix, by summing over a grid.
pub fn exchange_correlation(
    method: Method,
    basis: &Basis,
    grid: &Grid,
    density: ArrayView2<'_, f64>,
) -> Result<ExchangeCorrelation> {
    let n = basis.n_functions;
    if density.dim() != (n, n) {
        return Err(Error::Input(format!(
            "{n} basis functions need a density of shape {:?}, got {:?}",
            (n, n),
            density.dim()
        )));
    }
    let functional = Functional::new(method)?;
    let points = grid.weights.len();
    let span = tracing::debug_span!("exchange_correlation").entered();

    let mut energy = 0.0;
    let mut electrons = 0.0;
    // Half of V_xc: the other half is its transpose.
    let mut half = Array2::<f64>::zeros((n, n));
    for start in (0..points).step_by(BATCH) {
        let end = (start + BATCH).min(points);
        let batch_points = grid.points.slice(s![start..end, ..]);
        let weights = grid.weights.slice(s![start..end]);

        // The density at each point is sum_ij D_ij f_i f_j, and its gradient
        // is 2 sum_ij D_ij (grad f_i) f_j, for basis functions f.
        let (values, gradients) = if functional.uses_gradient {
            let (values, gradients) = basis.values_and_gradients(batch_points)?;
            (values, Some(gradients))
        } else {
            (basis.values(batch_points)?, None)
        };
        let weighted_by_density = values.dot(&density);
        let point_density = (&values * &weighted_by_density).sum_axis(Axis(1));
        let density_gradient = gradients.as_ref().map(|gradients| {
            [0, 1, 2].map(|axis| {
                (&gradients.index_axis(Axis(0), axis) * &weighted_by_density).sum_axis(Axis(1))
                    * 2.0
            })
        });
        let gradient_squared = density_gradient
            .as_ref()
            .map(|[x, y, z]| x * x + y * y + z * z);

        let at_points = functional.evaluate(
            point_density.view(),
            gradient_squared.as_ref().map(|values| values.view()),
        )?;
        energy += (&weights * &point_density * &at_points.energy_per_electron).sum();
        electrons += (&weights * &point_density).sum();

        // V_ij = sum over points of w [vrho f_i f_j
        //        + 2 vsigma grad(rho) . (grad(f_i) f_j + f_i grad(f_j))].
        // Build `right` so that V = values^T right + its transpose.
        let mut right = &values * &(&weights * &at_points.d_density * 0.5).insert_axis(Axis(1));
        if let (Some(gradients), Some(density_gradient), Some(d_gradient_squared)) =
            (&gradients, &density_gradient, &at_points.d_gradient_squared)
        {
            for (axis, component) in density_gradient.iter().enumerate() {
                let scale = (&weights * d_gradient_squared * component * 2.0).insert_axis(Axis(1));
                right += &(&gradients.index_axis(Axis(0), axis) * &scale);
            }
        }
        half += &values.t().dot(&right);
    }
    let potential = &half + &half.t();
    drop(span);
    Ok(ExchangeCorrelation {
        energy,
        potential,
        electrons,
    })
}
