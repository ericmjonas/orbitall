"""The three schemas: what they hold, what they refuse, and their files."""

import json
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import pytest
from orbitall import units
from orbitall.molsim import codec, columns, schema


@pytest.fixture
def results(water, hydrogen):
    """Made-up results for two molecules; the numbers mean nothing."""
    hessian = np.arange(81.0).reshape(9, 9)
    return {
        "states": [water, hydrogen],
        "meta": [{"name": "water", "method": "example"}, None],
        "energy": [-2079.1, -31.7],
        "forces": [np.full((3, 3), 0.25), np.zeros((2, 3))],
        "hessian": [schema.pack_hessian(hessian + hessian.T), None],
        "dipole": [[0.0, 0.0, 0.4], None],
        "quadrupole": [np.eye(3), None],
        "mulliken_charges": [[-0.8, 0.4, 0.4], [0.0, 0.0]],
        "orbital_energies_alpha": [[-20.0, -1.0, 0.5, 2.0], None],
        "scf_converged": [True, None],
        "n_scf_steps": [12, None],
        "warnings": [["one", "two"], None],
    }


def write(a_schema, path, results, *names):
    chosen = {name: results[name] for name in names}
    a_schema.write(path, results["states"], results["meta"], **chosen)


def test_each_schema_includes_the_one_before():
    names = [[column.name for column in each.columns] for each in SCHEMAS]
    assert names[0] == [
        "atomicnos",
        "positions",
        "charge",
        "multiplicity",
        "velocities",
        "masses",
        "meta",
    ]
    assert names[1] == [*names[0], "energy", "forces"]
    assert names[2][: len(names[1])] == names[1]
    assert schema.properties.includes == ["molsim.state", "molsim.singlepoint"]


SCHEMAS = [schema.state, schema.singlepoint, schema.properties]


def test_required_columns():
    def required(a_schema):
        return [column.name for column in a_schema.columns if column.required]

    core = ["atomicnos", "positions", "charge", "multiplicity"]
    assert required(schema.state) == core
    assert required(schema.singlepoint) == [*core, "energy", "forces"]
    assert required(schema.properties) == [*core, "energy", "forces"]


def test_every_unit_is_one_pint_knows():
    for column in schema.properties.columns:
        if column.unit:
            units.Quantity(1.0, column.unit)
    assert units.Quantity(1.0, columns.BY_NAME["velocities"].unit).check(
        "[length] / [time]"
    )
    assert units.Quantity(1.0, columns.BY_NAME["forces"].unit).check(
        "[energy] / [length]"
    )


def test_no_column_is_a_bare_charges_or_spins():
    names = {column.name for column in schema.properties.columns}
    assert "charges" not in names
    assert "spins" not in names


def test_a_state_file_round_trips(tmp_path, results):
    path = tmp_path / "states.parquet"
    write(schema.state, path, results)
    table = schema.state.read(path)
    assert schema.state.states(table) == results["states"]
    assert schema.state.meta(table) == results["meta"]


def test_a_properties_file_round_trips(tmp_path, results):
    path = tmp_path / "results.parquet"
    names = [name for name in results if name not in ("states", "meta")]
    write(schema.properties, path, results, *names)
    table = schema.properties.read(path)
    assert table.schema.equals(schema.properties.arrow, check_metadata=True)
    assert schema.properties.states(table) == results["states"]
    assert table["energy"].to_pylist() == results["energy"]
    assert table["forces"].to_pylist()[0] == [[0.25] * 3] * 3
    assert table["dipole"].to_pylist() == results["dipole"]
    assert table["quadrupole"].to_pylist()[0] == np.eye(3).ravel().tolist()
    assert table["n_scf_steps"].to_pylist() == [12, None]
    assert table["warnings"].to_pylist() == [["one", "two"], None]
    hessian = schema.unpack_hessian(table["hessian"].to_pylist()[0])
    assert hessian.shape == (9, 9)
    assert hessian[2, 7] == hessian[7, 2] == 2 * 9 + 7 + 7 * 9 + 2
    # Columns nobody gave are there, and null.
    assert table["polarizability"].null_count == 2


