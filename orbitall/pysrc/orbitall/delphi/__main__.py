"""Run a Delphi calculation and watch it: `python -m orbitall.delphi --help`.

It does what the `delphi` program does with a YAML input file: writes the
result (`.json`) and the event stream (`.jsonl`). While the calculation runs,
it shows the stream with one of the renderers in `orbitall.delphi.log.reports`.
The default is console text on standard output.

Exit status, as for the `delphi` program: 0 if the calculation converged, 1
for an error, 2 if it ran but didn't converge.
"""

import argparse
import os
import sys
import threading

from orbitall import native
from orbitall.delphi.log import reports


def parser():
    top = argparse.ArgumentParser(
        prog="python -m orbitall.delphi",
        description="Run the calculation a YAML file describes, and watch it.",
    )
    top.add_argument("input", help="the YAML input file")
    top.add_argument(
        "--view",
        choices=["text", "tui", "web", "none"],
        default="text",
        help="how to show the calculation as it runs: console text on standard "
        "output (the default), the terminal app, a live web page, or nothing",
    )
    top.add_argument(
        "--report",
        nargs="?",
        const="",
        metavar="FILE",
        help="afterwards, write a static HTML report (default: next to the stream)",
    )
    return top


class Calculation(threading.Thread):
    """Runs the input file in the background. Rust does the work without
    holding Python's lock, so a view can draw while it runs."""

    def __init__(self, input_path):
        super().__init__(daemon=True)
        self.input_path = input_path
        self.result = None
        self.error = None
        self.done = threading.Event()

    def run(self):
        try:
            self.result = native.run_yaml(self.input_path)
        except Exception as error:
            self.error = error
        finally:
            self.done.set()


def main(arguments=None):
    options = parser().parse_args(arguments)
    try:
        _, stream = native.yaml_paths(options.input)
    except (OSError, ValueError) as error:
        print(f"delphi: {error}", file=sys.stderr)
        return 1
    # The view follows the stream file, so start from an empty one.
    with open(stream, "w"):
        pass
    # A view replaces Delphi's own lines on standard error.
    native.set_stderr("text" if options.view in ("none", "web") else "off")

    calculation = Calculation(options.input)
    server = None
    if options.view == "web":
        server = reports.serve(stream)
        print(f"watch it at {server.url}", file=sys.stderr, flush=True)
    calculation.start()
    try:
        if options.view == "text":
            reports.text(stream, follow=True, stop=calculation.done.is_set)
        elif options.view == "tui":
            reports.tui(stream)
            if not calculation.done.is_set():
                print("the calculation is still running...", file=sys.stderr)
        calculation.join()
        if server is not None:
            print("finished; Ctrl-C stops the web page", file=sys.stderr, flush=True)
            server.wait()
    except KeyboardInterrupt:
        if server is not None:
            server.close()
        if not calculation.done.is_set():
            return 130

    if options.report is not None:
        written = reports.html(stream, options.report or None)
        print(f"wrote {written}", file=sys.stderr)
    if calculation.error is not None:
        print(f"delphi: {calculation.error}", file=sys.stderr)
        return 1
    return 0 if calculation.result["converged"] else 2


if __name__ == "__main__":
    sys.exit(main())
