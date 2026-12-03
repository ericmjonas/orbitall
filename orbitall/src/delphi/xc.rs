//! Exchange-correlation functionals. Not implemented yet: this is the
//! interface the rest of Delphi is written against.

use ndarray::{Array2, ArrayView2};

use super::basis::Basis;
use super::error::{Error, Result};
use super::grid::Grid;
use super::method::Method;

/// What a functional adds to an SCF step.
#[derive(Debug, Clone)]
pub struct ExchangeCorrelation {
    /// The exchange-correlation energy, in Hartree.
    pub energy: f64,
    /// The matrix V_xc to add to the Fock matrix.
    pub potential: Array2<f64>,
}

/// Evaluate a method's exchange-correlation energy and potential for a
/// density, by integrating on a grid.
pub fn exchange_correlation(
    method: Method,
    basis: &Basis,
    grid: &Grid,
    density: ArrayView2<'_, f64>,
) -> Result<ExchangeCorrelation> {
    let functions = basis.n_functions;
    let points = grid.weights.len();
    let size = density.nrows();
    Err(Error::NotImplemented(format!(
        "exchange-correlation for method {:?} ({functions} functions, {points} grid points, \
         density of size {size})",
        method.name()
    )))
}
