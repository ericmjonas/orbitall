# orbitall-data-types: data types for molecules and their properties

What should OrbitAll's own types for a molecule and its computed properties be,
and how should they be stored on disk? We studied how QCSchema, ASE and OMol25
do it, looked more briefly at a dozen other formats, measured a candidate
Parquet layout on real data, and wrote a proposal.

## Status

A proposal, written on 2026-12-05. Nothing is built yet. The only code here
measures the candidate layout: `measure_parquet.py` and `rust-check/`. Their
output is in [`measurements.txt`](measurements.txt).

## The proposal in short

1. **One type in Rust to start with: `AtomState`**, wrapped in Python. It
   holds the atoms, where they are and how they move, with the total charge
   and multiplicity. It is enough to start a calculation or continue a
   molecular dynamics run.

   Results aren't a Rust type yet (decided on 2026-12-05). They are columns
   in the file, which Python reads and writes with pyarrow. A row on disk is a
   state, a `meta` column of JSON, and optionally results.
2. **Explicit schemas, each built from the one before.** `molsim.singlepoint` is
   the columns of `molsim.state` plus energy and forces, and
   `molsim.properties` is those plus every other property. The columns are
   flat. An all-null column costs about 160 bytes per row group, whatever the
   number of rows ([measured](#an-unused-column-is-nearly-free)), so the rich
   schema can list every property and leave most empty.

   The codec takes a prefix, so one row can hold several states, such as
   `initial_positions` and `final_positions`.
3. **A column's name fixes its meaning, unit, shape and sign.** `forces` is
   always minus the gradient, in eV/Å, one row of three numbers per atom. A
   file can't choose its own units, so a reader never has to look them up.
   Units are ASE's (Å, eV, atomic mass units), with pint's values, as
   [`UNITS.md`](../../UNITS.md) says.
4. **Charge and multiplicity are required, typed columns.** They are never
   optional metadata. Kept as side data, OMol25's are lost in three different
   ways ([traps](#traps-we-found)).
5. **Missing means null.** Never NaN, zero, or an empty list. A column that
   isn't in the file is the same as a column of nulls.
6. **Every row has a `meta` column of JSON** for everything else about it:
   where it came from, and which program and method computed it. There are no
   separate columns for those (decided on 2026-12-05).
7. **Float64 everywhere, no dictionary encoding for floats.** Float32 would
   lose up to 9 meV on the OMol25 total energies we have. pyarrow's default
   settings make float columns 25% *larger* than the raw numbers
   ([measured](#floats-barely-compress)).
8. **The codec is Python code, written with pyarrow.** Rust has the type and
   no file code. Other readers can use the files without our code: we checked
   polars, DuckDB and Rust's arrow-rs
   ([measured](#rust-and-python-agree-on-the-files)).

The [full proposal](#the-proposal) is below, after what we learned.

## Open decisions

None of these is settled. Each has a recommendation.

| Decision | Recommended | The alternative |
|---|---|---|
| Names | Keep `molsim` as the name of the schema and the module, and `AtomState`. | Any others. Nothing depends on them yet. |
| Unit of velocity | ASE's own: √(eV/amu), which is Å per ASE time unit. One unit is 0.0982 Å/fs. Then nothing in an `AtomState` needs a conversion factor to become an ASE `Atoms`, and kinetic energy is ½mv² in eV as it stands. | Å/fs, which people read more easily. Every use with ASE, and every integrator, then needs a factor. |
| Periodic cells | Leave `cell` and `pbc` out, since this is for molecules. Keep the two names free, so adding them later breaks nothing. | Add them now, always empty, as OMol25 does. |
| Which properties are in version 1 | The [table below](#the-columns): what OMol25, ORCA and Delphi already give us, plus the Hessian, multipoles and polarizability. | Start with only energy and forces, and add the rest as each is needed. |
| The Hessian | Store the full 3N × 3N matrix. It is simple, and Hessians are rare. | Store the upper triangle, which is half the size ([measured](#hessians-fit)), but every reader must unpack it. |
| Delphi | Leave `delphi::Molecule` as it is for now. Give it a conversion from `AtomState` once the type exists. | Replace it now. That touches every Delphi test for no new ability. |

## What we studied

We read three systems closely, from their installed code and from data we
already have. For the rest we relied on their documentation.

### QCSchema

[QCSchema](https://github.com/MolSSI/QCSchema) is MolSSI's JSON format for
quantum chemistry inputs and results. QCElemental is its Python implementation,
and Delphi already uses it for molecule and reference files. We read the models
in QCElemental 0.51.4.

**What it stores.** A `Molecule` has `symbols`, `geometry` (bohr),
`molecular_charge`, `molecular_multiplicity`, and optional `masses`,
`mass_numbers`, `real` (ghost atoms), `atom_labels`, `fragments` and
`connectivity`. An `AtomicResult` holds the input, the molecule, a flat list of
named `properties`, an optional `wavefunction` (matrices in the basis set), and
`provenance`.

**What is good.**

- **Inputs and results are separate, and a result contains its input.** A
  result always says which program, method and basis made it.
- **Every property is declared with its shape and unit**, such as
  `scf_dipole_moment`, three numbers in e·a0.
- **Charge and multiplicity are part of the molecule**, and are checked against
  the number of electrons.

**What to avoid.**

- **The property list is one name per method per quantity**:
  `scf_total_energy`, `mp2_total_energy`, `ccsd_total_energy`, and so on for 47
  fields. It grows with every method.
- **It stores gradients, not forces**, in Hartree/bohr. Most machine-learning
  datasets store forces.
- **Nothing for dynamics.** There are no velocities, and QCArchive has no
  molecular dynamics record type.
- **Nothing for periodic systems.** Two requests for it have been open since
  2019 and 2024.
- **Its constants are CODATA 2014**, like ASE's, so its conversions differ from
  ours in the same way ([`UNITS.md`](../../UNITS.md)).
- **It is still changing.** Version 2 of the models shipped in May 2026, and the
  [roadmap](https://molssi.github.io/QCElemental/next/_sources/models.rst.txt)
  says the layout is final only at QCElemental 0.60. Version 1 doesn't work on
  Python 3.14.
- **JSON is the wrong container for many molecules.** QCArchive itself stores
  wavefunctions and output files as compressed binary blobs, outside the JSON.

**One surprise.** QCElemental's default masses are those of each element's
most common isotope: chlorine is 34.969. ASE's are standard atomic weights:
chlorine is 35.45. A type that fills in default masses silently has to choose
one, and vibrational frequencies depend on the choice.

### ASE

[ASE](https://docs.ase-lib.org) is the Python library most atomistic machine
learning is built on. We read ASE 3.29.0.

**What it stores.** An `Atoms` object has per-atom arrays: `numbers` and
`positions` always, and `momenta`, `masses`, `initial_charges`,
`initial_magmoms` and `tags` when set. It also has `cell`, `pbc`, and `info`, a
free-form dict. Results live on a calculator: `energy`, `forces`, `stress`,
`dipole`, `charges`, `magmoms` and a few more, each declared with a shape in
`ase.outputs`.

**What is good.**

- **One coherent unit system.** Å, eV and atomic mass units are all 1, so time
  is in Å√(amu/eV), about 10.18 fs, and no formula needs a conversion factor.
- **Small and memorable.** `energy` and `forces` mean the same thing
  everywhere.
- **Results declare their shapes** in terms of `natoms`, as QCSchema's do.

**What to avoid.**

- **An `Atoms` has no total charge and no multiplicity.** By convention they go
  in `info["charge"]` and `info["spin"]`, untyped and unchecked.
- **Everything else goes in `info` too.** It is a grab bag by design.
- **It stores momenta, not velocities.** Every other format we looked at
  stores velocities.
- **`charge` means two things in extended XYZ files.** ASE writes a
  calculator's per-atom `charges` as a column named `charge`, next to the
  `charge=-1` that means the total. We checked that it reads back correctly,
  but a person reading the file can't tell them apart.
- **Its formats aren't columnar.** The database format OMol25 uses stores
  each row as one compressed JSON blob.

### OMol25

[OMol25](https://arxiv.org/abs/2505.08762) is Meta's dataset of 140 million
molecular DFT calculations, and the data we most want to read. We have 400 of
its validation rows locally, from ColabFit's open copy
([orca-01](../orca-01/README.md)). The official description of its fields is
behind a login we don't have, so the list below comes from the paper,
fairchem's code and issues, and those rows.

**How it's stored.** Each split is a set of
[ASE-LMDB](https://gitlab.com/ase/ase-db-backends/-/blob/main/ase_db_backends/aselmdb.py)
files. Each row is an ASE `Atoms` as compressed JSON. Energy and forces are
calculator results. Everything else is in `atoms.info`:

| Key | What it is |
|---|---|
| `charge`, `spin` | Total charge, and the multiplicity 2S + 1. `spin` is not the number of unpaired electrons. |
| `mulliken_charges`, `lowdin_charges` | One number per atom. Always present. |
| `nbo_charges` | Per atom. Present in 377 of our 400 rows. |
| `mulliken_spins`, `lowdin_spins`, `nbo_spins` | Per atom. Present only for unrestricted calculations: 220 of our 400 rows. |
| `s_squared`, `s_squared_dev` | ⟨S²⟩, and how far it is from the ideal value. |
| `homo_energy`, `homo_lumo_gap` | One number for a restricted calculation, two (α and β) for an unrestricted one. |
| `unrestricted` | Whether α and β orbitals could differ. True for some singlets. |
| `nl_energy` | The VV10 part of the energy. |
| `integrated_densities` | The electron count from the integration grid: α, β and total. |
| `num_atoms`, `num_electrons`, `num_ecp_electrons`, `n_basis`, `n_scf_steps` | Counts. |
| `warnings` | ORCA's warnings. |
| `source`, `data_id`, `composition` | The path of the original ORCA output, which is unique; the subset it belongs to; the formula. |

**What is good.**

- **eV and Å throughout, with total energies.** The energy is ORCA's own, with
  nothing subtracted, so it can be compared with a rerun.
- **Diagnostics are kept with every structure**: SCF steps, ⟨S²⟩, warnings and
  the grid's electron count. orca-01 could only check its ORCA settings because
  these were there.
- **Charges are named by their scheme.**

**What to avoid.**

- **Charge and multiplicity are untyped side data.** fairchem's own dataset
  loader returns both as 0 unless a config option names them
  ([fairchem #2070](https://github.com/facebookresearch/fairchem/issues/2070);
  a maintainer there calls the default "a bit confusing"). They are stored as
  the database row's extra data, which ASE's own conversion to `Atoms` leaves
  out unless asked, and then puts under `info["data"]`. fairchem's loader
  copies them into `info` itself.
- **A list whose length depends on another field.** `homo_energy` has one or
  two entries, depending on `unrestricted`.
- **Missing values are missing keys.** A reader must know which keys can be
  absent, and why.
- **Derived values are stored**: `num_atoms`, `composition`, `s_squared_dev`.
- **The format suits training and little else.** Each row is one blob, so
  nothing can read just the energies, or filter by charge, without decoding
  every row.
- **Much of what was computed isn't in it.** Dipoles, quadrupoles, bond orders
  and orbital energies were all computed, but are only in the raw ORCA
  outputs, which have been released for the 4-million-structure split alone.
- **Its eV were converted with CODATA 2014 values**
  ([`UNITS.md`](../../UNITS.md)).

**ColabFit's copy is a lesson of its own.** It is Parquet, and it has a column
called `multiplicity`. That column is 1 in all 400 of our rows, although 62 of
them aren't singlets. ColabFit's
[schema](https://materials.colabfit.org/docs/configuration_schema) defines it
as the "number of occurences of this structure" in the dataset: a count of
duplicates. The real charge and multiplicity are inside a JSON string column.
Read as a spin multiplicity, the column is impossible for 29 of the 400 rows,
which have an odd number of electrons. A check of multiplicity against the
electron count, as Delphi's `Molecule` makes, would catch those 29.

### Other formats, briefly

From their documentation; we didn't run these.

- **cclib** parses the output of quantum chemistry programs into several
  dozen named attributes. It is the nearest thing to a standard list of
  everything such a program can produce, and it mixes units: `scfenergies` in
  eV, `grads` in Hartree/bohr, dipoles in Debye.
- **SPICE** (HDF5) and **QCML** store everything in atomic units, and SPICE
  stores gradients. SPICE's file description lists no field for charge or
  multiplicity.
- **ANI-1x**, **QCML** and **Transition1x** put the method in the name:
  `wb97x_dz.energy`, `pbe0_energy`. That allows several methods per row, and
  makes the list of names endless.
- **MatPES** is the closest prior art for the layout: Parquet, float64,
  positions as a list of fixed-length lists of 3. We checked its schema on
  Hugging Face. Its units are only in its description.
- **H5MD**, **OpenMM** and **MDTraj** store a dynamics state as positions and
  velocities, not momenta. OpenMM and MDTraj use nm/ps; H5MD leaves the unit
  to each file. OpenMM and MDTraj keep masses somewhere else.
- **GeoParquet** is the best-known standard built on Parquet, and the model
  for ours: one JSON entry in the file's metadata with a version, required
  columns, and the rule that readers ignore what they don't know.

### The same things under different names

| Ours | QCSchema | ASE | OMol25 | Elsewhere |
|---|---|---|---|---|
| `atomicnos` | `symbols` | `numbers` | `numbers` | `atomnos` (cclib), `atomic_numbers` (ColabFit, SPICE), `species` (H5MD) |
| `positions`, Å | `geometry`, bohr | `positions`, Å | `positions`, Å | `conformations`, bohr (SPICE) |
| `velocities` | none | `momenta` | none | `velocity` (H5MD), nm/ps (OpenMM) |
| `masses`, amu | `masses`, isotope by default | `masses`, average by default | none | `atommasses` (cclib) |
| `charge` | `molecular_charge`, a float | `info["charge"]` by convention | `charge` | `total_charge` (MACE, SchNetPack) |
| `multiplicity` | `molecular_multiplicity` | `info["spin"]` by convention | `spin` | `mult` (cclib), `spin_multiplicity` (pymatgen), `total_spin` (MACE) |
| `energy`, eV | `return_energy`, Hartree | `energy`, eV | `energy`, eV | `scfenergies` (cclib), `dft_total_energy` (SPICE) |
| `forces`, eV/Å | `return_gradient`: the gradient, Hartree/bohr | `forces`, eV/Å | `forces`, eV/Å | `dft_total_gradient` (SPICE), `REF_forces` (MACE) |
| `hessian`, eV/Å² | `return_hessian`, Hartree/bohr² | none | none | `hessian` (cclib, SchNetPack) |
| `dipole`, e·Å | `scf_dipole_moment`, e·a0 | `dipole`, e·Å | computed, not released | Debye (cclib, QM9) |
| `quadrupole`, e·Å², 3 × 3 | `scf_quadrupole_moment`, 3 × 3 | none | computed, not released | 6 numbers (cclib, ANI-1x), 5 (QCML) |
| `mulliken_charges` and others | none | `charges`, one unnamed scheme | `mulliken_charges` and others | `atomcharges[scheme]` (cclib), `mbis_charges` (SPICE) |
| `s_squared` | none | none | `s_squared` | none found |
| `orbital_energies_alpha` | `scf_eigenvalues_a` | `eigenvalues` | only `homo_energy` | `moenergies` (cclib) |

### Traps we found

Each is a way that existing data goes wrong, and each shaped a rule in the
proposal.

1. **Seven names for 2S + 1**, and one name, `multiplicity`, that means
   something else in ColabFit. *We call it `multiplicity`, define it once, and
   check it against the electron count.*
2. **Charge and multiplicity as optional side data.** For OMol25 they are
   left out by ASE's default conversion, zeroed by fairchem's default loader,
   and absent from ColabFit's columns. *Required columns.*
3. **Forces or gradients.** They differ by a sign, and both are called the
   "first derivative". *`forces`, always minus the gradient.*
4. **`charge` and `charges`.** One letter separates the total from the
   per-atom values, and extended XYZ uses one word for both. *Per-atom columns
   always carry their scheme's name. There is no bare `charges`.*
5. **Dipole units and origin.** We found Debye, e·Å and e·a0. For an ion, the
   dipole also depends on the origin, which only cclib records. *e·Å, about
   the origin of the stored positions.*
6. **Quadrupoles** come as 3 × 3, as 6 numbers and as 5, traceless or not.
   *3 × 3, not traceless.*
7. **Default masses** differ between QCSchema and ASE. *No silent defaults in
   the file: `masses` is filled in or null.*
8. **Units recorded only in a description.** *Fixed by the column's name.*
9. **Lists whose length depends on another field.** *One column for α and one
   for β.*
10. **Constants.** ASE and QCElemental both convert with CODATA 2014 values.
    *Importers convert again with ours; see [`UNITS.md`](../../UNITS.md).*

## The proposal

### The types

```rust
pub struct AtomState {
    atomicnos: Vec<u8>,
    positions: Vec<[f64; 3]>,           // Å
    velocities: Option<Vec<[f64; 3]>>,  // √(eV/amu)
    masses: Option<Vec<f64>>,           // atomic mass units
    charge: i32,                        // the total charge, in e
    multiplicity: u32,                  // 2S + 1
}
```

- **It checks itself when made**, as Delphi's `Molecule` does: at least one
  atom, known elements, finite positions, arrays of equal length, and a
  multiplicity that the number of electrons allows.
- **`masses` is null unless someone chose them.** Code that needs masses and
  finds none asks for standard atomic weights by name. Nothing fills them in
  silently.
- **It holds values in the storage units and converts nothing**, so the Rust
  type needs no constants. This matters because Rust can't call pint.
  Conversions happen in Python. Where Rust code must convert, as Delphi does
  from Å to bohr, the constant is written by a script from pint, and a test
  checks the two agree.
- **It leaves out** ghost atoms, fragments, isotope labels, bonds and periodic
  cells. Each can be added later as an optional column.

**The rest isn't built in Rust yet.** Results are plain columns, added and
read in Python with pyarrow, next to the state columns the codec makes. When
Delphi or a Rust dynamics code needs to hand back results as a type, that is
the time to build the type below.

The column table still has to be defined once. It lives in Python, with the
codec.

`Properties` would be a struct of optional fields, one per property column in the
table below. It is a struct and not a map of names to arrays, so that Rust
code gets `properties.forces` with a type, and a misspelt name doesn't compile.

From Python, the same types, wrapped thinly as Delphi's are, with arrays as
NumPy arrays:

```python
from orbitall import molsim

state = molsim.AtomState(atomicnos=[8, 1, 1], positions=xyz, charge=0, multiplicity=1)
state.positions                                   # NumPy array, shape (3, 3), in Å

columns = molsim.to_arrow([state, other])         # the six state columns, as Arrow
columns = molsim.to_arrow(finals, prefix="final_")
states = molsim.from_arrow(table)                 # a list of AtomState
finals = molsim.from_arrow(table, prefix="final_", optional=True)
```

The function names are placeholders.

### Explicit schemas, each built from the one before

Decided on 2026-12-05: schemas are explicit and named, and each includes the
one before it, as a Python dict would with `**`:

```python
state = {**atom_state(), "meta": ...}
singlepoint = {**state, "energy": ..., "forces": ...}
properties = {**singlepoint, **more_properties()}
```

They were `molsim.input`, `molsim.output` and `molsim.output.rich`. The new
names say what a row holds, not how a file is used. In Python they are
`orbitall.molsim.schema.state`, `orbitall.molsim.schema.singlepoint` and
`orbitall.molsim.schema.properties`.

| Schema | Columns |
|---|---|
| `molsim.state` | the columns of one `AtomState`, and `meta` |
| `molsim.singlepoint` | those of `molsim.state`, `energy` and `forces` |
| `molsim.properties` | those of `molsim.singlepoint`, and every other property column, each optional |

- **Nesting means including, not Parquet structs.** The columns stay flat and
  top-level, so a `molsim.singlepoint` file read as `molsim.state` just uses fewer
  columns.
- **A file names its schema** in its metadata, and has exactly that schema's
  columns. Unused optional columns are still written, as nulls, since they
  cost almost nothing ([measured](#an-unused-column-is-nearly-free)). A
  reader can then check a file by comparing schemas, not by inspecting data.
- **A result row repeats the state it was computed for.** A file of results
  stands alone, and nothing has to be joined back to its inputs.
- **Every schema has `meta`,** because every schema includes
  `molsim.state`. It is one JSON object per row, as text, and can be null.
  The schema gives it no required keys. It is where a row's name, its source,
  and the program, method and basis of a calculation go. An earlier draft had
  columns for those; they were removed on 2026-12-05.
- **`meta` belongs to the row, not to a state.** It takes no prefix, and it
  isn't a field of `AtomState`.
- **What this gives up:** a query can't filter on a key inside `meta` without
  parsing the JSON of every row. If one key turns out to be filtered on
  often, it can become a column then.

### Prefixes: several states in one row

The codec takes a prefix, and reads or writes the columns of an `AtomState`
under it. With the prefix `initial_`, the columns are
`initial_atomicnos`, `initial_positions`, and so on. The default prefix
is empty. A row can then hold several states:

```python
optimization = {
    **atom_state("initial_"),
    **atom_state("final_"),
    "meta": ...,
    "final_energy": ...,
}
```

- **The caller gives the whole prefix**, with its own separator. Use an
  underscore, not a dot: Parquet and DuckDB read a dot as a path into a
  nested column.
- **The codec turns states into Arrow columns, not into files.** One call
  gives the columns for one prefix. The schema code puts several sets side by
  side, adds the other columns, and writes the file. It is all Python, so
  nothing has to cross to Rust.
- **A whole state can be optional**, such as the final state of an
  optimization that failed. Then all its columns are null in that row
  together. The codec is told whether a prefix is required or optional, and
  refuses a row where only some of a state's columns are null.
- **Property columns can take a prefix the same way**: `final_energy`,
  `final_forces`.

### The columns

Flat, top-level columns with plain names. `N` is the number of atoms. All
floats are float64. A first draft: the property rows are the ones to argue
about.

**`molsim.state`**

| Column | Shape | Unit | Meaning |
|---|---|---|---|
| `atomicnos` | N, uint8 | | Required. Atomic numbers. |
| `positions` | N × 3 | Å | Required. |
| `charge` | int32 | e | Required. The total charge. |
| `multiplicity` | int32 | | Required. 2S + 1: 1 for a singlet, 2 for a doublet. |
| `velocities` | N × 3 | √(eV/amu) | |
| `masses` | N | amu | Null means nobody chose them. |
| `meta` | text (JSON) | | One JSON object for the row. No required keys. |

**`molsim.singlepoint` adds**

| Column | Shape | Unit | Meaning |
|---|---|---|---|
| `energy` | 1 | eV | The total energy as the method defines it, with the nuclear repulsion and any dispersion term. Nothing subtracted. |
| `forces` | N × 3 | eV/Å | Minus the gradient of `energy`. |

**`molsim.properties` adds**

| Column | Shape | Unit | Meaning |
|---|---|---|---|
| `hessian` | 3N × 3N | eV/Å² | Second derivatives of `energy` in Cartesian coordinates, in the order x, y, z of atom 1, then atom 2. Not mass-weighted. |
| `dipole` | 3 | e·Å | Of nuclei and electrons, about the origin of `positions`. |
| `quadrupole` | 3 × 3 | e·Å² | The sum of charge × r × r about the same origin. Not traceless. |
| `polarizability` | 3 × 3 | e²·Å²/eV | Static. |
| `mulliken_charges`, `lowdin_charges`, `nbo_charges`, `hirshfeld_charges`, `mbis_charges` | N | e | Partial charges, by scheme. |
| `mulliken_spins`, `lowdin_spins`, `nbo_spins` | N | electrons | Unpaired electrons on each atom, by scheme. |
| `s_squared` | 1 | | ⟨S²⟩. Its ideal value is S(S + 1). |
| `orbital_energies_alpha`, `orbital_energies_beta` | orbitals | eV | Lowest first. `_beta` is null for a restricted calculation. |
| `orbital_occupations_alpha`, `orbital_occupations_beta` | orbitals | electrons | |
| `homo_energy_alpha`, `homo_energy_beta`, `lumo_energy_alpha`, `lumo_energy_beta` | 1 | eV | For data that has these but not all the orbital energies, such as OMol25. |

**Parts of the energy, and diagnostics**

| Column | Shape | Unit | Meaning |
|---|---|---|---|
| `nuclear_repulsion_energy`, `one_electron_energy`, `two_electron_energy`, `xc_energy`, `vv10_energy`, `dispersion_energy` | 1 | eV | Parts of `energy`, named as QCSchema names them, without its `scf_` prefix. |
| `scf_converged` | bool | | |
| `n_scf_steps`, `n_basis`, `n_ecp_electrons` | int32 | | |
| `integrated_electrons` | 1 | electrons | The density summed over the integration grid. How far it is from the true count shows how good the grid is. |
| `warnings` | list of text | | The program's warnings. |

### Rules for adding a column

The old `molsim.output.rich` became a grab bag. These rules are meant to stop
that happening again.

1. **Define it completely before using it**: one meaning, one unit, one shape,
   one sign. If two programs disagree about it, the importer converts.
2. **Don't store what the other columns give exactly.** No atom counts,
   formulas, HOMO–LUMO gaps, or largest forces.
3. **Per-atom and per-orbital columns say which scheme or spin** in their
   name.
4. **A length never depends on another column.**
5. **Trial columns start with `x_`.** Readers ignore them, and they follow
   none of these rules. A column moves out of `x_` when it's defined.
6. **The table is defined once, in the Rust code.** The Arrow schema, the
   writer's settings, the reader's checks and the table in the documentation
   all come from it. A test fails if they disagree.

### How a file is laid out

- **N × 3 columns are `list<fixed_size_list<float64, 3>>`.** Parquet has no
  fixed-size list, so the 3 is kept in the Arrow schema that pyarrow and
  arrow-rs store in the file. polars restores it. DuckDB doesn't, and sees a
  list of lists, which it can still index. A flat list is no smaller.
- **Square matrices that grow with N are a flat `list<float64>`**, row by
  row. Fixed small ones are a `fixed_size_list`: 3 for the dipole, 9 for the
  quadrupole.
- **Our reader accepts what other writers make of these**: plain lists of
  lists from DuckDB, and `large_list` from polars. It checks lengths itself.
- **Floats: no dictionary, byte-stream-split, zstd.** Text: dictionary, zstd.
- **Row groups are sized in bytes**, about 100 MB, not in rows. A row with a
  Hessian can be 9 MB.
- **One entry in the file's metadata, `molsim`**, holds JSON with the schema's
  name and version: `{"schema": "molsim.singlepoint", "version": "1.0.0"}`. From Rust it must be set in the writer's own
  key-value metadata too, or only Arrow readers see it
  ([measured](#rust-and-python-agree-on-the-files)).
- **Units and shapes are also written on each column**, as Arrow field
  metadata, for people who open a file. A reader must not rely on them: one
  rewrite by polars or DuckDB removes them
  ([measured](#what-each-reader-sees)).
- **Columns stay at the top level.** arrow-rs has an open bug reading a
  fixed-size list inside a nullable struct
  ([arrow-rs #12535](https://github.com/apache/arrow-rs/issues/12535)).

**Versions.** The version has three parts. Adding an optional column raises
the middle one, and changing what a column means raises the first. A reader
ignores columns it doesn't know, treats an absent optional column as null, and
refuses a file whose first number is higher than it knows.

### Rust and Python

Decided on 2026-12-05: **the codec is Python code.** The Rust part is the
`AtomState` type alone.

- **Rust:** the type, its checks, and whatever computes with it. It needs no
  new crates: no `arrow`, no `parquet`, and no bridge between them and Python.
- **Python:** the wrapped type, and the codec, written with pyarrow. The codec
  gets a state's arrays as NumPy arrays and builds the Arrow columns from
  them. Reading goes the other way.
- **pyarrow is needed at run time** by anything that reads or writes files.
  Using an `AtomState` alone doesn't need it.
- **Rust code can't read or write these files by itself.** A Rust program
  with no Python, such as the `delphi` binary, would need a Rust codec. We
  checked that one is possible
  ([measured](#rust-and-python-agree-on-the-files)): `arrow` and `parquet`
  60.2.0 resolve next to the package's pyo3 0.30.1, and read and write the
  same files. arrow-rs's defaults would need changing: it writes without
  compression, with dictionaries, in row groups of a million rows.
- **For a whole dataset, use pyarrow directly.** All the positions in a file
  come out as one NumPy array without a copy
  ([measured](#what-each-reader-sees)). Making one `AtomState` per row is for
  when you want the objects.

### Converters

Each lives at the edge and is the only place that knows the other format.

| To and from | Notes |
|---|---|
| ASE `Atoms` | No conversion factors at all, if velocities are in ASE's unit. Charge and multiplicity go to `info["charge"]` and `info["spin"]`, as fairchem expects. Momenta are masses × velocities. |
| QCSchema `Molecule` and `AtomicResult` | Å to bohr, forces to gradients, eV to Hartree, with pint's values. QCSchema results name properties by method, so the converter needs the method. |
| OMol25 | `spin` becomes `multiplicity`. `homo_energy` and `homo_lumo_gap` become the four HOMO and LUMO columns. `nl_energy` becomes `vv10_energy`. Energies and forces are converted again, as `UNITS.md` describes. The derived keys are dropped. |
| XYZ | The caller gives charge and multiplicity, as with Delphi today. |
| Delphi | `delphi::Molecule` from an `AtomState`. Delphi's result fields map onto the energy parts, `orbital_energies_alpha`, `n_scf_steps`, `scf_converged` and `integrated_electrons`. |

### What is left out, and why

- **Matrices in the basis set**: density, Fock and orbital coefficients. They
  mean nothing without the basis set and its ordering, and one matrix for a
  50-atom OMol25 structure is 15 MB. They need their own type.
- **Vibrations.** Frequencies and normal modes follow from the Hessian and the
  masses, and their conventions (which masses, which normalization) are a
  trap of their own.
- **Bond orders.** ORCA writes a short list of pairs above a threshold; SPICE
  and QCML store full N × N matrices. We'd have to choose.
- **Trajectories.** A trajectory is rows in order. It needs columns for the
  run, the step and the time, which can be added later without breaking
  anything.
- **Periodic cells and stress.**
- **Molecular graphs**: bonds, SMILES. `reorgo` will need these, but a graph
  isn't a state.

## Measurements

All on 2026-12-05, with pyarrow 26.0.1, polars 2.1.0, DuckDB 2.0.1, pandas
3.1.1, and the `arrow` and `parquet` crates 60.2.0. The data is the 400 OMol25
validation rows from orca-01: 12,111 atoms, 3 to 60 per molecule. That is a
small sample, so sizes are a guide, not a benchmark. The whole output is in
[`measurements.txt`](measurements.txt).

### An unused column is nearly free

| File | Cost of one all-null column |
|---|---|
| The 400 real rows | 452 bytes |
| 1,000,000 rows, one row group | 2,638 bytes |
| 1,000,000 rows, 100 row groups | 16,161 bytes: 162 per row group |

The cost is per row group, not per row. A column of text that is the same in
every row, such as `method`, costs about 100 bytes for the 400 rows.

The measured file used an earlier draft's names: `atomic_numbers` for
`atomicnos`, and separate `method`, `basis` and `program` columns where the
proposal now has `meta`. Neither changes the sizes.

### Floats barely compress

One N × 3 float64 column of the 400 rows is 290,664 bytes of raw numbers.

| Layout | pyarrow's defaults | zstd, no dictionary | byte-stream-split and zstd |
|---|---|---|---|
| Positions, `list<fixed_size_list<float64, 3>>` | 364,578 | 283,233 | 263,079 |
| Positions, `list<list<float64>>` | 364,536 | 283,191 | 263,037 |
| Positions, flat `list<float64>` | 363,737 | 282,568 | 267,525 |
| Positions, as float32 | 219,706 | 137,284 | 128,967 |
| Forces, `list<fixed_size_list<float64, 3>>` | 365,386 | 280,727 | 264,304 |

- **pyarrow's defaults make the column 25% larger than the raw numbers.**
  Dictionary encoding does nothing for floats that are all different.
- **The best setting saves 9%.** So budget 8 bytes per number, minus a little.
- **The layout makes no difference** to size: under 2% either way.
- **Float32 halves the size and isn't safe for energies.** The largest error
  was 9.1 meV on energy, 1.7e-6 eV/Å on forces and 1.9e-6 Å on positions. The
  energies here go down to −480,269 eV, where float32 can't resolve 10 meV.

With these settings the 400 rows take 834 kB, or 69 bytes per atom, for
positions, forces, three sets of charges and one of spins. Positions and
forces alone are 43 bytes per atom. For all 140 million OMol25 structures, at
about 50 atoms each, that would be roughly 300 GB. This is an estimate from a
small sample of small molecules.

### What each reader sees

The same file, written by pyarrow with units on each column and the `molsim`
entry in the file's metadata.

| Reader | `positions` | `atomic_numbers` | Units on columns | `molsim` entry |
|---|---|---|---|---|
| pyarrow | `list<fixed_size_list<double>[3]>` | `list<uint8>` | kept | kept |
| arrow-rs | `List(FixedSizeList(3 x Float64))` | `List(UInt8)` | kept | kept |
| polars | `List(Array(Float64, shape=(3,)))` | `List(UInt8)` | not shown | readable |
| DuckDB | `DOUBLE[][]` | `UTINYINT[]` | not shown | readable |
| pandas | a column of arrays of arrays | the same | not shown | not checked |

- **pyarrow read back exactly what it wrote**: every type, which columns can
  be null, and all the metadata.
- **In pyarrow, all positions in the file are one NumPy array of shape
  (12111, 3), without copying.** The list offsets say where each molecule
  starts.
- **DuckDB can query the nested columns**: `positions[1][3]` is the z of the
  first atom.
- **A rewrite loses the extras.** After polars rewrote the file, positions
  were `large_list<fixed_size_list<double>[3]>` with no units and no `molsim`
  entry. After DuckDB, they were `list<list<double>>`, the same.
- **pandas is the awkward one.** Each cell is an array of three-number arrays,
  not an N × 3 array.

### Rust and Python agree on the files

`rust-check` is a scratch program. It shows a Rust codec is possible; we
aren't building one now.

- **Rust read the file pyarrow wrote** with the same types, the same
  nullability, the units on every column and the `molsim` entry. All the
  positions in a batch are one `&[f64]`.
- **pyarrow and polars read the file Rust wrote** the same way, including a
  null energy and an all-null `forces` column.
- **One thing needed fixing.** arrow-rs keeps the schema's metadata only
  inside its own `ARROW:schema` entry, so at first DuckDB and polars couldn't
  see `molsim` in the Rust file. Setting it in the writer's key-value metadata
  as well fixed that.

### Hessians fit

Random symmetric matrices, not chemistry, for molecules of 3 to 350 atoms.

- **A 350-atom Hessian is one 8.8 MB cell**, and it reads back exactly, in
  pyarrow, polars and DuckDB.
- **Storing the upper triangle halves the file**: 9.6 MB against 19.2 MB for
  eight matrices.
- **A list column holds at most 1,947 such cells in one batch**, because its
  offsets are 32-bit. The writer must keep batches small when a Hessian
  column is filled in.

### Not measured

- Speed, at any scale. Nothing here is timed on more than 400 rows.
- A file larger than memory, or many files as one dataset.
- The real OMol25 files. We have only ColabFit's copy of 400 rows.
- macOS.

## How to build it

In order, each usable on its own:

1. **`AtomState`.** The Rust type, its checks and the Python wrapper, with
   tests in both languages.
1. **Its codec, in Python:** turning states into Arrow columns and back,
   under any prefix, with tests that the columns are the documented ones.
1. **The three schemas, in Python**: the column table defined once, the
   schemas built from it and from the codec's state columns, and reading and
   writing files with pyarrow.
1. **`Properties` in Rust, and perhaps a Rust codec**, when
   Rust code first needs them, such as Delphi's.

**Not yet** (decided on 2026-12-05): the ASE and XYZ converters, and the
OMol25 importer. Their design is under [Converters](#converters).

None of this needs a new crate. pyarrow goes in `environment.yml` and the
package's Python dependencies, from the codec's step on.

## Rerun the measurements

The Python script needs pyarrow, polars, DuckDB and pandas, which aren't in
the project's env. We used a throwaway virtual environment, with the cooldown
from [`SECURITY.md`](../../SECURITY.md):

```sh
python -m venv /tmp/pq-env
/tmp/pq-env/bin/python -m pip install --only-binary=:all: --uploaded-prior-to=P14D \
    numpy pyarrow polars duckdb pandas
/tmp/pq-env/bin/python measure_parquet.py --out /tmp/pq-out
```

Then the Rust check, which reads the file that wrote and writes one back.
`rust-check/` has its own cooldown settings, because the ones in `orbitall/`
only apply there:

```sh
cd rust-check
cargo run --release --locked -- /tmp/pq-out/from_python.parquet /tmp/pq-out/from_rust.parquet
cd ..
/tmp/pq-env/bin/python measure_parquet.py --out /tmp/pq-out --read-rust
```

Both work on Linux; neither has been run on macOS. They use no
platform-specific paths.

## Sources

**Read from installed code or our own data:** QCElemental 0.51.4, ASE 3.29.0,
and the 400 OMol25 rows in `research/orca-01/data/reference_rows.json`.

**Read online, on 2026-12-05:**

- OMol25: the paper, [arXiv:2505.08762](https://arxiv.org/abs/2505.08762);
  fairchem's
  [dataset page](https://github.com/facebookresearch/fairchem/blob/main/docs/molecules/datasets/omol25.md),
  [loader](https://github.com/facebookresearch/fairchem/blob/main/packages/fairchem-core/src/fairchem/core/datasets/ase_datasets.py)
  and issues
  [#1760](https://github.com/facebookresearch/fairchem/issues/1760),
  [#1952](https://github.com/facebookresearch/fairchem/issues/1952) and
  [#2070](https://github.com/facebookresearch/fairchem/issues/2070); the
  [raw outputs' page](https://github.com/facebookresearch/fairchem/blob/main/docs/molecules/datasets/omol25_elec.md).
- ColabFit: its
  [schema](https://materials.colabfit.org/docs/configuration_schema) and its
  [copy of OMol25's validation split](https://huggingface.co/datasets/colabfit/OMol25_validation).
- QCSchema: the [repository](https://github.com/MolSSI/QCSchema), QCElemental's
  [changelog](https://molssi.github.io/QCElemental/dev/changelog.html), and
  QCArchive's [records](https://docs.qcarchive.molssi.org/user_guide/records/optimization.html).
- Other formats: [cclib](https://cclib.github.io/data.html),
  [SPICE](https://zenodo.org/records/10975225),
  [QCML](https://pmc.ncbi.nlm.nih.gov/articles/PMC11890765/),
  [ANI-1x](https://pmc.ncbi.nlm.nih.gov/articles/PMC7195467/),
  [MACE's key names](https://raw.githubusercontent.com/ACEsuit/mace/main/mace/tools/default_keys.py),
  [SchNetPack's](https://raw.githubusercontent.com/atomistic-machine-learning/schnetpack/master/src/schnetpack/properties.py),
  [MatPES](https://huggingface.co/datasets/materialyze/matpes),
  [H5MD](https://www.nongnu.org/h5md/h5md.html),
  [MDTraj](https://mdtraj.readthedocs.io/en/latest/hdf5_format.html).
- Parquet and Arrow: [GeoParquet 1.1](https://geoparquet.org/releases/v1.1.0/),
  Parquet's
  [implementation status](https://parquet.apache.org/docs/file-format/implementationstatus/),
  the
  [proposal for a fixed-size list in Parquet](https://github.com/apache/parquet-format/pull/592),
  and [pyo3-arrow](https://docs.rs/pyo3-arrow/0.21.0/pyo3_arrow/).

**Not confirmed:**

- OMol25's official description of its fields. It is behind a login, so our
  list could miss keys, or keys added in a later release.
- That OMol25 converted with CODATA 2014 values. orca-01 found agreement to
  0.13 meV using ASE's values, which supports it, but OMol25's own conversion
  code isn't public.
- Most claims about the other formats, which come from their documentation
  and weren't run.
