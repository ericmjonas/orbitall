//! Python bindings for Delphi: thin wrappers that take and return NumPy
//! arrays. `bindings.rs` adds them to the `orbitall.native` module, and the
//! `orbitall.delphi` package gives them their public names.

use std::fs;
use std::path::PathBuf;

use ndarray::Dimension;
use numpy::{
    IntoPyArray, PyArray1, PyArray2, PyArray4, PyReadonlyArray, PyReadonlyArray2, PyReadonlyArray4,
    PyUntypedArrayMethods, ToPyArray,
};
use pyo3::exceptions::{PyArithmeticError, PyNotImplementedError, PyOSError, PyValueError};
use pyo3::prelude::*;
use pyo3::types::PyDict;
use tracing::field::{Field, Visit};
use tracing_subscriber::layer::{Context, SubscriberExt};

use super::basis::Basis;
use super::config::Config;
use super::error::Error;
use super::molecule::Molecule;
use super::{driver, integrals, scf};

impl From<Error> for PyErr {
    fn from(error: Error) -> PyErr {
        let message = error.to_string();
        match error {
            Error::Input(_) => PyValueError::new_err(message),
            Error::NotImplemented(_) => PyNotImplementedError::new_err(message),
            Error::Numerical(_) => PyArithmeticError::new_err(message),
            Error::Io(_) => PyOSError::new_err(message),
        }
    }
}

/// Reject misaligned arrays. rust-numpy doesn't check this when it makes a
/// view, and reading misaligned values through one is undefined behavior.
fn ensure_aligned<D: Dimension>(array: &PyReadonlyArray<'_, f64, D>) -> PyResult<()> {
    if array.is_aligned() {
        Ok(())
    } else {
        Err(PyValueError::new_err("array must be aligned"))
    }
}

/// A molecule: atoms, positions in bohr, charge and multiplicity (2S + 1).
#[pyclass(name = "Molecule", module = "orbitall.delphi", frozen)]
pub struct PyMolecule {
    pub inner: Molecule,
}

#[pymethods]
impl PyMolecule {
    /// Make a molecule from element symbols and an (atoms, 3) array of
    /// positions in bohr.
    #[new]
    #[pyo3(signature = (symbols, coordinates, charge=0, multiplicity=1))]
    fn new(
        symbols: Vec<String>,
        coordinates: PyReadonlyArray2<'_, f64>,
        charge: i32,
        multiplicity: u32,
    ) -> PyResult<PyMolecule> {
        ensure_aligned(&coordinates)?;
        let inner = Molecule::new(
            symbols,
            coordinates.as_array().to_owned(),
            charge,
            multiplicity,
        )?;
        Ok(PyMolecule { inner })
    }

    /// Read an XYZ file, whose positions are in Ångström.
    #[staticmethod]
    #[pyo3(signature = (path, charge=0, multiplicity=1))]
    fn from_xyz(path: PathBuf, charge: i32, multiplicity: u32) -> PyResult<PyMolecule> {
        let text = fs::read_to_string(&path)
            .map_err(|error| Error::Io(format!("can't read {}: {error}", path.display())))?;
        let inner = Molecule::from_xyz_str(&text, charge, multiplicity)?;
        Ok(PyMolecule { inner })
    }

    /// Read a QCElemental (QCSchema) molecule file, which holds the charge and
    /// multiplicity too.
    #[staticmethod]
    fn from_qcschema(path: PathBuf) -> PyResult<PyMolecule> {
        let text = fs::read_to_string(&path)
            .map_err(|error| Error::Io(format!("can't read {}: {error}", path.display())))?;
        let inner = Molecule::from_qcschema_str(&text)?;
        Ok(PyMolecule { inner })
    }

    /// Read a `.xyz` or `.json` (QCSchema) molecule file. A charge or
    /// multiplicity given here replaces the file's.
    #[staticmethod]
    #[pyo3(signature = (path, charge=None, multiplicity=None))]
    fn from_file(
        path: PathBuf,
        charge: Option<i32>,
        multiplicity: Option<u32>,
    ) -> PyResult<PyMolecule> {
        let inner = Molecule::from_file(&path, charge, multiplicity)?;
        Ok(PyMolecule { inner })
    }

    #[getter]
    fn symbols(&self) -> Vec<String> {
        self.inner.symbols.clone()
    }

    #[getter]
    fn atomic_numbers(&self) -> Vec<u32> {
        self.inner.atomic_numbers.clone()
    }

