# Molsim

`orbitall.molsim` has our own type for a molecule, `AtomState`, and stores it,
and results computed for it, in Parquet files.

- `AtomState` is Rust code with a Python wrapper.
- `schema.py` is three plain pyarrow schemas.
- `codec.py` turns `AtomState`s into Arrow columns and back, and writes files.

The last two need pyarrow. Why it is designed this way, with what we learned
from QCSchema, ASE and OMol25, is in
[`research/orbitall-data-types`](../../research/orbitall-data-types/README.md).

## In short

```python
import numpy as np
import pyarrow.parquet as pq
from orbitall import molsim
from orbitall.molsim import codec, schema

water = molsim.AtomState(
    atomicnos=[8, 1, 1],
    positions=[[0.0, 0.0, 0.12], [0.0, 0.76, -0.47], [0.0, -0.76, -0.47]],
    charge=0,
    multiplicity=1,
)

# Example numbers, not results.
table = codec.table(
    schema.singlepoint,
    {
        **codec.to_arrow([water]),
        "energy": [-2079.1],
        "forces": codec.vectors([np.zeros((3, 3))]),
    },
)
codec.write_parquet(table, "water.parquet")

table = pq.read_table("water.parquet")   # an ordinary pyarrow Table
codec.from_arrow(table)                  # [AtomState(3 atoms, ...)]
table["energy"].to_numpy()               # array([-2079.1])
```

## Units

Lengths are in Ångström, energies in eV, masses in atomic mass units and
charges in units of the elementary charge, as in ASE. Velocities are in Å/fs,
which is not ASE's velocity unit. The values of the units are pint's; see
[`UNITS.md`](../../UNITS.md).

**A column's name fixes its unit.** `forces` is always in eV/Å. A file can't
choose its own, so nothing has to look units up. Each field of a schema also
carries its unit, as a string `orbitall.units` reads:

```python
from orbitall import units

unit = schema.singlepoint.field("energy").metadata[b"unit"].decode()   # "eV"
units.Quantity(table["energy"].to_numpy(), unit).to(units.hartree)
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

`orbitall.molsim.schema` has three pyarrow schemas, written out field by
field. Each includes the one before it:

| Schema | Columns |
|---|---|
| `schema.state` | one `AtomState`, and `meta` |
| `schema.singlepoint` | those, and `energy` and `forces` |
| `schema.properties` | those, and every other property, each optional |

- **The columns are flat.** Including means having the same columns, not
  nesting one inside another. So a `singlepoint` file read with only the
  `state` columns is a `state` file.
- **A row of results repeats the state it was computed for.** A results file
  stands alone.
- **Missing means null**, never NaN, zero or an empty list.
- **`meta` is one JSON object per row**, as text, or null. It has no required
  keys. Put a row's name there, where it came from, and the program, method
  and basis of a calculation. Those have no columns of their own. Nothing can
  filter on a key inside `meta` without reading every row's JSON, so a key
  that needs filtering on often should become a column.
- **Each schema names itself** in its metadata, under `molsim`, with a
  version. That goes into every file written from it.
- **Nothing checks a table for you** beyond its types. `AtomState` checks
  itself, so reading states back with `codec.from_arrow` fails on a bad one.

### Write

`codec.table` makes a table of a schema from a dict of columns. Columns you
leave out are filled with nulls, which cost about 160 bytes each in the file.

```python
import json

table = codec.table(
    schema.properties,
    {
        **codec.to_arrow(states),                       # one AtomState per row
        "meta": [json.dumps({"name": "water"}), None],
        "energy": [-2079.1, -31.7],
        "forces": codec.vectors([forces_water, forces_hydrogen]),
        "dipole": [[0.0, 0.0, 0.4], None],              # None where a row has no value
        "mulliken_charges": [[-0.8, 0.4, 0.4], [0.0, 0.0]],
    },
)
codec.write_parquet(table, "results.parquet")
```

- **A column is a sequence with one value per row**, or an Arrow array, such
  as a column of a table you read from a file.
- **In a list column, each value is a NumPy array or a list**: an (N, 3)
  array for `forces`. `codec.vectors`, as above, makes such a column
  directly.
- **Use `codec.write_parquet`, not pyarrow's own writer.** pyarrow's defaults
  make float columns larger than the raw numbers.

### Write a DataFrame

`molsim.to_parquet` does both steps for a pandas DataFrame whose columns are
named as the schema's are:

```python
import pandas as pd

df = pd.DataFrame(
    {
        "atomicnos": [water.atomicnos, hydrogen.atomicnos],
        "positions": [water.positions, hydrogen.positions],   # (N, 3) arrays
        "charge": [0, 0],
        "multiplicity": [1, 1],
        "energy": [-2079.1, -31.7],
        "forces": [forces_water, forces_hydrogen],
    }
)
molsim.to_parquet(df, schema.singlepoint, "results.parquet")
molsim.to_parquet(df, schema.singlepoint, "results.parquet", compression="snappy")
```

- **Columns of the schema that the DataFrame lacks are written as nulls.**
- **Columns of the DataFrame that the schema lacks are left out**, without a
  warning. Check the spelling of a column that comes out empty.
- **A missing cell is None or NaN.**
- **`compression`** is zstd unless you name another.

### Read

Files are ordinary Parquet, so read them with pyarrow:

```python
table = pq.read_table("results.parquet")
states = codec.from_arrow(table)             # a list of AtomState
energies = table["energy"].to_numpy()
metas = [text and json.loads(text) for text in table["meta"].to_pylist()]

