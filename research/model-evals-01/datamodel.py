"""The data model for model evaluations: what the files are and where they go.

A first sketch, kept as one file in this folder until it settles. There are
four things on disk, all Parquet:

- A **dataset** file holds structures: one `AtomState` per row. There is one
  file per dataset, named for it, such as `gscdb137_aconf`. Nothing groups
  datasets yet.
- A **benchmark** file holds reference data of one kind, for one dataset, at
  one level of theory (or other tag). The kind fixes the file's schema:
  `relative_energy` has one row per reaction, `forces` one row per structure.
- A **prediction** file holds what one method computed for one dataset: the
  `molsim.properties` columns, any of which can be null.
- An **evaluation** file is one prediction set against one benchmark, row by
  row: the reference, what the method predicted, and how they differ. It is
  made from the other files, and can be deleted and made again.

Rows in different files are matched by `structure_id`, a hash of the
structure, never by row position.

Units are molsim's: a column's name fixes its unit. Energies are in eV and
forces in eV/Å. Missing means null, never NaN.
"""

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pyarrow as pa
import yaml
from orbitall.molsim import codec, schema

VERSION = "0.1.0"

HERE = Path(__file__).resolve().parent

# Where the files go on this machine. Git ignores it.
DATA_ROOT = HERE / "data"

# Which kinds of benchmark each method is evaluated as. It is edited by hand
# and tracked in Git, so it is here, not with the data.
METHODS_FILE = HERE / "methods.yaml"

# The paths of the four kinds of file, under the root.
DATASET_PATH = "datasets/{dataset}.pq"
BENCHMARK_PATH = "benchmarks/{kind}/{dataset}/{tag}/{filename}.pq"
PREDICTION_PATH = "predictions/{method}/{dataset}/{tag}/{filename}.pq"
EVALUATION_PATH = (
    "evaluations/{kind}/{dataset}/{benchmark_tag}/{method}/{prediction_tag}"
    "/{filename}.pq"
)

# A prediction's tag is optional; this is the tag of one that has none.
DEFAULT_TAG = "default"
DEFAULT_FILENAME = "0"

# Names become folder names, so they are plain: letters, numbers, and dots,
# hyphens and underscores inside. File names are case-sensitive on Linux and
# S3, so spell each name one way everywhere.
NAME = re.compile(r"[A-Za-z0-9]([A-Za-z0-9._-]*[A-Za-z0-9])?")


def check_name(name):
    if not NAME.fullmatch(name):
        raise ValueError(
            f"bad name {name!r}: use letters and numbers, with dots, hyphens and "
            "underscores only inside"
        )
    return name


def dataset_path(dataset, root=DATA_ROOT):
    return Path(root) / DATASET_PATH.format(dataset=check_name(dataset))


def benchmark_path(kind, dataset, tag, filename=DEFAULT_FILENAME, root=DATA_ROOT):
    if kind not in KINDS:
        raise ValueError(f"no benchmark kind {kind!r}; there are {sorted(KINDS)}")
    return Path(root) / BENCHMARK_PATH.format(
        kind=kind,
        dataset=check_name(dataset),
        tag=check_name(tag),
        filename=check_name(filename),
    )


def prediction_path(
    method, dataset, tag=DEFAULT_TAG, filename=DEFAULT_FILENAME, root=DATA_ROOT
):
    return Path(root) / PREDICTION_PATH.format(
        method=check_name(method),
        dataset=check_name(dataset),
        tag=check_name(tag),
        filename=check_name(filename),
    )


def evaluation_path(
    kind,
    dataset,
    benchmark_tag,
    method,
    prediction_tag=DEFAULT_TAG,
    filename=DEFAULT_FILENAME,
    root=DATA_ROOT,
):
    if kind not in KINDS:
        raise ValueError(f"no benchmark kind {kind!r}; there are {sorted(KINDS)}")
    return Path(root) / EVALUATION_PATH.format(
        kind=kind,
        dataset=check_name(dataset),
        benchmark_tag=check_name(benchmark_tag),
        method=check_name(method),
        prediction_tag=check_name(prediction_tag),
        filename=check_name(filename),
    )


