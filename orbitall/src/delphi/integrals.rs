//! Integrals over basis functions, computed by libcint.
//!
//! All values are in atomic units.

use std::os::raw::{c_int, c_void};
use std::ptr;

use ndarray::{Array2, Array4};

use super::basis::Basis;

/// The signature every libcint integral function shares (see its
/// `cint_funcs.h`). With `dims`, `opt` and `cache` null, libcint uses the
/// shells' own sizes, no optimizer and its own scratch memory.
type IntegralFunction = unsafe extern "C" fn(
    out: *mut f64,
    dims: *const c_int,
    shls: *const c_int,
    atm: *const c_int,
    natm: c_int,
    bas: *const c_int,
    nbas: c_int,
    env: *const f64,
    opt: *const c_void,
    cache: *mut f64,
) -> c_int;

macro_rules! libcint_functions {
    ($($name:ident),*) => {
        unsafe extern "C" {
            $(fn $name(
                out: *mut f64,
                dims: *const c_int,
                shls: *const c_int,
                atm: *const c_int,
                natm: c_int,
                bas: *const c_int,
                nbas: c_int,
                env: *const f64,
                opt: *const c_void,
                cache: *mut f64,
            ) -> c_int;)*
        }
    };
}

libcint_functions!(int1e_ovlp_sph, int1e_kin_sph, int1e_nuc_sph, int2e_sph);

/// Fill `buffer` with one block of integrals, for the given shells.
fn integrate(basis: &Basis, function: IntegralFunction, shells: &[usize], buffer: &mut [f64]) {
    let size: usize = shells
        .iter()
        .map(|&shell| basis.shells[shell].n_functions())
        .product();
    assert!(buffer.len() >= size, "integral buffer is too small");
    buffer[..size].fill(0.0);
    let shells: Vec<c_int> = shells.iter().map(|&shell| shell as c_int).collect();
    // SAFETY: the tables come from `Basis::new`, which lays them out as libcint
    // expects, and the buffer holds one value for every combination of the
    // shells' functions, which is all libcint writes.
    unsafe {
        function(
            buffer.as_mut_ptr(),
            ptr::null(),
            shells.as_ptr(),
            basis.atm.as_ptr(),
            basis.n_atoms() as c_int,
            basis.bas.as_ptr(),
            basis.n_shells() as c_int,
            basis.env.as_ptr(),
            ptr::null(),
            ptr::null_mut(),
        );
    }
}

/// The largest number of functions in one shell.
fn largest_shell(basis: &Basis) -> usize {
    basis
        .shells
        .iter()
        .map(|shell| shell.n_functions())
        .max()
        .unwrap_or(0)
}

/// A matrix of one-electron integrals, one row and column per basis function.
fn one_electron(basis: &Basis, function: IntegralFunction) -> Array2<f64> {
    let n = basis.n_functions;
    let mut matrix = Array2::zeros((n, n));
    let mut buffer = vec![0.0; largest_shell(basis).pow(2)];
    for row_shell in 0..basis.n_shells() {
        let rows = basis.shells[row_shell].n_functions();
        for column_shell in 0..basis.n_shells() {
            let columns = basis.shells[column_shell].n_functions();
            integrate(basis, function, &[row_shell, column_shell], &mut buffer);
            // libcint's blocks have the first index running fastest.
            for column in 0..columns {
                for row in 0..rows {
                    matrix[[
                        basis.offsets[row_shell] + row,
                        basis.offsets[column_shell] + column,
                    ]] = buffer[row + rows * column];
                }
            }
        }
    }
    matrix
}

/// The overlap matrix S: the integral of each pair of basis functions.
pub fn overlap(basis: &Basis) -> Array2<f64> {
    tracing::info_span!("overlap").in_scope(|| one_electron(basis, int1e_ovlp_sph))
}

/// The kinetic energy matrix T.
pub fn kinetic(basis: &Basis) -> Array2<f64> {
    tracing::info_span!("kinetic").in_scope(|| one_electron(basis, int1e_kin_sph))
}

/// The matrix V of the electrons' attraction to all the nuclei. Its values are
/// negative on the diagonal: attraction lowers the energy.
pub fn nuclear_attraction(basis: &Basis) -> Array2<f64> {
    tracing::info_span!("nuclear_attraction").in_scope(|| one_electron(basis, int1e_nuc_sph))
}

/// All the electron-repulsion integrals (ij|kl), as an array with four
/// indices. It has n^4 values, so this is only for small molecules.
pub fn electron_repulsion(basis: &Basis) -> Array4<f64> {
    tracing::info_span!("electron_repulsion").in_scope(|| all_electron_repulsion(basis))
}

fn all_electron_repulsion(basis: &Basis) -> Array4<f64> {
    let n = basis.n_functions;
    let mut integrals = Array4::zeros((n, n, n, n));
    let mut buffer = vec![0.0; largest_shell(basis).pow(4)];
    let shells = basis.n_shells();
    // (ij|kl) doesn't change when i and j swap, k and l swap, or the pairs
    // swap. So compute one of each set of eight shell blocks and copy it.
    for i_shell in 0..shells {
        for j_shell in 0..=i_shell {
            let pair = i_shell * (i_shell + 1) / 2 + j_shell;
            for k_shell in 0..=i_shell {
                for l_shell in 0..=k_shell {
                    if k_shell * (k_shell + 1) / 2 + l_shell > pair {
                        continue;
                    }
                    let block = [i_shell, j_shell, k_shell, l_shell];
                    integrate(basis, int2e_sph, &block, &mut buffer);
                    let sizes = block.map(|shell| basis.shells[shell].n_functions());
                    let starts = block.map(|shell| basis.offsets[shell]);
                    let mut position = 0;
                    for l in starts[3]..starts[3] + sizes[3] {
                        for k in starts[2]..starts[2] + sizes[2] {
                            for j in starts[1]..starts[1] + sizes[1] {
                                for i in starts[0]..starts[0] + sizes[0] {
                                    let value = buffer[position];
                                    position += 1;
                                    integrals[[i, j, k, l]] = value;
                                    integrals[[j, i, k, l]] = value;
                                    integrals[[i, j, l, k]] = value;
                                    integrals[[j, i, l, k]] = value;
                                    integrals[[k, l, i, j]] = value;
                                    integrals[[l, k, i, j]] = value;
                                    integrals[[k, l, j, i]] = value;
                                    integrals[[l, k, j, i]] = value;
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    integrals
}
