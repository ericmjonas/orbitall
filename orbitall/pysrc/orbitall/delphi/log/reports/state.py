"""What a stream says happened, rebuilt from its events.

`Session.apply(event)` takes the events one at a time, in order, so the state
is right after every one of them: a live view shows a calculation that's still
running, and a report shows one that has finished, with the same code.

A `Session` is everything in one stream. It holds a `Run` for each
calculation, with its inputs, SCF steps, result and failure, and the tree of
spans with their timings.
"""

import dataclasses
from dataclasses import dataclass, field

from orbitall.delphi.log.records import GridBuilt, RunStart, ScfEnd, ScfStep, parse

# Keys every line has; the rest of a line is the event's own fields.
FIXED_KEYS = ("time", "level", "source", "run_id", "spans", "span_id", "event")
# Fields of span events that aren't the span's own.
SPAN_KEYS = ("span", "parent_id", "elapsed_ms")
# Fields of the `run` span that say what ran the calculation.
PROVENANCE = ("delphi_version", "stream_version", "host", "pid")

RUNNING = "running"
CONVERGED = "converged"
NOT_CONVERGED = "not converged"
FAILED = "failed"
FINISHED = "finished"  # ended without an SCF result or a failure
INCOMPLETE = "incomplete"  # the stream ended before the run did


def own_fields(event, also=()):
    """An event's own fields: everything but the fixed keys."""
    return {
        key: value
        for key, value in event.items()
        if key not in FIXED_KEYS and key not in also
    }


@dataclass
class Span:
    """A named, timed part of a calculation."""

    id: int
    name: str
    parent_id: int | None
    source: str
    level: str
    opened: str  # the time it opened
    fields: dict
    elapsed_ms: float | None = None  # None while it's open
    children: list["Span"] = field(default_factory=list)

    @property
    def open(self):
        return self.elapsed_ms is None

    def walk(self):
        """This span and every span inside it."""
        yield self
        for child in self.children:
            yield from child.walk()

    def find(self, name):
        """The first span with this name, here or inside, or None."""
        return next((span for span in self.walk() if span.name == name), None)


@dataclass
class Message:
    """An event that isn't one of the records or a span event."""

    time: str
    level: str
    source: str
    event: str
    fields: dict
    span_id: int | None = None


@dataclass
class Run:
    """One calculation."""

    run_id: str
    started: str = ""  # the time its span opened
    status: str = RUNNING
    provenance: dict = field(default_factory=dict)
    start: RunStart | None = None
    grid: GridBuilt | None = None  # only with a density functional
    steps: list[ScfStep] = field(default_factory=list)
    step_times: list[str] = field(default_factory=list)  # when each step's event came
    end: ScfEnd | None = None
    converged: bool | None = None
    error: str | None = None
    span: Span | None = None  # its `run` span, the root of its timings
    messages: list[Message] = field(default_factory=list)

    @property
    def ended(self):
        return self.status != RUNNING

    @property
    def elapsed_ms(self):
        return None if self.span is None else self.span.elapsed_ms