def structure_id(state):
    """A structure's identity: a hash of its atoms, positions, charge and
    multiplicity.

    It is exact. The same atoms in another order, or moved by any amount, are
    another structure. Velocities and masses aren't part of it.
    """
    digest = hashlib.sha256(b"atomstate-1")
    digest.update(np.asarray(state.atomicnos, dtype=np.uint8).tobytes())
    digest.update(np.ascontiguousarray(state.positions, dtype="<f8").tobytes())
    digest.update(np.array([state.charge, state.multiplicity], dtype="<i4").tobytes())
    return digest.hexdigest()


def named(name):
    """The file metadata that says which schema a file follows."""
    return {"evals": json.dumps({"schema": name, "version": VERSION})}


def text(name, required=True):
    return pa.field(name, pa.string(), nullable=not required)


# One JSON object per row, as text, as in molsim. Simulated data says so here.
META = text("meta", required=False)

# A dataset file: one structure per row.
dataset = pa.schema(
    [
        text("structure_id"),
        # The structure's name within its dataset.
        text("name"),
        text("dataset"),
        *schema.state,  # the AtomState's columns, and meta
    ],
    metadata=named("evals.dataset"),
)

# A prediction file: one structure per row, as one method computed it. The state
# is repeated, so the file stands alone. Every property is optional: molsim
# requires `energy` and `forces`, but a method may give only one of them, and a
# calculation that failed gives neither. (To do: make them optional in
# `molsim.properties` itself.)
prediction = pa.schema(
    [
        text("structure_id"),
        text("dataset"),
        text("method"),
        text("tag"),
        *(
            field.with_nullable(True) if field.name in ("energy", "forces") else field
            for field in schema.properties
        ),
    ],
    metadata=named("evals.prediction"),
)

# One structure in a reaction, and how many times it counts: 1 for a product,
# -1 for a reactant.
TERM = pa.struct(
    [
        pa.field("structure_id", pa.string(), nullable=False),
        pa.field("coefficient", pa.float64(), nullable=False),
    ]
)

# A relative-energy benchmark file: one reaction per row. Each file repeats
# its reactions, so files at two levels of theory for one dataset stand alone.
relative_energy = pa.schema(
    [
        # The reaction's name within its dataset.
        text("name"),
        text("dataset"),
        # The level of theory, or other tag, of the reference values.
        text("tag"),
        pa.field("terms", pa.list_(schema.element(TERM)), nullable=False),
        # The sum of coefficient x energy over the terms.
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.EV),
        META,
    ],
    metadata=named("evals.benchmark.relative_energy"),
)

# A forces benchmark file: one structure per row.
forces = pa.schema(
    [
        text("structure_id"),
        text("dataset"),
        text("tag"),
        pa.field(
            "forces",
            schema.VECTORS_COORDS_3D,
            nullable=False,
            metadata={"unit": "eV / angstrom"},
        ),
        META,
    ],
    metadata=named("evals.benchmark.forces"),
)


FORCE = {"unit": "eV / angstrom"}

# The columns every evaluation file starts with, whatever its kind.
EVALUATION_KEYS = [
    # The reaction's or structure's name within its dataset.
    text("name"),
    text("dataset"),
    text("method"),
    text("benchmark_tag"),
    text("prediction_tag"),
    # "ok", or "missing" if the prediction lacks something the row needs.
    # A missing row keeps its reference and has nulls for the rest.
    text("status"),
]

# A relative-energy evaluation file: one reaction per row.
relative_energy_evaluation = pa.schema(
    [
        *EVALUATION_KEYS,
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.EV),
        # The sum of coefficient x predicted energy over the reaction's terms.
        pa.field("predicted_energy", pa.float64(), metadata=schema.EV),
        # Predicted minus reference.
        pa.field("energy_error", pa.float64(), metadata=schema.EV),
        # How many structures the reaction has, and their atoms in all.
        pa.field("n_structures", pa.int32(), nullable=False),
        pa.field("n_atoms", pa.int32()),
    ],
    metadata=named("evals.evaluation.relative_energy"),
)

# A forces evaluation file: one structure per row.
forces_evaluation = pa.schema(
    [
        *EVALUATION_KEYS,
        text("structure_id"),
        pa.field("n_atoms", pa.int32(), nullable=False),
        pa.field(
            "reference_forces", schema.VECTORS_COORDS_3D, nullable=False, metadata=FORCE
        ),
        pa.field("predicted_forces", schema.VECTORS_COORDS_3D, metadata=FORCE),
        # Over the 3 x n_atoms components of predicted minus reference: the
        # root of the mean square, and the mean size.
        pa.field("forces_rmse", pa.float64(), metadata=FORCE),
        pa.field("forces_mae", pa.float64(), metadata=FORCE),
        # The largest error on one atom: the length of its difference vector.
        pa.field("forces_max_error", pa.float64(), metadata=FORCE),
    ],
    metadata=named("evals.evaluation.forces"),
)


