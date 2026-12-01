use ndarray::{Array1, array, s};
use template::kernels;

#[test]
fn hello_greets_by_name() {
    assert_eq!(kernels::hello("Rust"), "Hello, Rust!");
}

#[test]
fn sum_squares_adds_squared_elements() {
    assert_eq!(kernels::sum_squares(array![1.0, 2.0, 3.0].view()), 14.0);
}

#[test]
fn sum_squares_of_empty_array_is_zero() {
    assert_eq!(kernels::sum_squares(Array1::zeros(0).view()), 0.0);
}

#[test]
fn sum_squares_follows_strides() {
    let values = array![1.0, 100.0, 2.0, 100.0, 3.0];
    assert_eq!(kernels::sum_squares(values.slice(s![..;2])), 14.0);
}

#[test]
fn scale_inplace_changes_only_the_elements_in_the_view() {
    let mut values = array![1.0, 2.0, 3.0, 4.0];
    kernels::scale_inplace(values.slice_mut(s![..;2]), 10.0);
    assert_eq!(values, array![10.0, 2.0, 30.0, 4.0]);
}

#[test]
fn arange_squares_starts_at_zero_and_excludes_n() {
    assert_eq!(kernels::arange_squares(4), array![0.0, 1.0, 4.0, 9.0]);
}
