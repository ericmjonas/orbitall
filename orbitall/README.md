# OrbitAll package

The `orbitall` package: Rust and Python code, built with maturin and PyO3.

- `src/`: Rust code. `kernels.rs` is plain Rust; `bindings.rs` makes it available
  to Python. `src/delphi/` is [Delphi](#delphi), and `src/bin/delphi.rs` is its
  program. `src/molsim/` is [molsim](#molsim).
- `pysrc/orbitall/`: Python code, including [tools for asking ChatGPT and
  Gemini questions](#ask-chatgpt-and-gemini)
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

## Units

Whenever code needs a unit or a conversion factor, it gets it from
`orbitall.units`, which holds the project's one
[pint](https://pint.readthedocs.io) unit registry:

```python
from orbitall import units

units.Quantity(1.0, "hartree").to("eV").magnitude
```

Don't type physical constants or conversion factors into code, and don't make
a registry of your own. `import orbitall` doesn't load `orbitall.units`, so
code that needs no units doesn't import pint. Not all existing code does this yet; new code must.
[`UNITS.md`](../UNITS.md) has the rules, which units we store, and how pint's
values differ from ASE's.

## Molsim

`orbitall.molsim` holds our own type for a molecule, `AtomState`, and stores
it and results computed for it in Parquet files.

### AtomState

A molecule's atoms, where they are and how they move, with its total charge
and multiplicity. It is enough to start a calculation on, or to continue a
molecular dynamics run from.

```python
from orbitall import molsim

water = molsim.AtomState(
    atomicnos=[8, 1, 1],
    positions=[[0.0, 0.0, 0.12], [0.0, 0.76, -0.47], [0.0, -0.76, -0.47]],
    charge=0,
    multiplicity=1,
)
water.positions  # a NumPy array of shape (3, 3), in Ångström
```

- **Units:** positions in Ångström, velocities in Å/fs, masses in atomic mass
  units. See [`UNITS.md`](../UNITS.md).
- **`charge` and `multiplicity` must be given.** Multiplicity is 2S + 1, and a
  state refuses one its electrons can't have.
- **`velocities` and `masses` are optional.** No masses means nobody chose
  them, not standard atomic weights.
- **From Python a state can't be changed**, and its arrays come back as new
  NumPy arrays. From Rust, `set_positions`, `set_velocities` and `set_masses`
  change one, with the same checks.

The type is Rust code, in `src/molsim/atom_state.rs`. Delphi still has its own
`Molecule`.

### Files

There are three schemas, and each includes the one before it:

| Schema | Columns |
|---|---|
| `schema.state` | one `AtomState` (`atomicnos`, `positions`, `charge`, `multiplicity`, `velocities`, `masses`) and `meta` |
| `schema.singlepoint` | those, and `energy` and `forces` |
| `schema.properties` | those, and every other property, each optional |

```python
from orbitall.molsim import schema

schema.singlepoint.write(
    "results.parquet",
    states,                                  # a list of AtomState
    meta=[{"name": "water"}, None],          # one dict per row, or None
    energy=[-2079.1, -31.7],                 # eV; example numbers
    forces=[forces_water, forces_hydrogen],  # (atoms, 3) arrays, in eV/Å
)
table = schema.singlepoint.read("results.parquet")  # a checked pyarrow Table
states = schema.singlepoint.states(table)
table["energy"].to_numpy()
```

- **A column's name fixes its meaning, unit, shape and sign.** They are all
  defined once, in `pysrc/orbitall/molsim/columns.py`. Units are in
  [`UNITS.md`](../UNITS.md).
- **`meta` is one JSON object per row**, for a row's name, where it came from,
  and the program and method that computed it.
- **Missing means null**, never NaN. A table with a NaN is refused.
- **A file names its schema** in its metadata. A `singlepoint` file can be
  read as `state`.
- **The Hessian is stored as its upper triangle.** Use `schema.pack_hessian`
  and `schema.unpack_hessian`.
- **polars and DuckDB read the files too.** If one of them rewrites a file, it
  loses the entry that names the schema: read it with pyarrow and pass the
  table to `schema.singlepoint.validate`.

The codec, `orbitall.molsim.codec`, turns `AtomState`s into Arrow columns
under a prefix, so one row can hold several states. Make a schema of your own
for that:

```python
import pyarrow as pa
from orbitall.molsim import codec, columns, schema

optimization = schema.Schema(
    "example.optimization",
    [
        *columns.state("initial_"),
        *columns.state("final_", optional=True),
        columns.META,
        columns.column("energy", prefix="final_"),
    ],
)
table = pa.table(
    {
        **codec.to_arrow(initials, prefix="initial_"),
        **codec.to_arrow(finals, prefix="final_"),  # None where it failed
        "final_energy": pa.array(energies),
    }
)
optimization.write("optimizations.parquet", table)
```

The codec and schemas are Python code and need pyarrow. Importing
`orbitall.molsim` for `AtomState` alone doesn't load it. Rust code can't read
or write these files. The reasons for the design are in
[`research/orbitall-data-types`](../research/orbitall-data-types/README.md).

## Delphi

`orbitall.delphi` is our own electronic structure program. So far it does
closed-shell Hartree–Fock and DFT (LDA, PBE and B3LYP) in the def2-SVP basis,
for hydrogen to krypton. The plan and results are in
[`research/delphi-01`](../research/delphi-01/README.md), and DFT is in
[`research/delphi-03`](../research/delphi-03/README.md).

It links two C libraries from the conda env: libcint, for integrals, and
libxc, for density functionals. `build.rs` finds them through `$CONDA_PREFIX`,
so build inside the env (activated, or with `micromamba run`). To use copies in
another folder, set `DELPHI_LIB_DIR`. Linear algebra is done by faer, a Rust
crate.

From Python, the pieces are separate calls, and the SCF loop is a short Python
function you can read in `pysrc/orbitall/delphi/scf.py`:

```python
from orbitall import delphi

molecule = delphi.Molecule.from_xyz("water.xyz", charge=0, multiplicity=1)
basis = delphi.Basis(molecule, "def2-svp")
result = delphi.hartree_fock(molecule, basis)
result.energy  # total energy, in Hartree
result = delphi.kohn_sham(molecule, basis, "b3lyp")  # or "lda", "pbe"
```

XYZ files are in Ångström; everything else is in atomic units (bohr and
Hartree). Multiplicity is 2S + 1. `Molecule.from_qcschema` reads a QCElemental
molecule file, which holds the charge and multiplicity too.

`delphi.run` does the same calculation entirely in Rust, from a dict:

```python
result = delphi.run(
    {"molecule": {"file": "water.xyz"}, "method": "hf", "basis": "def2-svp"}
)
result["scf_total_energy"]
```

The `delphi` program takes the same settings as a YAML file. There is an
example in [`delphi/examples/`](../delphi/examples/):

```sh
cargo build --locked --bin delphi
target/debug/delphi ../delphi/examples/water.yaml    # writes water.json and water.jsonl next to it
```

Paths in the YAML file are relative to that file. The result goes to the file
named by `output`, or to the input's name with `.json`. The event stream goes to
the file named by `log`, or next to the result with `.jsonl`. Delphi refuses to
write either over the molecule file or the input file, so a molecule file
`water.json` next to `water.yaml` needs an `output`. The exit status is 0 if
the calculation converged, 2 if it ran but didn't, and 1 for an error.

`method` is `hf`, `lda`, `pbe` or `b3lyp`. A molecule that isn't a singlet
gives a "not implemented" error.

**Every step emits structured events into one stream of JSON lines**, from
Rust (`tracing`) and Python (structlog) alike. The `delphi` program writes the
stream next to the result (`water.jsonl`, or the file named by `log`) and shows
readable progress on standard error. From Python, the stream goes to standard
error unless a file is named: `delphi.log.to_file(...)`, `hartree_fock(...,
log=...)`, or `log` or `output` in the config given to `delphi.run`.
`delphi.log.read` loads a stream file into pandas. See
`pysrc/orbitall/delphi/log.py` and
[`research/delphi-02`](../research/delphi-02/README.md). Delphi never writes to
standard output.

To run a calculation and watch it, use `python -m orbitall.delphi water.yaml`.
It writes the same files as the `delphi` program, and prints the calculation
as console text on standard output while it runs. `--view tui` opens a
terminal app instead, `--view web` serves a live web page, and `--report`
writes a static HTML report afterwards. The same four renderers show any
stream file: `python -m orbitall.delphi.log.reports --help`. The terminal app
needs the `textual` package.

Event fields can be lists, through `tracing`'s `valuable` support. That needs
`--cfg tracing_unstable`, which `.cargo/config.toml` sets. Cargo ignores that
setting when `RUSTFLAGS` is set; the build then stops with an error that says
so.

`maturin develop` may warn that it can't set an rpath without `patchelf`. That's
harmless here: `build.rs` already sets one.

Dev builds are optimized (`opt-level = 3` in `Cargo.toml`), because unoptimized
numerical code makes the tests take minutes.

## Ask ChatGPT and Gemini

`orbitall.tools.agents` sends a question to OpenAI's Responses API or Google's
Interactions API, using the vendor's SDK. In the project's env, run:

```sh
ask chatgpt "What is a Slater determinant?"
ask gemini --search --effort high "What's new in DFT?"
ask gemini --json - < question.txt
```

Add `--help` after `chatgpt` or `gemini` to see its options and default model. From
Python, use `ask_chatgpt` and `ask_gemini`. They return an `Answer`, or raise
`AgentError` if they can't get a complete one. The command then prints the error
to stderr and exits with a nonzero status.

Each question is separate, and both vendors charge for use. Don't send anything
you wouldn't share with the vendor. Requests set `store=False`, which turns off
storing responses to retrieve later, but vendors may still keep data under their
own policies.

Create keys with [OpenAI](https://platform.openai.com/api-keys) and
[Google AI Studio](https://aistudio.google.com/apikey). **Keep them secret.** Don't
put them in chat, code, logs or commits. Set the ones you need in your terminal,
and start any agent that needs them from that same terminal:

```sh
printf 'OpenAI API key: '; read -rs OPENAI_API_KEY; echo
printf 'Gemini API key: '; read -rs GEMINI_API_KEY; echo
export OPENAI_API_KEY GEMINI_API_KEY
```

The tests use fake keys and a local server, so they don't need real keys or
cost anything.

The SDKs are in `environment.yml`. If your env is older, add them, following
[the cooldown rules](../SECURITY.md):

```sh
MAMBA_EXCLUDE_NEWER=14d micromamba install -n <env> 'openai>=3' 'google-genai>=3'
```

Then [build the package](#build-and-test) to install the `ask` command.
