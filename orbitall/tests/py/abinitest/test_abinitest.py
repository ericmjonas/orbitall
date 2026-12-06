"""Abinitest, end to end, on simulated data: local folders and fsspec's
in-memory filesystem. Nothing here tests S3."""

import dataclasses
import json
import uuid
from typing import ClassVar

import pytest

pytest.importorskip("pyarrow")
pytest.importorskip("fsspec")
pytest.importorskip("ase")

import numpy as np
import pyarrow.compute as pc
from click.testing import CliRunner
from orbitall.abinitest import cli, datamodel, evaluate, kinds, store
from orbitall.abinitest.synthdata import generate
from orbitall.molsim import AtomState

METHODS = """
synth-method-a:
  kinds: [relative_energy, absolute_energy, forces]
synth-method-b:
  kinds: [relative_energy]
"""


@pytest.fixture
def methods(tmp_path):
    path = tmp_path / "methods.yaml"
    path.write_text(METHODS, encoding="utf-8")
    return str(path)


@pytest.fixture
def root(tmp_path):
    return str(tmp_path / "data")


def quiet(line):
    pass


def check_whole_run(root, methods):
    """Write the simulated data, evaluate it, and check what comes out."""
    written = generate.write_all(root)
    assert len(written) == 13
    assert len(store.list_benchmarks(root)) == 7
    assert len(store.list_predictions(root)) == 4

    lines = []
    evaluations = evaluate.run(root, methods, say=lines.append)
    assert len(evaluations) == 11
    # synth-method-b lists only relative_energy.
    assert sum(line.startswith("not applicable") for line in lines) == 3

    rows = {name: store.load_evaluations(root, name) for name in kinds.KINDS}
    assert {name: table.num_rows for name, table in rows.items()} == {
        "relative_energy": 144,
        "absolute_energy": 48,
        "forces": 40,
    }
    for name, table in rows.items():
        assert table.schema.equals(kinds.get(name).evaluation.schema)
    return rows


def test_local_folder(root, methods):
    rows = check_whole_run(root, methods)

    # synth-method-a answers everything; synth-method-b fails on some rows.
    table = rows["relative_energy"]
    by_a = table.filter(pc.equal(table["method"], "synth-method-a"))
    by_b = table.filter(pc.equal(table["method"], "synth-method-b"))
    assert set(by_a["status"].to_pylist()) == {"ok"}
    assert set(by_b["status"].to_pylist()) == {"ok", "missing"}

    # An error is the prediction minus the reference, and a missing row has
    # its reference and nothing else.
    for row in table.to_pylist():
        if row["status"] == "ok":
            assert row["energy_error"] == pytest.approx(
                row["predicted_energy"] - row["reference_energy"]
            )
        else:
            assert row["predicted_energy"] is None and row["energy_error"] is None
            assert row["reference_energy"] is not None


def test_in_memory_filesystem(methods):
    root = f"memory://abinitest-{uuid.uuid4().hex}"
    check_whole_run(root, methods)


def test_everything_says_it_is_simulated(root):
    for path in generate.write_all(root):
        for meta in store.read(path)["meta"].to_pylist():
            assert json.loads(meta)["simulated"] is True


def test_same_seed_same_files(tmp_path):
    first = generate.write_all(str(tmp_path / "one"), seed=3)
    second = generate.write_all(str(tmp_path / "two"), seed=3)
    for one, two in zip(first, second, strict=True):
        assert store.read(one).equals(store.read(two))


def test_repeated_structure_is_an_error(root, methods):
    generate.write_all(root)
    folder = store.list_predictions(root)[0].folder
    store.write(store.read(f"{folder}/0.pq"), f"{folder}/1.pq")
    with pytest.raises(ValueError, match="more than once"):
        evaluate.run(root, methods, say=quiet)


def test_stale_evaluations_are_removed(root, methods):
    generate.write_all(root)
    real = evaluate.run(root, methods, say=quiet)
    stale = datamodel.evaluation_path(
        root, "forces", "synth_distorted", "synth-exact", "gone-method"
    )
    store.write(store.read(real[0]), stale)

    lines = []
    assert evaluate.run(root, methods, say=lines.append) == real
    assert any("gone-method" in line for line in lines if line.startswith("removed"))
    files, inner = store.filesystem(root)
    assert not files.exists(
        f"{inner}/evaluations/forces/synth_distorted/synth-exact/gone-method"
    )
    # Nothing outside evaluations/ is removed.
    assert len(store.list_benchmarks(root)) == 7
    assert len(store.list_predictions(root)) == 4


