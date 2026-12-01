# OrbitAll package

The `orbitall` package: Rust and Python code, built with maturin and PyO3.

- `src/`: Rust code. `kernels.rs` is plain Rust; `bindings.rs` makes it available
  to Python.
- `pysrc/orbitall/`: Python code
- `tests/py/` and `tests/rust/`: tests

## Build and test

Use the main `orbitall` env (see [Setup](../README.md#setup)): activate it, or put
`micromamba run -n orbitall` before each command. In a
[worktree](../README.md#worktrees), use its own env instead, with
`micromamba run -n orbitall-<slug>`.

Run these from this folder (`orbitall/`):

```sh
maturin develop --locked    # rerun after changing Rust code
pytest                      # Python tests, in parallel with pytest-xdist
cargo test --locked         # Rust tests; these don't need Python
```

`maturin develop` makes a debug build. Add `--release` when measuring speed.

Always run Cargo and maturin from `orbitall/`, so they use the 14-day cooldown in
`.cargo/config.toml`. List each new Rust test file in `Cargo.toml` under its own
`[[test]]` section.
