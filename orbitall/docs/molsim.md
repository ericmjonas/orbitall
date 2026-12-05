# Molsim

`orbitall.molsim` has our own type for a molecule, `AtomState`, and stores it,
and results computed for it, in Parquet files.

- `AtomState` is Rust code with a Python wrapper.
- The codec and the schemas are Python code, and need pyarrow.

Why it is designed this way, with what we learned from QCSchema, ASE and
OMol25, is in
[`research/orbitall-data-types`](../../research/orbitall-data-types/README.md).

## In short

```python
import numpy as np
from orbitall import molsim
from orbitall.molsim import schema

water = molsim.AtomState(
    atomicnos=[8, 1, 1],
    positions=[[0.0, 0.0, 0.12], [0.0, 0.76, -0.47], [0.0, -0.76, -0.47]],
    charge=0,
    multiplicity=1,
)

# Example numbers, not results.
schema.singlepoint.write(
    "water.parquet",
    [water],
    meta=[{"name": "water", "method": "example"}],
    energy=[-2079.1],
    forces=[np.zeros((3, 3))],
)

table = schema.singlepoint.read("water.parquet")   # a checked pyarrow Table
schema.singlepoint.states(table)                   # [AtomState(3 atoms, ...)]
table["energy"].to_numpy()                         # array([-2079.1])
```

## Units

Lengths are in Ångström, energies in eV, masses in atomic mass units and
charges in units of the elementary charge, as in ASE. Velocities are in Å/fs,
which is not ASE's velocity unit. The values of the units are pint's; see
[`UNITS.md`](../../UNITS.md).

**A column's name fixes its unit.** `forces` is always in eV/Å. A file can't
choose its own, so nothing has to look units up. The unit strings in the
tables below are ones `orbitall.units` reads:

```python
from orbitall import units
from orbitall.molsim import columns

units.Quantity(table["energy"].to_numpy(), columns.BY_NAME["energy"].unit).to("hartree")
```

## AtomState

The state of a molecule: enough to start a calculation on, or to continue a
molecular dynamics run from.

| Field | Type | Unit | |
|---|---|---|---|
| `atomicnos` | N whole numbers, 1 to 118 | | Atomic numbers. |
| `positions` | N × 3 | Å | |
| `charge` | whole number | e | The total charge. Must be given. |
| `multiplicity` | whole number | | 2S + 1: 1 for a singlet, 2 for a doublet. Must be given. |
| `velocities` | N × 3, or None | Å/fs | |
| `masses` | N, or None | amu | None means nobody chose them. It doesn't mean standard atomic weights. |

It also has `n_atoms`, and `n_electrons`: the atomic numbers' sum, less the
charge.

**A state checks itself when it's made**, so one that exists is valid. It
raises `ValueError` unless:

- it has at least one atom, and every atomic number is an element;
- every array has one entry per atom, and every number is finite;
- masses are greater than zero;
- its electrons can have the multiplicity. Water, with 10 electrons, can be a
  singlet or a triplet, never a doublet.

**`charge` and `multiplicity` have no defaults.** Other formats keep them as
optional side data, and lose them.

**From Python a state can't be changed.** Its arrays come back as new NumPy
arrays, so changing one doesn't change the state. Make a new state instead.
Two states are equal if all their values are.

**From Rust**, `orbitall::molsim::AtomState` has the same checks, and
`set_positions`, `set_velocities` and `set_masses` change one in place. A
change that fails leaves the state as it was. It holds its values in the units
above and converts nothing, so it needs no physical constants.

It leaves out ghost atoms, fragments, isotope labels and bonds. We aren't
concerned with periodic systems, so there is no cell.

## The schemas

A schema is a named list of columns. There are three, and each includes the
one before it:

| Schema | In Python | Columns |
|---|---|---|
| `molsim.state` | `schema.state` | one `AtomState`, and `meta` |
| `molsim.singlepoint` | `schema.singlepoint` | those, and `energy` and `forces` |
| `molsim.properties` | `schema.properties` | those, and every other property, each optional |

