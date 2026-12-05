"""Molsim's Parquet schemas.

There are three, and each includes the one before it:

- `state`: the columns of one `AtomState`, and `meta`.
- `singlepoint`: those, and `energy` and `forces`.
- `properties`: those, and every other property, each optional.

    from orbitall.molsim import schema

    schema.singlepoint.write("results.parquet", states, energy=energies, forces=forces)
    table = schema.singlepoint.read("results.parquet")   # a pyarrow Table
    states = schema.singlepoint.states(table)

The columns are flat, so a `singlepoint` file read as `state` just uses fewer
of them. A file names its schema in its metadata, under `molsim`. Every column
is defined in `orbitall.molsim.columns`.

To hold several states in a row, make a `Schema` of your own from
`columns.state(prefix)`, and build its table from `codec.to_arrow(states,
prefix)`.
"""

import json
import math

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

from orbitall.molsim import codec, columns

VERSION = "1.0.0"
# The file metadata entry that names a file's schema.
KEY = b"molsim"
# Aim for row groups of about this size. A row with a Hessian can be megabytes.
ROW_GROUP_BYTES = 100 * 1024 * 1024


def pack_hessian(matrix):
    """The upper triangle of a symmetric matrix, row by row, as `hessian` stores it."""
    matrix = np.asarray(matrix, dtype=np.float64)
    if matrix.ndim != 2 or matrix.shape[0] != matrix.shape[1]:
        raise ValueError(f"a Hessian must be square, got shape {matrix.shape}")
    if not np.array_equal(matrix, matrix.T):
        raise ValueError(
            "a Hessian must be symmetric; average it with its transpose first"
        )
    return matrix[np.triu_indices(len(matrix))]


def unpack_hessian(values):
    """The full symmetric matrix from its upper triangle."""
    values = np.asarray(values, dtype=np.float64)
    size = (math.isqrt(8 * len(values) + 1) - 1) // 2
    if size * (size + 1) // 2 != len(values):
        raise ValueError(
            f"{len(values)} values aren't the upper triangle of a square matrix"
        )
    matrix = np.zeros((size, size))
    matrix[np.triu_indices(size)] = values
    return matrix + np.triu(matrix, 1).T


def float_leaves(kind, path):
    """The Parquet paths of the float64 values inside a column."""
    if pa.types.is_list(kind) or pa.types.is_fixed_size_list(kind):
        return float_leaves(kind.value_type, f"{path}.list.element")
    return [path] if pa.types.is_floating(kind) else []


