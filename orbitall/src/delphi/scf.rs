//! The steps of a closed-shell self-consistent field (SCF) calculation.
//!
//! Each function is one line of the textbook loop, so the loop itself can be
//! written out in Python (`orbitall.delphi.scf`) or in Rust (`driver`).
//!
//! The density matrix D counts both electrons of each occupied orbital, so
//! trace(D S) is the number of electrons.

use ndarray::{Array1, Array2, ArrayView2, ArrayView4, s};

use super::error::{Error, Result};
use super::linalg;

fn same_shape(first: &ArrayView2<'_, f64>, second: &ArrayView2<'_, f64>) -> Result<()> {
    if first.dim() == second.dim() && first.nrows() == first.ncols() {
        Ok(())
    } else {
        Err(Error::Input(format!(
            "matrices must be square and the same size, got {:?} and {:?}",
            first.dim(),
            second.dim()
        )))
    }
}

/// Solve the Roothaan equations F C = S C e.
///
/// Returns the orbital energies e, lowest first, and the orbital coefficients
/// C, one orbital per column, with C^T S C = 1.
pub fn solve_roothaan(
    fock: ArrayView2<'_, f64>,
    overlap: ArrayView2<'_, f64>,
) -> Result<(Array1<f64>, Array2<f64>)> {
    tracing::debug_span!("eigenproblem")
        .in_scope(|| linalg::symmetric_generalized_eigen(fock, overlap))
}

/// The density matrix of a closed-shell molecule: D = 2 C_occ C_occ^T, where
/// C_occ holds the n_electrons / 2 lowest orbitals.
pub fn density_matrix(
    coefficients: ArrayView2<'_, f64>,
    n_electrons: usize,
) -> Result<Array2<f64>> {
    if n_electrons % 2 != 0 {
        return Err(Error::NotImplemented(format!(
            "open shells: {n_electrons} electrons can't all be paired"
        )));
    }
    let occupied = n_electrons / 2;
    if occupied > coefficients.ncols() {
        return Err(Error::Input(format!(
            "{n_electrons} electrons need {occupied} orbitals, but there are only {}",
            coefficients.ncols()
        )));
    }
    let occupied_orbitals = coefficients.slice(s![.., ..occupied]);
    Ok(occupied_orbitals.dot(&occupied_orbitals.t()) * 2.0)
}

/// The starting density: the orbitals of one electron that feels only the
/// nuclei, filled as if the electrons didn't repel each other.
pub fn core_guess(
    core_hamiltonian: ArrayView2<'_, f64>,
    overlap: ArrayView2<'_, f64>,
    n_electrons: usize,
) -> Result<Array2<f64>> {
    let (_, coefficients) = solve_roothaan(core_hamiltonian, overlap)?;
    density_matrix(coefficients.view(), n_electrons)
}

/// The Coulomb matrix J and the exchange matrix K of a density:
/// J_ij = sum_kl (ij|kl) D_kl and K_ij = sum_kl (ik|jl) D_kl.
pub fn coulomb_exchange(
    electron_repulsion: ArrayView4<'_, f64>,
    density: ArrayView2<'_, f64>,
) -> Result<(Array2<f64>, Array2<f64>)> {
    let n = density.nrows();
    if density.ncols() != n || electron_repulsion.dim() != (n, n, n, n) {
        return Err(Error::Input(format!(
            "a density of shape {:?} needs integrals of shape {:?}, got {:?}",
            density.dim(),
            (n, n, n, n),
            electron_repulsion.dim()
        )));
    }
    let span = tracing::debug_span!("coulomb_exchange").entered();
    let mut coulomb = Array2::zeros((n, n));
    let mut exchange = Array2::zeros((n, n));
    for i in 0..n {
        for j in 0..n {
            coulomb[[i, j]] = electron_repulsion
                .slice(s![i, j, .., ..])
                .iter()
                .zip(density.iter())
                .map(|(integral, density_value)| integral * density_value)
                .sum();
        }
        for k in 0..n {
            let density_row = density.row(k);
            for j in 0..n {
                exchange[[i, j]] += electron_repulsion.slice(s![i, k, j, ..]).dot(&density_row);
            }
        }
    }
    drop(span);
    Ok((coulomb, exchange))
}

/// The Fock matrix, built from its parts:
/// F = H + J - (exact_exchange / 2) K + V_xc.
///
/// Hartree-Fock is `exact_exchange` 1 with no exchange-correlation matrix.
/// A density functional uses a smaller fraction and adds V_xc.
pub fn fock_matrix(
    core_hamiltonian: ArrayView2<'_, f64>,
    coulomb: ArrayView2<'_, f64>,
    exchange: ArrayView2<'_, f64>,
    exact_exchange: f64,
    exchange_correlation: Option<ArrayView2<'_, f64>>,
) -> Result<Array2<f64>> {
    same_shape(&core_hamiltonian, &coulomb)?;
    same_shape(&core_hamiltonian, &exchange)?;
    let mut fock = &core_hamiltonian + &coulomb - &exchange * (exact_exchange / 2.0);
    if let Some(exchange_correlation) = exchange_correlation {
        same_shape(&core_hamiltonian, &exchange_correlation)?;
        fock += &exchange_correlation;
    }
    Ok(fock)
}

/// The Hartree-Fock energy of the electrons: (1/2) sum_ij D_ij (H_ij + F_ij).
/// Add the nuclear repulsion to get the total energy.
pub fn hf_energy(
    density: ArrayView2<'_, f64>,
    core_hamiltonian: ArrayView2<'_, f64>,
    fock: ArrayView2<'_, f64>,
) -> Result<f64> {
    same_shape(&density, &core_hamiltonian)?;
    same_shape(&density, &fock)?;
    Ok(0.5 * (&density * &(&core_hamiltonian + &fock)).sum())
}