@dataclass(frozen=True)
class BenchmarkKind:
    """One kind of benchmark: its file's schema, what it needs of a prediction,
    and the schema of the evaluation it gives."""

    name: str
    schema: pa.Schema
    evaluation: pa.Schema
    # The columns of a prediction that it reads.
    requires: frozenset
    # What one row of its file is.
    row: str


KINDS = {
    kind.name: kind
    for kind in (
        BenchmarkKind(
            "relative_energy",
            relative_energy,
            relative_energy_evaluation,
            frozenset({"energy"}),
            "reaction",
        ),
        BenchmarkKind(
            "forces", forces, forces_evaluation, frozenset({"forces"}), "structure"
        ),
    )
}

for kind in KINDS.values():
    unknown = kind.requires - set(prediction.names)
    if unknown:
        raise ValueError(f"{kind.name} requires columns no prediction has: {unknown}")


def write(table, path):
    """Write a table to a file, making its folders."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    codec.write_parquet(table, path)
    return path


@dataclass(frozen=True)
class BenchmarkFiles:
    """The folder of one benchmark: one kind, one dataset, one tag."""

    kind: str
    dataset: str
    tag: str
    folder: Path


@dataclass(frozen=True)
class PredictionFiles:
    """The folder of one method's predictions for one dataset, under one tag."""

    method: str
    dataset: str
    tag: str
    folder: Path


def folders(template, root):
    """The folders that hold files of one kind, each with the names in its path.

    `template` is one of the paths above. It gives (names, folder) pairs, where
    names is a dict such as {"kind": "forces", "dataset": ..., "tag": ...}.
    """
    keys = [part.strip("{}") for part in Path(template).parent.parts[1:]]
    top = Path(root) / Path(template).parts[0]
    found = set()
    for path in top.glob("/".join(["*"] * len(keys)) + "/*.pq"):
        found.add(path.parent)
    return [
        (dict(zip(keys, folder.relative_to(top).parts)), folder)
        for folder in sorted(found)
    ]


def list_benchmarks(root=DATA_ROOT):
    return [
        BenchmarkFiles(folder=folder, **names)
        for names, folder in folders(BENCHMARK_PATH, root)
    ]


def list_predictions(root=DATA_ROOT):
    return [
        PredictionFiles(folder=folder, **names)
        for names, folder in folders(PREDICTION_PATH, root)
    ]


def check_kinds(kinds, where):
    if not isinstance(kinds, list) or set(kinds) - set(KINDS):
        raise ValueError(
            f"{where}: kinds must be a list of {sorted(KINDS)}, not {kinds!r}"
        )
    return frozenset(kinds)


def load_methods(path=METHODS_FILE):
    """Which kinds of benchmark each method is evaluated as, from the YAML file.

    It gives {method: (kinds, {(dataset, tag): kinds})}: what the method can
    always be evaluated as, and the predictions that differ.
    """
    methods = {}
    for method, entry in (yaml.safe_load(Path(path).read_text()) or {}).items():
        check_name(method)
        unknown = set(entry) - {"kinds", "predictions"}
        if unknown:
            raise ValueError(f"{path}: {method}: unknown keys {sorted(unknown)}")
        differing = {}
        for key, other in (entry.get("predictions") or {}).items():
            dataset, slash, tag = key.partition("/")
            if not slash or set(other) != {"kinds"}:
                raise ValueError(
                    f"{path}: {method}: predictions are '<dataset>/<tag>: "
                    f"{{kinds: [...]}}', not {key!r}: {other!r}"
                )
            differing[check_name(dataset), check_name(tag)] = check_kinds(
                other["kinds"], f"{path}: {method}: {key}"
            )
        methods[method] = (
            check_kinds(entry.get("kinds"), f"{path}: {method}"),
            differing,
        )
    return methods


def kinds_of(methods, method, dataset, tag):
    """The kinds of benchmark one prediction is evaluated as."""
    if method not in methods:
        raise ValueError(
            f"{method} isn't in {METHODS_FILE.name}, so nothing says which kinds "
            "of benchmark it can be evaluated as; add it there"
        )
    kinds, differing = methods[method]
    return differing.get((dataset, tag), kinds)
