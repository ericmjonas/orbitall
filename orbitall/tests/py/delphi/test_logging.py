"""The event stream: one format for the Python loop, the Rust driver and the
program, with results, arrays and timings in it, and nothing on standard
output."""

import json
import subprocess
import sys

import numpy as np
import pytest
import structlog

from orbitall import delphi, native
from orbitall.delphi import log

# Keys whose values differ from one run to the next, or by where it ran.
VARYING = {"time", "source", "run_id", "elapsed_ms", "span_id", "parent_id", "pid"}
SPAN_NAMES = [
    "overlap",
    "kinetic",
    "nuclear_attraction",
    "electron_repulsion",
    "integrals",
    "guess",
    "scf",
    "run",
]


def in_run(events):
    return [event for event in events if "run_id" in event]


def named(events, name):
    return [event for event in events if event["event"] == name]


def closed(events, span):
    return [
        event
        for event in events
        if event["event"] == "span closed" and event["span"] == span
    ]


@pytest.fixture(scope="module")
def both_loops(standard, water, water_basis):
    """Water's events from the Python loop and from the Rust driver."""
    with log.capture() as from_python:
        python_result = delphi.hartree_fock(water, water_basis)
    with log.capture() as from_rust:
        rust_result = delphi.run(standard.hf_config("h2o"))
    return in_run(from_python), python_result, in_run(from_rust), rust_result


def test_python_loop_and_driver_emit_the_same_events(both_loops):
    from_python, _, from_rust, _ = both_loops
    assert_same_events(from_python, from_rust)


def test_they_emit_the_same_events_for_a_density_functional(standard, functional):
    molecule = standard.molecule("h2")
    with log.capture() as from_python:
        delphi.kohn_sham(molecule, delphi.Basis(molecule, standard.basis), functional)
    with log.capture() as from_rust:
        delphi.run(standard.config("h2", functional))
    from_python, from_rust = in_run(from_python), in_run(from_rust)
    assert_same_events(from_python, from_rust)

    # What a functional adds to the stream: the grid, and its energy.
    [grid] = named(from_rust, "grid built")
    assert (grid["grid_level"], grid["points"]) == (3, 19616)
    assert [event["spans"] for event in named(from_rust, "grid built")] == [
        ["run", "grid"]
    ]
    [final] = named(from_rust, "scf converged")
    assert final["xc_energy"] < 0
    np.testing.assert_allclose(final["grid_electrons"], 2, rtol=0, atol=1e-6)
    np.testing.assert_allclose(
        final["nuclear_repulsion_energy"]
        + final["one_electron_energy"]
        + final["two_electron_energy"]
        + final["xc_energy"],
        final["energy"],
        rtol=0,
        atol=1e-10,
    )


def test_hartree_fock_events_have_no_grid_or_functional(both_loops):
    for events in (both_loops[0], both_loops[2]):
        assert not named(events, "grid built")
        [final] = named(events, "scf converged")
        assert "xc_energy" not in final and "grid_electrons" not in final


def assert_same_events(from_python, from_rust):
    assert {event["source"] for event in from_rust} == {"rust"}
    assert "python" in {event["source"] for event in from_python}

    def shape(event):
        return [key for key in event if key not in VARYING]

    assert [shape(event) for event in from_python] == [
        shape(event) for event in from_rust
    ]
    for python_event, rust_event in zip(from_python, from_rust):
        for key in shape(python_event):
            if key in ("one_electron_energy", "two_electron_energy"):
                # NumPy and ndarray add up D * H in different orders.
                np.testing.assert_allclose(
                    python_event[key], rust_event[key], rtol=0, atol=1e-12
                )
            else:
                assert python_event[key] == rust_event[key], (python_event, key)


def test_the_stream_holds_the_results(standard, both_loops):
    from_python, python_result, from_rust, rust_result = both_loops
    reference = standard.reference("h2o")["properties"]["scf_total_energy"]

    [final] = named(from_python, "scf converged")
    assert final["energy"] == python_result.energy
    assert final["iterations"] == len(python_result.steps)
    assert final["orbital_energies"] == python_result.orbital_energies.tolist()
    assert [step["energy"] for step in named(from_python, "scf step")] == [
        step.energy for step in python_result.steps
    ]

    [final] = named(from_rust, "scf converged")
    assert final["energy"] == rust_result["scf_total_energy"]
    assert final["orbital_energies"] == rust_result["orbital_energies"]
    assert [step["energy"] for step in named(from_rust, "scf step")] == [
        step["energy"] for step in rust_result["steps"]
    ]
    np.testing.assert_allclose(final["energy"], reference, rtol=0, atol=1e-8)
    np.testing.assert_allclose(
        final["nuclear_repulsion_energy"]
        + final["one_electron_energy"]
        + final["two_electron_energy"],
        final["energy"],
        rtol=0,
        atol=1e-12,
    )


