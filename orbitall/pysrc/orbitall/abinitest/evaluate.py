"""Set every prediction against every benchmark it can answer.

`run` finds every benchmark and every prediction under a root. A benchmark and
a prediction go together when they are for the same dataset and the methods
file lists the benchmark's kind for the prediction's method. What the
prediction file holds doesn't decide it: where a listed kind finds nothing,
the evaluation's rows say "missing".

Each such pair gives one evaluation file, with one row per reaction or per
structure: the reference, what the method predicted, and how they differ.
What each kind of benchmark does is in `kinds/`, one module each.

It makes every evaluation again each time, and removes evaluation files that
no longer have a benchmark and a prediction behind them. It is cheap: it reads
files and subtracts.
"""

import pyarrow.compute as pc

from orbitall.abinitest import datamodel, kinds, store
from orbitall.molsim import codec

EVALUATIONS = datamodel.EVALUATION_PATH.split("/")[0]


def evaluate(root, benchmark, prediction):
    """The evaluation of one prediction against one benchmark, as a table."""
    kind = kinds.get(benchmark.kind)
    predicted = store.read_folder(prediction.folder, "structure_id")
    lacking = kind.requires - set(predicted.column_names)
    if lacking:
        raise ValueError(f"{prediction.folder} has no column {sorted(lacking)}")
    reference = store.read_folder(benchmark.folder, kind.key)
    structures = store.read(datamodel.dataset_path(root, benchmark.dataset))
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


def remove_stale(root, written, say=print):
    """Delete the evaluation files that aren't in `written`, and the folders
    that leaves empty. Only files under evaluations/ are touched."""
    top = datamodel.join(root, EVALUATIONS)
    keep = {path[len(top) :].strip("/") for path in written}
    files, inner = store.filesystem(top)
    for path in store.find(root, EVALUATIONS):
        if path not in keep:
            files.rm(f"{inner}/{path}")
            say(f"removed, as nothing gives it now: {EVALUATIONS}/{path}")
    if not files.exists(inner):
        return
    # Deepest first. Object stores such as S3 have no empty folders to remove.
    folders = sorted(
        (
            path
            for path, about in files.find(inner, withdirs=True, detail=True).items()
            if about["type"] == "directory"
        ),
        reverse=True,
    )
    for folder in folders:
        if files.exists(folder) and not files.ls(folder):
            files.rmdir(folder)


def run(root, methods_file, say=print):
    """Make every evaluation under a root, and remove the stale ones.

    `root` is a folder or a URL. `methods_file` says which kinds of benchmark
    each method is evaluated as. `say` is called with each line of the report.
    It gives the paths it wrote.
    """
    methods = kinds.load_methods(methods_file)
    predictions = store.list_predictions(root)
    written = []
    for benchmark in store.list_benchmarks(root):
        for prediction in predictions:
            if prediction.dataset != benchmark.dataset:
                continue
            path = datamodel.evaluation_path(
                root,
                benchmark.kind,
                benchmark.dataset,
                benchmark.tag,
                prediction.method,
                prediction.tag,
            )
            where = path[len(datamodel.join(root)) + 1 :]
            listed = kinds.kinds_of(
                methods, prediction.method, prediction.dataset, prediction.tag
            )
            if benchmark.kind not in listed:
                say(f"not applicable: {where.rpartition('/')[0]}")
                continue
            table = evaluate(root, benchmark, prediction)
            written.append(store.write(table, path))
            say(f"{where}: {summary(table, kinds.get(benchmark.kind))}")
    remove_stale(root, written, say)
    return written
