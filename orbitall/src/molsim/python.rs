//! Python bindings for molsim. `bindings.rs` adds them to the
//! `orbitall.native` module, and the `orbitall.molsim` package gives them
//! their public names.

use ndarray::Array2;
use numpy::{AllowTypeChange, IntoPyArray, PyArray1, PyArray2, PyArrayLike1, PyArrayLike2};
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;
use pyo3::types::{PyDict, PyTuple};

use super::atom_state::{AtomState, Error};

impl From<Error> for PyErr {
    fn from(error: Error) -> PyErr {
        PyValueError::new_err(error.to_string())
    }
}

type Vectors<'py> = PyArrayLike2<'py, f64, AllowTypeChange>;

/// Copy an (atoms, 3) array into one `[x, y, z]` per atom.
fn to_vectors(what: &str, array: &Vectors<'_>) -> PyResult<Vec<[f64; 3]>> {
    let array = array.as_array();
    if array.ncols() != 3 {
        return Err(PyValueError::new_err(format!(
            "{what} must have shape (atoms, 3), got {:?}",
            array.dim()
        )));
    }
    Ok(array
        .rows()
        .into_iter()
        .map(|row| [row[0], row[1], row[2]])
        .collect())
}

fn to_array<'py>(py: Python<'py>, vectors: &[[f64; 3]]) -> Bound<'py, PyArray2<f64>> {
    let flat: Vec<f64> = vectors.iter().flatten().copied().collect();
    Array2::from_shape_vec((vectors.len(), 3), flat)
        .expect("three numbers per atom")
        .into_pyarray(py)
}

/// The state of a molecule: its atoms, where they are and how they move, and
/// its total charge and multiplicity.
///
/// Positions are in Ångström, velocities in Å/fs and masses in atomic mass
/// units. `charge` is the total charge. `multiplicity` is 2S + 1: 1 for a
/// singlet, 2 for a doublet. Both must be given.
///
/// A state can't be changed. Its arrays come back as new NumPy arrays.
#[pyclass(name = "AtomState", module = "orbitall.molsim", frozen, eq)]
#[derive(PartialEq)]
pub struct PyAtomState {
    pub inner: AtomState,
}

#[pymethods]
impl PyAtomState {
    #[new]
    #[pyo3(signature = (atomicnos, positions, *, charge, multiplicity, velocities=None, masses=None))]
    fn new(
        atomicnos: Vec<i64>,
        positions: Vectors<'_>,
        charge: i32,
        multiplicity: u32,
        velocities: Option<Vectors<'_>>,
        masses: Option<PyArrayLike1<'_, f64, AllowTypeChange>>,
    ) -> PyResult<PyAtomState> {
        // Taken as integers, not as an array, so that 8.5 is refused and not
        // rounded.
        let atomicnos = atomicnos
            .into_iter()
            .map(|number| {
                u8::try_from(number).map_err(|_| {
                    PyValueError::new_err(format!("atomic number {number} is not an element"))
                })
            })
            .collect::<PyResult<Vec<u8>>>()?;
        let positions = to_vectors("positions", &positions)?;
        let velocities = velocities
            .map(|velocities| to_vectors("velocities", &velocities))
            .transpose()?;
        let masses = masses.map(|masses| masses.as_array().to_vec());
        let inner = AtomState::new(atomicnos, positions, charge, multiplicity)?
            .with_velocities(velocities)?
            .with_masses(masses)?;
        Ok(PyAtomState { inner })
    }

    /// Atomic numbers, as a new array of uint8 with one entry per atom.
    #[getter]
    fn atomicnos<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray1<u8>> {
        self.inner.atomicnos().to_vec().into_pyarray(py)
    }

    /// Positions in Ångström, as a new (atoms, 3) array.
    #[getter]
    fn positions<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        to_array(py, self.inner.positions())
    }

    /// Velocities in Å/fs, as a new (atoms, 3) array, or None.
    #[getter]
    fn velocities<'py>(&self, py: Python<'py>) -> Option<Bound<'py, PyArray2<f64>>> {
        self.inner
            .velocities()
            .map(|velocities| to_array(py, velocities))
    }

    /// Masses in atomic mass units, as a new array, or None if nobody chose
    /// them. None doesn't mean standard atomic weights.
    #[getter]
    fn masses<'py>(&self, py: Python<'py>) -> Option<Bound<'py, PyArray1<f64>>> {
        self.inner
            .masses()
            .map(|masses| masses.to_vec().into_pyarray(py))
    }

    /// The total charge, in units of the elementary charge.
    #[getter]
    fn charge(&self) -> i32 {
        self.inner.charge()
    }

    /// The multiplicity, 2S + 1.
    #[getter]
    fn multiplicity(&self) -> u32 {
        self.inner.multiplicity()
    }

    #[getter]
    fn n_atoms(&self) -> usize {
        self.inner.n_atoms()
    }

    /// The number of electrons: the atomic numbers' sum, less the charge.
    #[getter]
    fn n_electrons(&self) -> usize {
        self.inner.n_electrons()
    }

    /// The arguments that make this state again, so that it can be pickled,
    /// copied and sent to other processes.
    fn __getnewargs_ex__<'py>(
        &self,
        py: Python<'py>,
    ) -> PyResult<(Bound<'py, PyTuple>, Bound<'py, PyDict>)> {
        let arguments = PyTuple::new(
            py,
            [self.atomicnos(py).into_any(), self.positions(py).into_any()],
        )?;
        let named = PyDict::new(py);
        named.set_item("charge", self.inner.charge())?;
        named.set_item("multiplicity", self.inner.multiplicity())?;
        named.set_item("velocities", self.velocities(py))?;
        named.set_item("masses", self.masses(py))?;
        Ok((arguments, named))
    }

    fn __repr__(&self) -> String {
        let mut extras = String::new();
        if self.inner.velocities().is_some() {
            extras.push_str(", with velocities");
        }
        if self.inner.masses().is_some() {
            extras.push_str(", with masses");
        }
        format!(
            "AtomState({} atoms, charge={}, multiplicity={}{extras})",
            self.inner.n_atoms(),
            self.inner.charge(),
            self.inner.multiplicity(),
        )
    }
}
