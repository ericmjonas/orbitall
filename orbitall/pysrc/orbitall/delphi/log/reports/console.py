"""The console renderer: plain text, printed as the calculation runs.

It writes what a quantum chemistry program traditionally prints: the input,
each step as it's done, a row for each SCF step, the energies and the
timings. It only ever adds text, with no cursor movement, so it reads the same
on a terminal, in a file and through a pipe.

Each time the state changes the whole document is drawn again and only its new
text is printed. A section that could still change waits until it can't. Two
kinds of block are drawn as they grow: a step that has started prints
`Electron repulsion integrals ...` and, when it's done, ` done (6.25 s)` on
the same line; and the SCF table gets a row for each step.
"""

import sys
import time

from orbitall.delphi.log.reports import sections as report
from orbitall.delphi.log.reports import source, state

WIDTH = 78
RULE = " " + "=" * (WIDTH - 1)
LABEL_WIDTH = 24


def fields_lines(block):
    # The same column everywhere, so a list that's still growing lines up.
    width = max([LABEL_WIDTH] + [len(label) + 2 for label, _ in block.items])
    return [f"   {label:<{width}}{value}" for label, value in block.items]


def progress_lines(block):
    """One line for each step. The last is left unfinished if it's running."""
    return [
        f"   {label} ..." + ("" if took is None else f" done ({took})")
        for label, took in block.items
    ]


def table_lines(block):
    widths = [
        max([len(column)] + [len(row[index]) for row in block.rows])
        for index, column in enumerate(block.columns)
    ]

    def line(cells):
        parts = [
            cell.rjust(width) if numeric else cell.ljust(width)
            for cell, width, numeric in zip(cells, widths, block.numeric)
        ]
        return ("   " + "   ".join(parts)).rstrip()

    return [line(block.columns)] + [line(row) for row in block.rows]


def tree_lines(block):
    rows = []

    def visit(node, depth):
        if node.minor:
            return
        rows.append(("  " * depth + node.label, node.value))
        for child in node.children:
            visit(child, depth + 1)

    for node in block.nodes:
        visit(node, 0)
    width = max((len(label) for label, _ in rows), default=0) + 3
    return [f"   {label:<{width}}{value:>12}" for label, value in rows]


def messages_lines(block):
    return [f"   {item.time}  {item.level:<7}  {item.text}" for item in block.items]


def block_lines(block):
    if isinstance(block, report.Fields):
        return fields_lines(block)
    if isinstance(block, report.Progress):
        return progress_lines(block)
    if isinstance(block, report.Table):
        return table_lines(block)
    if isinstance(block, report.Tree):
        return tree_lines(block)
    if isinstance(block, report.Messages):
        return messages_lines(block)
    return []  # a chart: text has its table instead


def section_lines(section):
    lines = ["", " " + section.title.upper()]
    for block in section.blocks:
        lines += block_lines(block)
    return lines


def group_lines(group):
    """A group's lines so far, whether it has all been drawn, and whether the
    last line is unfinished: a step that's still running."""
    if group.run is None:
        lines = []
    else:
        version = group.run.provenance.get("delphi_version", "")
        banner = f"D E L P H I   {version}".strip()
        lines = ["", RULE, banner.center(WIDTH).rstrip(), RULE]
    for section in group.sections:
        if section.settled:
            lines += section_lines(section)
            continue
        # Not settled: draw the blocks that only ever get added to, as far as
        # they've got.
        growing = (report.Progress, report.Table)
        if not section.blocks or not isinstance(section.blocks[0], growing):
            return lines, False, False
        lines += ["", " " + section.title.upper()]
        for block in section.blocks:
            if isinstance(block, report.Progress):
                lines += progress_lines(block)
                if block.items and block.items[-1][1] is None:
                    return lines, False, True
            elif isinstance(block, report.Table):
                lines += table_lines(block)
                return lines, False, False
            else:
                break
        return lines, False, False
    return lines, True, False


def document(session):
    """The text for a stream's state. It ends without a newline when its last
    line is a step that's still running."""
    lines = []
    unfinished = False
    for group in report.build(session):
        drawn, complete, unfinished = group_lines(group)
        lines += drawn
        if not complete:
            break
    if not lines:
        return ""
    return "\n".join(lines) + ("" if unfinished else "\n")


def render(session):
    """The text for a stream's state, as a list of lines."""
    return document(session).splitlines()


class Printer:
    """Prints the document's new text each time the state changes."""

    def __init__(self, out=None):
        self.out = sys.stdout if out is None else out
        self.printed = ""

    def update(self, session):
        text = document(session)
        if text.startswith(self.printed):
            self.out.write(text[len(self.printed) :])
        else:
            # What's printed can't be taken back; carry on from a new line.
            shared = len(self.printed.splitlines())
            self.out.write("\n" + "\n".join(text.splitlines()[shared:]) + "\n")
        self.printed = text
        self.out.flush()


def all_ended(session):
    return bool(session.runs) and all(run.ended for run in session.runs)


def text(path, *, follow=False, out=None, stop=None, quiet=1.0):
    """Print a stream file as console text, and return its state.

    With `follow`, keep printing as the file grows. It stops when `stop()`
    returns true or, if no `stop` is given, when every run in the file has
    ended and nothing new has arrived for `quiet` seconds.
    """
    session = state.Session()
    printer = Printer(out)
    if not follow:
        session.apply_all(source.read(path))
    else:
        follower = source.Follower(path)
        last_news = time.monotonic()
        while True:
            stopping = stop is not None and stop()
            events = follower.poll()
            if events:
                session.apply_all(events)
                printer.update(session)
                last_news = time.monotonic()
            if stopping:
                break
            if stop is None and all_ended(session):
                if time.monotonic() - last_news > quiet:
                    break
            if not events:
                time.sleep(0.05)
    session.close()
    printer.update(session)
    return session
