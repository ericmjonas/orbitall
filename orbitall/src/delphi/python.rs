//! Python bindings for Delphi: thin wrappers that take and return NumPy
//! arrays. `bindings.rs` adds them to the `orbitall.native` module, and the
//! `orbitall.delphi` package gives them their public names.

use std::fs;
use std::path::PathBuf;

use numpy::{
    IntoPyArray, PyArray1, PyArray2, PyArray3, PyArray4, PyReadonlyArray1, PyReadonlyArray2,
    PyReadonlyArray4, ToPyArray,
};
use pyo3::exceptions::{PyArithmeticError, PyNotImplementedError, PyOSError, PyValueError};
use pyo3::prelude::*;
use pyo3::types::PyDict;

use super::basis::Basis;
use super::config::Config;
use super::error::Error;
use super::grid::{self, Grid};
use super::method::Method;
use super::molecule::Molecule;
use super::stream::{self, Severity, SinkGuard, StderrMode};
use super::xc::{self, ExchangeCorrelation, Functional};
use super::{driver, integrals, scf};
use crate::bindings::ensure_aligned;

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

    /// The value of every basis function at each point, as a (points,
    /// functions) array. `points` is a (points, 3) array of positions in bohr.
    fn values<'py>(
        &self,
        py: Python<'py>,
        points: PyReadonlyArray2<'py, f64>,
    ) -> PyResult<Bound<'py, PyArray2<f64>>> {
        ensure_aligned(&points)?;
        Ok(self.inner.values(points.as_array())?.into_pyarray(py))
    }

    /// The derivatives of every basis function along x, y and z at each
    /// point, as a (3, points, functions) array.
    fn gradients<'py>(
        &self,
        py: Python<'py>,
        points: PyReadonlyArray2<'py, f64>,
    ) -> PyResult<Bound<'py, PyArray3<f64>>> {
        ensure_aligned(&points)?;
        let (_, gradients) = self.inner.values_and_gradients(points.as_array())?;
        Ok(gradients.into_pyarray(py))
    }

    fn __repr__(&self) -> String {
        format!(
            "Basis({:?}, n_functions={})",
            self.inner.name, self.inner.n_functions
        )
    }
}

/// The integration grid for density functionals: points around the atoms of
/// a molecule, and their weights. The integral of a function is the sum of
/// weight times value over the points.
#[pyclass(name = "Grid", module = "orbitall.delphi", frozen)]
pub struct PyGrid {
    pub inner: Grid,
}

#[pymethods]
impl PyGrid {
    /// Build the grid for a molecule. A higher level has more points; 3 is
    /// the usual one, and PySCF's default.
    #[new]
    #[pyo3(signature = (molecule, level=grid::DEFAULT_LEVEL))]
    fn new(molecule: &PyMolecule, level: u32) -> PyResult<PyGrid> {
        Ok(PyGrid {
            inner: Grid::new(&molecule.inner, level)?,
        })
    }

    /// Positions in bohr, as a new (points, 3) array.
    #[getter]
    fn points<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        self.inner.points.to_pyarray(py)
    }

    #[getter]
    fn weights<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray1<f64>> {
        self.inner.weights.to_pyarray(py)
    }

    #[getter]
    fn n_points(&self) -> usize {
        self.inner.n_points()
    }

    #[getter]
    fn level(&self) -> u32 {
        self.inner.level
    }

    fn __repr__(&self) -> String {
        format!(
            "Grid(level={}, n_points={})",
            self.inner.level,
            self.inner.n_points()
        )
    }
}

/// The Lebedev grid with `count` points, as a (count, 4) array: x, y and z on
/// the unit sphere, and a weight. The weights sum to 1.
#[pyfunction]
pub fn lebedev_grid<'py>(py: Python<'py>, count: usize) -> PyResult<Bound<'py, PyArray2<f64>>> {
    let points = grid::lebedev(count)?;
    let rows: Vec<Vec<f64>> = points.iter().map(|point| point.to_vec()).collect();
    PyArray2::from_vec2(py, &rows).map_err(|error| PyValueError::new_err(error.to_string()))
}

/// The fraction of exact exchange a method uses: 1 for "hf", 0.2 for "b3lyp",
/// 0 for "lda" and "pbe".
#[pyfunction]
pub fn exact_exchange(method: &str) -> PyResult<f64> {
    Ok(Method::parse(method)?.exact_exchange())
}

/// Whether a method has a density functional, and so needs a grid.
#[pyfunction]
pub fn has_exchange_correlation(method: &str) -> PyResult<bool> {
    Ok(Method::parse(method)?.has_exchange_correlation())
}