def test_arrays_are_json_arrays(both_loops, water_basis):
    # If --cfg tracing_unstable went missing, Rust would write these as text.
    _, _, from_rust, _ = both_loops
    [final] = named(from_rust, "scf converged")
    energies = final["orbital_energies"]
    assert isinstance(energies, list)
    assert len(energies) == water_basis.n_functions
    assert all(isinstance(value, float) for value in energies)
    assert energies == sorted(energies)
    [start] = named(from_rust, "run started")
    assert start["symbols"] == ["O", "H", "H"]


@pytest.mark.parametrize("loop", ["python", "rust"])
def test_spans_close_once_each_with_a_time(both_loops, loop):
    from_python, _, from_rust, _ = both_loops
    events = from_python if loop == "python" else from_rust
    [final] = named(events, "scf converged")
    for name in SPAN_NAMES:
        assert len(closed(events, name)) == 1, name
    iterations = closed(events, "iteration")
    assert [event["iteration"] for event in iterations] == list(
        range(1, final["iterations"] + 1)
    )
    assert {event["level"] for event in iterations} == {"debug"}
    for event in named(events, "span closed"):
        assert event["elapsed_ms"] >= 0
    assert closed(events, "overlap")[0]["spans"] == ["run", "integrals"]
    assert named(events, "scf step")[0]["spans"] == ["run", "scf", "iteration"]
    assert closed(events, "run")[0]["spans"] == []
    # The run span closes last, and takes at least as long as what's inside.
    assert events[-1]["event"] == "span closed"
    assert events[-1]["span"] == "run"
    assert events[-1]["elapsed_ms"] >= closed(events, "scf")[0]["elapsed_ms"]


def test_span_ids_give_the_tree(both_loops):
    for events in both_loops[0], both_loops[2]:
        opened = {e["span_id"]: e for e in named(events, "span opened")}
        closed_ids = [e["span_id"] for e in named(events, "span closed")]
        assert sorted(closed_ids) == sorted(opened)
        [run] = [e for e in opened.values() if e["span"] == "run"]
        assert "parent_id" not in run
        for event in opened.values():
            if event is not run:
                parent = opened[event["parent_id"]]
                assert event["spans"][-1] == parent["span"]
        # Other events point at the innermost span around them.
        for step in named(events, "scf step"):
            assert opened[step["span_id"]]["span"] == "iteration"
        [start] = named(events, "run started")
        assert start["span_id"] == run["span_id"]
        # A span opens before anything inside it, and closes after.
        order = [e["span_id"] for e in events]
        for span_id in opened:
            inside = [i for i, e in enumerate(events) if e["span_id"] == span_id]
            assert events[inside[0]]["event"] == "span opened"
            assert events[inside[-1]]["event"] == "span closed"
        assert order[0] == run["span_id"]


def test_the_run_span_says_what_ran_it(both_loops):
    import os
    import socket

    for events in both_loops[0], both_loops[2]:
        [run] = [e for e in named(events, "span opened") if e["span"] == "run"]
        assert run["stream_version"] == 1
        assert run["delphi_version"]
        assert run["host"] == socket.gethostname()
        assert run["pid"] == os.getpid()


def test_a_failure_inside_a_run_is_an_event(standard):
    logger = log.get_logger()
    with log.capture() as events:
        with pytest.raises(RuntimeError):
            with log.run():
                logger.info("working")
                raise RuntimeError("it broke")
        with pytest.raises(ValueError, match="orbitals"):
            # A calculation that fails inside the Rust driver: more electrons
            # than the basis has room for.
            delphi.run(
                {
                    "molecule": {
                        "symbols": ["H", "H"],
                        "geometry": [0, 0, 0, 0, 0, 1.4],
                        "charge": -20,
                    },
                    "method": "hf",
                    "basis": "def2-svp",
                }
            )
    failures = named(events, "run failed")
    assert [f["source"] for f in failures] == ["python", "rust"]
    assert failures[0]["error"] == "it broke"
    assert all(f["level"] == "error" and "run_id" in f for f in failures)
    # Each run span still closes, after its failure.
    assert [e["span"] for e in events[-1:]] == ["run"]


def test_rust_spans_nest_under_python_spans(water_basis):
    with log.capture() as events:
        with log.span("outer", purpose="test"):
            water_basis.overlap()
    [overlap] = closed(events, "overlap")
    assert overlap["source"] == "rust"
    assert overlap["spans"] == ["outer"]
    [outer] = closed(events, "outer")
    assert (outer["source"], outer["purpose"], outer["spans"]) == (
        "python",
        "test",
        [],
    )


def test_your_own_events_carry_the_run_id_and_bound_context():
    logger = log.get_logger()
    with log.capture() as events:
        logger.info("before")
        with log.run() as run_id:
            structlog.contextvars.bind_contextvars(study="test")
            try:
                logger.info("inside", values=np.array([1.5, 2.5]), count=np.int64(3))
            finally:
                structlog.contextvars.unbind_contextvars("study")
    [before] = named(events, "before")
    [inside] = named(events, "inside")
    assert "run_id" not in before
    assert inside["run_id"] == run_id
    assert (inside["study"], inside["values"], inside["count"]) == (
        "test",
        [1.5, 2.5],
        3,
    )


