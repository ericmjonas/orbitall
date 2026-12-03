"""Delphi's event stream.

Every step of a Delphi calculation emits events: structured records such as
`scf step`, with fields such as `energy`. Rust code emits them with `tracing`,
and Python code with structlog. They all go to one writer, in Rust, which writes
each as one line of JSON:

    {"time": "...", "level": "info", "source": "rust", "run_id": "...",
     "spans": ["run", "scf"], "event": "scf step", "iteration": 7, ...}

A span is a named, timed part of a calculation. When one closes, the stream
gets a `span closed` event with the span's name and `elapsed_ms`.

Where the stream goes:

- Into a file, for one calculation: `run(log="water.jsonl")`, or the `log` or
  `output` entry of the config given to `orbitall.delphi.run`.
- Into a file, for everything from now on: `to_file("session.jsonl")`.
- Into memory, for tests: `with capture() as events: ...`.
- To standard error: readable lines if a file is attached, or else the JSON
  lines themselves, so nothing is lost. `stderr()` changes this.

Nothing goes to standard output. `read` loads a stream file into pandas.

Your own code can add events to the stream with `get_logger()`, or by adding
`to_stream` as the last processor of your own structlog configuration.
"""

import contextlib
import json
import logging
from pathlib import Path

import numpy as np
import structlog

from orbitall import native


def jsonable(value):
    """Turn a value JSON can't write into one it can."""
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, np.generic):
        return value.item()
    if isinstance(value, Path):
        return str(value)
    return repr(value)


def to_stream(logger, method_name, event_dict):
    """structlog processor: give the event to Delphi's writer.

    Put it last. It stops structlog from printing the event, because the
    stream has it.
    """
    fields = dict(event_dict)
    event = str(fields.pop("event", ""))
    native.emit(method_name, event, json.dumps(fields, default=jsonable))
    raise structlog.DropEvent


class Nowhere:
    """The logger structlog would print to. `to_stream` drops every event
    before it gets here."""


def get_logger():
    """Return a structlog logger that writes to Delphi's stream.

    It has its own processors, so it works the same whatever else has
    configured structlog. Context bound with `structlog.contextvars` is added
    to its events.
    """
    return structlog.wrap_logger(
        Nowhere(),
        processors=[structlog.contextvars.merge_contextvars, to_stream],
        wrapper_class=structlog.make_filtering_bound_logger(logging.DEBUG),
    )


@contextlib.contextmanager
def span(name, *, level="info", **fields):
    """A named, timed part of a calculation.

    Events inside it, from Python or Rust, list it in their `spans`. When it
    closes, the stream gets `span closed` with its fields and `elapsed_ms`.
    """
    with native.Span(name, json.dumps(fields, default=jsonable), level):
        yield


@contextlib.contextmanager
def run(log=None):
    """One calculation: a `run` span with a new id, which it yields.

    Every event inside it has that `run_id`. If `log` is a path, the
    calculation's events are written there too, replacing what's in it. An
    exception that leaves it is recorded as a `run failed` event.
    """
    calculation = native.Span.run(None if log is None else str(log))
    with calculation:
        try:
            yield calculation.run_id
        except Exception as error:
            get_logger().error("run failed", error=str(error))
            raise


file_sink = None


def to_file(path):
    """Write the whole stream to `path` from now on, replacing what's in it.

    Only one such file at a time: this stops writing to the previous one.
    `to_file(None)` stops.
    """
    global file_sink
    if file_sink is not None:
        native.detach(file_sink)
        file_sink = None
    if path is not None:
        file_sink = native.attach_file(str(path))


def stderr(mode):
    """Choose what standard error shows.

    "auto" (the default): readable lines if a file is attached, or else the
    JSON lines. "text": readable lines. "json": JSON lines. "off": nothing.
    Standard error only shows info and above; files and captures get debug
    events too. Returns the mode it replaces.
    """
    return native.set_stderr(mode)


@contextlib.contextmanager
def capture():
    """Collect the stream's events in a list of dicts, filled in at the end of
    the `with` block."""
    events = []
    sink = native.start_capture()
    try:
        yield events
    finally:
        events.extend(json.loads(line) for line in native.finish_capture(sink))


def read(path):
    """Load a stream file into a pandas DataFrame, one row per event.

    Columns are the union of all the events' fields; an event without a field
    has NaN there. `time` is a pandas timestamp.
    """
    import pandas as pd

    with open(path) as file:
        events = [json.loads(line) for line in file if line.strip()]
    table = pd.DataFrame(events)
    if "time" in table:
        table["time"] = pd.to_datetime(table["time"])
    return table
