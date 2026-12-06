"""Abinitest, end to end, on simulated data: local folders and fsspec's
in-memory filesystem. Nothing here tests S3."""

import json
import uuid

import pytest

pytest.importorskip("pyarrow")
pytest.importorskip("fsspec")
pytest.importorskip("ase")

import pyarrow.compute as pc
from click.testing import CliRunner
from orbitall.abinitest import cli, datamodel, evaluate, kinds, store
from orbitall.abinitest.synthdata import generate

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
        assert table.schema.equals(kinds.get(name).evaluation)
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