def test_to_stream_joins_your_own_structlog_setup():
    logger = structlog.wrap_logger(
        None, processors=[structlog.processors.add_log_level, log.to_stream]
    )
    with log.capture() as events:
        logger.warning("from my code", answer=42)
    [event] = named(events, "from my code")
    assert (event["level"], event["source"], event["answer"]) == (
        "warning",
        "python",
        42,
    )


def test_not_converging_is_a_warning(standard, water, water_basis):
    with log.capture() as events:
        delphi.run(standard.hf_config("h2o", scf={"max_iterations": 2}))
        delphi.hartree_fock(water, water_basis, max_iterations=2)
    stopped = named(events, "scf did not converge")
    assert [event["source"] for event in stopped] == ["rust", "python"]
    assert {event["level"] for event in stopped} == {"warning"}
    assert all(event["iterations"] == 2 for event in stopped)


def test_a_calculation_writes_its_log_file(standard, water, water_basis, tmp_path):
    other = tmp_path / "other.jsonl"
    with log.run(log=other):
        log.get_logger().info("not this one")
    result = delphi.hartree_fock(water, water_basis, log=tmp_path / "loop.jsonl")
    delphi.run(standard.hf_config("h2o", output=str(tmp_path / "driver.json")))
    delphi.run(standard.hf_config("h2o", log=str(tmp_path / "named.jsonl")))

    loop = log.read(tmp_path / "loop.jsonl")
    assert loop.run_id.nunique() == 1
    assert "not this one" not in set(loop.event)
    final = loop[loop.event == "scf converged"].iloc[-1]
    assert final.energy == result.energy
    for name in ("driver.jsonl", "named.jsonl"):
        events = log.read(tmp_path / name)
        assert events.run_id.nunique() == 1
        assert list(events.event[:2]) == ["span opened", "run started"]
        assert events.span.iloc[-1] == "run"
    assert list(log.read(other).event) == [
        "span opened",
        "not this one",
        "span closed",
    ]


def test_to_file_takes_everything_from_then_on(water_basis, tmp_path):
    path = tmp_path / "session.jsonl"
    log.to_file(path)
    try:
        log.get_logger().info("first")
        water_basis.overlap()
    finally:
        log.to_file(None)
    log.get_logger().info("after")
    events = log.read(path)
    assert list(events.event) == ["first", "span opened", "span closed"]
    assert events.span.iloc[-1] == "overlap"


def test_read_gives_a_table(water, water_basis, tmp_path):
    path = tmp_path / "water.jsonl"
    delphi.hartree_fock(water, water_basis, log=path)
    events = log.read(path)
    steps = events[events.event == "scf step"]
    assert list(steps.iteration) == list(range(1, len(steps) + 1))
    timings = events[events.event == "span closed"].set_index("span").elapsed_ms
    assert timings["run"] >= timings["scf"] >= 0
    assert str(events.time.dtype).startswith("datetime64")


def test_nothing_is_written_to_standard_output(standard, water, water_basis, capfd):
    delphi.hartree_fock(water, water_basis)
    delphi.run(standard.hf_config("h2o"))
    assert capfd.readouterr().out == ""


def run_python(script):
    """Run a script in a new interpreter, where nothing has been set up."""
    return subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True
    )


def test_standard_error_shows_json_lines_with_no_file(standard):
    finished = run_python(
        "from orbitall import delphi\n"
        f"molecule = delphi.Molecule.from_qcschema({str(standard.molecule_path('h2'))!r})\n"
        "delphi.hartree_fock(molecule, delphi.Basis(molecule, 'def2-svp'))\n"
        f"delphi.run({standard.hf_config('h2')!r})\n"
    )
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == ""
    events = [json.loads(line) for line in finished.stderr.splitlines()]
    assert len(named(events, "scf converged")) == 2
    assert len(named(events, "run started")) == 2
    # Standard error only shows info and above.
    assert {event["level"] for event in events} == {"info"}


def test_standard_error_shows_readable_lines_when_a_file_has_the_stream(
    standard, tmp_path
):
    path = tmp_path / "session.jsonl"
    finished = run_python(
        "from orbitall import delphi\n"
        f"delphi.log.to_file({str(path)!r})\n"
        f"delphi.run({standard.hf_config('h2')!r})\n"
    )
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == ""
    assert "scf converged" in finished.stderr
    assert not finished.stderr.lstrip().startswith("{")
    assert "scf converged" in set(log.read(path).event)


def test_standard_error_can_be_turned_off(standard):
    finished = run_python(
        "from orbitall import delphi\n"
        "delphi.log.stderr('off')\n"
        f"delphi.run({standard.hf_config('h2')!r})\n"
    )
    assert finished.returncode == 0
    assert (finished.stdout, finished.stderr) == ("", "")


def test_bad_levels_and_modes_are_refused():
    with pytest.raises(ValueError, match="log level"):
        native.emit("loud", "event", "{}")
    with pytest.raises(ValueError, match="standard error"):
        log.stderr("sometimes")