- **The columns are flat.** Including means having the same columns, not
  nesting one inside another. So a `molsim.singlepoint` file read as
  `molsim.state` just uses fewer columns.
- **A file has exactly its schema's columns.** Optional ones nobody filled in
  are written as nulls. That costs about 160 bytes per column.
- **A row of results repeats the state it was computed for.** A results file
  stands alone.
- **Missing means null**, never NaN, zero or an empty list. A table with a NaN
  is refused.
- **`meta` is one JSON object per row**, or null. It has no required keys. Put
  a row's name there, where it came from, and the program, method and basis of
  a calculation. Those have no columns of their own. Nothing can filter on a
  key inside `meta` without reading every row's JSON, so a key that needs
  filtering on often should become a column.

### Write

```python
schema.properties.write(
    "results.parquet",
    states,                           # one AtomState per row
    meta=[{"name": "water"}, None],   # one dict per row, or None
    energy=[-2079.1, -31.7],
    forces=[forces_water, forces_hydrogen],
    dipole=[[0.0, 0.0, 0.4], None],   # None where a row has no value
)
```

Each argument after `meta` is named after a column, and gives one value per
row: a number, or an array of the column's shape, or None. `write` checks
everything before it writes:

- a required column has no nulls;
- a per-atom column has one entry per atom of its row's state;
- every float is finite;
- every `meta` is a JSON object.

`schema.properties.table(...)` takes the same arguments and gives the checked
table without writing it. `write` also accepts a pyarrow Table you made
yourself, and checks it the same way.

### Read

```python
table = schema.singlepoint.read("results.parquet")
states = schema.singlepoint.states(table)   # a list of AtomState
metas = schema.singlepoint.meta(table)      # a list of dicts, or None
energies = table["energy"].to_numpy()
```

`read` gives a pyarrow Table with exactly the schema's columns and types, and
makes the same checks as `write`. It refuses a file that doesn't name this
schema or one that includes it.

For a whole dataset, work with the table, not with one `AtomState` per row.
All of a column's numbers are one NumPy array, without copying:

```python
column = table["positions"].combine_chunks()
xyz = column.values.values.to_numpy().reshape(-1, 3)   # every atom of every row
starts = column.offsets.to_numpy()                     # where each row begins
```

### The Hessian

`hessian` holds the upper triangle of the 3N × 3N matrix of second
derivatives, row by row: entries (1,1), (1,2), … (1,3N), (2,2), (2,3), and so
on. That is 3N(3N + 1)/2 numbers. The coordinates are in the order x, y, z of
atom 1, then atom 2.

```python
schema.properties.write(path, states, ..., hessian=[schema.pack_hessian(matrix)])
matrix = schema.unpack_hessian(table["hessian"][0].values.to_numpy())
```

`pack_hessian` refuses a matrix that isn't symmetric.

## The columns

These tables are written from `pysrc/orbitall/molsim/columns.py`, where every
column is defined once. After changing a column there, run this from
`orbitall/`, and a test fails until you do:

```sh
python -m orbitall.molsim.columns docs/molsim.md
```

