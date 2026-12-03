"""The sections every renderer draws, and the console text renderer."""

import io
import subprocess
import sys
import threading
import time
from pathlib import Path

import numpy as np
import pytest

from orbitall import delphi
from orbitall.delphi.log import reports
from orbitall.delphi.log.reports import console, fmt, sections, source, state

STREAMS = Path(__file__).parent / "streams"
NAMES = sorted(path.stem for path in STREAMS.glob("*.jsonl"))


def stream(name):
    return STREAMS / f"{name}.jsonl"


def section(group, key):
    return next(s for s in group.sections if s.key == key)


def run_cli(*arguments):
    return subprocess.run(
        [sys.executable, "-m", "orbitall.delphi.log.reports", *arguments],
        capture_output=True,
        text=True,
    )


# Formatting.


def test_formats():
    assert fmt.energy(-75.96016577777766) == "-75.9601657778"
    assert fmt.scientific(-2.5e-12) == "-2.500e-12"
    assert [fmt.duration(ms) for ms in (0.034, 8.26, 1234.5, 61_000, 3_725_000)] == [
        "0.03 ms",
        "8.3 ms",
        "1.23 s",
        "1 min 1 s",
        "1 h 2 min",
    ]
    assert fmt.clock("2026-12-03T17:17:18.599820Z") == "2026-12-03 17:17:18 UTC"
    assert fmt.formula(["O", "H", "H"]) == "H2O"
    assert fmt.formula(["H", "C", "H", "O", "H", "H"]) == "CH4O"
    assert fmt.electron_volts(1.0) == "27.2114"
    assert fmt.value([1.0] * 24) == "[24 values]"
    assert fmt.message_text("grid built", {"points": 5, "ok": True}) == (
        "grid built points=5 ok=true"
    )


# Sections.


def test_sections_of_a_converged_run(standard):
    session = state.load(stream("water-loop"))
    [group] = sections.build(session)
    assert group.title == "H2O  hf/def2-svp"
    assert group.status == state.CONVERGED
    assert [s.key for s in group.sections] == [
        "run",
        "input",
        "integrals",
        "scf",
        "result",
        "orbitals",
        "timings",
    ]
    assert all(s.settled for s in group.sections)

    run = session.runs[0]
    guess, table, chart = section(group, "scf").blocks
    assert guess.items[0][0] == "Starting guess" and guess.items[0][1].endswith(" ms")
    steps = section(group, "integrals").blocks[0]
    assert [label for label, _ in steps.items] == [
        "Overlap integrals",
        "Kinetic integrals",
        "Nuclear attraction integrals",
        "Electron repulsion integrals",
    ]
    assert len(table.rows) == len(run.steps)
    assert table.rows[-1][1] == fmt.energy(run.end.energy)
    assert chart.log_y
    assert chart.series[1].y == [step.error for step in run.steps]
    assert all(value > 0 for series in chart.series for value in series.y)

    result = dict(section(group, "result").blocks[0].items)
    assert result["SCF"] == "converged after 14 steps"
    reference = standard.reference("h2o")["properties"]["scf_total_energy"]
    shown = float(result["Total energy"].removesuffix(" Eh"))
    np.testing.assert_allclose(shown, reference, rtol=0, atol=1e-8)

    orbitals = section(group, "orbitals").blocks[0]
    assert [row[1] for row in orbitals.rows] == ["2"] * 5 + ["0"] * 19

    tree, bars = section(group, "timings").blocks
    [root] = tree.nodes
    assert [child.label for child in root.children] == ["integrals", "guess", "scf"]
    iterations = root.children[2].children
    assert iterations[2].label == "iteration 3"
    assert all(node.minor for node in iterations)
    assert bars.kind == "bar"
    assert bars.series[0].x == ["integrals", "guess", "scf"]


def test_sections_of_a_run_in_progress():
    events = source.read(stream("water-loop"))
    cut = next(
        i
        for i, e in enumerate(events)
        if e["event"] == "scf step" and e["iteration"] == 3
    )
    session = state.Session().apply_all(events[: cut + 1])
    [group] = sections.build(session)
    by_key = {s.key: s for s in group.sections}
    assert by_key["input"].settled and by_key["integrals"].settled
    assert not by_key["scf"].settled
    assert len(by_key["scf"].blocks[1].rows) == 3
    assert (by_key["result"].blocks, by_key["result"].settled) == ([], False)
    [root] = by_key["timings"].blocks[0].nodes
    assert root.running and root.value == "running"
    assert "orbitals" not in by_key


def test_sections_of_runs_that_end_badly():
    [failed] = sections.build(state.load(stream("failed")))
    result = dict(section(failed, "result").blocks[0].items)
    assert result["Run"] == "FAILED"
    assert "isn't a number" in result["Error"]
    lines = section(failed, "messages").blocks[0].items
    assert [line.level for line in lines] == ["warning", "error"]

    [stopped] = sections.build(state.load(stream("not-converged")))
    result = dict(section(stopped, "result").blocks[0].items)
    assert result["SCF"] == "NOT CONVERGED after 4 steps"

    [cut] = sections.build(state.load(stream("cut-off")))
    result = dict(section(cut, "result").blocks[0].items)
    assert result["Run"].startswith("NOT FINISHED")
    [root] = section(cut, "timings").blocks[0].nodes
    assert (root.value, root.running) == ("not finished", False)


