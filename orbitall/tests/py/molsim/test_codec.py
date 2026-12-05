"""The codec: AtomStates to Arrow columns and back, under a prefix."""

import pyarrow as pa
import pytest
from orbitall.molsim import codec, columns


def test_states_survive_a_round_trip(water, hydrogen, hydroxide):
    states = [water, hydrogen, hydroxide]
    table = pa.table(codec.to_arrow(states))
    assert codec.from_arrow(table) == states


def test_columns_have_the_documented_names_and_types(water):
    arrays = codec.to_arrow([water])
    assert list(arrays) == [
        "atomicnos",
        "positions",
        "charge",
        "multiplicity",
        "velocities",
        "masses",
    ]
    for column in columns.STATE:
        assert arrays[column.name].type == column.kind
    assert str(arrays["atomicnos"].type) == "list<element: uint8 not null>"
    assert (
        str(arrays["positions"].type)
        == "list<element: fixed_size_list<element: double not null>[3] not null>"
    )
    assert arrays["charge"].type == pa.int32()


def test_missing_velocities_and_masses_are_null(water, hydrogen):
    arrays = codec.to_arrow([water, hydrogen])
    assert arrays["velocities"].is_null().to_pylist() == [False, True]
    assert arrays["masses"].is_null().to_pylist() == [True, False]
    assert arrays["masses"].to_pylist()[1] == [1.008, 2.014]


def test_a_prefix_names_every_column(water, hydrogen):
    arrays = codec.to_arrow([water, hydrogen], prefix="final_")
    assert all(name.startswith("final_") for name in arrays)
    assert "final_atomicnos" in arrays
    table = pa.table(arrays)
    assert codec.from_arrow(table, prefix="final_") == [water, hydrogen]
    with pytest.raises(KeyError, match="no column 'atomicnos'"):
        codec.from_arrow(table)


def test_one_row_can_hold_several_states(water, hydrogen, hydroxide):
    table = pa.table(
        {
            **codec.to_arrow([water, hydrogen], prefix="initial_"),
            **codec.to_arrow([hydroxide, None], prefix="final_"),
        }
    )
    assert codec.from_arrow(table, prefix="initial_") == [water, hydrogen]
    assert codec.from_arrow(table, prefix="final_", optional=True) == [hydroxide, None]
    with pytest.raises(ValueError, match="row 1 has no final_state"):
        codec.from_arrow(table, prefix="final_")


def test_a_half_null_state_is_refused(water, hydrogen):
    arrays = codec.to_arrow([water, hydrogen])
    arrays["charge"] = pa.array([0, None], pa.int32())
    with pytest.raises(ValueError, match="row 1: charge is null but"):
        codec.from_arrow(pa.table(arrays), optional=True)
    arrays = codec.to_arrow([water, None])
    arrays["masses"] = pa.array([None, [1.0]], columns.FLOATS)
    with pytest.raises(
        ValueError, match="row 1: masses is filled in but atomicnos is null"
    ):
        codec.from_arrow(pa.table(arrays), optional=True)


def test_a_bad_state_in_a_table_names_its_row(water):
    arrays = codec.to_arrow([water, water])
    arrays["multiplicity"] = pa.array([1, 2], pa.int32())
    with pytest.raises(
        ValueError, match="row 1: 10 electrons can't have multiplicity 2"
    ):
        codec.from_arrow(pa.table(arrays))


def test_only_atom_states_are_accepted(water):
    with pytest.raises(TypeError, match="expected an AtomState or None, got dict"):
        codec.to_arrow([water, {}])


def test_tables_without_velocities_or_masses_read(water):
    arrays = codec.to_arrow([water])
    del arrays["velocities"], arrays["masses"]
    (state,) = codec.from_arrow(pa.table(arrays))
    assert state.velocities is None
    assert state.positions.tolist() == water.positions.tolist()


@pytest.mark.parametrize("layout", ["list of lists", "large list", "two chunks"])
def test_other_writers_layouts_read(water, hydrogen, layout):
    """DuckDB writes N x 3 columns as lists of plain lists, and polars as
    large lists. Both lose the fixed size of 3."""
    table = pa.table(codec.to_arrow([water, hydrogen]))
    if layout == "two chunks":
        table = pa.concat_tables([table.slice(0, 1), table.slice(1, 1)])
    else:
        inner = pa.list_(pa.float64())
        kind = pa.list_(inner) if layout == "list of lists" else pa.large_list(inner)
        for name in ("positions", "velocities"):
            index = table.column_names.index(name)
            table = table.set_column(index, name, table[name].cast(kind))
    assert codec.from_arrow(table) == [water, hydrogen]


def test_no_rows(water):
    table = pa.table(codec.to_arrow([]))
    assert table.num_rows == 0
    assert codec.from_arrow(table) == []
