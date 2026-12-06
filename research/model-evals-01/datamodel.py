"""The data model for model evaluations: what the files are and where they go.

A first sketch, kept as a few files in this folder until it settles. There
are four things on disk, all Parquet:

- A **dataset** file holds structures: one `AtomState` per row. There is one
  file per dataset, named for it, such as `gscdb137_aconf`. Nothing groups
  datasets yet.
- A **benchmark** file holds reference data of one kind, for one dataset, at
  one level of theory (or other tag). The kind fixes the file's schema.
- A **prediction** file holds what one method computed for one dataset: the
  `molsim.properties` columns, any of which can be null.
- An **evaluation** file is one prediction set against one benchmark, row by
  row: the reference, what the method predicted, and how they differ. It is
  made from the other files, and can be deleted and made again.

This file has the paths, and what is the same for every kind of benchmark.
The kinds themselves are in `kinds.py`, each in one place.

Rows in different files are matched by `structure_id`, a hash of the
structure, never by row position.

Units are molsim's: a column's name fixes its unit. Energies are in eV and
forces in eV/Å. Missing means null, never NaN.
"""

import hashlib
import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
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
    return Path(root) / BENCHMARK_PATH.format(
        kind=check_name(kind),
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
    return Path(root) / EVALUATION_PATH.format(
        kind=check_name(kind),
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

FORCE = {"unit": "eV / angstrom"}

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

# A prediction file: one structure per row, as one method computed it. The
# state is repeated, so the file stands alone. Every property is optional:
# molsim requires `energy` and `forces`, but a method may give only one of
# them, and a calculation that failed gives neither. (To do: make them optional
# in `molsim.properties` itself.)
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


def write(table, path):
    """Write a table to a file, making its folders."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    codec.write_parquet(table, path)
    return path


def read_folder(folder, key):
    """Every file in a folder, as one table.

    `key` is the column that names a row, such as `structure_id`. Two rows
    with the same key are an error, since nothing says which one is right.
    """
    table = pq.read_table(folder)
    counts = Counter(table[key].to_pylist())
    repeated = sorted(value for value, count in counts.items() if count > 1)
    if repeated:
        raise ValueError(
            f"{folder} has {len(repeated)} value(s) of {key} more than once, such "
            f"as {repeated[0]}; remove the rows or files that repeat them"
        )
    return table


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
    found = {path.parent for path in top.glob("/".join(["*"] * len(keys)) + "/*.pq")}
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
