"""OrbitAll's Rust/Python package.

Units and conversion factors are in `orbitall.units`; see `UNITS.md` at the
root of the repo. Importing `orbitall` doesn't load it, or pint.

The functions here are hello-world and zero-copy NumPy examples, implemented
in Rust.
"""

from orbitall.native import arange_squares, hello, scale_inplace, sum_squares

__all__ = ["arange_squares", "hello", "scale_inplace", "sum_squares"]
