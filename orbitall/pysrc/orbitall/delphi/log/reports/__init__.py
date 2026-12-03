"""Renderers of Delphi's event stream.

Each one reads a stream file (see `orbitall.delphi.log`), finished or still
growing, and shows what the calculation did:

- `text`: console output, printed as events arrive
- `tui`: a terminal app
- `serve`: a web page that updates as the calculation runs
- `html`: a static HTML report

They share one reading of the stream: `source` yields the events, `state`
rebuilds what the calculation knows from them, and `sections` turns that into
the titled blocks every renderer draws. `load` gives you the state itself,
and `watching` prints a calculation as it runs.

From a shell: `python -m orbitall.delphi.log.reports --help`.
"""

from orbitall.delphi.log.reports.page import html_report as html
from orbitall.delphi.log.reports.state import Session, load
from orbitall.delphi.log.reports.web import serve
import contextlib
import os
import tempfile
import threading

from orbitall import native
from orbitall.delphi.log.reports.console import text


@contextlib.contextmanager
def watching(view="text", *, out=None):
    """Print what Delphi does inside the `with` block, as it happens.

        with reports.watching():
            result = delphi.hartree_fock(molecule, basis)

    The only view is "text", the console renderer, which prints to `out`
    (standard output by default). While it's on, Delphi's own lines on
    standard error are off.
    """
    if view != "text":
        raise ValueError(f'view {view!r}: watching() only has "text"')
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "watching.jsonl")
        sink = native.attach_file(path)
        previous = native.set_stderr("off")
        done = threading.Event()
        printer = threading.Thread(
            target=text,
            args=(path,),
            kwargs={"follow": True, "out": out, "stop": done.is_set},
        )
        printer.start()
        try:
            yield
        finally:
            native.detach(sink)
            native.set_stderr(previous)
            done.set()
            printer.join()


def tui(path, *, follow=True):
    """Open the terminal app on a stream file. Returns when it's closed.
    Needs the `textual` package."""
    try:
        from orbitall.delphi.log.reports import terminal
    except ModuleNotFoundError as error:
        if (error.name or "").split(".")[0] != "textual":
            raise
        raise ModuleNotFoundError(
            "the terminal app needs the textual package: "
            "micromamba install textual, or pip install 'orbitall[tui]'",
            name="textual",
        ) from error
    terminal.tui(path, follow=follow)


__all__ = ["Session", "html", "load", "serve", "text", "tui", "watching"]
