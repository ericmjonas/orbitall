"""The codec: AtomStates to Arrow columns and back, and Parquet files."""

import json

import numpy as np
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from orbitall import molsim
from orbitall.molsim import codec, schema


def test_states_survive_a_round_trip(water, hydrogen, hydroxide):
    states = [water, hydrogen, hydroxide]
    assert codec.from_arrow(pa.table(codec.to_arrow(states))) == states
    assert codec.from_arrow(pa.table(codec.to_arrow([]))) == []


def test_columns_are_the_state_schemas(water, hydrogen):
    arrays = codec.to_arrow([water, hydrogen])
    for field in schema.state_fields():
        assert arrays[field.name].type == field.type
    # water has velocities and no masses; hydrogen the reverse.
    assert arrays["velocities"].is_null().to_pylist() == [False, True]
    assert arrays["masses"].to_pylist() == [None, [1.008, 2.014]]


def test_a_prefix_puts_several_states_in_one_row(water, hydrogen, hydroxide):
    table = pa.table(
        {
            **codec.to_arrow([water, hydrogen], prefix="initial_"),
            **codec.to_arrow([hydroxide, None], prefix="final_"),
        }
    )
    assert "final_atomicnos" in table.column_names
    assert codec.from_arrow(table, prefix="initial_") == [water, hydrogen]
    assert codec.from_arrow(table, prefix="final_") == [hydroxide, None]


def test_tables_without_velocities_or_masses_read(hydroxide):
    table = pa.table(codec.to_arrow([hydroxide])).drop_columns(["velocities", "masses"])
    assert codec.from_arrow(table) == [hydroxide]


@pytest.mark.parametrize("layout", ["list of lists", "large list", "two chunks"])
def test_other_writers_layouts_read(water, hydrogen, layout):
    """DuckDB rewrites N x 3 columns as lists of plain lists, and polars as
    large lists."""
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


def results(water, hydrogen):
    """A properties table for two molecules. The numbers are made up."""
    return codec.table(
        schema.properties,
        {
            **codec.to_arrow([water, hydrogen]),
            "meta": [json.dumps({"name": "water"}), None],
            "energy": [-2079.1, -31.7],
            "forces": codec.vectors([np.full((3, 3), 0.25), np.zeros((2, 3))]),
            "dipole": [[0.0, 0.0, 0.4], None],
            "mulliken_charges": [[-0.8, 0.4, 0.4], [0.0, 0.0]],
            "n_scf_steps": [12, None],
        },
    )


def test_table_fills_in_the_columns_nobody_gave(water, hydrogen):
    table = results(water, hydrogen)
    assert table.schema.equals(schema.properties, check_metadata=True)
    assert table["hessian"].null_count == 2
    assert table["dipole"].to_pylist() == [[0.0, 0.0, 0.4], None]
    assert table["forces"].to_pylist()[0] == [[0.25] * 3] * 3


def test_a_file_round_trips(tmp_path, water, hydrogen):
    path = tmp_path / "results.parquet"
    codec.write_parquet(results(water, hydrogen), path)
    table = pq.read_table(path)
    assert table.schema.equals(schema.properties, check_metadata=True)
    assert codec.from_arrow(table) == [water, hydrogen]
    assert table["energy"].to_pylist() == [-2079.1, -31.7]
    assert json.loads(table["meta"][0].as_py()) == {"name": "water"}
    # A file read with fewer columns is a file of the smaller schema.
    assert codec.from_arrow(pq.read_table(path, columns=schema.state.names)) == [
        water,
        hydrogen,
    ]


def test_files_are_written_with_our_settings(tmp_path, water, hydrogen):
    path = tmp_path / "results.parquet"
    codec.write_parquet(results(water, hydrogen), path)
    group = pq.ParquetFile(path).metadata.row_group(0)
    found = {
        group.column(index).path_in_schema: group.column(index)
        for index in range(group.num_columns)
    }
    positions = found["positions.list.element.list.element"]
    assert positions.compression == "ZSTD"
    assert "BYTE_STREAM_SPLIT" in positions.encodings
    assert "RLE_DICTIONARY" not in positions.encodings
    assert "BYTE_STREAM_SPLIT" in found["energy"].encodings
    assert "RLE_DICTIONARY" in found["meta"].encodings


