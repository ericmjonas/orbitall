"""Abinitest's files: what they are and where they go.

There are four things on disk, all Parquet: datasets, benchmarks, predictions
and evaluations. `orbitall/docs/ABINITEST.md` describes them. This file has
their paths, and the schemas and classes that are the same for every kind of
benchmark. The kinds themselves are in `kinds/`, one module each. Nothing here
reads or writes a file: that is `store.py`.

Each kind of file has a schema and a class. The schema says what the file's
columns are. The class is one row of the file as a Python object, and turns
itself into a row and back with `to_pa_row` and `from_pa_row`. The two are
written side by side and must match; `Row.check` checks that they do.

A `root` is a folder or a URL, such as `data`, `/some/folder` or
`s3://bucket/prefix`. Paths are text, joined with `/`.

Rows in different files are matched by `structure_id`, a hash of the
structure, never by row position.

Units are molsim's: a column's name fixes its unit. Energies are in eV and
forces in eV/Å. Missing means null, never NaN.
"""

import dataclasses
import hashlib
import json
import re
from dataclasses import dataclass
from typing import ClassVar

import numpy as np
import pyarrow as pa

from orbitall.molsim import AtomState, codec, schema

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

# What an evaluation's `status` can be: the row was answered, or the
# prediction lacks something the row needs.
OK = "ok"
MISSING = "missing"


def meta_text(meta):
    """A `meta` dict as the text a file holds."""
    return None if meta is None else json.dumps(meta)


def meta_of(value):
    """The dict in a file's `meta` text."""
    return None if value is None else json.loads(value)


def vectors_of(value):
    """An N x 3 column's value, such as forces, as a NumPy array, or None."""
    return None if value is None else np.asarray(value, dtype=np.float64)


class Row:
    """One row of one of abinitest's files, as a Python object.

    Each kind of file has a class that inherits this. The class is a frozen
    dataclass with one field per column of `schema`, in the same order and
    with the same names. A field that can be None is a column that can be
    null. `check` checks all of that.

    A "pa row" is a dict by column name, as `pyarrow.Table.to_pylist` gives
    and takes. A column of numbers per atom, such as forces, is a NumPy array
    or a list.
    """

    # The schema of the file this is a row of.
    schema: ClassVar[pa.Schema]

    # The fields that stand for several columns, with those columns' names. A
    # field that holds an AtomState stands for molsim's state columns.
    stands_for: ClassVar[dict] = {}

    def to_pa_row(self):
        """This row as a dict by column name."""
        row = {
            field.name: getattr(self, field.name) for field in dataclasses.fields(self)
        }
        if "meta" in row:
            row["meta"] = meta_text(row["meta"])
        return row

    @classmethod
    def from_pa_row(cls, row):
        """The object for a row that is a dict by column name."""
        row = dict(row)
        if "meta" in row:
            row["meta"] = meta_of(row["meta"])
        return cls(**row)

    @classmethod
    def to_table(cls, rows):
        """A table of this class's schema, from its objects."""
        rows = [row.to_pa_row() for row in rows]
        if not rows:
            return cls.schema.empty_table()
        for row in rows:
            unknown = set(row) - set(cls.schema.names)
            if unknown:
                raise ValueError(f"{cls.__qualname__} has no column {sorted(unknown)}")
        columns = {}
        for field in cls.schema:
            values = [row.get(field.name) for row in rows]
            if pa.types.is_list(field.type) and pa.types.is_struct(
                field.type.value_type
            ):
                # A list of records, such as a reaction's terms.
                values = pa.array(values, type=field.type)
            columns[field.name] = values
        table = codec.table(cls.schema, columns)
        for field, column in zip(table.schema, table.columns):
            if not field.nullable and column.null_count:
                raise ValueError(
                    f"{cls.__qualname__}: {field.name} is required, and "
                    f"{column.null_count} row(s) have none"
                )
        return table

    @classmethod
    def from_table(cls, table):
        """This class's objects, from a table of its schema, one per row."""
        names, columns = [], []
        for field in cls.schema:
            if field.name not in table.column_names:
                continue
            names.append(field.name)
            numbers = pa.types.is_list(field.type) and not pa.types.is_struct(
                field.type.value_type
            )
            columns.append(
                # One NumPy array per row, without going through Python lists.
                codec.split(table, field.name, field.type)
                if numbers
                else table[field.name].to_pylist()
            )
        return [cls.from_pa_row(dict(zip(names, values))) for values in zip(*columns)]

    @classmethod
    def check(cls):
        """Check that this class matches its schema: the same columns in the
        same order, and a field can be None just when its column can be null.
        It doesn't check the types."""
        columns = []
        for field in dataclasses.fields(cls):
            if field.name in cls.stands_for:
                columns.extend(cls.stands_for[field.name])
                continue
            columns.append(field.name)
            if field.name not in cls.schema.names:
                continue  # reported below
            optional = field.default is None
            if cls.schema.field(field.name).nullable != optional:
                raise TypeError(
                    f"{cls.__module__}.{cls.__qualname__}.{field.name}: the field "
                    f"{'can' if optional else 'cannot'} be None, and the column "
                    f"{'cannot' if optional else 'can'} be null"
                )
        if columns != cls.schema.names:
            raise TypeError(
                f"{cls.__module__}.{cls.__qualname__} doesn't match its schema: "
                f"its fields are {columns}, and the columns are {cls.schema.names}"
            )


