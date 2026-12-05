//! Python bindings: thin wrappers around `kernels`.
//!
//! No array data is copied, but each call has a small fixed cost for type,
//! borrow and alignment checks. The functions stay attached to the Python
//! interpreter because other threads could change the arrays if they detached
//! (released the GIL).

use ndarray::Dimension;
use numpy::{PyArray, PyUntypedArrayMethods};
use pyo3::exceptions::PyValueError;
use pyo3::prelude::*;

/// Reject misaligned arrays, such as fields of packed records.
///
/// rust-numpy doesn't check this when it makes a view, and reading misaligned
/// values through one is undefined behavior. Call this before `as_array` or
/// `as_array_mut`.
pub(crate) fn ensure_aligned<D: Dimension>(array: &Bound<'_, PyArray<f64, D>>) -> PyResult<()> {
    if array.is_aligned() {
        Ok(())
    } else {
        Err(PyValueError::new_err("array must be aligned"))
    }
}

/// Compiled extension module, imported as `orbitall.native`.
#[pymodule]
mod native {
    use numpy::{IntoPyArray, PyArray1, PyReadonlyArray1, PyReadwriteArray1};
    use pyo3::prelude::*;

    use super::ensure_aligned;
    use crate::kernels;

    // Delphi. The `orbitall.delphi` package gives these their public names.
    #[pymodule_export]
    use crate::delphi::python::{
        PyBasis, PyDiis, PyExchangeCorrelation, PyGrid, PyMolecule, PySpan, attach_file,
        core_guess, coulomb_exchange, density_matrix, detach, emit, exact_exchange,
        exchange_correlation, finish_capture, fock_matrix, functional_values,
        has_exchange_correlation, hf_energy, lebedev_grid, run, run_yaml, scf_energy, scf_error,
        set_stderr, solve_roothaan, start_capture, yaml_paths,
    };

    // Molsim. The `orbitall.molsim` package gives this its public name.
    #[pymodule_export]
    use crate::molsim::python::PyAtomState;

    #[pymodule_init]
    fn init(module: &Bound<'_, PyModule>) -> PyResult<()> {
        let _ = module;
        crate::delphi::stream::install();
        Ok(())
    }

    /// Return a greeting.
    #[pyfunction]
    fn hello(name: &str) -> String {
        kernels::hello(name)
    }

    /// Return the sum of squares of a 1-D float64 array, without copying it.
    #[pyfunction]
    fn sum_squares(values: PyReadonlyArray1<'_, f64>) -> PyResult<f64> {
        ensure_aligned(&values)?;
        Ok(kernels::sum_squares(values.as_array()))
    }

    /// Multiply a writable 1-D float64 array by `factor`, in place.
    #[pyfunction]
    fn scale_inplace(mut values: PyReadwriteArray1<'_, f64>, factor: f64) -> PyResult<()> {
        ensure_aligned(&values)?;
        kernels::scale_inplace(values.as_array_mut(), factor);
        Ok(())
    }

    /// Return the squares of 0 to n - 1. NumPy uses the memory Rust allocated.
    #[pyfunction]
    fn arange_squares(py: Python<'_>, n: usize) -> Bound<'_, PyArray1<f64>> {
        kernels::arange_squares(n).into_pyarray(py)
    }
}