In "Shape", `natoms` is the number of atoms in the row's state, `hessian` is
described [above](#the-hessian), and `orbitals` is any length.

### `molsim.state`

<!-- columns: state -->
| Column | Type | Shape | Unit | Required | Meaning |
|---|---|---|---|---|---|
| `atomicnos` | uint8 | natoms |  | yes | Atomic numbers. |
| `positions` | float64 | natoms × 3 | `angstrom` | yes | Positions. |
| `charge` | int32 | 1 | `e` | yes | The total charge. |
| `multiplicity` | int32 | 1 |  | yes | 2S + 1: 1 for a singlet, 2 for a doublet. |
| `velocities` | float64 | natoms × 3 | `angstrom / fs` |  | Velocities. |
| `masses` | float64 | natoms | `amu` |  | Masses. Null means nobody chose them, not standard atomic weights. |
| `meta` | text | 1 |  |  | One JSON object for the row: its name, where it came from, the program and method that computed it. No required keys. |
<!-- end columns -->

### `molsim.singlepoint` adds

<!-- columns: singlepoint -->
| Column | Type | Shape | Unit | Required | Meaning |
|---|---|---|---|---|---|
| `energy` | float64 | 1 | `eV` | yes | The total energy as the method defines it, with the nuclear repulsion and any dispersion term. Nothing subtracted. |
| `forces` | float64 | natoms × 3 | `eV / angstrom` | yes | Minus the gradient of `energy`. |
<!-- end columns -->

### `molsim.properties` adds

<!-- columns: properties -->
| Column | Type | Shape | Unit | Required | Meaning |
|---|---|---|---|---|---|
| `hessian` | float64 | hessian | `eV / angstrom ** 2` |  | The upper triangle of the second derivatives of `energy` in Cartesian coordinates, row by row. Not mass-weighted. Coordinates are x, y, z of atom 1, then atom 2. |
| `dipole` | float64 | 3 | `e * angstrom` |  | The dipole of nuclei and electrons, about the origin of `positions`. |
| `quadrupole` | float64 | 3 × 3 | `e * angstrom ** 2` |  | The sum of charge x r x r about the same origin, row by row. Not traceless. |
| `polarizability` | float64 | 3 × 3 | `e ** 2 * angstrom ** 2 / eV` |  | The static dipole polarizability, row by row. |
| `mulliken_charges` | float64 | natoms | `e` |  | Partial charges, by the mulliken scheme. |
| `lowdin_charges` | float64 | natoms | `e` |  | Partial charges, by the lowdin scheme. |
| `nbo_charges` | float64 | natoms | `e` |  | Partial charges, by the nbo scheme. |
| `hirshfeld_charges` | float64 | natoms | `e` |  | Partial charges, by the hirshfeld scheme. |
| `mbis_charges` | float64 | natoms | `e` |  | Partial charges, by the mbis scheme. |
| `mulliken_spins` | float64 | natoms |  |  | Unpaired electrons on each atom, by the mulliken scheme. |
| `lowdin_spins` | float64 | natoms |  |  | Unpaired electrons on each atom, by the lowdin scheme. |
| `nbo_spins` | float64 | natoms |  |  | Unpaired electrons on each atom, by the nbo scheme. |
| `s_squared` | float64 | 1 |  |  | <S^2>. Its ideal value is S(S + 1). |
| `orbital_energies_alpha` | float64 | orbitals | `eV` |  | Orbital energies, lowest first. |
| `orbital_energies_beta` | float64 | orbitals | `eV` |  | The same for beta spin. Null for a restricted calculation. |
| `orbital_occupations_alpha` | float64 | orbitals |  |  | Electrons in each orbital. |
| `orbital_occupations_beta` | float64 | orbitals |  |  | The same for beta spin. Null for a restricted calculation. |
| `homo_energy_alpha` | float64 | 1 | `eV` |  | The highest occupied orbital's energy. |
| `homo_energy_beta` | float64 | 1 | `eV` |  | The same for beta spin. |
| `lumo_energy_alpha` | float64 | 1 | `eV` |  | The lowest unoccupied orbital's energy. |
| `lumo_energy_beta` | float64 | 1 | `eV` |  | The same for beta spin. |
| `nuclear_repulsion_energy` | float64 | 1 | `eV` |  | The repulsion between the nuclei. |
| `one_electron_energy` | float64 | 1 | `eV` |  | The one-electron (core Hamiltonian) energy. |
| `two_electron_energy` | float64 | 1 | `eV` |  | The Coulomb repulsion and exact exchange. |
| `xc_energy` | float64 | 1 | `eV` |  | The functional's exchange-correlation energy. |
| `vv10_energy` | float64 | 1 | `eV` |  | The VV10 nonlocal correlation energy. |
| `dispersion_energy` | float64 | 1 | `eV` |  | A dispersion correction added to the functional. |
| `scf_converged` | bool | 1 |  |  | Whether the SCF loop converged. |
| `n_scf_steps` | int32 | 1 |  |  | How many SCF steps were taken. |
| `n_basis` | int32 | 1 |  |  | The number of basis functions. |
| `n_ecp_electrons` | int32 | 1 |  |  | Electrons replaced by effective core potentials. |
| `integrated_electrons` | float64 | 1 |  |  | The density summed over the integration grid. How far it is from the true count shows how good the grid is. |
| `warnings` | text | any |  |  | The program's warnings. |
<!-- end columns -->

### Adding a column

1. **Define it completely first:** one meaning, one unit, one shape, one sign.
   If two programs disagree, whatever imports their data converts.
2. **Don't store what the other columns give exactly:** no atom counts,
   formulas or HOMO–LUMO gaps.
3. **Per-atom and per-orbital columns say which scheme or spin** in their
   name. There is no bare `charges`: it would be one letter from `charge`, the
   total.
4. **A length never depends on another column's value.**
5. **Trial columns start with `x_`.** No schema lists them, so `read` and
   `validate` drop them.

Adding an optional column raises the middle number of the version, which is in
every file. Changing what a column means raises the first. A reader refuses a
file whose first number is higher than its own.

## Several states in one row

The codec, `orbitall.molsim.codec`, turns `AtomState`s into Arrow columns and
back, under a prefix. With the prefix `final_`, the columns are
`final_atomicnos`, `final_positions`, and so on.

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
        **codec.to_arrow(finals, prefix="final_"),   # None where there is none
        "final_energy": pa.array(energies),
    }
)
optimization.write("optimizations.parquet", table)

