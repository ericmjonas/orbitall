"""Where a renderer's events come from: a stream file, finished or growing.

The file is the only interface between a calculation and its renderers, so a
renderer works the same on a calculation that's running, one that finished
last week, and one run by the `delphi` program.
"""

import json
import os
import time


def parse_line(line):
    """One line of a stream as an event dict, or None if it isn't one (a blank
    line, or one cut short by a crash)."""
    line = line.strip()
    if not line:
        return None
    try:
        event = json.loads(line)
    except ValueError:
        return None
    return event if isinstance(event, dict) and "event" in event else None


def lines(text_lines):
    """The events in an iterable of lines, such as an open file."""
    for line in text_lines:
        event = parse_line(line)
        if event is not None:
            yield event


def read(path):
    """The events in a stream file, as a list of dicts."""
    with open(path, encoding="utf-8") as file:
        return list(lines(file))


class Follower:
    """Reads a stream file as it grows.

    `poll()` returns the events written since the last call, without waiting.
    The file doesn't have to exist yet. A line still being written is left for
    the next call. If the file is replaced by a shorter one, reading starts
    again from its beginning.
    """

    def __init__(self, path):
        self.path = os.fspath(path)
        self.position = 0
        self.pending = b""

    def poll(self):
        try:
            size = os.path.getsize(self.path)
        except OSError:
            return []
        if size < self.position:
            self.position = 0
            self.pending = b""
        if size == self.position:
            return []
        with open(self.path, "rb") as file:
            file.seek(self.position)
            data = file.read()
        self.position += len(data)
        *complete, self.pending = (self.pending + data).split(b"\n")
        events = []
        for line in complete:
            event = parse_line(line.decode("utf-8", errors="replace"))
            if event is not None:
                events.append(event)
        return events


def follow(path, *, stop=None, interval=0.05):
    """Yield a stream file's events as they're written.

    `stop` is a function called between reads; when it returns true, the file
    is read once more and the generator ends. Without it, this never ends.
    """
    follower = Follower(path)
    while True:
        stopping = stop is not None and stop()
        events = follower.poll()
        yield from events
        if stopping:
            return
        if not events:
            time.sleep(interval)