def test_states_can_come_from_a_generator(water, hydrogen):
    arrays = codec.to_arrow(state for state in [water, hydrogen])
    assert {len(array) for array in arrays.values()} == {2}


def test_table_takes_columns_read_from_a_file(tmp_path, water, hydrogen):
    """Read a file of states, add results, and write a single-point table."""
    path = tmp_path / "states.parquet"
    codec.write_parquet(
        codec.table(schema.state, codec.to_arrow([water, hydrogen])), path
    )
    states = pq.read_table(path)
    table = codec.table(
        schema.singlepoint,
        {
            **{name: states[name] for name in states.column_names},
            "energy": [-2079.1, -31.7],
            "forces": [np.zeros((3, 3)), np.zeros((2, 3))],
        },
    )
    assert table.schema.equals(schema.singlepoint, check_metadata=True)
    assert codec.from_arrow(table) == [water, hydrogen]


def test_a_schema_of_your_own_can_have_an_optional_state(tmp_path, water, hydrogen):
    optimization = pa.schema(
        [
            *schema.state_fields("initial_"),
            *schema.state_fields("final_", optional=True),
            pa.field("final_energy", pa.float64(), metadata={"unit": "eV"}),
        ]
    )
    table = codec.table(
        optimization,
        {
            **codec.to_arrow([water, hydrogen], prefix="initial_"),
            **codec.to_arrow([water, None], prefix="final_"),
            "final_energy": [-2079.1, None],
        },
    )
    path = tmp_path / "optimizations.parquet"
    codec.write_parquet(table, path)
    back = pq.read_table(path)
    assert back.schema.equals(optimization, check_metadata=True)
    assert codec.from_arrow(back, prefix="initial_") == [water, hydrogen]
    assert codec.from_arrow(back, prefix="final_") == [water, None]


def frame(water, hydrogen):
    """A DataFrame of results for two molecules. The numbers are made up."""
    return pd.DataFrame(
        {
            "atomicnos": [water.atomicnos, hydrogen.atomicnos],
            "positions": [water.positions, hydrogen.positions],
            "charge": [0, 0],
            "multiplicity": [1, 1],
            "velocities": [water.velocities, None],
            "masses": [None, hydrogen.masses],
            "energy": [-2079.1, -31.7],
            "forces": [np.full((3, 3), 0.25), np.zeros((2, 3))],
            "dipole": [np.array([0.0, 0.0, 0.4]), None],
            "n_scf_steps": [12, np.nan],
            "not_in_the_schema": ["a", "b"],
        }
    )


def test_a_dataframe_is_written_as_a_schema(tmp_path, water, hydrogen):
    path = tmp_path / "results.parquet"
    molsim.to_parquet(frame(water, hydrogen), schema.properties, path)
    table = pq.read_table(path)
    assert table.schema.equals(schema.properties, check_metadata=True)
    assert codec.from_arrow(table) == [water, hydrogen]
    assert table["forces"].to_pylist()[0] == [[0.25] * 3] * 3
    assert table["dipole"].to_pylist() == [[0.0, 0.0, 0.4], None]
    # pandas writes a missing whole number as NaN; it is stored as null.
    assert table["n_scf_steps"].to_pylist() == [12, None]
    assert table["hessian"].null_count == 2


def test_a_dataframe_can_be_written_with_another_compression(tmp_path, water, hydrogen):
    path = tmp_path / "results.parquet"
    molsim.to_parquet(
        frame(water, hydrogen), schema.singlepoint, path, compression="snappy"
    )
    assert pq.read_table(path).schema.equals(schema.singlepoint, check_metadata=True)
    assert pq.ParquetFile(path).metadata.row_group(0).column(0).compression == "SNAPPY"