    /// Positions in bohr, as a new (atoms, 3) array.
    #[getter]
    fn coordinates<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        self.inner.coordinates.to_pyarray(py)
    }

    #[getter]
    fn charge(&self) -> i32 {
        self.inner.charge
    }

    #[getter]
    fn multiplicity(&self) -> u32 {
        self.inner.multiplicity
    }

    #[getter]
    fn n_atoms(&self) -> usize {
        self.inner.n_atoms()
    }

    #[getter]
    fn n_electrons(&self) -> usize {
        self.inner.n_electrons()
    }

    /// The repulsion energy between the nuclei, in Hartree.
    fn nuclear_repulsion(&self) -> f64 {
        self.inner.nuclear_repulsion()
    }

    fn __repr__(&self) -> String {
        format!(
            "Molecule({}, charge={}, multiplicity={})",
            self.inner.symbols.join(""),
            self.inner.charge,
            self.inner.multiplicity
        )
    }
}

/// A basis set placed on a molecule, and the integrals over its functions.
#[pyclass(name = "Basis", module = "orbitall.delphi", frozen)]
pub struct PyBasis {
    pub inner: Basis,
}

#[pymethods]
impl PyBasis {
    /// Put the built-in basis set `name`, such as "def2-svp", on a molecule.
    #[new]
    fn new(molecule: &PyMolecule, name: &str) -> PyResult<PyBasis> {
        Ok(PyBasis {
            inner: Basis::new(&molecule.inner, name)?,
        })
    }

    #[getter]
    fn name(&self) -> String {
        self.inner.name.clone()
    }

    /// The number of basis functions.
    #[getter]
    fn n_functions(&self) -> usize {
        self.inner.n_functions
    }

    #[getter]
    fn n_shells(&self) -> usize {
        self.inner.n_shells()
    }

    /// The shells in order, each as a dict with keys `atom`,
    /// `angular_momentum`, `exponents`, `coefficients` and `first_function`.
    fn shells<'py>(&self, py: Python<'py>) -> PyResult<Vec<Bound<'py, PyDict>>> {
        self.inner
            .shells
            .iter()
            .zip(&self.inner.offsets)
            .map(|(shell, &offset)| {
                let entry = PyDict::new(py);
                entry.set_item("atom", shell.atom)?;
                entry.set_item("angular_momentum", shell.angular_momentum)?;
                entry.set_item("exponents", shell.exponents.clone())?;
                entry.set_item("coefficients", shell.coefficients.clone())?;
                entry.set_item("first_function", offset)?;
                Ok(entry)
            })
            .collect()
    }

    /// The overlap matrix S.
    fn overlap<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        integrals::overlap(&self.inner).into_pyarray(py)
    }

    /// The kinetic energy matrix T.
    fn kinetic<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        integrals::kinetic(&self.inner).into_pyarray(py)
    }

    /// The matrix V of the electrons' attraction to the nuclei.
    fn nuclear_attraction<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        integrals::nuclear_attraction(&self.inner).into_pyarray(py)
    }

    /// All the electron-repulsion integrals (ij|kl), as an (n, n, n, n) array.
    /// Only for small molecules.
    fn eri<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray4<f64>> {
        integrals::electron_repulsion(&self.inner).into_pyarray(py)
    }

    fn __repr__(&self) -> String {
        format!(
            "Basis({:?}, n_functions={})",
            self.inner.name, self.inner.n_functions
        )
    }
}

/// Solve the Roothaan equations F C = S C e. Returns the orbital energies,
/// lowest first, and the coefficients C, one orbital per column.
#[pyfunction]
pub fn solve_roothaan<'py>(
    py: Python<'py>,
    fock: PyReadonlyArray2<'py, f64>,
    overlap: PyReadonlyArray2<'py, f64>,
) -> PyResult<(Bound<'py, PyArray1<f64>>, Bound<'py, PyArray2<f64>>)> {
    ensure_aligned(&fock)?;
    ensure_aligned(&overlap)?;
    let (energies, coefficients) = scf::solve_roothaan(fock.as_array(), overlap.as_array())?;
    Ok((energies.into_pyarray(py), coefficients.into_pyarray(py)))
}

/// The closed-shell density matrix D = 2 C_occ C_occ^T.
#[pyfunction]
pub fn density_matrix<'py>(
    py: Python<'py>,
    coefficients: PyReadonlyArray2<'py, f64>,
    n_electrons: usize,
) -> PyResult<Bound<'py, PyArray2<f64>>> {
    ensure_aligned(&coefficients)?;
    Ok(scf::density_matrix(coefficients.as_array(), n_electrons)?.into_pyarray(py))
}

