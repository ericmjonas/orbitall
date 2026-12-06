# Abinitest

`orbitall.abinitest` evaluates methods against benchmarks. A method is anything
that computes properties of molecules: a neural network potential, a quantum
chemistry program, our own DFT code. Abinitest sets what a method predicts
against reference data, row by row, and keeps everything as Parquet files built
on [molsim](molsim.md)'s schemas.

This page describes the data model. To run it, see
[`abinitest/README.md`](../../abinitest/README.md) at the root of the repo.

**It is a first version.** So far it has only been run on simulated data. No
real benchmark has been loaded and no real method has been run through it.

## The model

There are four things on disk, all Parquet:

- A **dataset** holds structures: one `AtomState` per row. There is one file
  per dataset, named for it, such as `gscdb137_aconf`. Nothing groups datasets
  yet.
- A **benchmark** holds reference data of one [kind](#kinds), for one dataset,
  at one level of theory. The kind fixes the file's schema.
- A **prediction** holds what one method computed for one dataset: molsim's
  property columns, any of which can be null.
- An **evaluation** is one prediction set against one benchmark, row by row:
  the reference, what the method predicted, and how they differ. It is made
  from the other files, and can be deleted and made again.

```
dataset ──┬──> benchmark ───┐
          │                 ├──> evaluation
          └──> prediction ──┘
```

Two more things say how they go together:

- A **kind**, such as `relative_energy`, is a transformation. It fixes the
  schema of its benchmark files, the prediction columns it reads, how to
  compare the two, and the schema of the evaluation it gives.
- The **methods file** says which kinds each method is evaluated as. See
  [Which methods are evaluated as which kinds](#which-methods-are-evaluated-as-which-kinds).

Some things are left out on purpose:

- **Metrics.** An evaluation keeps one row per reaction or structure, with the
  reference, the prediction and the error. A mean absolute error, or any other
  number over many rows, is for whoever reads the evaluations to compute.
- **Groups of datasets.** GSCDB137 would be 137 datasets, each its own file.

## Matching rows

Rows in different files are matched by `structure_id`, never by row position.
It is the SHA-256 hash of a structure's atomic numbers, positions, charge and
multiplicity (`datamodel.structure_id`).

It is exact. The same atoms in another order, or moved by any amount, are
another structure. Velocities and masses aren't part of it. The same structure
in two datasets has the same id in both.

## Where the files go

Everything is under one root, which is a local folder or a URL such as
`s3://bucket/prefix`. The paths are constants in `datamodel.py`:

```
datasets/{dataset}.pq
benchmarks/{kind}/{dataset}/{tag}/{filename}.pq
predictions/{method}/{dataset}/{tag}/{filename}.pq
evaluations/{kind}/{dataset}/{benchmark_tag}/{method}/{prediction_tag}/{filename}.pq
```

- A benchmark's `{tag}` is its level of theory, or whatever else tells two sets
  of reference values apart.
- A prediction's `{tag}` is optional. It is `default` if you don't give one.
- `{filename}` is `0` unless you give another. A benchmark or prediction folder
  can hold several files, which are read as one table. Two rows with the same
  `structure_id` (or, for relative energies, the same reaction name) in one
  folder are an error.
- Names are letters and numbers, with dots, hyphens and underscores only
  inside. File names are case-sensitive on Linux and S3, so spell each name
  one way everywhere.

## Columns

Units are molsim's: a column's name fixes its unit. Energies are in eV and
forces in eV/Å. Missing means null, never NaN. `meta` is one JSON object per
row, as text; simulated data says `"simulated": true` there.

Each file's metadata has an `abinitest` key that names its schema and version.

### Dataset

| Column | Type | Meaning |
|---|---|---|
| `structure_id` | text | The structure's hash |
| `name` | text | The structure's name within its dataset |
| `dataset` | text | The dataset's name |
| molsim's state columns | | `atomicnos`, `positions`, `charge`, `multiplicity` and the rest of [`molsim.state`](molsim.md), with `meta` |

### Prediction

| Column | Type | Meaning |
|---|---|---|
| `structure_id` | text | The structure's hash |
| `dataset` | text | The dataset's name |
| `method` | text | The method's name |
| `tag` | text | The prediction's tag |
| molsim's property columns | | Everything in [`molsim.properties`](molsim.md): the state, `energy`, `forces` and the rest |

The state is repeated, so a prediction file stands alone.

Every property can be null: a method may give only some of them, and a
calculation that failed gives none. `molsim.properties` itself requires
`energy` and `forces`, so the prediction schema loosens those two. We plan to
make them optional in molsim.

### Every evaluation

Every evaluation starts with these columns, whatever its kind:

| Column | Type | Meaning |
|---|---|---|
| `name` | text | The reaction's or structure's name within its dataset |
| `dataset` | text | The dataset's name |
| `method` | text | The method's name |
| `benchmark_tag` | text | The benchmark's tag |
| `prediction_tag` | text | The prediction's tag |
| `status` | text | `ok`, or `missing` if the prediction lacks something the row needs |

A missing row keeps its reference values and has nulls for the rest.

## Classes

Each kind of file has a schema and a class. The schema, a pyarrow schema, says
what the file's columns are. The class is one row of the file as a Python
object.

| File | Class | Schema |
|---|---|---|
| Dataset | `datamodel.Structure` | `datamodel.dataset_schema` |
| Prediction | `datamodel.Prediction` | `datamodel.prediction_schema` |
| Benchmark | each kind's `Benchmark`, such as `kinds.forces.Benchmark` | the kind's `benchmark_schema` |
| Evaluation | each kind's `Evaluation` | the kind's `evaluation_schema` |

Each class is a frozen dataclass, made with keywords:

```python
from orbitall.abinitest.kinds import relative_energy

row = relative_energy.Benchmark(
    name="water_dimer_binding",
    dataset="some_dataset",
    tag="some-level",
    terms=(
        relative_energy.Term(dimer_id, 1),
        relative_energy.Term(water_id, -2),
    ),
    reference_energy=-0.21,  # eV. A made-up number.
)
```

Every class has these four methods:

| Method | What it does |
|---|---|
| `row.to_pa_row()` | Gives the row as a dict by column name |
| `Class.from_pa_row(row)` | Makes the object from such a dict |
| `Class.to_table(rows)` | Makes a pyarrow table of the class's schema from objects |
| `Class.from_table(table)` | Gives the objects in a table, one per row |

Writing a file is `store.write(Class.to_table(rows), path)`, and reading one is
`Class.from_table(store.read(path))`.

A few fields aren't the same as their column:

- **`state`** is an `AtomState`. In the file it is molsim's state columns.
- **`meta`** is a dict. In the file it is JSON text.
- **Forces** are an N × 3 NumPy array.
- **`terms`** is a tuple of `Term`s.
- **`Prediction.properties`** is a dict that holds every molsim property other
  than `energy` and `forces`, by column name. Those two have fields of their
  own because kinds read them. When a kind comes to read another property,
  give it a field.

**The class and the schema must match.** They are written side by side, by
hand. Each class's `check` method checks that the fields and columns have the
same names in the same order, and that a field can be None exactly when its
column can be null. It runs when the package is imported, so a mismatch stops
everything at once. It doesn't check types: a field annotated `float` against
an integer column would pass.

`to_table` also refuses a row with nothing in a required column.

Classes that hold arrays or an `AtomState` are never equal with `==`. That is
`Structure`, `Prediction`, and the forces classes.

## Kinds

Each kind is one module in `kinds/`, such as `kinds/forces.py`. Its benchmark
files also have `dataset`, `tag` and `meta` columns.

### `relative_energy`

The energy of a reaction: a sum of the energies of several structures, each
times a coefficient. One row is one reaction. A constant energy per atom
cancels if the reaction is balanced, so most methods that give an energy can
be evaluated as this.

It reads the prediction's `energy`. A reaction is missing if any of its
structures is.

| Benchmark column | Type | Meaning |
|---|---|---|
| `name` | text | The reaction's name within its dataset |
| `terms` | list of (`structure_id`, `coefficient`) | The reaction's structures: 1 for a product, -1 for a reactant |
| `reference_energy` | float, eV | The sum of coefficient × energy over the terms |

| Evaluation column | Type | Meaning |
|---|---|---|
| `reference_energy` | float, eV | From the benchmark |
| `predicted_energy` | float, eV | The sum of coefficient × predicted energy over the terms |
| `energy_error` | float, eV | Predicted minus reference |
| `n_structures` | integer | How many structures the reaction has |
| `n_atoms` | integer | Their atoms in all |

### `absolute_energy`

The total energy of one structure. One row is one structure.

It only means something for a method with the same zero of energy as the
reference, such as the same level of theory in another program, or a model
fitted to that level's total energies. Most methods should not list it.

It reads the prediction's `energy`.

| Benchmark column | Type | Meaning |
|---|---|---|
| `structure_id` | text | The structure |
| `energy` | float, eV | The total energy, as molsim's `energy` column defines it |

| Evaluation column | Type | Meaning |
|---|---|---|
| `structure_id` | text | The structure |
| `n_atoms` | integer | How many atoms it has |
| `reference_energy` | float, eV | From the benchmark |
| `predicted_energy` | float, eV | From the prediction |
| `energy_error` | float, eV | Predicted minus reference |
| `energy_error_per_atom` | float, eV | `energy_error` divided by `n_atoms` |

### `forces`

The force on every atom of one structure: minus the gradient of the energy.
One row is one structure.

It reads the prediction's `forces`.

| Benchmark column | Type | Meaning |
|---|---|---|
| `structure_id` | text | The structure |
| `forces` | n × 3 floats, eV/Å | The reference forces |

| Evaluation column | Type | Meaning |
|---|---|---|
| `structure_id` | text | The structure |
| `n_atoms` | integer | How many atoms it has |
| `reference_forces` | n × 3 floats, eV/Å | From the benchmark |
| `predicted_forces` | n × 3 floats, eV/Å | From the prediction |
| `forces_rmse` | float, eV/Å | The root mean square of predicted minus reference, over its 3 × n components |
| `forces_mae` | float, eV/Å | The mean size of those components |
| `forces_max_error` | float, eV/Å | The largest error on one atom: the length of its difference vector |

### Add a kind

Add a module to `kinds/` with the same six names as the others:

- `benchmark_schema` and `Benchmark`: the benchmark file's schema, and the
  class of one row of it
- `evaluation_schema` and `Evaluation`: the same for the evaluation.
  `Evaluation` inherits `datamodel.Evaluation`, which has the fields every
  evaluation starts with.
- `evaluate(reference, predictions, structures, labels)`: sets what the method
  predicted against one `Benchmark` row, and gives one `Evaluation` row.
  `predictions` and `structures` are dicts by `structure_id`.
- `kind`: the `Kind` that names them

Then list it in `KINDS` in `kinds/__init__.py`, and describe it here. Nothing else in abinitest knows about any one
kind.

## Which methods are evaluated as which kinds

A methods file lists, for each method, the kinds it is evaluated as. Ours is
[`abinitest/methods.yaml`](../../abinitest/methods.yaml). It is edited by hand
and tracked in Git, so it isn't kept with the data.

```yaml
my-method:
  kinds: [relative_energy, forces]   # what it can always be evaluated as
  predictions:                       # optional: one prediction that differs
    some_dataset/default:
      kinds: [relative_energy]
```

It lists kinds, not columns. A method can give an energy that is right in
relative energies and meaningless as an absolute energy, and the `energy`
column can't say which.

A benchmark and a prediction make an evaluation when they are for the same
dataset and the benchmark's kind is listed for the prediction's method.

- **A kind that isn't listed is not applicable.** No evaluation is written.
- **A kind that is listed is always evaluated.** Where the prediction has
  nothing, the rows say `missing`. So a method that gives no forces and one
  whose force calculations all failed don't look the same.
- **A method that isn't in the file can't be evaluated.** The run stops and
  says so.

**Not yet handled:** whether `absolute_energy` applies also depends on the
benchmark's level of theory, and the file can't yet say "only against this
tag".

## A run

`evaluate.run(root, methods_file)`, or `abinitest evaluate` on the command
line, does this:

1. Finds every benchmark folder and every prediction folder under the root.
2. For each pair that goes together, writes one evaluation file.
3. Removes every evaluation file it didn't write, since no benchmark and
   prediction give it any more. Only files under `evaluations/` are removed,
   and only if every pair before succeeded.

It makes every evaluation again each time. That is cheap so far: it reads
files and subtracts.

To read the evaluations back:

```python
from orbitall.abinitest import store

table = store.load_evaluations("data", "relative_energy")
```

That gives every evaluation of one kind as one pyarrow table, with the dataset,
method and both tags as columns. For objects, pass it to the kind's class:
`kinds.relative_energy.Evaluation.from_table(table)`.

## The code

All in `orbitall/pysrc/orbitall/abinitest/`:

| File | What it holds |
|---|---|
| `datamodel.py` | The paths, `structure_id`, and the schemas and classes that are the same for every kind: `Row`, `Structure`, `Prediction`. It reads and writes nothing. |
| `kinds/` | One module for each kind (`relative_energy.py`, `absolute_energy.py`, `forces.py`), with its schemas, classes and `evaluate`; `base.py`, what a kind is; and in `__init__.py`, the list of kinds and the methods file's reader |
| `store.py` | Reading, writing and finding the files. The only part that touches them. It uses fsspec, so a root can be local or on S3. |
| `evaluate.py` | The run |
| `cli.py` | The `abinitest` command |
| `synthdata/` | Simulated examples of every file, and the `abinitest synthdata` command |

It needs the package's `abinitest` extra (pyarrow, fsspec, pyyaml, click, and
ASE for the simulated data), and s3fs for S3.

The tests are in `orbitall/tests/py/abinitest/`. They run everything on a local
folder and on fsspec's in-memory filesystem. **Nothing tests S3 yet.**

## Simulated data

`orbitall.abinitest.synthdata` writes an example of every kind of file.
**Nothing it writes is a real calculation.** Every name starts with `synth`,
and every row's `meta` says `"simulated": true`.

The geometries are real small molecules from ASE's G2 set, some with the atoms
moved at random. The energies and forces come from a toy model: a Morse
potential between every pair of atoms, plus a constant for each atom. Each
"level of theory" and "method" is that model with its own parameters, and
methods also get random noise.

| What | Names |
|---|---|
| Datasets | `synth_distorted` (40 structures, 32 reactions), `synth_dimers` (8 structures, 4 reactions) |
| Levels of theory | `synth-exact`, `synth-approx` |
| Methods | `synth-method-a` (energy and forces), `synth-method-b` (energy only, and fails on some structures) |