/// The energy of the electrons for any method, from its parts:
/// sum D H + (1/2) sum D J - (exact_exchange / 4) sum D K + E_xc.
///
/// The first term is the one-electron energy, the next two are the Coulomb
/// repulsion and exact exchange, and `xc_energy` is a functional's
/// exchange-correlation energy (0 for Hartree-Fock). Add the nuclear repulsion
/// to get the total energy.
pub fn scf_energy(
    density: ArrayView2<'_, f64>,
    core_hamiltonian: ArrayView2<'_, f64>,
    coulomb: ArrayView2<'_, f64>,
    exchange: ArrayView2<'_, f64>,
    exact_exchange: f64,
    xc_energy: f64,
) -> Result<f64> {
    same_shape(&density, &core_hamiltonian)?;
    same_shape(&density, &coulomb)?;
    same_shape(&density, &exchange)?;
    let one_electron = (&density * &core_hamiltonian).sum();
    let coulomb_energy = 0.5 * (&density * &coulomb).sum();
    let exchange_energy = -0.25 * exact_exchange * (&density * &exchange).sum();
    Ok(one_electron + coulomb_energy + exchange_energy + xc_energy)
}

/// How far the density is from self-consistent: F D S - S D F. It is zero
/// when the orbitals that made D are eigenvectors of F.
pub fn scf_error(
    fock: ArrayView2<'_, f64>,
    density: ArrayView2<'_, f64>,
    overlap: ArrayView2<'_, f64>,
) -> Result<Array2<f64>> {
    same_shape(&fock, &density)?;
    same_shape(&fock, &overlap)?;
    let fds = fock.dot(&density).dot(&overlap);
    Ok(&fds - &fds.t())
}

/// DIIS (direct inversion in the iterative subspace), Pulay's way to make an
/// SCF calculation converge faster.
///
/// It remembers the last few Fock matrices and their errors, and returns the
/// mix of them whose combined error is smallest.
#[derive(Debug, Clone)]
pub struct Diis {
    max_vectors: usize,
    focks: Vec<Array2<f64>>,
    errors: Vec<Array2<f64>>,
}

impl Diis {
    /// Remember at most `max_vectors` Fock matrices. With 0 or 1, `extrapolate`
    /// returns each Fock matrix unchanged.
    pub fn new(max_vectors: usize) -> Diis {
        Diis {
            max_vectors,
            focks: Vec::new(),
            errors: Vec::new(),
        }
    }

    /// How many Fock matrices are remembered now.
    pub fn n_vectors(&self) -> usize {
        self.focks.len()
    }

    /// Add a Fock matrix and its error (see `scf_error`), and return the
    /// extrapolated Fock matrix.
    pub fn extrapolate(
        &mut self,
        fock: ArrayView2<'_, f64>,
        error: ArrayView2<'_, f64>,
    ) -> Result<Array2<f64>> {
        same_shape(&fock, &error)?;
        if self.max_vectors < 2 {
            return Ok(fock.to_owned());
        }
        let span = tracing::debug_span!("diis").entered();
        let mixed = self.mix(fock, error);
        drop(span);
        mixed
    }

    fn mix(
        &mut self,
        fock: ArrayView2<'_, f64>,
        error: ArrayView2<'_, f64>,
    ) -> Result<Array2<f64>> {
        if let Some(previous) = self.focks.first()
            && previous.dim() != fock.dim()
        {
            return Err(Error::Input(format!(
                "this Diis holds matrices of shape {:?}, got {:?}",
                previous.dim(),
                fock.dim()
            )));
        }
        self.focks.push(fock.to_owned());
        self.errors.push(error.to_owned());
        if self.focks.len() > self.max_vectors {
            self.focks.remove(0);
            self.errors.remove(0);
        }
        let count = self.focks.len();
        if count == 1 {
            return Ok(fock.to_owned());
        }

        // Minimize the size of sum_i c_i error_i with sum_i c_i = 1. With a
        // Lagrange multiplier, that is these linear equations.
        let mut matrix = Array2::zeros((count + 1, count + 1));
        let mut right_side = Array1::zeros(count + 1);
        for first in 0..count {
            for second in 0..=first {
                let product = (&self.errors[first] * &self.errors[second]).sum();
                matrix[[first, second]] = product;
                matrix[[second, first]] = product;
            }
            matrix[[first, count]] = -1.0;
            matrix[[count, first]] = -1.0;
        }
        right_side[count] = -1.0;

        match linalg::solve_linear(matrix.view(), right_side.view()) {
            Ok(solution) => {
                let mut mixed = Array2::zeros(fock.dim());
                for (weight, stored) in solution.iter().zip(&self.focks) {
                    mixed.scaled_add(*weight, stored);
                }
                Ok(mixed)
            }
            // The stored errors have become linearly dependent, which happens
            // near convergence. Start again from this Fock matrix.
            Err(Error::Numerical(_)) => {
                self.focks.drain(..count - 1);
                self.errors.drain(..count - 1);
                Ok(fock.to_owned())
            }
            Err(error) => Err(error),
        }
    }
}

/// The largest absolute value in a matrix.
pub fn max_abs(matrix: ArrayView2<'_, f64>) -> f64 {
    matrix
        .iter()
        .fold(0.0, |largest, value| largest.max(value.abs()))
}
