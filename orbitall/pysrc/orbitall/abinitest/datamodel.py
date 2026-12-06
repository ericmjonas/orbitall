"""Abinitest's files: what they are and where they go.

There are four things on disk, all Parquet: datasets, benchmarks, predictions
and evaluations. `orbitall/docs/ABINITEST.md` describes them. This file has
their paths, and the schemas that are the same for every kind of benchmark.
The kinds themselves are in `kinds/`, one module each. Nothing here reads
or writes a file: that is `store.py`.

A `root` is a folder or a URL, such as `data`, `/some/folder` or
`s3://bucket/prefix`. Paths are text, joined with `/`.

Rows in different files are matched by `structure_id`, a hash of the
structure, never by row position.

Units are molsim's: a column's name fixes its unit. Energies are in eV and
forces in eV/Å. Missing means null, never NaN.
"""

import hashlib
import json
import re

import numpy as np
import pyarrow as pa

from orbitall.molsim import schema

VERSION = "0.1.0"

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


def join(root, *parts):
    """A path under a root, which is a folder or a URL."""
    return "/".join([str(root).rstrip("/"), *parts])


def dataset_path(root, dataset):
    return join(root, DATASET_PATH.format(dataset=check_name(dataset)))


def benchmark_path(root, kind, dataset, tag, filename=DEFAULT_FILENAME):
    return join(
        root,
        BENCHMARK_PATH.format(
            kind=check_name(kind),
            dataset=check_name(dataset),
            tag=check_name(tag),
            filename=check_name(filename),
        ),
    )


def prediction_path(root, method, dataset, tag=DEFAULT_TAG, filename=DEFAULT_FILENAME):
    return join(
        root,
        PREDICTION_PATH.format(
            method=check_name(method),
            dataset=check_name(dataset),
            tag=check_name(tag),
            filename=check_name(filename),
        ),
    )


def evaluation_path(
    root,
    kind,
    dataset,
    benchmark_tag,
    method,
    prediction_tag=DEFAULT_TAG,
    filename=DEFAULT_FILENAME,
):
    return join(
        root,
        EVALUATION_PATH.format(
            kind=check_name(kind),
            dataset=check_name(dataset),
            benchmark_tag=check_name(benchmark_tag),
            method=check_name(method),
            prediction_tag=check_name(prediction_tag),
            filename=check_name(filename),
        ),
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
    return {"abinitest": json.dumps({"schema": name, "version": VERSION})}


def text(name, required=True):
    return pa.field(name, pa.string(), nullable=not required)


# One JSON object per row, as text, as in molsim. Simulated data says so here.
META = text("meta", required=False)

# A dataset file: one structure per row.
# fmt: off
dataset = pa.schema(
    [
        # structure_id: the structure's hash; see `structure_id` above
        text("structure_id"),

        # name: the structure's name within its dataset
        text("name"),

        # dataset: the dataset's name
        text("dataset"),

        # molsim's state columns: the AtomState, and meta
        *schema.state,
    ],
    metadata=named("abinitest.dataset"),
)
# fmt: on

# A prediction file: one structure per row, as one method computed it. The
# state is repeated, so the file stands alone. Every property is optional:
# molsim requires `energy` and `forces`, but a method may give only one of
# them, and a calculation that failed gives neither. (To do: make them optional
# in `molsim.properties` itself.)
# fmt: off
prediction = pa.schema(
    [
        # structure_id: the structure's hash
        text("structure_id"),

        # dataset: the dataset's name
        text("dataset"),

        # method: the method's name
        text("method"),

        # tag: the prediction's tag, "default" if it was given none
        text("tag"),

        # molsim's property columns: the state, energy, forces and the rest
        *(
            field.with_nullable(True) if field.name in ("energy", "forces") else field
            for field in schema.properties
        ),
    ],
    metadata=named("abinitest.prediction"),
)
# fmt: on

# The columns every evaluation file starts with, whatever its kind.
# fmt: off
EVALUATION_KEYS = [
    # name: the reaction's or structure's name within its dataset
    text("name"),

    # dataset: the dataset's name
    text("dataset"),

    # method: the method's name
    text("method"),

    # benchmark_tag: the benchmark's tag, such as its level of theory
    text("benchmark_tag"),

    # prediction_tag: the prediction's tag
    text("prediction_tag"),

    # status: "ok", or "missing" if the prediction lacks something the row
    # needs. A missing row keeps its reference and has nulls for the rest.
    text("status"),
]
# fmt: on