/// A method's functional at points where the density is `density` and the
/// squared length of its gradient is `gradient_squared` (needed for "pbe" and
/// "b3lyp"). Returns three arrays: the energy per electron, its energy
/// density's derivative with respect to the density, and with respect to the
/// squared gradient (None for "lda").
#[pyfunction]
#[pyo3(signature = (method, density, gradient_squared=None))]
#[allow(clippy::type_complexity)]
pub fn functional_values<'py>(
    py: Python<'py>,
    method: &str,
    density: PyReadonlyArray1<'py, f64>,
    gradient_squared: Option<PyReadonlyArray1<'py, f64>>,
) -> PyResult<(
    Bound<'py, PyArray1<f64>>,
    Bound<'py, PyArray1<f64>>,
    Option<Bound<'py, PyArray1<f64>>>,
)> {
    ensure_aligned(&density)?;
    if let Some(values) = &gradient_squared {
        ensure_aligned(values)?;
    }
    let functional = Functional::new(Method::parse(method)?)?;
    let values = functional.evaluate(
        density.as_array(),
        gradient_squared.as_ref().map(|values| values.as_array()),
    )?;
    Ok((
        values.energy_per_electron.into_pyarray(py),
        values.d_density.into_pyarray(py),
        values
            .d_gradient_squared
            .map(|values| values.into_pyarray(py)),
    ))
}

/// What a functional adds to an SCF step: its energy and its matrix.
#[pyclass(name = "ExchangeCorrelation", module = "orbitall.delphi", frozen)]
pub struct PyExchangeCorrelation {
    inner: ExchangeCorrelation,
}

#[pymethods]
impl PyExchangeCorrelation {
    /// The exchange-correlation energy, in Hartree.
    #[getter]
    fn energy(&self) -> f64 {
        self.inner.energy
    }

    /// The matrix V_xc to add to the Fock matrix, as a new array.
    #[getter]
    fn potential<'py>(&self, py: Python<'py>) -> Bound<'py, PyArray2<f64>> {
        self.inner.potential.to_pyarray(py)
    }

    /// The density summed over the grid, which should be the number of
    /// electrons.
    #[getter]
    fn electrons(&self) -> f64 {
        self.inner.electrons
    }

    fn __repr__(&self) -> String {
        format!(
            "ExchangeCorrelation(energy={}, electrons={})",
            self.inner.energy, self.inner.electrons
        )
    }
}