/// The starting density, from the orbitals of the core Hamiltonian.
#[pyfunction]
pub fn core_guess<'py>(
    py: Python<'py>,
    core_hamiltonian: PyReadonlyArray2<'py, f64>,
    overlap: PyReadonlyArray2<'py, f64>,
    n_electrons: usize,
) -> PyResult<Bound<'py, PyArray2<f64>>> {
    ensure_aligned(&core_hamiltonian)?;
    ensure_aligned(&overlap)?;
    let density = scf::core_guess(core_hamiltonian.as_array(), overlap.as_array(), n_electrons)?;
    Ok(density.into_pyarray(py))
}

/// The Coulomb matrix J and the exchange matrix K of a density.
#[pyfunction]
pub fn coulomb_exchange<'py>(
    py: Python<'py>,
    eri: PyReadonlyArray4<'py, f64>,
    density: PyReadonlyArray2<'py, f64>,
) -> PyResult<(Bound<'py, PyArray2<f64>>, Bound<'py, PyArray2<f64>>)> {
    ensure_aligned(&eri)?;
    ensure_aligned(&density)?;
    let (coulomb, exchange) = scf::coulomb_exchange(eri.as_array(), density.as_array())?;
    Ok((coulomb.into_pyarray(py), exchange.into_pyarray(py)))
}

/// The Fock matrix F = H + J - (exact_exchange / 2) K + V_xc.
#[pyfunction]
#[pyo3(signature = (core_hamiltonian, coulomb, exchange, exact_exchange=1.0, exchange_correlation=None))]
pub fn fock_matrix<'py>(
    py: Python<'py>,
    core_hamiltonian: PyReadonlyArray2<'py, f64>,
    coulomb: PyReadonlyArray2<'py, f64>,
    exchange: PyReadonlyArray2<'py, f64>,
    exact_exchange: f64,
    exchange_correlation: Option<PyReadonlyArray2<'py, f64>>,
) -> PyResult<Bound<'py, PyArray2<f64>>> {
    ensure_aligned(&core_hamiltonian)?;
    ensure_aligned(&coulomb)?;
    ensure_aligned(&exchange)?;
    if let Some(matrix) = &exchange_correlation {
        ensure_aligned(matrix)?;
    }
    let fock = scf::fock_matrix(
        core_hamiltonian.as_array(),
        coulomb.as_array(),
        exchange.as_array(),
        exact_exchange,
        exchange_correlation
            .as_ref()
            .map(|matrix| matrix.as_array()),
    )?;
    Ok(fock.into_pyarray(py))
}

/// The Hartree-Fock energy of the electrons, (1/2) sum D (H + F).
#[pyfunction]
pub fn hf_energy(
    density: PyReadonlyArray2<'_, f64>,
    core_hamiltonian: PyReadonlyArray2<'_, f64>,
    fock: PyReadonlyArray2<'_, f64>,
) -> PyResult<f64> {
    ensure_aligned(&density)?;
    ensure_aligned(&core_hamiltonian)?;
    ensure_aligned(&fock)?;
    Ok(scf::hf_energy(
        density.as_array(),
        core_hamiltonian.as_array(),
        fock.as_array(),
    )?)
}

/// The SCF error F D S - S D F, which is zero at self-consistency.
#[pyfunction]
pub fn scf_error<'py>(
    py: Python<'py>,
    fock: PyReadonlyArray2<'py, f64>,
    density: PyReadonlyArray2<'py, f64>,
    overlap: PyReadonlyArray2<'py, f64>,
) -> PyResult<Bound<'py, PyArray2<f64>>> {
    ensure_aligned(&fock)?;
    ensure_aligned(&density)?;
    ensure_aligned(&overlap)?;
    let error = scf::scf_error(fock.as_array(), density.as_array(), overlap.as_array())?;
    Ok(error.into_pyarray(py))
}

/// DIIS: remembers the last few Fock matrices and their errors, and mixes
/// them to make the SCF loop converge faster.
#[pyclass(name = "Diis", module = "orbitall.delphi")]
pub struct PyDiis {
    inner: scf::Diis,
}

#[pymethods]
impl PyDiis {
    #[new]
    #[pyo3(signature = (max_vectors=8))]
    fn new(max_vectors: usize) -> PyDiis {
        PyDiis {
            inner: scf::Diis::new(max_vectors),
        }
    }

    /// How many Fock matrices are remembered now.
    #[getter]
    fn n_vectors(&self) -> usize {
        self.inner.n_vectors()
    }

