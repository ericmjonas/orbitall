"""Fetch small OMol25 validation structures from the open ColabFit mirror.

Uses Hugging Face's dataset-server filter API, so no token or parquet reader is
needed. Saves the raw rows, as returned, in data/reference_rows.json.
"""

import json
import time
import urllib.parse
import urllib.request
from pathlib import Path

DATASET = "colabfit/OMol25_validation"
API = "https://datasets-server.huggingface.co/filter"
HERE = Path(__file__).resolve().parent


def fetch(where, offset=0, length=100):
    query = urllib.parse.urlencode(
        {
            "dataset": DATASET,
            "config": "default",
            "split": "train",
            "where": where,
            "offset": offset,
            "length": length,
        }
    )
    for attempt in range(6):
        try:
            with urllib.request.urlopen(f"{API}?{query}", timeout=120) as reply:
                return json.load(reply)
        except Exception as error:  # the API often needs a retry
            print("retry:", error)
            time.sleep(5 * (attempt + 1))
    raise SystemExit("the filter API kept failing")


def main():
    rows = []
    # Small systems, then some medium-sized ones from further into the split.
    queries = [
        ('"nsites" <= 8', 0),
        ('"nsites" > 8 AND "nsites" <= 14', 0),
        ('"nsites" >= 40 AND "nsites" <= 60', 0),
        ('"nsites" >= 40 AND "nsites" <= 60', 20000),
    ]
    for where, offset in queries:
        reply = fetch(where, offset)
        print(where, "matches", reply.get("num_rows_total"))
        rows += [item["row"] for item in reply["rows"]]
    for row in rows:
        row["property_metadata"] = json.loads(row["property_metadata"])
    (HERE / "data/reference_rows.json").write_text(json.dumps(rows))
    print("saved", len(rows))


if __name__ == "__main__":
    main()
