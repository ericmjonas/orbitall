"""Reading, writing and finding abinitest's files.

This is the only part of abinitest that touches files. It goes through fsspec,
so a root can be a local folder or a URL such as `s3://bucket/prefix` (which
needs s3fs). What the files are and where they go is in `datamodel.py`.
"""

from collections import Counter
from dataclasses import dataclass

import fsspec
import pyarrow as pa
import pyarrow.parquet as pq

from orbitall.abinitest import datamodel, kinds
from orbitall.molsim import codec


def filesystem(location):
    """The fsspec filesystem of a folder or URL, and its path there."""
    files, path = fsspec.core.url_to_fs(str(location))
    return files, path.rstrip("/")


def write(table, path):
    """Write a table to a file, making its folders."""
    files, inner = filesystem(path)
    files.makedirs(inner.rpartition("/")[0], exist_ok=True)
    with files.open(inner, "wb") as out:
        codec.write_parquet(table, out)
    return path


def read(path):
    """One file, as a table."""
    files, inner = filesystem(path)
    return pq.read_table(inner, filesystem=files)


def read_folder(folder, key):
    """Every file in a folder, as one table.

    `key` is the column that names a row, such as `structure_id`. Two rows
    with the same key are an error, since nothing says which one is right.
    """
    files, inner = filesystem(folder)
    paths = sorted(
        path for path in files.ls(inner, detail=False) if path.endswith(".pq")
    )
    table = pa.concat_tables(pq.read_table(path, filesystem=files) for path in paths)
    counts = Counter(table[key].to_pylist())
    repeated = sorted(value for value, count in counts.items() if count > 1)
    if repeated:
        raise ValueError(
            f"{folder} has {len(repeated)} value(s) of {key} more than once, such "
            f"as {repeated[0]}; remove the rows or files that repeat them"
        )
    return table


def find(root, top):
    """The Parquet files under one of a root's top folders, such as
    "evaluations/forces", as paths from that folder. Sorted."""
    files, inner = filesystem(datamodel.join(root, top))
    if not files.exists(inner):
        return []
    found = (path for path in files.find(inner) if path.endswith(".pq"))
    return sorted(path[len(inner) :].strip("/") for path in found)


@dataclass(frozen=True)
class BenchmarkFiles:
    """The folder of one benchmark: one kind, one dataset, one tag."""

    kind: str
    dataset: str
    tag: str
    folder: str


@dataclass(frozen=True)
class PredictionFiles:
    """The folder of one method's predictions for one dataset, under one tag."""

    method: str
    dataset: str
    tag: str
    folder: str


def folders(root, template):
    """The folders that hold files of one kind, each with the names in its path.

    `template` is one of the paths above. It gives (names, folder) pairs, where
    names is a dict such as {"kind": "forces", "dataset": ..., "tag": ...}.
    """
    top, *middle = template.split("/")[:-1]
    keys = [part.strip("{}") for part in middle]
    found = set()
    for path in find(root, top):
        parts = path.split("/")
        if len(parts) == len(keys) + 1:
            found.add(tuple(parts[:-1]))
    return [
        (dict(zip(keys, parts)), datamodel.join(root, top, *parts))
        for parts in sorted(found)
    ]


def list_benchmarks(root):
    return [
        BenchmarkFiles(folder=folder, **names)
        for names, folder in folders(root, datamodel.BENCHMARK_PATH)
    ]


def list_predictions(root):
    return [
        PredictionFiles(folder=folder, **names)
        for names, folder in folders(root, datamodel.PREDICTION_PATH)
    ]


def load_evaluations(root, name):
    """Every evaluation of one kind, as one table: all methods, datasets and
    tags, each named in its rows."""
    kind = kinds.get(name)
    top = f"evaluations/{name}"
    paths = find(root, top)
    if not paths:
        return kind.evaluation.schema.empty_table()
    return pa.concat_tables(read(datamodel.join(root, top, path)) for path in paths)