def test_method_not_in_the_methods_file(root, tmp_path):
    generate.write_all(root)
    path = tmp_path / "few.yaml"
    path.write_text("synth-method-a:\n  kinds: [forces]\n", encoding="utf-8")
    with pytest.raises(ValueError, match="synth-method-b isn't in the methods file"):
        evaluate.run(root, str(path), say=quiet)


def test_methods_file(tmp_path):
    path = tmp_path / "methods.yaml"
    path.write_text(
        "m:\n"
        "  kinds: [relative_energy, forces]\n"
        "  predictions:\n"
        "    some_set/default:\n"
        "      kinds: [relative_energy]\n",
        encoding="utf-8",
    )
    methods = kinds.load_methods(str(path))
    assert kinds.kinds_of(methods, "m", "other_set", "default") == {
        "relative_energy",
        "forces",
    }
    assert kinds.kinds_of(methods, "m", "some_set", "default") == {"relative_energy"}

    path.write_text("m:\n  kinds: [charges]\n", encoding="utf-8")
    with pytest.raises(ValueError, match="kinds must be a list of"):
        kinds.load_methods(str(path))


def test_bad_names():
    for name in ("", "a/b", ".hidden", "trailing-", "with space"):
        with pytest.raises(ValueError, match="bad name"):
            datamodel.dataset_path("data", name)
    assert datamodel.dataset_path("s3://bucket/prefix/", "gscdb137_aconf") == (
        "s3://bucket/prefix/datasets/gscdb137_aconf.pq"
    )


def test_command_line(root, methods):
    runner = CliRunner()
    result = runner.invoke(cli.main, ["synthdata", "--root", root])
    assert result.exit_code == 0, result.output
    assert "Wrote 13 simulated files" in result.output
    result = runner.invoke(cli.main, ["evaluate", "--root", root, "--methods", methods])
    assert result.exit_code == 0, result.output
    assert result.output.count(" ok") == 11


# --- the classes, and their rows -------------------------------------------

WATER = AtomState(
    [8, 1, 1],
    [[0.0, 0.0, 0.1173], [0.0, 0.7572, -0.4692], [0.0, -0.7572, -0.4692]],
    charge=0,
    multiplicity=1,
)
# Made-up numbers, to check that rows come back as they went in.
FORCES = np.arange(9.0).reshape(3, 3) / 10
LABELS = {
    "name": "water",
    "dataset": "some_set",
    "method": "some-method",
    "benchmark_tag": "some-level",
    "prediction_tag": "default",
}

EXAMPLES = [
    datamodel.Structure(
        structure_id="abc", name="water", dataset="some_set", state=WATER
    ),
    datamodel.Structure(
        structure_id="abc",
        name="water",
        dataset="some_set",
        state=WATER,
        meta={"simulated": True},
    ),
    datamodel.Prediction(
        structure_id="abc", dataset="some_set", method="m", tag="default", state=WATER
    ),
    datamodel.Prediction(
        structure_id="abc",
        dataset="some_set",
        method="m",
        tag="default",
        state=WATER,
        meta={"simulated": True},
        energy=-1.5,
        forces=FORCES,
        properties={"dipole": [0.0, 0.0, 0.4], "mulliken_charges": [-0.6, 0.3, 0.3]},
    ),
    kinds.relative_energy.Benchmark(
        name="a_vs_b",
        dataset="some_set",
        tag="some-level",
        terms=(
            kinds.relative_energy.Term("abc", 1.0),
            kinds.relative_energy.Term("def", -1.0),
        ),
        reference_energy=0.25,
        meta={"simulated": True},
    ),
    kinds.relative_energy.Evaluation(
        **LABELS, status="missing", reference_energy=0.25, n_structures=2
    ),
    kinds.relative_energy.Evaluation(
        **LABELS,
        status="ok",
        reference_energy=0.25,
        predicted_energy=0.5,
        energy_error=0.25,
        n_structures=2,
        n_atoms=6,
    ),
    kinds.absolute_energy.Benchmark(
        structure_id="abc", dataset="some_set", tag="some-level", energy=-1.0
    ),
    kinds.absolute_energy.Evaluation(
        **LABELS,
        status="ok",
        structure_id="abc",
        n_atoms=3,
        reference_energy=-1.0,
        predicted_energy=-1.5,
        energy_error=-0.5,
        energy_error_per_atom=-0.5 / 3,
    ),
    kinds.forces.Benchmark(
        structure_id="abc", dataset="some_set", tag="some-level", forces=FORCES
    ),
    kinds.forces.Evaluation(
        **LABELS,
        status="missing",
        structure_id="abc",
        n_atoms=3,
        reference_forces=FORCES,
    ),
    kinds.forces.Evaluation(
        **LABELS,
        status="ok",
        structure_id="abc",
        n_atoms=3,
        reference_forces=FORCES,
        predicted_forces=FORCES + 0.1,
        forces_rmse=0.1,
        forces_mae=0.1,
        forces_max_error=0.1 * 3**0.5,
    ),
]


