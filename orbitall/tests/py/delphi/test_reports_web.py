"""The live web page's server."""

import http.client
import json
import signal
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

import pytest

from orbitall.delphi.log import reports
from orbitall.delphi.log.reports import page, source, state, web

STREAMS = Path(__file__).parent / "streams"


def stream(name):
    return STREAMS / f"{name}.jsonl"


def get(url):
    with urllib.request.urlopen(url, timeout=10) as response:
        return response.read().decode("utf-8")


class Updates:
    """The updates a browser would get from the server's /events."""

    def __init__(self, url):
        address = urlparse(url)
        self.connection = http.client.HTTPConnection(
            address.hostname, address.port, timeout=10
        )
        self.connection.request("GET", "/events")
        self.response = self.connection.getresponse()
        assert self.response.status == 200
        assert self.response.getheader("Content-Type") == "text/event-stream"

    def next(self):
        while True:
            line = self.response.readline().decode("utf-8")
            assert line, "the server closed the connection"
            if line.startswith("data: "):
                return json.loads(line[len("data: ") :])

    def close(self):
        self.connection.close()


def test_the_server_serves_the_page_the_state_and_the_stream():
    with reports.serve(stream("water-loop")) as server:
        assert server.url.startswith("http://127.0.0.1:")
        document = get(server.url)
        assert "EventSource" in document and 'id="run1-result"' in document
        assert "converged after 14 steps" in document
        saved = json.loads(get(server.url + "state.json"))
        loaded = state.Session.from_dict(saved)
        assert loaded == state.Session().apply_all(source.read(stream("water-loop")))
        assert get(server.url + "stream.jsonl") == stream("water-loop").read_text()
        with pytest.raises(urllib.error.HTTPError) as missing:
            get(server.url + "nothing")
        assert missing.value.code == 404


def test_a_browser_gets_the_whole_page_then_only_what_changes(tmp_path):
    lines = stream("h2-driver").read_text().splitlines(keepends=True)
    first_step = next(i for i, line in enumerate(lines) if '"scf step"' in line)
    path = tmp_path / "growing.jsonl"
    path.write_text("".join(lines[: first_step + 1]))

    with reports.serve(path, interval=0.01) as server:
        updates = Updates(server.url)
        whole = updates.next()
        # Connecting late: everything so far arrives at once.
        assert whole["order"][:3] == ["run1-head", "run1-run", "run1-input"]
        assert set(whole["html"]) == set(whole["order"])
        assert "running" in whole["html"]["run1-head"]
        assert whole["title"] == "Delphi: H2 hf/def2-svp"

        # One more step: only the parts that show it are sent again.
        second_step = next(
            i for i, line in enumerate(lines) if i > first_step and '"scf step"' in line
        )
        with open(path, "a") as file:
            file.write("".join(lines[first_step + 1 : second_step + 1]))
        update = updates.next()
        assert update["version"] > whole["version"]
        assert "run1-scf" in update["html"]
        assert "run1-input" not in update["html"] and "run1-run" not in update["html"]
        assert update["html"]["run1-scf"].count("<tr>") == 3

        # The rest of the run: the result appears, and the status changes.
        with open(path, "a") as file:
            file.write("".join(lines[second_step + 1 :]))
        seen = {}
        while "converged" not in seen.get("run1-head", ""):
            update = updates.next()
            seen.update(update["html"])
        assert "run1-result" in update["order"] and "run1-orbitals" in update["order"]
        assert "run1-result" in seen
        updates.close()

        # The page a new browser loads now is the finished one.
        expected = page.parts(state.Session().apply_all(source.read(path)))
        assert server.live.update(0)["html"] == dict(expected)


def test_the_file_can_appear_after_the_server_starts(tmp_path):
    path = tmp_path / "later.jsonl"
    with reports.serve(path, interval=0.01) as server:
        assert 'id="report"></div>' in get(server.url)
        with pytest.raises(urllib.error.HTTPError):
            get(server.url + "stream.jsonl")
        updates = Updates(server.url)
        assert updates.next()["order"] == []
        path.write_text(stream("failed").read_text())
        update = updates.next()
        assert "failed" in update["html"]["run1-head"]
        updates.close()


def test_live_only_reports_real_changes(tmp_path):
    path = tmp_path / "stream.jsonl"
    path.write_text(stream("h2-driver").read_text())
    live = web.Live(path)
    version = live.version
    assert not live.refresh()
    assert live.version == version
    assert not live.wait(version, timeout=0.01)
    assert live.update(version)["html"] == {}


def test_command_serves_until_interrupted():
    process = subprocess.Popen(
        [
            sys.executable,
            "-m",
            "orbitall.delphi.log.reports",
            "web",
            str(stream("failed")),
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        line = process.stderr.readline()
        url = line.split()[1]
        assert "FAILED" in get(url)
    finally:
        process.send_signal(signal.SIGINT)
        out, _ = process.communicate(timeout=10)
    assert out == ""
    assert process.returncode == 0