back = optimization.read("optimizations.parquet")
initials = optimization.states(back, "initial_")
finals = optimization.states(back, "final_", optional=True)
```

- **Give the whole prefix, ending in an underscore.** Don't use a dot: Parquet
  and DuckDB read a dot as a path into a nested column.
- **An optional state is whole or absent.** In a row without one, all its
  columns are null. A row where only some are null is refused.
- **A prefixed result column belongs to that state.** `final_forces` must have
  one row per atom of the final state.
- **`meta` belongs to the row**, so it has no prefix.
- **In a schema of your own, `columns.column(...)` is optional** unless you
  pass `required=True`.

## Files

They are ordinary Parquet files.

- **N × 3 columns** are a list of fixed-size lists of 3 float64s. Per-atom
  columns are lists. All floats are float64: float32 can't hold a total energy
  to better than about 10 meV.
- **Floats are written without dictionaries**, with byte-stream-split and
  zstd. pyarrow's own defaults make float columns larger than the raw numbers.
- **One entry in the file's metadata, `molsim`**, names the schema, its
  version and the schemas it includes, as JSON.
- **Each column also carries its unit and shape**, as Arrow field metadata,
  for people who open a file. Our code doesn't rely on them.

**Other programs read them.** polars sees `positions` as a list of arrays of
3, and DuckDB as `DOUBLE[][]`, where `positions[1][3]` is the z of the first
atom and `meta->>'name'` reads a key from `meta`.

**If polars or DuckDB rewrites a file**, it loses the `molsim` entry and the
units, and DuckDB turns the lists of 3 into plain lists. `read` then refuses
it. Read it with pyarrow and check the table instead:

```python
import pyarrow.parquet as pq

table = schema.singlepoint.validate(pq.read_table("rewritten.parquet"))
```

## What isn't here yet

- **Converters** to and from ASE and XYZ, and an importer for OMol25.
- **Results as a Rust type.** Results are columns, read and written in Python.
- **Reading or writing files from Rust.** A Rust program with no Python can't.
- **Trajectories**, matrices in the basis set, vibrations and bond orders.
- **macOS.** All of this has only been run on Linux.
