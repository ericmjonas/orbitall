//! Gaussian basis sets, and the tables libcint needs to integrate them.
//!
//! Basis set data comes from the Basis Set Exchange, saved as JSON in
//! `delphi/data/basis/` by `delphi/scripts/make_basis.py` and built into this
//! code. Functions are spherical (5 d functions, not 6).

use std::collections::BTreeMap;
use std::f64::consts::PI;
use std::os::raw::c_int;

use serde::Deserialize;

use super::error::{Error, Result};
use super::molecule::Molecule;

const DEF2_SVP: &str = include_str!("../../../delphi/data/basis/def2-svp.json");

/// The text of a built-in basis set file. Names ignore letter case.
fn basis_file(name: &str) -> Result<&'static str> {
    match name.to_ascii_lowercase().as_str() {
        "def2-svp" => Ok(DEF2_SVP),
        _ => Err(Error::Input(format!(
            "unknown basis set {name:?}; the only one built in is def2-svp"
        ))),
    }
}

// The parts of the Basis Set Exchange's JSON format that we read. Numbers are
// stored as strings there.
#[derive(Deserialize)]
struct BseFile {
    elements: BTreeMap<String, BseElement>,
}

#[derive(Deserialize)]
struct BseElement {
    electron_shells: Vec<BseShell>,
}

#[derive(Deserialize)]
struct BseShell {
    angular_momentum: Vec<usize>,
    exponents: Vec<String>,
    coefficients: Vec<Vec<String>>,
}

fn parse_number(text: &str) -> Result<f64> {
    text.trim()
        .parse()
        .map_err(|_| Error::Input(format!("basis set file: {text:?} is not a number")))
}

/// One contracted shell on one atom: a fixed sum of Gaussians that share a
/// center and an angular momentum.
#[derive(Debug, Clone, PartialEq)]
pub struct Shell {
    /// Index of the atom the shell sits on.
    pub atom: usize,
    /// 0 for s, 1 for p, 2 for d, and so on.
    pub angular_momentum: usize,
    pub exponents: Vec<f64>,
    /// Contraction coefficients as the basis set file gives them, for
    /// normalized primitive Gaussians.
    pub coefficients: Vec<f64>,
}

impl Shell {
    /// How many basis functions the shell has: 2l + 1.
    pub fn n_functions(&self) -> usize {
        2 * self.angular_momentum + 1
    }
}

/// The integral of r^n exp(-a r^2) from 0 to infinity, for even n:
/// gamma((n + 1) / 2) / (2 a^((n + 1) / 2)).
fn gaussian_integral(n: usize, a: f64) -> f64 {
    debug_assert!(n % 2 == 0);
    // gamma(1/2) = sqrt(pi), and gamma(x + 1) = x gamma(x).
    let mut gamma = PI.sqrt();
    for step in 0..n / 2 {
        gamma *= step as f64 + 0.5;
    }
    let power = (n as f64 + 1.0) / 2.0;
    gamma / (2.0 * a.powf(power))
}

/// Coefficients in the form libcint wants: each multiplied by its primitive's
/// radial normalization, then scaled so the contracted function is normalized.
fn libcint_coefficients(shell: &Shell) -> Vec<f64> {
    let power = 2 * shell.angular_momentum + 2;
    let mut scaled: Vec<f64> = shell
        .exponents
        .iter()
        .zip(&shell.coefficients)
        .map(|(&exponent, &coefficient)| {
            coefficient / gaussian_integral(power, 2.0 * exponent).sqrt()
        })
        .collect();
    let mut norm = 0.0;
    for (first, &exponent_first) in shell.exponents.iter().enumerate() {
        for (second, &exponent_second) in shell.exponents.iter().enumerate() {
            norm += scaled[first]
                * scaled[second]
                * gaussian_integral(power, exponent_first + exponent_second);
        }
    }
    for value in &mut scaled {
        *value /= norm.sqrt();
    }
    scaled
}

// libcint's table layout (see its cint.h).
const ATM_SLOTS: usize = 6;
const BAS_SLOTS: usize = 8;
const ENV_START: usize = 20;
const POINT_NUCLEUS: c_int = 1;

