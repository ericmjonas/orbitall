"""Check the examples' sources, and report how many examples have one.

Run it from this folder, in the project's env:

    python check_sources.py              # check the DOIs, then report
    python check_sources.py --refresh    # look every DOI up again

It looks up each DOI in the examples' `sources` on Crossref, and saves what it
finds in sources-crossref.json: each DOI's title, journal, year, volume and
pages. compile_reactions.py reads that file to show the titles, so it doesn't
need the network. A DOI that Crossref doesn't know is a problem: it may be made
up. It exits with status 1 if there are problems.

It can't check that a source's conditions match its example. Only reading the
source can, and each source's `read` field says whether someone did.
"""

import argparse
import json
import sys
from pathlib import Path

from check_reactions import load_reactions
from orgsyn import citation, crossref_record, summary

HERE = Path(__file__).resolve().parent
CACHE = HERE / "sources-crossref.json"


def load_cache():
    if CACHE.exists():
        return json.loads(CACHE.read_text(encoding="utf-8"))
    return {}


def save_cache(cache):
    text = json.dumps(dict(sorted(cache.items())), indent=2, ensure_ascii=False)
    CACHE.write_text(text + "\n", encoding="utf-8")


def all_sources(reactions):
    """Yield (reaction id, example number, source) for every source."""
    for reaction in reactions:
        for number, example in enumerate(reaction["examples"]):
            for source in example.get("sources") or []:
                yield reaction["id"], number, source


def look_up(dois, cache, refresh):
    """Add each DOI's Crossref record to the cache: a summary, or None."""
    for doi in sorted(dois):
        if doi in cache and not refresh:
            continue
        record = crossref_record(doi)
        cache[doi] = summary(record) if record else None
        print(f"looked up {doi}: {'found' if record else 'NOT FOUND'}")


def report(reactions):
    examples = [e for r in reactions for e in r["examples"]]
    sourced = [e for e in examples if e.get("sources")]
    read = [e for e in sourced if any(s["read"] for s in e["sources"])]
    by_match = {}
    for example in sourced:
        best = min(
            (s["match"] for s in example["sources"]),
            key=["exact", "close", "analogous"].index,
        )
        by_match[best] = by_match.get(best, 0) + 1
    unsourced = [
        r["id"] for r in reactions if not any(e.get("sources") for e in r["examples"])
    ]
    lines = [
        (
            f"{len(sourced)} of {len(examples)} examples have a source; "
            f"{len(read)} have one that was read."
        ),
        "Best match per sourced example: "
        + ", ".join(
            f"{k} {by_match.get(k, 0)}" for k in ("exact", "close", "analogous")
        ),
        f"{len(unsourced)} of {len(reactions)} reactions have no sourced example"
        + (f": {', '.join(unsourced)}" if unsourced else "."),
    ]
    print("\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--refresh", action="store_true", help="look up every DOI")
    args = parser.parse_args()

    reactions, problems = load_reactions()[1:]
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(f"{len(problems)} problems in the reaction files; fix them first")

    sources = list(all_sources(reactions))
    dois = {s["doi"].lower() for _, _, s in sources if "doi" in s}
    cache = load_cache()
    look_up(dois, cache, args.refresh)
    # Keep the cache to the DOIs in use.
    cache = {doi: info for doi, info in cache.items() if doi in dois}
    save_cache(cache)

    problems = []
    for rid, number, source in sources:
        doi = source.get("doi", "").lower()
        if doi and cache.get(doi) is None:
            problems.append(
                f"{rid}.yaml: examples[{number}]: Crossref has no record of {doi}"
            )
    report(reactions)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        sys.exit(f"{len(problems)} problems with sources")
    print(f"All {len(dois)} DOIs are in Crossref.")


def format_source(source, cache):
    """Return one markdown line describing a source, for the compiled pages."""
    if "doi" in source:
        info = (cache or {}).get(source["doi"].lower())
        where = f"[{source['doi']}](https://doi.org/{source['doi']})"
        if info:
            where = f"{citation(info)}, *{info['title']}* ({where})"
    elif "url" in source:
        where = f"<{source['url']}>"
    else:
        where = source["citation"]
    if "citation" in source and "doi" in source:
        where += f"; {source['citation']}"
    read = "read" if source["read"] else "not read yet"
    return (
        f"{where}: {source['match']} match, {read}. {' '.join(source['note'].split())}"
    )


if __name__ == "__main__":
    main()
