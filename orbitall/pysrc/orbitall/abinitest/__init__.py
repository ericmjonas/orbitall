"""Abinitest: evaluate methods against benchmarks.

A method is anything that computes properties of molecules: a neural network
potential, a quantum chemistry program, our own DFT code. Abinitest sets what a
method predicts against reference data, row by row, and keeps the result as
Parquet files built on molsim's schemas.

- `datamodel`: the files, their paths and their schemas
- `kinds`: the kinds of benchmark, such as relative energies and forces, one
  module each
- `store`: reads, writes and finds the files, locally or on S3
- `evaluate`: sets every prediction against every benchmark it can answer
- `synthdata`: simulated examples of every file

The whole data model is described in `orbitall/docs/ABINITEST.md`. To run it,
see `abinitest/README.md` at the root of the repo.

It needs pyarrow, fsspec, pyyaml and click (the `abinitest` extra), and s3fs
to read or write S3.
"""