/// A basis set placed on a molecule.
#[derive(Debug, Clone)]
pub struct Basis {
    pub name: String,
    /// Shells in order: by atom, then by angular momentum.
    pub shells: Vec<Shell>,
    /// Index of each shell's first basis function.
    pub offsets: Vec<usize>,
    pub n_functions: usize,
    // libcint's tables: atoms, shells, and the numbers both point into.
    pub(crate) atm: Vec<c_int>,
    pub(crate) bas: Vec<c_int>,
    pub(crate) env: Vec<f64>,
}

impl Basis {
    /// Put the built-in basis set `name` on every atom of the molecule.
    pub fn new(molecule: &Molecule, name: &str) -> Result<Basis> {
        let file: BseFile = serde_json::from_str(basis_file(name)?)
            .map_err(|error| Error::Input(format!("basis set file for {name}: {error}")))?;

        let mut shells = Vec::new();
        for (atom, (&number, symbol)) in molecule
            .atomic_numbers
            .iter()
            .zip(&molecule.symbols)
            .enumerate()
        {
            let element = file.elements.get(&number.to_string()).ok_or_else(|| {
                Error::Input(format!("basis set {name} has no functions for {symbol}"))
            })?;
            let mut atom_shells = Vec::new();
            for shell in &element.electron_shells {
                let exponents = shell
                    .exponents
                    .iter()
                    .map(|text| parse_number(text))
                    .collect::<Result<Vec<f64>>>()?;
                // Each row of coefficients is one contracted function. Rows
                // share the angular momentum, unless there is one per row.
                for (row, coefficients) in shell.coefficients.iter().enumerate() {
                    let angular_momentum = match shell.angular_momentum.as_slice() {
                        [single] => *single,
                        many => *many.get(row).ok_or_else(|| {
                            Error::Input(format!("basis set {name}: malformed shell for {symbol}"))
                        })?,
                    };
                    let coefficients = coefficients
                        .iter()
                        .map(|text| parse_number(text))
                        .collect::<Result<Vec<f64>>>()?;
                    if coefficients.len() != exponents.len() {
                        return Err(Error::Input(format!(
                            "basis set {name}: malformed shell for {symbol}"
                        )));
                    }
                    // Leave out primitives this function doesn't use.
                    let (exponents, coefficients): (Vec<f64>, Vec<f64>) = exponents
                        .iter()
                        .zip(&coefficients)
                        .filter(|(_, coefficient)| **coefficient != 0.0)
                        .map(|(&exponent, &coefficient)| (exponent, coefficient))
                        .unzip();
                    atom_shells.push(Shell {
                        atom,
                        angular_momentum,
                        exponents,
                        coefficients,
                    });
                }
            }
            // A stable sort: shells with the same angular momentum keep the
            // file's order. PySCF orders them the same way.
            atom_shells.sort_by_key(|shell| shell.angular_momentum);
            shells.extend(atom_shells);
        }

        let mut env = vec![0.0; ENV_START];
        let mut atm = Vec::with_capacity(ATM_SLOTS * molecule.n_atoms());
        for (atom, &number) in molecule.atomic_numbers.iter().enumerate() {
            let coordinates_at = env.len();
            env.extend(molecule.coordinates.row(atom).iter());
            let zeta_at = env.len();
            env.push(0.0); // a point nucleus has no width
            atm.extend([
                number as c_int,
                coordinates_at as c_int,
                POINT_NUCLEUS,
                zeta_at as c_int,
                0,
                0,
            ]);
        }

        let mut bas = Vec::with_capacity(BAS_SLOTS * shells.len());
        let mut offsets = Vec::with_capacity(shells.len());
        let mut n_functions = 0;
        for shell in &shells {
            let exponents_at = env.len();
            env.extend(&shell.exponents);
            let coefficients_at = env.len();
            env.extend(libcint_coefficients(shell));
            bas.extend([
                shell.atom as c_int,
                shell.angular_momentum as c_int,
                shell.exponents.len() as c_int,
                1, // one contracted function per shell
                0,
                exponents_at as c_int,
                coefficients_at as c_int,
                0,
            ]);
            offsets.push(n_functions);
            n_functions += shell.n_functions();
        }

        tracing::debug!(
            basis = name,
            shells = shells.len(),
            functions = n_functions,
            "built basis"
        );
        Ok(Basis {
            name: name.to_ascii_lowercase(),
            shells,
            offsets,
            n_functions,
            atm,
            bas,
            env,
        })
    }

    pub fn n_shells(&self) -> usize {
        self.shells.len()
    }

    pub(crate) fn n_atoms(&self) -> usize {
        self.atm.len() / ATM_SLOTS
    }
}