# The columns of one AtomState, as molsim names them.
STATE_COLUMNS = [field.name for field in schema.state_fields()]


def state_row(state):
    """An AtomState's columns, as part of a pa row."""
    return {name: getattr(state, name) for name in STATE_COLUMNS}


def state_of(row):
    """The AtomState in a pa row."""
    return AtomState(
        row["atomicnos"],
        row["positions"],
        charge=row["charge"],
        multiplicity=row["multiplicity"],
        velocities=row.get("velocities"),
        masses=row.get("masses"),
    )


# --- dataset -----------------------------------------------------------

# A dataset file: one structure per row.
# fmt: off
dataset_schema = pa.schema(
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


@dataclass(frozen=True, kw_only=True, eq=False)
class Structure(Row):
    """One row of a dataset file: a structure. `state` is its AtomState, which
    the file holds as molsim's state columns.

    Two of these are never equal with ==, since they hold arrays.
    """

    schema: ClassVar[pa.Schema] = dataset_schema
    stands_for: ClassVar[dict] = {"state": STATE_COLUMNS}

    structure_id: str
    name: str
    dataset: str
    state: AtomState
    meta: dict | None = None

    def to_pa_row(self):
        return {
            "structure_id": self.structure_id,
            "name": self.name,
            "dataset": self.dataset,
            **state_row(self.state),
            "meta": meta_text(self.meta),
        }

    @classmethod
    def from_pa_row(cls, row):
        return cls(
            structure_id=row["structure_id"],
            name=row["name"],
            dataset=row["dataset"],
            state=state_of(row),
            meta=meta_of(row.get("meta")),
        )


# --- prediction --------------------------------------------------------

# A prediction file: one structure per row, as one method computed it. The
# state is repeated, so the file stands alone. Every property is optional:
# molsim requires `energy` and `forces`, but a method may give only one of
# them, and a calculation that failed gives neither. (To do: make them optional
# in `molsim.properties` itself.)
# fmt: off
prediction_schema = pa.schema(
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

# The molsim properties that `Prediction` has no field of its own for, such as
# `hessian` and `mulliken_charges`.
OTHER_PROPERTIES = [
    name
    for name in schema.properties.names
    if name not in (*STATE_COLUMNS, "meta", "energy", "forces")
]


@dataclass(frozen=True, kw_only=True, eq=False)
class Prediction(Row):
    """One row of a prediction file: what one method computed for one
    structure.

    `energy` and `forces` are the properties that a kind of benchmark reads so
    far. `properties` holds any other molsim property the method gave, by
    column name, such as {"dipole": [0.0, 0.0, 0.4]}. When a kind comes to read
    one of them, give it a field here.

    Two of these are never equal with ==, since they hold arrays.
    """

    schema: ClassVar[pa.Schema] = prediction_schema
    stands_for: ClassVar[dict] = {
        "state": STATE_COLUMNS,
        "properties": OTHER_PROPERTIES,
    }

    structure_id: str
    dataset: str
    method: str
    tag: str
    state: AtomState
    meta: dict | None = None
    energy: float | None = None  # eV
    forces: np.ndarray | None = None  # eV/Å, N x 3
    properties: dict = dataclasses.field(default_factory=dict)

    def to_pa_row(self):
        unknown = set(self.properties) - set(OTHER_PROPERTIES)
        if unknown:
            raise ValueError(
                f"{sorted(unknown)} can't go in `properties`: it takes "
                f"{OTHER_PROPERTIES}"
            )
        return {
            "structure_id": self.structure_id,
            "dataset": self.dataset,
            "method": self.method,
            "tag": self.tag,
            **state_row(self.state),
            "meta": meta_text(self.meta),
            "energy": self.energy,
            "forces": self.forces,
            **{name: self.properties.get(name) for name in OTHER_PROPERTIES},
        }

    @classmethod
    def from_pa_row(cls, row):
        return cls(
            structure_id=row["structure_id"],
            dataset=row["dataset"],
            method=row["method"],
            tag=row["tag"],
            state=state_of(row),
            meta=meta_of(row.get("meta")),
            energy=row.get("energy"),
            forces=vectors_of(row.get("forces")),
            properties={
                name: row[name]
                for name in OTHER_PROPERTIES
                if row.get(name) is not None
            },
        )


# --- evaluation --------------------------------------------------------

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


@dataclass(frozen=True, kw_only=True, eq=False)
class Evaluation(Row):
    """The start of every evaluation's row, whatever its kind: the fields for
    `EVALUATION_KEYS`. Each kind's own `Evaluation` inherits this and adds its
    fields."""

    name: str
    dataset: str
    method: str
    benchmark_tag: str
    prediction_tag: str
    status: str


Structure.check()
Prediction.check()