# Only some columns:
table = pq.read_table("results.parquet", columns=schema.state.names)
```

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
upper = np.triu_indices(3 * n_atoms)
packed = matrix[upper]                    # to store

matrix = np.zeros((3 * n_atoms, 3 * n_atoms))
matrix[upper] = packed                    # to read back
matrix = matrix + np.triu(matrix, 1).T
```

## The columns

Every column is defined once, in `pysrc/orbitall/molsim/schema.py`. These
tables list them by hand: when you change a column there, change its row here
too.

In "Shape", `natoms` is the number of atoms in the row's state, `hessian` is
described [above](#the-hessian), and `orbitals` is any length.

### `molsim.state`

| Column | Type | Shape | Unit | Required | Meaning |
|---|---|---|---|---|---|
| `atomicnos` | uint8 | natoms |  | yes | Atomic numbers. |
| `positions` | float64 | natoms × 3 | `angstrom` | yes | Positions. |
| `charge` | int32 | 1 | `e` | yes | The total charge. |
| `multiplicity` | int32 | 1 |  | yes | 2S + 1: 1 for a singlet, 2 for a doublet. |
| `velocities` | float64 | natoms × 3 | `angstrom / fs` |  | Velocities. |
| `masses` | float64 | natoms | `amu` |  | Masses. Null means nobody chose them, not standard atomic weights. |
| `meta` | text | 1 |  |  | One JSON object for the row: its name, where it came from, the program and method that computed it. No required keys. |

### `molsim.singlepoint` adds

| Column | Type | Shape | Unit | Required | Meaning |
|---|---|---|---|---|---|
| `energy` | float64 | 1 | `eV` | yes | The total energy as the method defines it, with the nuclear repulsion and any dispersion term. Nothing subtracted. |
| `forces` | float64 | natoms × 3 | `eV / angstrom` | yes | Minus the gradient of `energy`. |

### `molsim.properties` adds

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

### Adding a column

Add a field to `schema.py`, and a row to the tables above.

1. **Define it completely first:** one meaning, one unit, one shape, one sign.
   If two programs disagree, whatever imports their data converts.
2. **Don't store what the other columns give exactly:** no atom counts,
   formulas or HOMO–LUMO gaps.
3. **Per-atom and per-orbital columns say which scheme or spin** in their
   name. There is no bare `charges`: it would be one letter from `charge`, the
   total.
4. **A length never depends on another column's value.**

Adding an optional column raises the middle number of `schema.VERSION`.
Changing what a column means raises the first.

## Several states in one row

`codec.to_arrow` and `codec.from_arrow` take a prefix. With the prefix
`final_`, the columns are `final_atomicnos`, `final_positions`, and so on.
`schema.state_fields(prefix)` gives the matching fields, to make a schema of
your own:

```python
import pyarrow as pa

optimization = pa.schema(
    [
        *schema.state_fields("initial_"),
        *schema.state_fields("final_", optional=True),   # some rows have none
        pa.field("final_energy", pa.float64(), metadata={"unit": "eV"}),
    ]
)

table = codec.table(
    optimization,
    {
        **codec.to_arrow(initials, prefix="initial_"),
        **codec.to_arrow(finals, prefix="final_"),   # None where there is none
        "final_energy": energies,
    },
)
codec.write_parquet(table, "optimizations.parquet")

back = pq.read_table("optimizations.parquet")
initials = codec.from_arrow(back, prefix="initial_")
finals = codec.from_arrow(back, prefix="final_")     # None where there is none
```

- **Give the whole prefix, ending in an underscore.** Don't use a dot: Parquet
  and DuckDB read a dot as a path into a nested column.
- **A row with no such state has nulls in all its columns**, and reads back as
  None. To allow that, ask for `state_fields(prefix, optional=True)`.
  Otherwise the state's first four fields are required.
- **`meta` belongs to the row**, so it has no prefix.

## Files

- **N × 3 columns** are a list of fixed-size lists of 3 float64s. Per-atom
  columns are lists. All floats are float64: float32 can't hold a total energy
  to better than about 10 meV.
- **`codec.write_parquet` writes floats without dictionaries**, with
  byte-stream-split and zstd, in row groups of about 100 MB.
- **One entry in the file's metadata, `molsim`**, names the schema and its
  version, as JSON.
- **Each column also carries its unit**, as Arrow field metadata.

**Other programs read them.** polars sees `positions` as a list of arrays of
3, and DuckDB as `DOUBLE[][]`, where `positions[1][3]` is the z of the first
atom and `meta->>'name'` reads a key from `meta`.

**If polars or DuckDB rewrites a file**, it loses the `molsim` entry and the
units, and DuckDB turns the lists of 3 into plain lists. `codec.from_arrow`
still reads the states.

## What isn't here yet

- **Checking a table** against a schema's rules, such as one force per atom.
  It would be a separate function.
- **Converters** to and from ASE and XYZ, and an importer for OMol25.
- **Results as a Rust type.** Results are columns, read and written in Python.
- **Reading or writing files from Rust.** A Rust program with no Python can't.
- **Trajectories**, matrices in the basis set, vibrations and bond orders.
- **macOS.** All of this has only been run on Linux.
