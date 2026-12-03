"""Logging: everything goes through structlog, nothing to standard output."""

import subprocess
import sys

import numpy as np
import structlog

from orbitall import delphi


def test_python_loop_logs_each_step(water, water_basis):
    with structlog.testing.capture_logs() as logs:
        result = delphi.hartree_fock(water, water_basis)
    steps = [entry for entry in logs if entry["event"] == "scf step"]
    assert [entry["iteration"] for entry in steps] == [
        step.iteration for step in result.steps
    ]
    np.testing.assert_array_equal(
        [entry["energy"] for entry in steps], [step.energy for step in result.steps]
    )
    assert logs[-1]["event"] == "scf converged"
    assert logs[-1]["log_level"] == "info"


def test_rust_driver_logs_through_structlog(standard):
    with structlog.testing.capture_logs() as logs:
        result = delphi.run(standard.hf_config("h2o"))
    events = [entry["event"] for entry in logs]
    assert "starting calculation" in events
    start = logs[events.index("starting calculation")]
    assert (start["method"], start["basis"], start["electrons"]) == (
        "hf",
        "def2-svp",
        10,
    )
    steps = [entry for entry in logs if entry["event"] == "scf step"]
    assert [entry["iteration"] for entry in steps] == list(
        range(1, result["scf_iterations"] + 1)
    )
    np.testing.assert_array_equal(
        [entry["energy"] for entry in steps],
        [step["energy"] for step in result["steps"]],
    )
    assert events[-1] == "scf converged"


def test_not_converging_is_logged_as_a_warning(standard):
    with structlog.testing.capture_logs() as logs:
        delphi.run(standard.hf_config("h2o", scf={"max_iterations": 2}))
    assert (logs[-1]["event"], logs[-1]["log_level"]) == (
        "scf did not converge",
        "warning",
    )


def test_nothing_is_written_to_standard_output(standard, water, water_basis, capfd):
    delphi.hartree_fock(water, water_basis)
    delphi.run(standard.hf_config("h2o"))
    assert capfd.readouterr().out == ""


def test_a_fresh_python_logs_to_standard_error_not_standard_output(standard):
    # A new interpreter, where nothing has configured structlog.
    script = (
        "from orbitall import delphi\n"
        f"molecule = delphi.Molecule.from_qcschema({str(standard.molecule_path('h2'))!r})\n"
        "delphi.hartree_fock(molecule, delphi.Basis(molecule, 'def2-svp'))\n"
        f"delphi.run({standard.hf_config('h2')!r})\n"
    )
    finished = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True
    )
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == ""
    assert finished.stderr.count("scf converged") == 2
    assert "starting calculation" in finished.stderr
