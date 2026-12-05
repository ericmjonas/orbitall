"""Turn `AtomState`s into Arrow columns and back, and write Parquet files.

One call handles the columns of one state per row, under a prefix:

    columns = codec.to_arrow(states)                    # atomicnos, positions, ...
    columns = codec.to_arrow(finals, prefix="final_")   # final_atomicnos, ...
    states = codec.from_arrow(table)
    finals = codec.from_arrow(table, prefix="final_")

It makes columns, not files, so that a row can hold several states next to
other columns. `table` puts columns together as one of the schemas in
`orbitall.molsim.schema`, and `write_parquet` writes it.
"""

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq

from orbitall.molsim import schema
from orbitall.native import AtomState


def lists(parts, kind=schema.F64_LIST):
    """An Arrow list column from one NumPy array per row, or None for a null row.

    For `schema.VECTORS_COORDS_3D`, each array has shape (n, 3). A NaN in
    place of an array, as pandas uses for a missing value, is a null row too.
    """
    parts = [
        None if part is None or isinstance(part, float) else part for part in parts
    ]
    lengths = [0 if part is None else len(part) for part in parts]
    offsets = np.concatenate([[0], np.cumsum(lengths)]).astype(np.int32)
    present = [np.asarray(part) for part in parts if part is not None]
    element = kind.value_type
    if pa.types.is_fixed_size_list(element):
        values = (
            np.concatenate(present) if present else np.zeros((0, element.list_size))
        )
        flat = pa.array(
            np.ascontiguousarray(values).reshape(-1), type=element.value_type
        )
        child = pa.FixedSizeListArray.from_arrays(flat, type=element)
    else:
        values = np.concatenate(present) if present else np.zeros(0)
        child = pa.array(values, type=element)
    mask = pa.array([part is None for part in parts], type=pa.bool_())
    return pa.ListArray.from_arrays(pa.array(offsets), child, type=kind, mask=mask)


def vectors(parts):
    """An N x 3 column, such as forces, from one (N, 3) array per row, or None."""
    return lists(parts, schema.VECTORS_COORDS_3D)


def to_arrow(states, prefix=""):
    """The Arrow columns of one `AtomState` per row, as a dict by column name.

    Each name starts with `prefix`. A row whose state is None gets nulls.
    """
    states = list(states)

    def get(name):
        return [None if state is None else getattr(state, name) for state in states]

    return {
        prefix + "atomicnos": lists(get("atomicnos"), schema.UINT8_LIST),
        prefix + "positions": vectors(get("positions")),
        prefix + "charge": pa.array(get("charge"), type=pa.int32()),
        prefix + "multiplicity": pa.array(get("multiplicity"), type=pa.int32()),
        prefix + "velocities": vectors(get("velocities")),
        prefix + "masses": lists(get("masses")),
    }


def split(table, name, kind):
    """A list column as one NumPy array per row, or None for a null row."""
    if name not in table.column_names:
        return [None] * table.num_rows
    # The cast is for files other programs rewrote: DuckDB turns N x 3
    # columns into lists of plain lists, and polars into large lists.
    array = table[name].cast(kind).combine_chunks()
    values = array.flatten()
    if pa.types.is_fixed_size_list(kind.value_type):
        width = kind.value_type.list_size
        values = values.flatten().to_numpy(zero_copy_only=False).reshape(-1, width)
    else:
        values = values.to_numpy(zero_copy_only=False)
    lengths = pc.list_value_length(array).fill_null(0).to_numpy()
    ends = np.cumsum(lengths)
    return [
        values[end - length : end] if present else None
        for end, length, present in zip(ends, lengths, array.is_valid().to_pylist())
    ]


def from_arrow(table, prefix=""):
    """The `AtomState` in each row of a table, from the columns under `prefix`.

    A row whose `atomicnos` is null gives None. The table needn't have
    `velocities` or `masses`.
    """
    columns = zip(
        split(table, prefix + "atomicnos", schema.UINT8_LIST),
        split(table, prefix + "positions", schema.VECTORS_COORDS_3D),
        table[prefix + "charge"].to_pylist(),
        table[prefix + "multiplicity"].to_pylist(),
        split(table, prefix + "velocities", schema.VECTORS_COORDS_3D),
        split(table, prefix + "masses", schema.F64_LIST),
    )
    return [
        None
        if atomicnos is None
        else AtomState(
            atomicnos,
            positions,
            charge=charge,
            multiplicity=multiplicity,
            velocities=velocities,
            masses=masses,
        )
        for atomicnos, positions, charge, multiplicity, velocities, masses in columns
    ]


def column(values, kind):
    """One Arrow column of a given type, from a value per row.

    `values` is an Arrow array (as read from a file), or a sequence such as a
    list or a pandas column. For list columns, each value is a NumPy array or
    a list.
    """
    if isinstance(values, (pa.Array, pa.ChunkedArray)):
        return values.cast(kind)
    if pa.types.is_list(kind):
        return lists(values, kind)
    if pa.types.is_fixed_size_list(kind):
        # A dipole or a 3 x 3 matrix: flatten each row's array.
        rows = [
            None
            if value is None or isinstance(value, float)
            else np.ravel(value).tolist()
            for value in values
        ]
        return pa.array(rows, type=kind)
    return pa.array(values, type=kind, from_pandas=True)


def table(arrow_schema, columns):
    """A table of one of our schemas, from columns by name.

    `columns` is a dict, or a pandas DataFrame. See `column` for what each
    one can be. Columns the schema has and `columns` lacks are filled with
    nulls.
    """
    names = [name for name in arrow_schema.names if name in columns]
    count = len(columns[names[0]])
    arrays = [
        column(columns[field.name], field.type)
        if field.name in names
        else pa.nulls(count, field.type)
        for field in arrow_schema
    ]
    return pa.table(arrays, schema=arrow_schema)


def float_leaves(kind, path):
    """The Parquet paths of the float values inside a column."""
    if pa.types.is_list(kind) or pa.types.is_fixed_size_list(kind):
        return float_leaves(kind.value_type, f"{path}.list.element")
    return [path] if pa.types.is_floating(kind) else []


def write_parquet(a_table, path, compression="zstd"):
    """Write a table to a Parquet file, with settings that suit our data.

    pyarrow's defaults make float columns larger than the raw numbers. This
    uses byte-stream-split for floats, dictionaries only for text, and zstd
    unless you name another compression, such as "snappy" or "none".
    """
    text = [field.name for field in a_table.schema if pa.types.is_string(field.type)]
    floats = [
        leaf
        for field in a_table.schema
        for leaf in float_leaves(field.type, field.name)
    ]
    # About 100 MB per row group. A row with a Hessian can be megabytes.
    row_bytes = max(1, a_table.nbytes // max(1, a_table.num_rows))
    pq.write_table(
        a_table,
        path,
        compression=compression,
        use_dictionary=text,
        use_byte_stream_split=floats,
        row_group_size=max(1, 100 * 1024 * 1024 // row_bytes),
    )