def same(one, two):
    """Whether two values are the same, where they may hold arrays or states."""
    if isinstance(one, AtomState):
        return same(datamodel.state_row(one), datamodel.state_row(two))
    if isinstance(one, dict):
        return one.keys() == two.keys() and all(same(one[k], two[k]) for k in one)
    if isinstance(one, (np.ndarray, list)) or isinstance(two, (np.ndarray, list)):
        return np.array_equal(np.asarray(one), np.asarray(two))
    return one == two


def same_rows(one, two):
    assert type(one) is type(two)
    return all(
        same(getattr(one, field.name), getattr(two, field.name))
        for field in dataclasses.fields(one)
    )


@pytest.mark.parametrize("example", EXAMPLES, ids=lambda e: type(e).__module__)
def test_rows_come_back_as_they_went_in(example, tmp_path):
    kind = type(example)
    row = example.to_pa_row()
    assert list(row) == kind.schema.names
    assert same_rows(kind.from_pa_row(row), example)

    # And through a table, and through a file.
    table = kind.to_table([example, example])
    assert table.schema.equals(kind.schema, check_metadata=True)
    assert all(same_rows(back, example) for back in kind.from_table(table))
    path = store.write(table, str(tmp_path / "rows.pq"))
    assert all(same_rows(back, example) for back in kind.from_table(store.read(path)))


def test_every_class_matches_its_schema():
    classes = [datamodel.Structure, datamodel.Prediction]
    for kind in kinds.KINDS.values():
        classes += [kind.benchmark, kind.evaluation]
    assert len(classes) == 8
    for one in classes:
        one.check()


def test_a_class_that_does_not_match_its_schema():
    schema = kinds.absolute_energy.benchmark_schema

    @dataclasses.dataclass(frozen=True, kw_only=True)
    class Renamed(datamodel.Row):
        schema: ClassVar = kinds.absolute_energy.benchmark_schema
        structure_id: str
        dataset: str
        tag: str
        total_energy: float
        meta: dict | None = None

    with pytest.raises(TypeError, match="doesn't match its schema"):
        Renamed.check()

    @dataclasses.dataclass(frozen=True, kw_only=True)
    class Optional(datamodel.Row):
        schema: ClassVar = kinds.absolute_energy.benchmark_schema
        structure_id: str
        dataset: str
        tag: str
        energy: float | None = None
        meta: dict | None = None

    with pytest.raises(TypeError, match="energy: the field can be None"):
        Optional.check()
    assert schema.names == [field.name for field in dataclasses.fields(Optional)]


def test_a_required_column_cannot_be_empty():
    row = kinds.absolute_energy.Benchmark(
        structure_id="abc", dataset="some_set", tag="some-level", energy=None
    )
    with pytest.raises(ValueError, match="energy is required"):
        kinds.absolute_energy.Benchmark.to_table([row])


def test_properties_takes_only_molsim_columns():
    row = datamodel.Prediction(
        structure_id="abc",
        dataset="some_set",
        method="m",
        tag="default",
        state=WATER,
        properties={"energy": 1.0},
    )
    with pytest.raises(ValueError, match="can't go in `properties`"):
        row.to_pa_row()


def test_no_rows():
    for kind in kinds.KINDS.values():
        table = kind.evaluation.to_table([])
        assert table.num_rows == 0 and table.schema.equals(kind.evaluation.schema)
        assert kind.evaluation.from_table(table) == []


def test_evaluations_read_back_as_objects(root, methods):
    generate.write_all(root)
    evaluate.run(root, methods, say=quiet)
    table = store.load_evaluations(root, "forces")
    rows = kinds.forces.Evaluation.from_table(table)
    assert len(rows) == 40
    for row in rows:
        assert row.status == "ok" and row.predicted_forces.shape == (row.n_atoms, 3)
        difference = row.predicted_forces - row.reference_forces
        assert row.forces_mae == pytest.approx(np.abs(difference).mean())
