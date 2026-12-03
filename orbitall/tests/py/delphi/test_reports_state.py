"""The shared layers under every renderer: records, the source of events and
the state rebuilt from them."""

import json
import threading
import time
from pathlib import Path

import numpy as np
import pytest

from orbitall import delphi
from orbitall.delphi import log
from orbitall.delphi.log.records import RunStart, ScfEnd, ScfStep, fields, parse
from orbitall.delphi.log.reports import source, state

STREAMS = Path(__file__).parent / "streams"
NAMES = sorted(path.stem for path in STREAMS.glob("*.jsonl"))


def stream(name):
    return STREAMS / f"{name}.jsonl"


# Records.

RECORDS = [
    (
        RunStart.event,
        RunStart(
            "hf", "def2-svp", ["O", "H", "H"], 0, 1, 3, 10, 24, 100, 1e-10, 1e-8, 8
        ),
    ),
    (ScfStep.event, ScfStep(7, -75.96015090900516, -0.00024158595806511585, 3.4e-3)),
    (
        ScfEnd.converged_event,
        ScfEnd(
            -75.96016577777766, 9.088293762681717, -122.85, 37.80, 14, [-20.5, 0.17]
        ),
    ),
]


@pytest.mark.parametrize(("event", "record"), RECORDS)
def test_a_record_comes_back_from_the_stream_unchanged(event, record):
    with log.capture() as events:
        log.get_logger().info(event, **fields(record))
    assert parse(type(record), events[0]) == record
    assert list(events[0])[-len(fields(record)) :] == list(fields(record))


def test_a_record_with_a_field_missing_is_not_parsed():
    assert parse(ScfStep, {"iteration": 1, "energy": -1.0}) is None


def test_the_rust_driver_emits_the_records_fields(standard):
    with log.capture() as events:
        result = delphi.run(standard.hf_config("h2"))
    by_name = {event["event"]: event for event in events}
    start = parse(RunStart, by_name[RunStart.event])
    assert (start.symbols, start.electrons, start.basis) == (["H", "H"], 2, "def2-svp")
    step = parse(ScfStep, by_name[ScfStep.event])
    assert step.iteration == result["scf_iterations"]
    end = parse(ScfEnd, by_name[ScfEnd.converged_event])
    assert end.energy == result["scf_total_energy"]
    assert end.orbital_energies == result["orbital_energies"]


# The source.


def test_read_skips_lines_that_are_not_events():
    whole = source.read(stream("h2-driver"))
    assert len(source.read(stream("unknown"))) == len(whole) + 2
    cut = source.read(stream("cut-off"))
    raw_lines = stream("cut-off").read_text().splitlines()
    assert len(cut) == len(raw_lines) - 1


def test_follow_yields_events_as_a_file_is_written_in_pieces(tmp_path):
    data = stream("water-loop").read_bytes()
    expected = source.read(stream("water-loop"))
    path = tmp_path / "growing.jsonl"
    done = threading.Event()

    def write():
        time.sleep(0.05)  # the follower starts before the file exists
        with open(path, "wb", buffering=0) as file:
            for start in range(0, len(data), 997):  # pieces that split lines
                file.write(data[start : start + 997])
                time.sleep(0.001)
        done.set()

    writer = threading.Thread(target=write)
    writer.start()
    events = list(source.follow(path, stop=done.is_set, interval=0.005))
    writer.join()
    assert events == expected


def test_a_follower_leaves_a_half_written_line_and_restarts_on_a_new_file(tmp_path):
    path = tmp_path / "stream.jsonl"
    follower = source.Follower(path)
    assert follower.poll() == []
    line = json.dumps({"event": "one", "value": 1})
    path.write_text(line + "\n" + line[:10])
    assert [event["event"] for event in follower.poll()] == ["one"]
    assert follower.poll() == []
    with open(path, "a") as file:
        file.write(line[10:] + "\n")
    assert follower.poll() == [{"event": "one", "value": 1}]
    path.write_text(json.dumps({"event": "new"}) + "\n")
    assert follower.poll() == [{"event": "new"}]


# The state.


def test_a_converged_run(standard):
    session = state.load(stream("h2-driver"))
    [run] = session.runs
    assert run.status == state.CONVERGED
    assert (run.start.method, run.start.symbols) == ("hf", ["H", "H"])
    assert [step.iteration for step in run.steps] == list(range(1, len(run.steps) + 1))
    assert run.end.iterations == len(run.steps)
    assert run.end.energy == run.steps[-1].energy
    reference = standard.reference("h2")["properties"]["scf_total_energy"]
    np.testing.assert_allclose(run.end.energy, reference, rtol=0, atol=1e-8)
    assert run.provenance["stream_version"] == 1
    assert run.provenance["delphi_version"]
    assert run.error is None


