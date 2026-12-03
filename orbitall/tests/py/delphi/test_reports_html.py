"""The HTML renderer: the page, its parts, its figures and the static report."""

import html
import json
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

from orbitall import delphi
from orbitall.delphi.log import reports
from orbitall.delphi.log.reports import fmt, page, sections, source, state

STREAMS = Path(__file__).parent / "streams"
NAMES = sorted(path.stem for path in STREAMS.glob("*.jsonl"))
VOID = {"meta", "link", "br", "hr", "img", "input"}


def stream(name):
    return STREAMS / f"{name}.jsonl"


class Checker(HTMLParser):
    """Checks that tags are closed in order, and collects ids, text and links."""

    def __init__(self):
        super().__init__()
        self.open_tags = []
        self.ids = []
        self.links = []
        self.text = []
        self.figures = []

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if tag not in VOID:
            self.open_tags.append(tag)
        if "id" in attributes:
            self.ids.append(attributes["id"])
        for key in ("src", "href"):
            if key in attributes:
                self.links.append(attributes[key])
        if "data-figure" in attributes:
            self.figures.append(json.loads(attributes["data-figure"]))

    def handle_endtag(self, tag):
        assert self.open_tags and self.open_tags[-1] == tag, (tag, self.open_tags[-3:])
        self.open_tags.pop()

    def handle_data(self, data):
        if self.open_tags and self.open_tags[-1] not in ("script", "style"):
            self.text.append(data)


def check(document):
    checker = Checker()
    checker.feed(document)
    checker.close()
    assert checker.open_tags == []
    assert len(set(checker.ids)) == len(checker.ids)
    return checker


@pytest.mark.parametrize("name", NAMES)
def test_the_page_is_well_formed_and_has_every_section(name):
    session = state.load(stream(name))
    checked = check(page.page(session, source_name=f"{name}.jsonl"))
    expected = ["report"]
    for group in sections.build(session):
        expected.append(f"{group.key}-head")
        expected += [f"{group.key}-{section.key}" for section in group.sections]
    assert checked.ids == expected
    # The page's only outside file is the pinned plotly.js.
    assert checked.links == [
        "https://cdn.jsdelivr.net/npm/plotly.js-dist-min@4.3.1/plotly.min.js"
    ]
    assert "EventSource" not in page.page(session)


def test_the_page_shows_the_runs_values():
    session = state.load(stream("water-loop"))
    run = session.runs[0]
    document = page.page(session, source_name="water-loop.jsonl")
    text = " ".join(check(document).text)
    assert fmt.energy(run.end.energy) + " Eh" in text
    assert "converged after 14 steps" in text
    assert "H2O  hf/def2-svp" in text
    assert "water-loop.jsonl" in text
    assert '<span class="status converged">converged</span>' in document
    assert document.count("<tr>") == 1 + len(run.steps) + 1 + len(
        run.end.orbital_energies
    )
    assert "<title>Delphi: H2O hf/def2-svp</title>" in document


def test_the_same_plotly_build_as_the_project_log():
    quarto = (Path(__file__).parents[4] / "log" / "_quarto.yml").read_text()
    assert page.PLOTLY in quarto


def test_step_timings_are_a_stacked_bar_chart():
    session = state.load(stream("h2-b3lyp"))
    figures = check(page.page(session)).figures
    [stacked] = [f for f in figures if f["layout"].get("barmode") == "stack"]
    assert [trace["name"] for trace in stacked["data"]] == [
        "Coulomb and exchange",
        "Functional",
        "DIIS",
        "Eigenproblem",
        "Other",
    ]
    assert all(trace["type"] == "bar" for trace in stacked["data"])
    assert stacked["data"][-1]["meta"] == {"color": "muted"}
    assert all("meta" not in trace for trace in stacked["data"][:-1])
    assert stacked["layout"]["yaxis"]["title"]["text"] == "Time (s)"
    assert stacked["layout"]["showlegend"] is True
    steps = len(session.runs[0].steps)
    assert all(len(trace["y"]) == steps for trace in stacked["data"])