def test_a_session_has_a_group_per_run_and_one_for_the_rest():
    groups = sections.build(state.load(stream("session")))
    assert [group.key for group in groups] == ["run1", "run2", "other"]
    [other] = groups[2].sections
    assert other.blocks[0].items[0].text.startswith("energy difference")


# Console text.


@pytest.mark.parametrize("name", NAMES)
def test_text_matches_the_checked_in_output(name):
    lines = console.render(state.load(stream(name)))
    expected = (STREAMS / f"{name}.txt").read_text().splitlines()
    assert lines == expected
    assert all(line == line.rstrip() for line in lines)


@pytest.mark.parametrize("name", NAMES)
def test_each_event_only_adds_text(name):
    # So printing as the events arrive gives the same text as printing at the
    # end, with nothing taken back.
    session = state.Session()
    out = io.StringIO()
    printer = console.Printer(out)
    before = ""
    for event in source.read(stream(name)):
        session.apply(event)
        text = console.document(session)
        assert text.startswith(before), event
        before = text
        printer.update(session)
        assert out.getvalue() == text
    session.close()
    assert console.document(session).startswith(before)
    printer.update(session)
    assert out.getvalue() == (STREAMS / f"{name}.txt").read_text()
    assert "\r" not in out.getvalue() and "\x1b" not in out.getvalue()


def test_the_scf_table_grows_while_later_sections_wait():
    events = source.read(stream("water-loop"))
    cut = next(
        i
        for i, e in enumerate(events)
        if e["event"] == "scf step" and e["iteration"] == 3
    )
    lines = console.render(state.Session().apply_all(events[: cut + 1]))
    assert lines[-1].split()[0] == "3"
    assert " SCF ITERATIONS" in lines
    assert " RESULT" not in lines and " TIMINGS" not in lines


def test_a_step_is_announced_when_it_starts_and_finished_on_the_same_line():
    events = source.read(stream("water-loop"))

    def text_after(event_name, span):
        cut = next(
            i
            for i, e in enumerate(events)
            if e["event"] == event_name and e.get("span") == span
        )
        return console.document(state.Session().apply_all(events[: cut + 1]))

    started = text_after("span opened", "electron_repulsion")
    assert started.endswith("   Electron repulsion integrals ...")
    finished = text_after("span closed", "electron_repulsion")
    assert finished.startswith(started)
    assert finished[len(started) :] == " done (17.0 ms)\n"
    guessing = text_after("span opened", "guess")
    assert guessing.endswith(" SCF ITERATIONS\n   Starting guess ...")
    assert "All integrals" in guessing

    [cut] = state.load(stream("cut-off")).runs
    assert cut.span.find("scf").open
    lines = console.render(state.load(stream("cut-off")))
    assert "   Starting guess ... done (10.4 ms)" in lines


def test_text_follows_a_file_as_it_grows(tmp_path):
    data = stream("h2-driver").read_bytes()
    path = tmp_path / "growing.jsonl"
    done = threading.Event()

    def write():
        with open(path, "wb", buffering=0) as file:
            for line in data.splitlines(keepends=True):
                file.write(line)
                time.sleep(0.002)
        done.set()

    writer = threading.Thread(target=write)
    writer.start()
    out = io.StringIO()
    session = reports.text(path, follow=True, out=out, stop=done.is_set)
    writer.join()
    assert session.runs[0].status == state.CONVERGED
    assert out.getvalue() == (STREAMS / "h2-driver.txt").read_text()


def test_following_ends_by_itself_when_the_runs_have(tmp_path):
    out = io.StringIO()
    started = time.monotonic()
    reports.text(stream("h2-driver"), follow=True, out=out, quiet=0.1)
    assert time.monotonic() - started < 5
    assert out.getvalue() == (STREAMS / "h2-driver.txt").read_text()


def test_text_of_a_fresh_calculation(standard, water, water_basis, tmp_path):
    path = tmp_path / "water.jsonl"
    result = delphi.hartree_fock(water, water_basis, log=path)
    out = io.StringIO()
    reports.text(path, out=out)
    printed = out.getvalue()
    [line] = [line for line in printed.splitlines() if "Total energy" in line]
    assert line.split() == ["Total", "energy", fmt.energy(result.energy), "Eh"]
    assert "converged after" in printed and "TIMINGS" in printed


# The command line.


def test_command_prints_text_to_standard_output():
    finished = run_cli("text", str(stream("water-loop")))
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == (STREAMS / "water-loop.txt").read_text()
    assert finished.stderr == ""


def test_command_reports_a_missing_file():
    finished = run_cli("text", "nowhere.jsonl")
    assert finished.returncode == 1
    assert finished.stdout == ""
    assert "nowhere.jsonl" in finished.stderr