/// A method's exchange-correlation energy and matrix for a density matrix,
/// summed over a grid.
#[pyfunction]
pub fn exchange_correlation(
    py: Python<'_>,
    method: &str,
    basis: &PyBasis,
    grid: &PyGrid,
    density: PyReadonlyArray2<'_, f64>,
) -> PyResult<PyExchangeCorrelation> {
    ensure_aligned(&density)?;
    let method = Method::parse(method)?;
    let density = density.as_array().to_owned();
    // Nothing here calls Python, so let other threads run.
    let inner =
        py.detach(|| xc::exchange_correlation(method, &basis.inner, &grid.inner, density.view()))?;
    Ok(PyExchangeCorrelation { inner })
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

/// The energy of the electrons for any method, from its parts:
/// sum D H + (1/2) sum D J - (exact_exchange / 4) sum D K + xc_energy.
#[pyfunction]
#[pyo3(signature = (density, core_hamiltonian, coulomb, exchange, exact_exchange=1.0, xc_energy=0.0))]
pub fn scf_energy(
    density: PyReadonlyArray2<'_, f64>,
    core_hamiltonian: PyReadonlyArray2<'_, f64>,
    coulomb: PyReadonlyArray2<'_, f64>,
    exchange: PyReadonlyArray2<'_, f64>,
    exact_exchange: f64,
    xc_energy: f64,
) -> PyResult<f64> {
    ensure_aligned(&density)?;
    ensure_aligned(&core_hamiltonian)?;
    ensure_aligned(&coulomb)?;
    ensure_aligned(&exchange)?;
    Ok(scf::scf_energy(
        density.as_array(),
        core_hamiltonian.as_array(),
        coulomb.as_array(),
        exchange.as_array(),
        exact_exchange,
        xc_energy,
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
/// and also writes it to the config's `output` file if there is one. The
/// calculation's events go to the config's `log` file, or next to `output`,
/// if either is given.
#[pyfunction]
pub fn run<'py>(py: Python<'py>, config: &Bound<'py, PyAny>) -> PyResult<Bound<'py, PyAny>> {
    let config: Config = pythonize::depythonize(config)
        .map_err(|error| PyValueError::new_err(format!("config: {error}")))?;
    let log = config.log_path();
    config.check_outputs(None, config.output.as_deref(), log.as_deref())?;
    // Nothing in the calculation calls Python, so let other threads run.
    let result = py.detach(|| driver::run_logged(&config, log.as_deref()))?;
    if let Some(output) = &config.output {
        driver::write_result(&result, output)?;
    }
    pythonize::pythonize(py, &result)
        .map_err(|error| PyValueError::new_err(format!("result: {error}")))
}

/// Where a YAML input file's result and event stream go, as two paths.
#[pyfunction]
pub fn yaml_paths(input: PathBuf) -> PyResult<(PathBuf, PathBuf)> {
    Ok(driver::yaml_paths(&input)?)
}

/// Run a YAML input file as the `delphi` program does: write its result and
/// its event stream to their files, and return the result as a dict.
#[pyfunction]
pub fn run_yaml<'py>(py: Python<'py>, input: PathBuf) -> PyResult<Bound<'py, PyAny>> {
    let result = py.detach(|| driver::run_yaml_file(&input))?;
    pythonize::pythonize(py, &result)
        .map_err(|error| PyValueError::new_err(format!("result: {error}")))
}

// The event stream: see `stream.rs` and `orbitall/delphi/log/`.

/// Write an event from Python to the stream. `fields` is a JSON object.
/// structlog's last processor in `orbitall.delphi.log` calls this.
#[pyfunction]
pub fn emit(level: &str, event: &str, fields: &str) -> PyResult<()> {
    stream::emit_python(Severity::parse(level)?, event, fields);
    Ok(())
}

/// A span of the event stream, used as a context manager. When it closes, the
/// stream gets a `span closed` event with its name, its fields and how long
/// it took. Events and spans inside it, from Python or Rust, list it in their
/// `spans`.
#[pyclass(name = "Span", module = "orbitall.delphi.log", unsendable)]
pub struct PySpan {
    pending: Option<tracing::Span>,
    entered: Option<tracing::span::EnteredSpan>,
    log_sink: Option<SinkGuard>,
    run_id: Option<String>,
}

#[pymethods]
impl PySpan {
    /// A span named `name`. `fields` is a JSON object.
    #[new]
    #[pyo3(signature = (name, fields="{}", level="info"))]
    fn new(name: &str, fields: &str, level: &str) -> PyResult<PySpan> {
        Ok(PySpan {
            pending: Some(stream::python_span(Severity::parse(level)?, name, fields)),
            entered: None,
            log_sink: None,
            run_id: None,
        })
    }

    /// A calculation: a `run` span with a new `run_id`. If `log` is a path,
    /// the calculation's events are written there too, as JSON lines.
    #[staticmethod]
    #[pyo3(signature = (log=None))]
    fn run(log: Option<PathBuf>) -> PyResult<PySpan> {
        let run_id = stream::new_run_id();
        let log_sink = match log {
            Some(path) => Some(stream::attach_file(&path, Some(run_id.clone()))?),
            None => None,
        };
        Ok(PySpan {
            pending: Some(stream::run_span(&run_id)),
            entered: None,
            log_sink,
            run_id: Some(run_id),
        })
    }

    /// The calculation's id, for a span made by `Span.run`.
    #[getter]
    fn run_id(&self) -> Option<String> {
        self.run_id.clone()
    }

    fn __enter__(mut slf: PyRefMut<'_, Self>) -> PyRefMut<'_, Self> {
        if let Some(span) = slf.pending.take() {
            slf.entered = Some(span.entered());
        }
        slf
    }

    fn __exit__(
        &mut self,
        exception_type: &Bound<'_, PyAny>,
        exception: &Bound<'_, PyAny>,
        traceback: &Bound<'_, PyAny>,
    ) -> bool {
        let _ = (exception_type, exception, traceback);
        if let Some(entered) = self.entered.take() {
            // Dropping the last handle closes the span, which writes its
            // `span closed` event while the log file is still attached.
            drop(entered.exit());
        }
        self.log_sink.take();
        false
    }
}

/// Write the stream to a file, replacing what's in it. Returns an id for
/// `detach`.
#[pyfunction]
pub fn attach_file(path: PathBuf) -> PyResult<u64> {
    Ok(stream::attach_file(&path, None)?.keep())
}

/// Stop writing to a file or capture.
#[pyfunction]
pub fn detach(id: u64) {
    stream::detach(id);
}

/// Start keeping the stream's lines in memory. Returns an id for
/// `finish_capture`.
#[pyfunction]
pub fn start_capture() -> u64 {
    stream::start_capture().keep()
}

/// Stop a capture and return its lines, each a JSON object.
#[pyfunction]
pub fn finish_capture(id: u64) -> Vec<String> {
    stream::take_capture(id)
}

/// Choose what standard error shows: "auto", "text", "json" or "off".
/// Returns what it showed before.
#[pyfunction]
pub fn set_stderr(mode: &str) -> PyResult<&'static str> {
    Ok(stream::set_stderr(StderrMode::parse(mode)?).name())
}
