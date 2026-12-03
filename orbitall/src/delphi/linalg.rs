//! The two linear-algebra problems Delphi needs, solved by faer.

use faer::linalg::solvers::Solve;
use faer::linalg::triangular_solve::{
    solve_lower_triangular_in_place, solve_upper_triangular_in_place,
};
use faer::{Mat, Par, Side};
use ndarray::{Array1, Array2, ArrayView1, ArrayView2};

use super::error::{Error, Result};

fn square_size(matrix: &ArrayView2<'_, f64>, name: &str) -> Result<usize> {
    let (rows, columns) = matrix.dim();
    if rows == columns {
        Ok(rows)
    } else {
        Err(Error::Input(format!(
            "{name} must be square, got {rows} by {columns}"
        )))
    }
}

fn to_faer(matrix: &ArrayView2<'_, f64>) -> Mat<f64> {
    Mat::from_fn(matrix.nrows(), matrix.ncols(), |row, column| {
        matrix[[row, column]]
    })
}

/// Solve A x = lambda B x for symmetric A and symmetric positive-definite B.
///
/// Returns the eigenvalues, lowest first, and a matrix whose column `i` is the
/// eigenvector of eigenvalue `i`. The eigenvectors X satisfy X^T B X = 1.
pub fn symmetric_generalized_eigen(
    a: ArrayView2<'_, f64>,
    b: ArrayView2<'_, f64>,
) -> Result<(Array1<f64>, Array2<f64>)> {
    let n = square_size(&a, "the matrix")?;
    if square_size(&b, "the overlap matrix")? != n {
        return Err(Error::Input(format!(
            "the two matrices must have the same size, got {n} and {}",
            b.nrows()
        )));
    }

    // Write B = L L^T (Cholesky). Then A x = lambda B x becomes the ordinary
    // problem A' y = lambda y, with A' = L^-1 A L^-T and x = L^-T y.
    let cholesky = to_faer(&b).llt(Side::Lower).map_err(|_| {
        Error::Numerical(
            "the overlap matrix is not positive definite: \
             the basis functions are linearly dependent"
                .into(),
        )
    })?;
    let lower = cholesky.L();

    // L^-1 A, then its transpose A L^-T, then L^-1 (A L^-T) = A'.
    let mut reduced = to_faer(&a);
    solve_lower_triangular_in_place(lower, reduced.as_mut(), Par::Seq);
    let mut reduced = reduced.transpose().to_owned();
    solve_lower_triangular_in_place(lower, reduced.as_mut(), Par::Seq);

    let eigen = reduced
        .self_adjoint_eigen(Side::Lower)
        .map_err(|_| Error::Numerical("the eigenvalue solver did not converge".into()))?;
    let values = eigen.S().column_vector();
    let mut vectors = eigen.U().to_owned();
    solve_upper_triangular_in_place(lower.transpose(), vectors.as_mut(), Par::Seq);

    Ok((
        Array1::from_shape_fn(n, |index| values[index]),
        Array2::from_shape_fn((n, n), |(row, column)| vectors[(row, column)]),
    ))
}

/// Solve the linear equations A x = b.
pub fn solve_linear(a: ArrayView2<'_, f64>, b: ArrayView1<'_, f64>) -> Result<Array1<f64>> {
    let n = square_size(&a, "the matrix")?;
    if b.len() != n {
        return Err(Error::Input(format!(
            "a {n} by {n} matrix needs a right-hand side of length {n}, got {}",
            b.len()
        )));
    }
    let right_side = Mat::from_fn(n, 1, |row, _| b[row]);
    let solution = to_faer(&a).partial_piv_lu().solve(&right_side);
    let solution = Array1::from_shape_fn(n, |row| solution[(row, 0)]);
    // A singular matrix makes the solver divide by zero.
    if solution.iter().all(|value| value.is_finite()) {
        Ok(solution)
    } else {
        Err(Error::Numerical(
            "the linear equations have no unique solution".into(),
        ))
    }
}