def test_the_page_is_always_light():
    text = page.page(state.load(stream("h2-b3lyp")))
    assert "color-scheme: light;" in text
    assert "prefers-color-scheme" not in text
    # A colour for each series the stacked chart can have, besides "Other".
    for slot in (1, 2, 3, 4):
        assert f"--series-{slot}:" in text


def test_figures_hold_the_runs_numbers():
    session = state.load(stream("water-loop"))
    run = session.runs[0]
    convergence, timings = check(page.page(session)).figures
    change, error = convergence["data"]
    assert change["x"] == [step.iteration for step in run.steps]
    assert change["y"] == [abs(step.energy_change) for step in run.steps]
    assert error["y"] == [step.error for step in run.steps]
    assert [trace["name"] for trace in convergence["data"]] == [
        "Energy change (Eh)",
        "Error",
    ]
    assert convergence["layout"]["yaxis"]["type"] == "log"
    assert convergence["layout"]["showlegend"] is True
    assert convergence["layout"]["xaxis"]["title"]["text"] == "SCF step"
    [bars] = timings["data"]
    assert bars["type"] == "bar"
    assert bars["x"] == ["integrals", "guess", "scf"]
    assert bars["y"] == [child.elapsed_ms for child in run.span.children]
    assert timings["layout"]["showlegend"] is False
    # One y axis each, and no colours: the page's script adds its own.
    assert not any("yaxis2" in figure["layout"] for figure in (convergence, timings))
    assert "color" not in json.dumps([convergence, timings])


def test_text_from_the_stream_is_escaped():
    session = state.Session()
    session.apply(
        {
            "time": "2026-12-03T10:00:00.000000Z",
            "level": "warning",
            "source": "python",
            "spans": [],
            "event": "<script>alert(1)</script>",
            "note": 'a "quoted" <b>value</b> & more',
        }
    )
    document = page.page(session.close())
    assert "<script>alert(1)</script>" not in document
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in document
    check(document)


def test_trees_can_be_opened_and_closed():
    document = page.page(state.load(stream("water-loop")))
    assert '<details data-key="/run" open>' in document
    # The SCF steps are details: closed until asked for.
    assert '<details data-key="/run/scf">' in document
    assert document.count('class="leaf minor"') == 14


@pytest.mark.parametrize("name", NAMES)
def test_every_prefix_of_a_stream_gives_a_page(name):
    session = state.Session()
    for event in source.read(stream(name)):
        session.apply(event)
        pieces = page.parts(session)
        assert len({part_id for part_id, _ in pieces}) == len(pieces)
    check(page.page(session, live=True))


def test_a_live_page_asks_for_updates():
    session = state.Session().apply_all(source.read(stream("cut-off")))
    document = page.page(session, live=True)
    assert "EventSource" in document
    assert 'id="live-status"' in document
    assert '<span class="status running">running</span>' in document


def test_html_writes_a_report_file(water, water_basis, tmp_path):
    path = tmp_path / "water.jsonl"
    result = delphi.hartree_fock(water, water_basis, log=path)
    written = reports.html(path)
    assert written == str(tmp_path / "water.html")
    document = (tmp_path / "water.html").read_text()
    assert fmt.energy(result.energy) in document
    check(document)
    assert reports.html(path, tmp_path / "other.html") == tmp_path / "other.html"


def test_command_writes_a_report(tmp_path):
    out = tmp_path / "report.html"
    finished = subprocess.run(
        [
            sys.executable,
            "-m",
            "orbitall.delphi.log.reports",
            "html",
            str(stream("session")),
            "-o",
            str(out),
        ],
        capture_output=True,
        text=True,
    )
    assert finished.returncode == 0, finished.stderr
    assert finished.stdout == ""
    assert str(out) in finished.stderr
    checked = check(out.read_text())
    assert "run2-result" in checked.ids and "other-other" in checked.ids
    figures = re.findall(r'data-figure="([^"]+)"', out.read_text())
    assert all(json.loads(html.unescape(figure))["data"] for figure in figures)
