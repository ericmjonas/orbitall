"""Find Organic Syntheses procedures through Crossref's records of them.

Run it from reorgo/, in the project's env:

    python scripts/orgsyn.py search "swern oxidation"       # search procedure titles
    python scripts/orgsyn.py search "cyclohexanone oxime" --rows 20
    python scripts/orgsyn.py info 10.15227/orgsyn.063.0066  # one procedure's record

Crossref indexes every Organic Syntheses procedure (DOI prefix 10.15227), with
its title, year, volume and pages, but not its text. Procedure titles usually
name the product, so search by compound or reaction name. Crossref's ranking
is loose: try several queries.

This never touches orgsyn.org itself. Its robots.txt disallows AI agents and
crawlers, and it blocks automated downloads, so a person has to read the
procedures there, in a browser.
"""

import argparse
import fcntl
import html
import json
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

CROSSREF = "https://api.crossref.org/works"
PREFIX = "10.15227"
# A generic client name: Crossref asks automated clients to identify themselves.
USER_AGENT = "reaction-source-checker/0.1"


# Crossref lets anonymous clients make one request at a time, five a second.
# Every run of this script, including ones running at the same time, takes
# this lock for each request, and waits a little after it.
LOCK = Path(tempfile.gettempdir()) / "orgsyn-crossref.lock"
PAUSE = 0.25
RETRIES = 8


def get_json(url):
    """Fetch JSON from Crossref, one request at a time, retrying when it's busy."""
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    wait = 2.0
    for attempt in range(RETRIES):
        with open(LOCK, "a") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                with urllib.request.urlopen(request, timeout=30) as response:
                    data = json.load(response)
                time.sleep(PAUSE)
                return data
            except urllib.error.HTTPError as error:
                if error.code not in (429, 503) or attempt == RETRIES - 1:
                    raise
                retry_after = error.headers.get("Retry-After", "")
                delay = float(retry_after) if retry_after.isdigit() else wait
                time.sleep(delay)
                wait = min(wait * 2, 60)
    raise RuntimeError("unreachable")


def crossref_record(doi):
    """Return Crossref's record for a DOI, or None if Crossref doesn't have it."""
    try:
        return get_json(f"{CROSSREF}/{urllib.parse.quote(doi)}")["message"]
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        raise


def summary(record):
    """Return the parts of a Crossref record we use, as a flat dict."""
    issued = (record.get("issued") or {}).get("date-parts") or [[None]]
    return {
        "doi": record["DOI"].lower(),
        # Some titles come HTML-escaped twice, such as "&amp;#916;" for Δ.
        "title": " ".join(
            html.unescape(
                html.unescape((record.get("title") or ["(no title)"])[0])
            ).split()
        ),
        "journal": html.unescape((record.get("container-title") or [""])[0]),
        "year": issued[0][0],
        "volume": record.get("volume"),
        "pages": record.get("page"),
    }


def citation(info):
    """Format a summary as "Org. Synth. 1985, 63, 66" style text."""
    journal = (
        "Org. Synth." if info["journal"] == "Organic Syntheses" else info["journal"]
    )
    first_page = (info["pages"] or "").split("-")[0]
    parts = [p for p in (str(info["year"] or ""), info["volume"], first_page) if p]
    return f"{journal} {', '.join(parts)}"


def search(query, rows):
    params = urllib.parse.urlencode(
        {
            "query.bibliographic": query,
            "filter": f"prefix:{PREFIX}",
            "rows": rows,
            "select": "DOI,title,container-title,issued,volume,page",
        }
    )
    items = get_json(f"{CROSSREF}?{params}")["message"]["items"]
    for item in items:
        info = summary(item)
        print(f"{info['doi']} | {citation(info)} | {info['title']}")
    if not items:
        print("no matches")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    commands = parser.add_subparsers(dest="command", required=True)
    find = commands.add_parser("search", help="search procedure titles")
    find.add_argument("query")
    find.add_argument("--rows", type=int, default=10)
    commands.add_parser("info", help="show a DOI's record").add_argument("doi")
    args = parser.parse_args()

    if args.command == "search":
        search(args.query, args.rows)
    else:
        record = crossref_record(args.doi)
        if record is None:
            sys.exit(f"Crossref has no record of {args.doi}")
        info = summary(record)
        print(f"{citation(info)}\n{info['title']}\nhttps://doi.org/{info['doi']}")


if __name__ == "__main__":
    main()
