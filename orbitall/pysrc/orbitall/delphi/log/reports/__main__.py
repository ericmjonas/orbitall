"""Show a Delphi stream file: `python -m orbitall.delphi.log.reports --help`."""

import argparse
import sys
from pathlib import Path

from orbitall.delphi.log import reports
from orbitall.delphi.log.reports import source


class NotAStream(Exception):
    pass


def check_has_events(path):
    """Refuse a finished file with no events in it, such as a calculation's
    result (`.json`) given in place of its stream (`.jsonl`). Otherwise the
    report would be an empty page, with nothing to say why."""
    if source.read(path):
        return
    message = f"{path} has no Delphi events in it, so there is nothing to show."
    stream = Path(path).with_suffix(".jsonl")
    if Path(path).suffix == ".json" and stream.exists():
        message += f" It looks like a result file; its stream is {stream}"
    else:
        message += (
            " A stream file has one JSON event per line and usually ends in .jsonl"
        )
    raise NotAStream(message)


def parser():
    top = argparse.ArgumentParser(
        prog="python -m orbitall.delphi.log.reports",
        description="Show a Delphi event stream file (.jsonl).",
    )
    commands = top.add_subparsers(dest="command", required=True)

    text = commands.add_parser("text", help="print it as console text")
    text.add_argument("stream", help="the stream file")
    text.add_argument(
        "-f",
        "--follow",
        action="store_true",
        help="keep printing as the file grows, until its runs have ended",
    )

    page = commands.add_parser("html", help="write it as a static HTML report")
    page.add_argument("stream", help="the stream file")
    page.add_argument(
        "-o", "--output", help="the report file (default: the stream's name with .html)"
    )

    web = commands.add_parser("web", help="serve it as a web page that updates live")
    web.add_argument("stream", help="the stream file; it doesn't have to exist yet")
    web.add_argument("--port", type=int, default=0, help="default: a free port")
    web.add_argument("--open", action="store_true", help="open it in a browser")

    tui = commands.add_parser("tui", help="browse it in a terminal app")
    tui.add_argument("stream", help="the stream file; it doesn't have to exist yet")
    return top


def main(arguments=None):
    options = parser().parse_args(arguments)
    try:
        if options.command == "text":
            if not options.follow:
                check_has_events(options.stream)
            reports.text(options.stream, follow=options.follow)
        elif options.command == "html":
            check_has_events(options.stream)
            written = reports.html(options.stream, options.output)
            print(f"wrote {written}", file=sys.stderr)
        elif options.command == "tui":
            reports.tui(options.stream)
        elif options.command == "web":
            server = reports.serve(options.stream, port=options.port)
            print(
                f"serving {server.url}  (Ctrl-C stops it)", file=sys.stderr, flush=True
            )
            if options.open:
                import webbrowser

                webbrowser.open(server.url)
            server.wait()
    except ModuleNotFoundError as error:
        if (error.name or "").split(".")[0] != "textual":
            raise
        print(error.msg, file=sys.stderr)
        return 1
    except NotAStream as error:
        print(error, file=sys.stderr)
        return 1
    except FileNotFoundError as error:
        print(f"can't read {error.filename}: no such file", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
    return 0


if __name__ == "__main__":
    sys.exit(main())