def test_a_file_says_which_schema_it_is(tmp_path, results):
    path = tmp_path / "results.parquet"
    write(schema.singlepoint, path, results, "energy", "forces")
    described = json.loads(pq.ParquetFile(path).schema_arrow.metadata[b"molsim"])
    assert described == {
        "schema": "molsim.singlepoint",
        "version": "1.0.0",
        "includes": ["molsim.state"],
    }


def test_a_file_can_be_read_as_a_schema_it_includes(tmp_path, results):
    path = tmp_path / "results.parquet"
    write(schema.singlepoint, path, results, "energy", "forces")
    table = schema.state.read(path)
    assert "energy" not in table.column_names
    assert schema.state.states(table) == results["states"]
    with pytest.raises(
        ValueError, match="is a molsim.singlepoint file, not molsim.properties"
    ):
        schema.properties.read(path)


def test_a_file_without_the_entry_is_refused_but_its_table_validates(tmp_path, results):
    """polars and DuckDB drop the file's metadata when they rewrite it."""
    path = tmp_path / "plain.parquet"
    table = schema.singlepoint.table(
        results["states"], energy=results["energy"], forces=results["forces"]
    )
    pq.write_table(table.replace_schema_metadata(None), path)
    with pytest.raises(ValueError, match="doesn't say it's a molsim file"):
        schema.singlepoint.read(path)
    again = schema.singlepoint.validate(pq.read_table(path))
    assert schema.singlepoint.states(again) == results["states"]


def test_a_newer_major_version_is_refused(tmp_path, results):
    path = tmp_path / "future.parquet"
    table = schema.state.table(results["states"])
    described = {"schema": "molsim.state", "version": "2.0.0", "includes": []}
    pq.write_table(
        table.replace_schema_metadata({"molsim": json.dumps(described)}), path
    )
    with pytest.raises(ValueError, match="newer than this code reads"):
        schema.state.read(path)


def test_files_are_written_with_our_settings(tmp_path, results):
    path = tmp_path / "results.parquet"
    write(schema.properties, path, results, "energy", "forces", "hessian")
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
    assert "BYTE_STREAM_SPLIT" in found["hessian.list.element"].encodings
    assert "RLE_DICTIONARY" in found["meta"].encodings
    # Units ride along on each column, for people who open the file.
    field = pq.read_table(path).schema.field("forces")
    assert field.metadata == {b"unit": b"eV / angstrom", b"shape": b"natoms,3"}


@pytest.mark.parametrize(
    ("change", "message"),
    [
        (
            {"energy": [None, -31.7]},
            "'energy' must be filled in, but 1 of 2 rows are null",
        ),
        ({"energy": [float("nan"), -31.7]}, "'energy' has a NaN or an infinity"),
        (
            {"forces": [np.zeros((2, 3)), np.zeros((2, 3))]},
            "row 0: forces has 2 entries, but 3 atoms need 3",
        ),
        (
            {"forces": [np.zeros((3, 2)), np.zeros((2, 3))]},
            r"'forces' must have shape \(n, 3\)",
        ),
        (
            {"mulliken_charges": [[0.0], [0.0, 0.0]]},
            "row 0: mulliken_charges has 1 entries",
        ),
        (
            {"hessian": [np.zeros(9), None]},
            "row 0: hessian has 9 entries, but 3 atoms need 45",
        ),
        ({"dipole": [[0.0, 0.0], None]}, r"'dipole' must have shape \(3\)"),
        ({"energy": [1.0]}, "different numbers of rows"),
    ],
)
def test_bad_results_are_refused(results, change, message):
    chosen = {name: results[name] for name in ("energy", "forces")} | change
    with pytest.raises(ValueError, match=message):
        schema.properties.table(results["states"], **chosen)


def test_unknown_columns_are_refused_by_name(results):
    with pytest.raises(
        TypeError, match="molsim.singlepoint has no result column 'hessian'"
    ):
        schema.singlepoint.table(
            results["states"],
            energy=results["energy"],
            forces=results["forces"],
            hessian=[None, None],
        )