class Session:
    """Everything in one stream."""

    def __init__(self):
        self.runs = []  # in the order they started
        self.spans = []  # the spans that aren't inside another
        self.messages = []  # events outside any run
        self.span_index = {}
        self.run_index = {}
        self.events_seen = 0
        self.closed = False  # the stream has ended

    # Reading events.

    def apply(self, event):
        """Take in the stream's next event."""
        self.events_seen += 1
        name = event.get("event")
        run = self.run_for(event)
        if name == "span opened":
            self.open_span(event, run)
        elif name == "span closed":
            self.close_span(event, run)
        elif run is not None and name == RunStart.event:
            run.start = parse(RunStart, event) or run.start
        elif run is not None and name == GridBuilt.event:
            grid = parse(GridBuilt, event)
            if grid is None:
                self.add_message(event, run)
            else:
                run.grid = grid
        elif run is not None and name == ScfStep.event:
            step = parse(ScfStep, event)
            if step is not None:
                run.steps.append(step)
                run.step_times.append(event.get("time", ""))
        elif run is not None and name in (
            ScfEnd.converged_event,
            ScfEnd.not_converged_event,
        ):
            run.end = parse(ScfEnd, event) or run.end
            run.converged = name == ScfEnd.converged_event
        elif run is not None and name == "run failed":
            run.error = str(event.get("error", "unknown error"))
            self.add_message(event, run)
        else:
            self.add_message(event, run)

    def apply_all(self, events):
        for event in events:
            self.apply(event)
        return self

    def close(self):
        """Say that the stream has ended: a run still going is incomplete."""
        self.closed = True
        for run in self.runs:
            if run.status == RUNNING:
                run.status = INCOMPLETE
        return self

    def run_for(self, event):
        run_id = event.get("run_id")
        if run_id is None:
            return None
        run = self.run_index.get(run_id)
        if run is None:
            run = Run(run_id=run_id, started=event.get("time", ""))
            self.run_index[run_id] = run
            self.runs.append(run)
        return run

    def add_message(self, event, run):
        message = Message(
            time=event.get("time", ""),
            level=event.get("level", "info"),
            source=event.get("source", ""),
            event=str(event.get("event", "")),
            fields=own_fields(event),
            span_id=event.get("span_id"),
        )
        (self.messages if run is None else run.messages).append(message)

    def open_span(self, event, run):
        span = Span(
            id=event.get("span_id"),
            name=str(event.get("span", "")),
            parent_id=event.get("parent_id"),
            source=event.get("source", ""),
            level=event.get("level", "info"),
            opened=event.get("time", ""),
            fields=own_fields(event, SPAN_KEYS),
        )
        self.span_index[span.id] = span
        parent = self.span_index.get(span.parent_id)
        (self.spans if parent is None else parent.children).append(span)
        if run is not None and run.span is None and span.name == "run":
            run.span = span
            run.started = span.opened
            run.provenance = {
                key: span.fields[key] for key in PROVENANCE if key in span.fields
            }

    def close_span(self, event, run):
        span = self.span_index.get(event.get("span_id"))
        if span is None:
            # A stream that starts part-way through: there was no opening.
            self.open_span(event, run)
            span = self.span_index.get(event.get("span_id"))
        span.elapsed_ms = event.get("elapsed_ms", 0.0)
        span.fields.update(own_fields(event, SPAN_KEYS))
        if run is not None and span is run.span:
            if run.error is not None:
                run.status = FAILED
            elif run.converged is None:
                run.status = FINISHED
            else:
                run.status = CONVERGED if run.converged else NOT_CONVERGED

    # Saving and loading.

    def to_dict(self):
        """The whole state as JSON-ready dicts and lists."""
        runs = []
        for run in self.runs:
            saved = dataclasses.asdict(run)
            saved["span"] = None if run.span is None else run.span.id
            runs.append(saved)
        return {
            "events_seen": self.events_seen,
            "closed": self.closed,
            "runs": runs,
            "spans": [dataclasses.asdict(span) for span in self.spans],
            "messages": [dataclasses.asdict(message) for message in self.messages],
        }

    @classmethod
    def from_dict(cls, saved):
        """A state made by `to_dict`."""
        session = cls()
        session.events_seen = saved["events_seen"]
        session.closed = saved["closed"]

        def load_span(entry):
            children = [load_span(child) for child in entry["children"]]
            span = Span(**{**entry, "children": children})
            session.span_index[span.id] = span
            return span

        session.spans = [load_span(entry) for entry in saved["spans"]]
        session.messages = [Message(**entry) for entry in saved["messages"]]
        for entry in saved["runs"]:
            run = Run(
                **{
                    **entry,
                    "start": entry["start"] and RunStart(**entry["start"]),
                    "grid": entry.get("grid") and GridBuilt(**entry["grid"]),
                    "steps": [ScfStep(**step) for step in entry["steps"]],
                    "end": entry["end"] and ScfEnd(**entry["end"]),
                    "span": session.span_index.get(entry["span"]),
                    "messages": [Message(**message) for message in entry["messages"]],
                }
            )
            session.runs.append(run)
            session.run_index[run.run_id] = run
        return session

    def __eq__(self, other):
        return isinstance(other, Session) and self.to_dict() == other.to_dict()


def load(path):
    """The state of a finished stream file."""
    from orbitall.delphi.log.reports import source

    return Session().apply_all(source.read(path)).close()
