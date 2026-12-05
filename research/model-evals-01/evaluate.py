"""Set every prediction against every benchmark it can answer.

    python evaluate.py                  # reads and writes under data/
    python evaluate.py --root /some/folder

A benchmark and a prediction go together when they are for the same dataset
and `methods.yaml` lists the benchmark's kind for the prediction's method.
What the prediction file holds doesn't decide it: where a listed kind finds
nothing, the evaluation's rows say "missing". Each such pair
gives one evaluation file, with one row per reaction or per structure: the
reference, what the method predicted, and how they differ.

This makes every evaluation again each time. It is cheap: it reads files and
subtracts.
"""

import argparse
from pathlib import Path

import numpy as np
import pyarrow.compute as pc
import pyarrow.parquet as pq
from orbitall.molsim import codec, schema

import datamodel


def keys(names, benchmark, prediction, status):
    """The columns every evaluation starts with."""
    count = len(names)
    return {
        "name": names,
        "dataset": [benchmark.dataset] * count,
        "method": [prediction.method] * count,
        "benchmark_tag": [benchmark.tag] * count,
        "prediction_tag": [prediction.tag] * count,
        "status": status,
    }


def evaluate_relative_energy(benchmark, prediction, reference, predicted, structures):
    """One row per reaction: the predicted energies, put together as the
    reaction says, against the reference."""
    energies = dict(
        zip(predicted["structure_id"].to_pylist(), predicted["energy"].to_pylist())
    )
    atoms = dict(
        zip(
            structures["structure_id"].to_pylist(),
            pc.list_value_length(structures["atomicnos"]).to_pylist(),
        )
    )
    status, values, errors, n_structures, n_atoms = [], [], [], [], []
    rows = zip(
        reference["terms"].to_pylist(), reference["reference_energy"].to_pylist()
    )
    for terms, reference_energy in rows:
        parts = [energies.get(term["structure_id"]) for term in terms]
        sizes = [atoms.get(term["structure_id"]) for term in terms]
        n_structures.append(len(terms))
        n_atoms.append(None if None in sizes else sum(sizes))
        if None in parts:
            status.append("missing")
            values.append(None)
            errors.append(None)
            continue
        value = sum(term["coefficient"] * part for term, part in zip(terms, parts))
        status.append("ok")
        values.append(value)
        errors.append(value - reference_energy)
    return {
        **keys(reference["name"].to_pylist(), benchmark, prediction, status),
        "reference_energy": reference["reference_energy"],
        "predicted_energy": values,
        "energy_error": errors,
        "n_structures": n_structures,
        "n_atoms": n_atoms,
    }


def evaluate_forces(benchmark, prediction, reference, predicted, structures):
    """One row per structure: the predicted forces against the reference."""
    names = dict(
        zip(structures["structure_id"].to_pylist(), structures["name"].to_pylist())
    )
    forces = dict(
        zip(
            predicted["structure_id"].to_pylist(),
            codec.split(predicted, "forces", schema.VECTORS_COORDS_3D),
        )
    )
    ids = reference["structure_id"].to_pylist()
    wanted = codec.split(reference, "forces", schema.VECTORS_COORDS_3D)
    status, given, rmse, mae, worst = [], [], [], [], []
    for one, true in zip(ids, wanted):
        guess = forces.get(one)
        given.append(guess)
        if guess is None:
            status.append("missing")
            rmse.append(None)
            mae.append(None)
            worst.append(None)
            continue
        difference = guess - true
        status.append("ok")
        rmse.append(float(np.sqrt(np.mean(difference**2))))
        mae.append(float(np.mean(np.abs(difference))))
        worst.append(float(np.linalg.norm(difference, axis=1).max()))
    return {
        # A structure the dataset file lacks is named by its id.
        **keys([names.get(one, one) for one in ids], benchmark, prediction, status),
        "structure_id": ids,
        "n_atoms": [len(true) for true in wanted],
        "reference_forces": reference["forces"],
        "predicted_forces": codec.vectors(given),
        "forces_rmse": rmse,
        "forces_mae": mae,
        "forces_max_error": worst,
    }


# What each kind of benchmark does with a prediction.
EVALUATORS = {
    "relative_energy": evaluate_relative_energy,
    "forces": evaluate_forces,
}
assert EVALUATORS.keys() == datamodel.KINDS.keys()


def evaluate(benchmark, prediction, root):
    """The evaluation of one prediction against one benchmark, as a table."""
    kind = datamodel.KINDS[benchmark.kind]
    predicted = pq.read_table(prediction.folder)
    lacking = kind.requires - set(predicted.column_names)
    if lacking:
        raise ValueError(f"{prediction.folder} has no column {sorted(lacking)}")
    reference = pq.read_table(benchmark.folder)
    structures = pq.read_table(datamodel.dataset_path(benchmark.dataset, root))
    columns = EVALUATORS[kind.name](
        benchmark, prediction, reference, predicted, structures
    )
    return codec.table(kind.evaluation, columns)


def summary(table):
    """One line on an evaluation: how much was answered, and the mean error."""
    done = pc.sum(pc.equal(table["status"], "ok")).as_py()
    line = f"{done}/{table.num_rows} ok"
    for name, label in (("energy_error", "eV"), ("forces_mae", "eV/Å")):
        if name in table.column_names and done:
            size = pc.mean(pc.abs(table[name])).as_py()
            line += f", mean |{name}| {size:.4f} {label}"
    return line


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=datamodel.DATA_ROOT)
    args = parser.parse_args()

    methods = datamodel.load_methods()
    predictions = datamodel.list_predictions(args.root)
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
            kinds = datamodel.kinds_of(
                methods, prediction.method, prediction.dataset, prediction.tag
            )
            if benchmark.kind not in kinds:
                print(f"not applicable: {where.parent}")
                continue
            table = evaluate(benchmark, prediction, args.root)
            datamodel.write(table, path)
            print(f"{where}: {summary(table)}")


if __name__ == "__main__":
    main()