def test_singlepoint_needs_energy_and_forces(results):
    with pytest.raises(ValueError, match="molsim.singlepoint needs a 'energy' column"):
        schema.singlepoint.table(results["states"], forces=results["forces"])


def test_meta_must_be_json_objects(results):
    table = schema.state.table(results["states"])
    for bad in ("not json", "[1, 2]"):
        broken = table.set_column(
            table.column_names.index("meta"), "meta", pa.array([bad, None])
        )
        with pytest.raises(ValueError, match="row 0: meta must be a JSON object"):
            schema.state.validate(broken)


def test_validate_drops_columns_the_schema_lacks(results):
    table = schema.state.table(results["states"]).append_column(
        "x_trial", pa.array([1, 2])
    )
    assert "x_trial" not in schema.state.validate(table).column_names


def test_hessians_pack_and_unpack():
    matrix = np.arange(9.0).reshape(3, 3)
    matrix = matrix + matrix.T
    packed = schema.pack_hessian(matrix)
    # Row by row: (1,1), (1,2), (1,3), (2,2), (2,3), (3,3).
    assert packed.tolist() == [0.0, 4.0, 8.0, 8.0, 12.0, 16.0]
    np.testing.assert_array_equal(schema.unpack_hessian(packed), matrix)
    with pytest.raises(ValueError, match="must be symmetric"):
        schema.pack_hessian(np.arange(9.0).reshape(3, 3))
    with pytest.raises(ValueError, match="aren't the upper triangle"):
        schema.unpack_hessian(np.zeros(5))


def test_a_schema_of_your_own_holds_several_states(
    tmp_path, water, hydrogen, hydroxide
):
    optimization = schema.Schema(
        "example.optimization",
        [
            *columns.state("initial_"),
            *columns.state("final_", optional=True),
            columns.META,
            columns.column("energy", prefix="final_"),
            columns.column("forces", prefix="final_"),
        ],
    )
    table = pa.table(
        {
            **codec.to_arrow([water, hydrogen], prefix="initial_"),
            **codec.to_arrow([water, None], prefix="final_"),
            "final_energy": pa.array([-2079.1, None]),
            "final_forces": codec.vectors_array([np.zeros((3, 3)), None]),
        }
    )
    path = tmp_path / "optimizations.parquet"
    optimization.write(path, table)
    back = optimization.read(path)
    assert optimization.states(back, "initial_") == [water, hydrogen]
    assert optimization.states(back, "final_", optional=True) == [water, None]
    # final_forces is counted against the final state's atoms, not the initial one's.
    wrong = table.set_column(
        table.column_names.index("final_forces"),
        "final_forces",
        codec.vectors_array([np.zeros((2, 3)), None]),
    )
    with pytest.raises(
        ValueError, match="row 0: final_forces has 2 entries, but 3 atoms"
    ):
        optimization.validate(wrong)
    # A state is whole or absent.
    half = table.set_column(
        table.column_names.index("final_charge"),
        "final_charge",
        pa.array([None, None], pa.int32()),
    )
    with pytest.raises(
        ValueError, match="final_charge and final_atomicnos must be null together"
    ):
        optimization.validate(half)
    # The initial state isn't optional.
    with pytest.raises(ValueError, match="'initial_atomicnos' must be filled in"):
        optimization.validate(
            pa.table(
                {
                    **codec.to_arrow([None, hydrogen], prefix="initial_"),
                    **codec.to_arrow([water, None], prefix="final_"),
                }
            )
        )


def test_a_column_cannot_appear_twice():
    with pytest.raises(ValueError, match=r"columns appear twice: \['meta'\]"):
        schema.Schema("example.twice", [*columns.STATE, columns.META, columns.META])


def test_the_documented_column_tables_are_current():
    """Run `python -m orbitall.molsim.columns docs/molsim.md` to update them."""
    document = Path(__file__).parents[3] / "docs" / "molsim.md"
    text = document.read_text(encoding="utf-8")
    assert columns.update_document(text) == text
    for column in schema.properties.columns:
        assert f"| `{column.name}` |" in text
