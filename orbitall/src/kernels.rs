//! Plain Rust code with no Python dependency. Test it in `tests/rust/`.
//!
//! Array functions take `ndarray` views, which borrow the caller's memory.

use ndarray::{Array1, ArrayView1, ArrayViewMut1};

pub fn hello(name: &str) -> String {
    format!("Hello, {name}!")
}

/// Read a borrowed array without copying it.
pub fn sum_squares(values: ArrayView1<'_, f64>) -> f64 {
    values.iter().map(|value| value * value).sum()
}

/// Modify a borrowed array in place.
pub fn scale_inplace(mut values: ArrayViewMut1<'_, f64>, factor: f64) {
    values.mapv_inplace(|value| value * factor);
}

/// Allocate an array holding `0², 1², …, (n - 1)²`.
pub fn arange_squares(n: usize) -> Array1<f64> {
    Array1::from_shape_fn(n, |index| {
        let value = index as f64;
        value * value
    })
}