class Schema:
    """A named list of columns, and how to check, write and read tables of them."""

    def __init__(self, name, column_list, includes=(), version=VERSION):
        names = [column.name for column in column_list]
        repeated = {name for name in names if names.count(name) > 1}
        if repeated:
            raise ValueError(f"schema {name}: columns appear twice: {sorted(repeated)}")
        self.name = name
        self.version = version
        self.columns = list(column_list)
        # The names of the schemas whose columns this one includes.
        self.includes = list(includes)
        description = {"schema": name, "version": version, "includes": self.includes}
        self.arrow = pa.schema(
            [column.field for column in self.columns],
            metadata={KEY: json.dumps(description)},
        )

    def __repr__(self):
        return f"Schema({self.name!r}, {len(self.columns)} columns)"

    def extend(self, name, column_list):
        """A schema with this one's columns and more."""
        return Schema(name, [*self.columns, *column_list], [*self.includes, self.name])

    @property
    def state_prefixes(self):
        return [
            column.name.removesuffix("atomicnos")
            for column in self.columns
            if column.core and column.name.endswith("atomicnos")
        ]

    def table(self, states, meta=None, **values):
        """Make a checked table from `AtomState`s and one sequence per column.

        `meta` is one dict (or None) per row. Each other argument is named
        after a column and gives one value per row, or None where a row has
        none: a number, or a NumPy array of the column's shape. A Hessian is
        its upper triangle; see `pack_hessian`. This is for schemas with one
        unprefixed state per row.
        """
        states = list(states)
        arrays = codec.to_arrow(states)
        known = {column.name: column for column in self.columns}
        if meta is not None:
            arrays["meta"] = pa.array(
                [None if item is None else json.dumps(item) for item in meta],
                pa.string(),
            )
        for name, column_values in values.items():
            if name not in known or name in arrays:
                raise TypeError(f"schema {self.name} has no result column {name!r}")
            arrays[name] = to_array(known[name], column_values)
        lengths = {name: len(array) for name, array in arrays.items()}
        if len(set(lengths.values())) > 1:
            raise ValueError(f"columns have different numbers of rows: {lengths}")
        return self.validate(pa.table(arrays))

    def validate(self, table):
        """Check a table against this schema and return it in the schema's types.

        Columns the schema doesn't have are dropped, and optional columns the
        table doesn't have are added as nulls.
        """
        arrays = []
        for column in self.columns:
            if column.name not in table.column_names:
                if column.required:
                    raise ValueError(
                        f"schema {self.name} needs a {column.name!r} column"
                    )
                arrays.append(pa.nulls(table.num_rows, column.kind))
                continue
            array = table[column.name]
            if array.type != column.kind:
                try:
                    array = array.cast(column.kind)
                except (pa.ArrowInvalid, pa.ArrowNotImplementedError) as error:
                    raise ValueError(
                        f"column {column.name!r} should be {column.kind}, got {array.type}: {error}"
                    ) from None
            if column.required and array.null_count:
                raise ValueError(
                    f"column {column.name!r} must be filled in, but {array.null_count} "
                    f"of {len(array)} rows are null"
                )
            arrays.append(array)
        result = pa.table(arrays, schema=self.arrow)
        self.check_states(result)
        self.check_shapes(result)
        self.check_values(result)
        return result

    def check_states(self, table):
        """A state is whole or absent: its columns are null in a row together."""
        for prefix in self.state_prefixes:
            masks = {
                column.name: table[column.name].is_null().combine_chunks()
                for column in self.columns
                if column.state == prefix
                and column.name.removeprefix(prefix) in STATE_NAMES
            }
            absent = masks[prefix + "atomicnos"]
            for name, mask in masks.items():
                core = columns.BY_NAME[name.removeprefix(prefix)].core
                wrong = (
                    pc.xor(mask, absent) if core else pc.and_(absent, pc.invert(mask))
                )
                if pc.any(wrong).as_py():
                    row = pc.index(wrong, True).as_py()
                    raise ValueError(
                        f"row {row}: {name} and {prefix}atomicnos must be null together"
                    )

    def check_shapes(self, table):
        for column in self.columns:
            if column.shape not in ("natoms", "natoms,3", "hessian"):
                continue
            counter = column.state + "atomicnos"
            if counter not in table.column_names:
                raise ValueError(
                    f"column {column.name!r} needs {counter!r} to count atoms"
                )
            atoms = pc.list_value_length(table[counter])
            expected = atoms
            if column.shape == "hessian":
                triple = pc.multiply(atoms, 3)
                expected = pc.divide(pc.multiply(triple, pc.add(triple, 1)), 2)
            wrong = pc.not_equal(pc.list_value_length(table[column.name]), expected)
            wrong = wrong.combine_chunks().fill_null(False)
            if pc.any(wrong).as_py():
                row = pc.index(wrong, True).as_py()
                raise ValueError(
                    f"row {row}: {column.name} has "
                    f"{pc.list_value_length(table[column.name])[row].as_py()} entries, but "
                    f"{atoms[row].as_py()} atoms need {expected[row].as_py()}"
                )

    def check_values(self, table):
        """Floats are finite (missing is null, never NaN), and meta is JSON objects."""
        for column in self.columns:
            array = table[column.name]
            if float_leaves(column.kind, column.name):
                values = array
                while pa.types.is_list(values.type) or pa.types.is_fixed_size_list(
                    values.type
                ):
                    values = pc.list_flatten(values)
                if not pc.all(pc.is_finite(values), min_count=0).as_py():
                    raise ValueError(
                        f"column {column.name!r} has a NaN or an infinity; use null for missing"
                    )
            if column.name == "meta":
                for row, text in enumerate(array.to_pylist()):
                    if text is None:
                        continue
                    try:
                        parsed = json.loads(text)
                    except json.JSONDecodeError:
                        parsed = None
                    if not isinstance(parsed, dict):
                        raise ValueError(  # noqa: TRY004 (a bad value in a file)
                            f"row {row}: meta must be a JSON object, got {text[:40]!r}"
                        )

    def write(self, path, states_or_table, meta=None, **values):
        """Write a Parquet file of this schema.

        Give either a table (it is checked with `validate`), or `AtomState`s
        and the arguments of `table`.
        """
        if isinstance(states_or_table, pa.Table):
            if meta is not None or values:
                raise TypeError("give either a table, or states and columns, not both")
            table = self.validate(states_or_table)
        else:
            table = self.table(states_or_table, meta, **values)
        text = [
            column.name for column in self.columns if pa.types.is_string(column.kind)
        ]
        floats = [
            leaf
            for column in self.columns
            for leaf in float_leaves(column.kind, column.name)
        ]
        row_bytes = max(1, table.nbytes // max(1, table.num_rows))
        pq.write_table(
            table,
            path,
            compression="zstd",
            # Dictionaries help repeated text and make floats larger.
            use_dictionary=text,
            use_byte_stream_split=floats,
            row_group_size=max(1, ROW_GROUP_BYTES // row_bytes),
        )

    def read(self, path):
        """Read a Parquet file as a checked pyarrow Table of this schema.

        The file must name this schema, or one that includes it: a
        `molsim.singlepoint` file can be read as `molsim.state`. For a file
        that lost its metadata, read it with pyarrow and call `validate`.
        """
        file = pq.ParquetFile(path)
        metadata = file.schema_arrow.metadata or {}
        if KEY not in metadata:
            raise ValueError(
                f"{path} doesn't say it's a molsim file (no 'molsim' entry in its metadata)"
            )
        described = json.loads(metadata[KEY])
        if int(described["version"].split(".")[0]) > int(self.version.split(".")[0]):
            raise ValueError(
                f"{path} is molsim version {described['version']}, newer than this code "
                f"reads ({self.version})"
            )
        if self.name not in [described["schema"], *described.get("includes", [])]:
            raise ValueError(f"{path} is a {described['schema']} file, not {self.name}")
        wanted = [column.name for column in self.columns]
        present = [name for name in wanted if name in file.schema_arrow.names]
        return self.validate(file.read(columns=present))

    def states(self, table, prefix="", optional=False):
        """The `AtomState` in each row of a table."""
        return codec.from_arrow(table, prefix, optional)

    def meta(self, table):
        """Each row's `meta`, as a dict or None."""
        return [
            None if text is None else json.loads(text)
            for text in table["meta"].to_pylist()
        ]


STATE_NAMES = {column.name for column in columns.STATE}


def to_array(column, values):
    """One Arrow column from a value per row (or None), in the column's type."""
    values = list(values)
    kind = column.kind
    if kind == columns.VECTORS:
        parts = [
            None if value is None else as_floats(column, value, (-1, 3))
            for value in values
        ]
        return codec.vectors_array(parts)
    if kind == columns.FLOATS:
        parts = [
            None if value is None else as_floats(column, value, (-1,))
            for value in values
        ]
        return codec.list_array(kind, parts)
    if pa.types.is_fixed_size_list(kind):
        shape = tuple(int(part) for part in column.shape.split(","))
        rows = [
            None
            if value is None
            else as_floats(column, value, shape).reshape(-1).tolist()
            for value in values
        ]
        return pa.array(rows, type=kind)
    return pa.array(values, type=kind)


def as_floats(column, value, shape):
    array = np.asarray(value, dtype=np.float64)
    wanted = len(shape)
    fits = array.ndim == wanted and all(
        need in (-1, have) for need, have in zip(shape, array.shape)
    )
    if not fits:
        described = ", ".join("n" if part == -1 else str(part) for part in shape)
        raise ValueError(
            f"a value of {column.name!r} must have shape ({described}), got {array.shape}"
        )
    return array


state = Schema("molsim.state", [*columns.STATE, columns.META])
singlepoint = state.extend("molsim.singlepoint", columns.SINGLEPOINT)
properties = singlepoint.extend("molsim.properties", columns.MORE_PROPERTIES)
