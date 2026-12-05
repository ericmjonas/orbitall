"""Turn `AtomState`s into Arrow columns, and back.

One call handles the columns of one state per row, under a prefix:

    columns = codec.to_arrow(states)                    # atomicnos, positions, ...
    columns = codec.to_arrow(finals, prefix="final_")   # final_atomicnos, ...
    states = codec.from_arrow(table)
    finals = codec.from_arrow(table, prefix="final_", optional=True)

It makes columns, not files, so that a row can hold several states next to
other columns. `orbitall.molsim.schema` puts them together and writes files.
"""

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc

from orbitall.molsim import columns
from orbitall.native import AtomState


def list_array(kind, parts, width=None):
    """An Arrow list column from one NumPy array per row, or None for a null row.

    With `width`, each array has shape (n, width) and the column holds
    fixed-size lists.
    """
    lengths = [0 if part is None else len(part) for part in parts]
    offsets = np.zeros(len(parts) + 1, dtype=np.int64)
    np.cumsum(lengths, out=offsets[1:])
    if offsets[-1] > np.iinfo(np.int32).max:
        raise ValueError(
            "too many values for one Arrow list column; write the rows in smaller batches"
        )
    present = [part for part in parts if part is not None and len(part)]
    element = kind.value_type
    if width is None:
        values = np.concatenate(present) if present else np.zeros(0)
        child = pa.array(values, type=element)
    else:
        values = np.concatenate(present) if present else np.zeros((0, width))
        flat = pa.array(
            np.ascontiguousarray(values).reshape(-1), type=element.value_type
        )
        child = pa.FixedSizeListArray.from_arrays(flat, type=element)
    mask = pa.array([part is None for part in parts], type=pa.bool_())
    return pa.ListArray.from_arrays(
        pa.array(offsets.astype(np.int32)), child, type=kind, mask=mask
    )


def vectors_array(parts):
    """An N x 3 column from one (N, 3) array per row, or None."""
    return list_array(columns.VECTORS, parts, width=3)


def to_arrow(states, prefix=""):
    """The Arrow columns of one `AtomState` per row, as a dict by column name.

    Each name starts with `prefix`. A row whose state is None gets nulls in
    every column.
    """
    states = list(states)
    for state in states:
        if state is not None and not isinstance(state, AtomState):
            raise TypeError(
                f"expected an AtomState or None, got {type(state).__name__}"
            )

    def each(get):
        return [None if state is None else get(state) for state in states]

    result = {
        "atomicnos": list_array(
            columns.BY_NAME["atomicnos"].kind, each(lambda state: state.atomicnos)
        ),
        "positions": vectors_array(each(lambda state: state.positions)),
        "charge": pa.array(each(lambda state: state.charge), type=pa.int32()),
        "multiplicity": pa.array(
            each(lambda state: state.multiplicity), type=pa.int32()
        ),
        "velocities": vectors_array(each(lambda state: state.velocities)),
        "masses": list_array(columns.FLOATS, each(lambda state: state.masses)),
    }
    return {prefix + name: array for name, array in result.items()}


def one_array(table, name, kind):
    """A table's column as one Arrow array of the type we expect.

    Other writers change the types a little: DuckDB writes a list of plain
    lists, and polars a `large_list`. Both cast back.
    """
    if name not in table.column_names:
        raise KeyError(f"the table has no column {name!r}")
    column = table[name]
    if column.type != kind:
        column = column.cast(kind)
    return column.combine_chunks() if isinstance(column, pa.ChunkedArray) else column


def split(array, width=None):
    """A list column as one NumPy array per row, or None for a null row."""
    valid = array.is_valid().to_numpy(zero_copy_only=False)
    lengths = pc.list_value_length(array).fill_null(0).to_numpy()
    values = array.flatten()
    if width is not None:
        values = values.flatten()
    values = values.to_numpy(zero_copy_only=False)
    if width is not None:
        values = values.reshape(-1, width)
    ends = np.cumsum(lengths)
    starts = ends - lengths
    return [
        values[start:end] if present else None
        for start, end, present in zip(starts, ends, valid)
    ]


def from_arrow(table, prefix="", optional=False):
    """The `AtomState` in each row of a table, from the columns under `prefix`.

    If `optional`, a row where all the state's columns are null gives None.
    Otherwise such a row is an error. A row where only some are null is
    always an error. The table needn't have `velocities` or `masses`.
    """
    core = {
        "atomicnos": split(
            one_array(table, prefix + "atomicnos", columns.STATE[0].kind)
        ),
        "positions": split(one_array(table, prefix + "positions", columns.VECTORS), 3),
        "charge": one_array(table, prefix + "charge", pa.int32()).to_pylist(),
        "multiplicity": one_array(
            table, prefix + "multiplicity", pa.int32()
        ).to_pylist(),
    }
    extras = {}
    for name, kind, width in (
        ("velocities", columns.VECTORS, 3),
        ("masses", columns.FLOATS, None),
    ):
        if prefix + name in table.column_names:
            extras[name] = split(one_array(table, prefix + name, kind), width)
        else:
            extras[name] = [None] * table.num_rows

    states = []
    for row in range(table.num_rows):
        values = {name: column[row] for name, column in core.items()}
        missing = [name for name, value in values.items() if value is None]
        more = {name: column[row] for name, column in extras.items()}
        if len(missing) == len(values):
            filled = [name for name, value in more.items() if value is not None]
            if filled:
                raise ValueError(
                    f"row {row}: {prefix}{filled[0]} is filled in but {prefix}atomicnos is null"
                )
            if not optional:
                raise ValueError(f"row {row} has no {prefix or 'unprefixed '}state")
            states.append(None)
            continue
        if missing:
            raise ValueError(
                f"row {row}: {prefix}{missing[0]} is null but the state's other columns aren't"
            )
        try:
            states.append(AtomState(**values, **more))
        except ValueError as error:
            raise ValueError(f"row {row}: {error}") from None
    return states
