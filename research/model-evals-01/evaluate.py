"""Set every prediction against every benchmark it can answer.

    python evaluate.py                  # reads and writes under data/
    python evaluate.py --root /some/folder

It finds every benchmark and every prediction on disk. A benchmark and a
prediction go together when they are for the same dataset and `methods.yaml`
lists the benchmark's kind for the prediction's method. What the prediction
file holds doesn't decide it: where a listed kind finds nothing, the
evaluation's rows say "missing".

Each such pair gives one evaluation file, with one row per reaction or per
structure: the reference, what the method predicted, and how they differ.
What each kind of benchmark does is in `kinds.py`.

This makes every evaluation again each time, and removes evaluation files
that no longer have a benchmark and a prediction behind them. It is cheap: it
reads files and subtracts.
"""

import argparse
from pathlib import Path

import pyarrow.compute as pc
import pyarrow.parquet as pq
from orbitall.molsim import codec

import datamodel
import kinds


def evaluate(benchmark, prediction, root):
    """The evaluation of one prediction against one benchmark, as a table."""
    kind = kinds.get(benchmark.kind)
    predicted = datamodel.read_folder(prediction.folder, "structure_id")
    lacking = kind.requires - set(predicted.column_names)
    if lacking:
        raise ValueError(f"{prediction.folder} has no column {sorted(lacking)}")
    reference = datamodel.read_folder(benchmark.folder, kind.key)
    structures = pq.read_table(datamodel.dataset_path(benchmark.dataset, root))
    columns = kind.evaluate(reference, predicted, structures)
    count = len(columns["name"])
    columns.update(
        dataset=[benchmark.dataset] * count,
        method=[prediction.method] * count,
        benchmark_tag=[benchmark.tag] * count,
        prediction_tag=[prediction.tag] * count,
    )
    return codec.table(kind.evaluation, columns)


def summary(table, kind):
    """One line on an evaluation: how much was answered, and the mean size of
    the kind's main number."""
    done = pc.sum(pc.equal(table["status"], "ok")).as_py()
    line = f"{done}/{table.num_rows} ok"
    if done:
        unit = kind.evaluation.field(kind.headline).metadata[b"unit"].decode()
        size = pc.mean(pc.abs(table[kind.headline])).as_py()
        line += f", mean |{kind.headline}| {size:.4f} {unit}"
    return line


def remove_stale(root, written):
    """Delete the evaluation files that this run didn't write, and the folders
    that leaves empty. Only files under evaluations/ are touched."""
    top = datamodel.evaluation_path("x", "x", "x", "x", root=root).parents[5]
    for path in sorted(top.rglob("*.pq")):
        if path not in written:
            path.unlink()
            print(f"removed, as nothing gives it now: {path.relative_to(root)}")
    for folder in sorted((p for p in top.rglob("*") if p.is_dir()), reverse=True):
        if not any(folder.iterdir()):
            folder.rmdir()


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=datamodel.DATA_ROOT)
    args = parser.parse_args()

    methods = kinds.load_methods()
    predictions = datamodel.list_predictions(args.root)
    written = set()
    for benchmark in datamodel.list_benchmarks(args.root):
        for prediction in predictions:
            if prediction.dataset != benchmark.dataset:
                continue
            path = datamodel.evaluation_path(
                benchmark.kind,
                benchmark.dataset,
                benchmark.tag,
                prediction.method,
                prediction.tag,
                root=args.root,
            )
            where = path.relative_to(args.root)
            listed = kinds.kinds_of(
                methods, prediction.method, prediction.dataset, prediction.tag
            )
            if benchmark.kind not in listed:
                print(f"not applicable: {where.parent}")
                continue
            table = evaluate(benchmark, prediction, args.root)
            written.add(datamodel.write(table, path))
            print(f"{where}: {summary(table, kinds.get(benchmark.kind))}")
    remove_stale(args.root, written)


if __name__ == "__main__":
    main()
