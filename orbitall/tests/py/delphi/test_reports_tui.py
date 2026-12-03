"""The terminal app, driven without a terminal by Textual's test pilot."""

import asyncio
import subprocess
import sys
from pathlib import Path

import pytest
from textual.widgets import DataTable, Input, RichLog, Sparkline, Static, Tree

from orbitall.delphi.log.reports import state
from orbitall.delphi.log.reports.terminal import StreamApp

STREAMS = Path(__file__).parent / "streams"
NAMES = sorted(path.stem for path in STREAMS.glob("*.jsonl"))


def stream(name):
    return STREAMS / f"{name}.jsonl"


def drive(path, scenario, **options):
    """Run the app on a stream file, and `scenario(app, pilot)` inside it."""

    async def main():
        app = StreamApp(path, **options)
        async with app.run_test(size=(120, 40)) as pilot:
            await pilot.pause()
            await scenario(app, pilot)

    asyncio.run(main())


def labels(node):
    return [str(child.label) for child in node.children]


def message_text(app):
    """The messages shown. (A long one wraps onto more lines; join them.)"""
    messages = []
    for line in app.query_one("#messages", RichLog).lines:
        if line.text[:2].isdigit() and line.text[2] == ":":
            messages.append(line.text)
        else:
            messages[-1] += line.text
    return messages


def test_a_finished_run_is_all_there():
    [run] = state.load(stream("water-loop")).runs

    async def scenario(app, pilot):
        assert app.sub_title == "H2O  hf/def2-svp  (converged)"
        table = app.query_one("#steps", DataTable)
        assert table.row_count == len(run.steps)
        assert [str(column.label) for column in table.columns.values()] == [
            "Iter",
            "Energy (Eh)",
            "Delta E (Eh)",
            "Error",
            "Step (s)",
            "Total (s)",
        ]
        assert table.get_row_at(13)[1] == "-75.9601657776"
        summary = str(app.query_one("#summary", Static).render())
        assert "Molecule: H2O  (O H H)" in summary
        assert "SCF: converged after 14 steps" in summary
        assert "Total energy: -75.9601657776 Eh" in summary
        spark = app.query_one("#convergence", Sparkline)
        assert len(spark.data) == len(run.steps) and min(spark.data) == 0

    drive(stream("water-loop"), scenario, follow=False)


def test_the_span_tree_opens_and_closes():
    async def scenario(app, pilot):
        tree = app.query_one("#spans", Tree)
        [root] = tree.root.children
        assert str(root.label).startswith("run  ")
        assert [label.split()[0] for label in labels(root)] == [
            "integrals",
            "guess",
            "scf",
        ]
        integrals, _, scf = root.children
        assert integrals.is_expanded and len(integrals.children) == 4
        # The SCF steps are details: closed until asked for.
        assert not scf.is_expanded and len(scf.children) == 14
        assert str(scf.children[2].label).startswith("iteration 3  ")

        await pilot.press("e")
        await pilot.pause()
        assert scf.is_expanded
        await pilot.press("c")
        await pilot.pause()
        assert not tree.root.children[0].is_expanded
        assert not integrals.is_expanded

    drive(stream("water-loop"), scenario, follow=False)


def test_messages_have_a_level_switch_and_a_filter():
    async def scenario(app, pilot):
        assert app.sub_title.endswith("(failed)")
        assert len(message_text(app)) == 2
        assert "warning  energy went up iteration=2" in message_text(app)[0]
        assert "(info and up)" in app.query_one("#messages", RichLog).border_title

        await pilot.press("slash")
        await pilot.pause()
        box = app.query_one("#filter", Input)
        assert box.has_class("shown") and box.has_focus
        await pilot.press(*"FOCK", "enter")
        await pilot.pause()
        [line] = message_text(app)
        assert "run failed" in line
        assert 'containing "FOCK"' in app.query_one("#messages", RichLog).border_title

        # An empty filter shows everything again and puts the box away.
        await pilot.press("slash")
        await pilot.press(*["backspace"] * 4, "enter")
        await pilot.pause()
        assert len(message_text(app)) == 2
        assert not box.has_class("shown")

    drive(stream("failed"), scenario, follow=False)


def test_debug_events_show_when_asked_for():
    async def scenario(app, pilot):
        await pilot.press("r", "r")
        await pilot.pause()
        assert app.sub_title == "Outside any run  [3/3]"
        assert [line.split("  ")[-1].split()[0] for line in message_text(app)] == [
            "energy"
        ]
        await pilot.press("d")
        await pilot.pause()
        assert any("basis built" in line for line in message_text(app))
        assert "(debug and up)" in app.query_one("#messages", RichLog).border_title

    drive(stream("session"), scenario, follow=False)


def test_r_goes_from_run_to_run():
    async def scenario(app, pilot):
        table = app.query_one("#steps", DataTable)
        assert app.sub_title == "H2  hf/def2-svp  (converged)  [1/3]"
        first = table.get_row_at(0)
        await pilot.press("r")
        await pilot.pause()
        assert app.sub_title == "H2  hf/def2-svp  (converged)  [2/3]"
        assert table.row_count == 10
        await pilot.press("r", "r")
        await pilot.pause()
        assert app.sub_title.endswith("[1/3]")
        assert table.get_row_at(0) == first

    drive(stream("session"), scenario, follow=False)


def test_it_follows_a_growing_file_and_keeps_what_was_opened(tmp_path):
    lines = stream("water-loop").read_text().splitlines(keepends=True)
    third = next(
        i
        for i, line in enumerate(lines)
        if '"scf step"' in line and '"iteration":3,' in line
    )
    path = tmp_path / "growing.jsonl"

    async def scenario(app, pilot):
        assert app.sub_title == f"waiting for {path}"
        path.write_text("".join(lines[: third + 1]))
        await pilot.pause(0.2)
        table = app.query_one("#steps", DataTable)
        tree = app.query_one("#spans", Tree)
        assert app.sub_title == "H2O  hf/def2-svp  (running)"
        assert table.row_count == 3
        [root] = tree.root.children
        assert str(root.label) == "● run  running"
        scf = root.children[2]
        assert str(scf.label) == "● scf  running"
        scf.expand()
        await pilot.pause()

        # Pausing stops it reading; following again catches up.
        await pilot.press("f")
        with open(path, "a") as file:
            file.write("".join(lines[third + 1 :]))
        await pilot.pause(0.2)
        assert table.row_count == 3
        await pilot.press("f")
        await pilot.pause(0.2)
        assert table.row_count == 14
        assert app.sub_title == "H2O  hf/def2-svp  (converged)"
        scf = tree.root.children[0].children[2]
        assert scf.is_expanded and len(scf.children) == 14
        assert table.cursor_row == 13

    drive(path, scenario, follow=True, interval=0.02)


@pytest.mark.parametrize("name", NAMES)
def test_every_stream_opens(name):
    async def scenario(app, pilot):
        assert app.sub_title
        await pilot.press("d", "e", "c", "r")
        await pilot.pause()

    drive(stream(name), scenario, follow=False)


def test_command_says_when_textual_is_missing():
    script = (
        "import sys; sys.modules['textual'] = None\n"
        "from orbitall.delphi.log.reports import __main__ as cli\n"
        f"sys.exit(cli.main(['tui', {str(stream('failed'))!r}]))\n"
    )
    finished = subprocess.run(
        [sys.executable, "-c", script], capture_output=True, text=True
    )
    assert finished.returncode == 1
    assert "needs the textual package" in finished.stderr
    assert finished.stdout == ""