def test_the_span_tree(standard):
    [run] = state.load(stream("water-loop")).runs
    assert run.span.name == "run"
    assert [child.name for child in run.span.children] == ["integrals", "guess", "scf"]
    integrals = run.span.find("integrals")
    assert [child.name for child in integrals.children] == [
        "overlap",
        "kinetic",
        "nuclear_attraction",
        "electron_repulsion",
    ]
    assert {child.source for child in integrals.children} == {"rust"}
    assert integrals.source == "python"
    iterations = run.span.find("scf").children
    assert [span.fields["iteration"] for span in iterations] == [
        step.iteration for step in run.steps
    ]
    assert not any(span.open for span in run.span.walk())
    assert run.elapsed_ms >= run.span.find("scf").elapsed_ms > 0


def test_other_ways_a_run_ends():
    [stopped] = state.load(stream("not-converged")).runs
    assert stopped.status == state.NOT_CONVERGED
    assert (stopped.converged, len(stopped.steps)) == (False, 4)

    [failed] = state.load(stream("failed")).runs
    assert failed.status == state.FAILED
    assert "isn't a number" in failed.error
    assert [m.event for m in failed.messages] == ["energy went up", "run failed"]
    assert failed.end is None

    [cut] = state.load(stream("cut-off")).runs
    assert cut.status == state.INCOMPLETE
    assert cut.span.open
    assert cut.span.find("scf").open
    assert not cut.span.find("integrals").open
    assert len(cut.steps) == 7


def test_a_run_is_running_until_its_span_closes():
    events = source.read(stream("h2-driver"))
    session = state.Session()
    statuses = []
    for event in events:
        session.apply(event)
        statuses.append(session.runs[0].status if session.runs else None)
    in_run = [status for status in statuses if status is not None]
    assert set(in_run[:-1]) == {state.RUNNING}
    assert in_run[-1] == state.CONVERGED


def test_a_session_with_two_runs_and_the_users_own_span():
    session = state.load(stream("session"))
    assert [run.status for run in session.runs] == [state.CONVERGED] * 2
    assert [run.span.source for run in session.runs] == ["rust", "rust"]
    [outer] = session.spans
    assert (outer.name, outer.fields) == ("compare loops", {"molecule": "h2"})
    assert [child.name for child in outer.children] == ["run", "run"]
    assert outer.children[0] is session.runs[0].span
    [difference] = [m for m in session.messages if m.event == "energy difference"]
    assert abs(difference.fields["difference"]) < 1e-10
    assert difference.span_id == outer.id


def test_unknown_events_and_fields_are_kept_as_messages():
    [run] = state.load(stream("unknown")).runs
    assert run.status == state.CONVERGED
    assert [m.event for m in run.messages] == ["density fitted", "something new"]
    assert run.messages[0].fields == {"points": 12345}
    assert run.messages[1].fields == {"nested": {"a": [1, 2]}}
    assert len(run.steps) == run.end.iterations


@pytest.mark.parametrize("name", NAMES)
def test_state_can_be_saved_and_loaded(name):
    session = state.load(stream(name))
    saved = json.loads(json.dumps(session.to_dict()))
    loaded = state.Session.from_dict(saved)
    assert loaded == session
    assert loaded.to_dict() == saved
    for run, again in zip(session.runs, loaded.runs):
        assert again.start == run.start
        assert again.steps == run.steps
        assert (again.span is None) == (run.span is None)


@pytest.mark.parametrize("name", NAMES)
def test_every_prefix_of_a_stream_gives_a_state(name):
    events = source.read(stream(name))
    session = state.Session()
    for count, event in enumerate(events, start=1):
        session.apply(event)
        assert session.events_seen == count
        assert session == state.Session().apply_all(events[:count])
    json.dumps(session.to_dict())


def test_both_loops_give_the_same_state(standard, water, water_basis, tmp_path):
    delphi.hartree_fock(water, water_basis, log=tmp_path / "loop.jsonl")
    delphi.run(standard.hf_config("h2o", log=str(tmp_path / "driver.jsonl")))
    [loop] = state.load(tmp_path / "loop.jsonl").runs
    [driver] = state.load(tmp_path / "driver.jsonl").runs
    assert loop.start == driver.start
    assert loop.steps == driver.steps
    assert loop.status == driver.status
    assert loop.end.energy == driver.end.energy
    assert loop.end.orbital_energies == driver.end.orbital_energies

    def shape(span):
        return (span.name, span.level, [shape(child) for child in span.children])

    assert shape(loop.span) == shape(driver.span)
