//! The integration grid for density functionals. Not implemented yet: this is
//! the interface the rest of Delphi is written against.

use ndarray::{Array1, Array2};

use super::error::{Error, Result};
use super::molecule::Molecule;

/// Points in space and their weights. The integral of a function is the sum
/// of weight times value over the points.
#[derive(Debug, Clone)]
pub struct Grid {
    /// Positions in bohr, one row per point.
    pub points: Array2<f64>,
    pub weights: Array1<f64>,
}

impl Grid {
    /// Build a grid around the atoms of a molecule. A higher level has more
    /// points.
    pub fn new(molecule: &Molecule, level: u32) -> Result<Grid> {
        let atoms = molecule.n_atoms();
        Err(Error::NotImplemented(format!(
            "integration grids (asked for level {level} on {atoms} atoms)"
        )))
    }
}