    /// Add a Fock matrix and its error, and return the extrapolated Fock
    /// matrix.
    fn extrapolate<'py>(
        &mut self,
        py: Python<'py>,
        fock: PyReadonlyArray2<'py, f64>,
        error: PyReadonlyArray2<'py, f64>,
    ) -> PyResult<Bound<'py, PyArray2<f64>>> {
        ensure_aligned(&fock)?;
        ensure_aligned(&error)?;
        let mixed = self.inner.extrapolate(fock.as_array(), error.as_array())?;
        Ok(mixed.into_pyarray(py))
    }
}

/// Run a whole calculation in Rust from a config dict, which has the same
/// fields as the `delphi` program's YAML file. Returns the result as a dict,
/// and also writes it to the config's `output` file if there is one.
#[pyfunction]
pub fn run<'py>(py: Python<'py>, config: &Bound<'py, PyAny>) -> PyResult<Bound<'py, PyAny>> {
    let config: Config = pythonize::depythonize(config)
        .map_err(|error| PyValueError::new_err(format!("config: {error}")))?;
    let result = driver::run(&config)?;
    if let Some(output) = &config.output {
        driver::write_result(&result, output)?;
    }
    pythonize::pythonize(py, &result)
        .map_err(|error| PyValueError::new_err(format!("result: {error}")))
}

// Logging: hand Rust's `tracing` events to Python's `structlog`.

enum Value {
    Float(f64),
    Integer(i64),
    Unsigned(u64),
    Boolean(bool),
    Text(String),
}

#[derive(Default)]
struct EventFields {
    message: String,
    fields: Vec<(&'static str, Value)>,
}

impl EventFields {
    fn add(&mut self, field: &Field, value: Value) {
        match (field.name(), value) {
            ("message", Value::Text(text)) => self.message = text,
            (name, value) => self.fields.push((name, value)),
        }
    }
}

impl Visit for EventFields {
    fn record_f64(&mut self, field: &Field, value: f64) {
        self.add(field, Value::Float(value));
    }

    fn record_i64(&mut self, field: &Field, value: i64) {
        self.add(field, Value::Integer(value));
    }

    fn record_u64(&mut self, field: &Field, value: u64) {
        self.add(field, Value::Unsigned(value));
    }

    fn record_bool(&mut self, field: &Field, value: bool) {
        self.add(field, Value::Boolean(value));
    }

    fn record_str(&mut self, field: &Field, value: &str) {
        self.add(field, Value::Text(value.to_string()));
    }

    fn record_debug(&mut self, field: &Field, value: &dyn std::fmt::Debug) {
        self.add(field, Value::Text(format!("{value:?}")));
    }
}

fn send_to_structlog(py: Python<'_>, level: tracing::Level, event: EventFields) -> PyResult<()> {
    let method = match level {
        tracing::Level::ERROR => "error",
        tracing::Level::WARN => "warning",
        tracing::Level::INFO => "info",
        tracing::Level::DEBUG | tracing::Level::TRACE => "debug",
    };
    let fields = PyDict::new(py);
    for (name, value) in event.fields {
        match value {
            Value::Float(value) => fields.set_item(name, value)?,
            Value::Integer(value) => fields.set_item(name, value)?,
            Value::Unsigned(value) => fields.set_item(name, value)?,
            Value::Boolean(value) => fields.set_item(name, value)?,
            Value::Text(value) => fields.set_item(name, value)?,
        }
    }
    py.import("structlog")?
        .call_method1("get_logger", ("orbitall.delphi",))?
        .call_method(method, (event.message,), Some(&fields))?;
    Ok(())
}

/// A `tracing` layer that logs each event through `structlog`.
struct StructlogLayer;

impl<S: tracing::Subscriber> tracing_subscriber::Layer<S> for StructlogLayer {
    fn on_event(&self, event: &tracing::Event<'_>, context: Context<'_, S>) {
        drop(context);
        let mut fields = EventFields::default();
        event.record(&mut fields);
        let level = *event.metadata().level();
        Python::attach(|py| {
            // Logging must never break a calculation, so a failure here is
            // shown as an unraisable error and otherwise ignored.
            if let Err(error) = send_to_structlog(py, level, fields) {
                error.write_unraisable(py, None);
            }
        });
    }
}

/// Send all of this module's `tracing` events to `structlog`. Call it once,
/// when Python imports the module.
pub fn install_logging() {
    let subscriber = tracing_subscriber::registry().with(StructlogLayer);
    // This fails if a subscriber is already set, which is fine: keep that one.
    drop(tracing::subscriber::set_global_default(subscriber));
}
