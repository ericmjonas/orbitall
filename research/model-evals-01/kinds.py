"""The kinds of benchmark, each described in one place.

A kind says what a benchmark file holds, what it needs of a prediction, how
to set a prediction against it, and what the evaluation it gives holds. To
add a kind, add one block below and list it in `KINDS`. Nothing else in
`datamodel.py` or `evaluate.py` knows about any one kind.

Which methods are evaluated as which kinds is in `methods.yaml`.
"""

from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pyarrow as pa
import pyarrow.compute as pc
import pyarrow.parquet as pq
import yaml
from orbitall.molsim import codec, schema

import datamodel
from datamodel import EVALUATION_KEYS, FORCE, META, named, text


@dataclass(frozen=True)
class Kind:
    name: str
    description: str
    # What one row of its benchmark file, and of its evaluation, is.
    row: str
    # The column that names a row of its benchmark file.
    key: str
    # The columns of a prediction that it reads.
    requires: frozenset
    # The schema of its benchmark file.
    benchmark: pa.Schema
    # The schema of the evaluation it gives.
    evaluation: pa.Schema
    # The evaluation's main number, for one-line summaries.
    headline: str
    # evaluate(reference, predicted, structures): the three tables in, and
    # the evaluation's columns out, as a dict. It gives `name`, `status` and
    # the kind's own columns; the caller adds the rest of the keys.
    evaluate: Callable


def by_structure(table, column):
    """One column of a table, as a dict by structure_id."""
    return dict(zip(table["structure_id"].to_pylist(), table[column].to_pylist()))


def atom_counts(*tables):
    """How many atoms each structure has, from tables that hold states."""
    counts = {}
    for table in tables:
        sizes = pc.list_value_length(table["atomicnos"]).to_pylist()
        counts.update(zip(table["structure_id"].to_pylist(), sizes))
    return counts


def names_of(ids, structures):
    """Each structure's name in its dataset, or its id if the dataset lacks it."""
    names = by_structure(structures, "name")
    return [names.get(one, one) for one in ids]


# --- relative_energy ---------------------------------------------------

# One structure in a reaction, and how many times it counts: 1 for a product,
# -1 for a reactant.
TERM = pa.struct(
    [
        pa.field("structure_id", pa.string(), nullable=False),
        pa.field("coefficient", pa.float64(), nullable=False),
    ]
)

relative_energy_benchmark = pa.schema(
    [
        # The reaction's name within its dataset.
        text("name"),
        text("dataset"),
        # The level of theory, or other tag, of the reference values.
        text("tag"),
        pa.field("terms", pa.list_(schema.element(TERM)), nullable=False),
        # The sum of coefficient x energy over the terms.
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.EV),
        META,
    ],
    metadata=named("evals.benchmark.relative_energy"),
)

relative_energy_evaluation = pa.schema(
    [
        *EVALUATION_KEYS,
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.EV),
        # The sum of coefficient x predicted energy over the reaction's terms.
        pa.field("predicted_energy", pa.float64(), metadata=schema.EV),
        # Predicted minus reference.
        pa.field("energy_error", pa.float64(), metadata=schema.EV),
        # How many structures the reaction has, and their atoms in all.
        pa.field("n_structures", pa.int32(), nullable=False),
        pa.field("n_atoms", pa.int32()),
    ],
    metadata=named("evals.evaluation.relative_energy"),
)


def evaluate_relative_energy(reference, predicted, structures):
    energies = by_structure(predicted, "energy")
    atoms = atom_counts(predicted, structures)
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
        "name": reference["name"],
        "status": status,
        "reference_energy": reference["reference_energy"],
        "predicted_energy": values,
        "energy_error": errors,
        "n_structures": n_structures,
        "n_atoms": n_atoms,
    }


relative_energy = Kind(
    name="relative_energy",
    description=(
        "The energy of a reaction: a sum of the energies of several structures, "
        "each times a coefficient. The benchmark gives each reaction's terms and "
        "its reference energy. A constant energy per atom cancels if the "
        "reaction is balanced, so most methods that give an energy can be "
        "evaluated as this. A reaction is missing if any of its structures is."
    ),
    row="reaction",
    key="name",
    requires=frozenset({"energy"}),
    benchmark=relative_energy_benchmark,
    evaluation=relative_energy_evaluation,
    headline="energy_error",
    evaluate=evaluate_relative_energy,
)


# --- absolute_energy ---------------------------------------------------

absolute_energy_benchmark = pa.schema(
    [
        text("structure_id"),
        text("dataset"),
        text("tag"),
        # The total energy, as molsim's `energy` column defines it.
        pa.field("energy", pa.float64(), nullable=False, metadata=schema.EV),
        META,
    ],
    metadata=named("evals.benchmark.absolute_energy"),
)

absolute_energy_evaluation = pa.schema(
    [
        *EVALUATION_KEYS,
        text("structure_id"),
        pa.field("n_atoms", pa.int32(), nullable=False),
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.EV),
        pa.field("predicted_energy", pa.float64(), metadata=schema.EV),
        # Predicted minus reference, and that divided by n_atoms.
        pa.field("energy_error", pa.float64(), metadata=schema.EV),
        pa.field("energy_error_per_atom", pa.float64(), metadata=schema.EV),
    ],
    metadata=named("evals.evaluation.absolute_energy"),
)


def evaluate_absolute_energy(reference, predicted, structures):
    energies = by_structure(predicted, "energy")
    atoms = atom_counts(predicted, structures)
    ids = reference["structure_id"].to_pylist()
    status, values, errors, per_atom = [], [], [], []
    for one, true in zip(ids, reference["energy"].to_pylist()):
        value = energies.get(one)
        values.append(value)
        if value is None:
            status.append("missing")
            errors.append(None)
            per_atom.append(None)
            continue
        status.append("ok")
        errors.append(value - true)
        per_atom.append((value - true) / atoms[one])
    return {
        "name": names_of(ids, structures),
        "status": status,
        "structure_id": ids,
        "n_atoms": [atoms[one] for one in ids],
        "reference_energy": reference["energy"],
        "predicted_energy": values,
        "energy_error": errors,
        "energy_error_per_atom": per_atom,
    }


absolute_energy = Kind(
    name="absolute_energy",
    description=(
        "The total energy of one structure. The benchmark gives each "
        "structure's reference energy. It only means something for a method "
        "with the same zero of energy as the reference, such as the same level "
        "of theory in another program, or a model fitted to that level's total "
        "energies. Most methods should not list it."
    ),
    row="structure",
    key="structure_id",
    requires=frozenset({"energy"}),
    benchmark=absolute_energy_benchmark,
    evaluation=absolute_energy_evaluation,
    headline="energy_error",
    evaluate=evaluate_absolute_energy,
)


# --- forces ------------------------------------------------------------

forces_benchmark = pa.schema(
    [
        text("structure_id"),
        text("dataset"),
        text("tag"),
        pa.field("forces", schema.VECTORS_COORDS_3D, nullable=False, metadata=FORCE),
        META,
    ],
    metadata=named("evals.benchmark.forces"),
)

forces_evaluation = pa.schema(
    [
        *EVALUATION_KEYS,
        text("structure_id"),
        pa.field("n_atoms", pa.int32(), nullable=False),
        pa.field(
            "reference_forces", schema.VECTORS_COORDS_3D, nullable=False, metadata=FORCE
        ),
        pa.field("predicted_forces", schema.VECTORS_COORDS_3D, metadata=FORCE),
        # Over the 3 x n_atoms components of predicted minus reference: the
        # root of the mean square, and the mean size.
        pa.field("forces_rmse", pa.float64(), metadata=FORCE),
        pa.field("forces_mae", pa.float64(), metadata=FORCE),
        # The largest error on one atom: the length of its difference vector.
        pa.field("forces_max_error", pa.float64(), metadata=FORCE),
    ],
    metadata=named("evals.evaluation.forces"),
)


def evaluate_forces(reference, predicted, structures):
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
        "name": names_of(ids, structures),
        "status": status,
        "structure_id": ids,
        "n_atoms": [len(true) for true in wanted],
        "reference_forces": reference["forces"],
        "predicted_forces": codec.vectors(given),
        "forces_rmse": rmse,
        "forces_mae": mae,
        "forces_max_error": worst,
    }


forces = Kind(
    name="forces",
    description=(
        "The force on every atom of one structure: minus the gradient of the "
        "energy. The benchmark gives each structure's reference forces. The "
        "evaluation keeps both sets of vectors and sums up their difference "
        "for each structure."
    ),
    row="structure",
    key="structure_id",
    requires=frozenset({"forces"}),
    benchmark=forces_benchmark,
    evaluation=forces_evaluation,
    headline="forces_mae",
    evaluate=evaluate_forces,
)


# --- all of them -------------------------------------------------------

KINDS = {kind.name: kind for kind in (relative_energy, absolute_energy, forces)}

for kind in KINDS.values():
    unknown = kind.requires - set(datamodel.prediction.names)
    if unknown:
        raise ValueError(f"{kind.name} requires columns no prediction has: {unknown}")
    if kind.headline not in kind.evaluation.names:
        raise ValueError(f"{kind.name}'s evaluation has no column {kind.headline}")


def get(name):
    if name not in KINDS:
        raise ValueError(f"no benchmark kind {name!r}; there are {sorted(KINDS)}")
    return KINDS[name]


def load_evaluations(name, root=datamodel.DATA_ROOT):
    """Every evaluation of one kind, as one table: all methods, datasets and
    tags, each named in its rows."""
    kind = get(name)
    top = datamodel.evaluation_path(name, "x", "x", "x", root=root).parents[4]
    files = sorted(top.rglob("*.pq"))
    if not files:
        return kind.evaluation.empty_table()
    return pa.concat_tables(pq.read_table(file) for file in files)


# --- which methods are evaluated as which kinds ------------------------


def check_kinds(kinds, where):
    if not isinstance(kinds, list) or set(kinds) - set(KINDS):
        raise ValueError(
            f"{where}: kinds must be a list of {sorted(KINDS)}, not {kinds!r}"
        )
    return frozenset(kinds)


def load_methods(path=datamodel.METHODS_FILE):
    """Which kinds of benchmark each method is evaluated as, from the YAML file.

    It gives {method: (kinds, {(dataset, tag): kinds})}: what the method can
    always be evaluated as, and the predictions that differ.
    """
    methods = {}
    for method, entry in (yaml.safe_load(Path(path).read_text()) or {}).items():
        datamodel.check_name(method)
        unknown = set(entry) - {"kinds", "predictions"}
        if unknown:
            raise ValueError(f"{path}: {method}: unknown keys {sorted(unknown)}")
        differing = {}
        for key, other in (entry.get("predictions") or {}).items():
            dataset, slash, tag = key.partition("/")
            if not slash or set(other) != {"kinds"}:
                raise ValueError(
                    f"{path}: {method}: predictions are '<dataset>/<tag>: "
                    f"{{kinds: [...]}}', not {key!r}: {other!r}"
                )
            names = datamodel.check_name(dataset), datamodel.check_name(tag)
            differing[names] = check_kinds(other["kinds"], f"{path}: {method}: {key}")
        methods[method] = (
            check_kinds(entry.get("kinds"), f"{path}: {method}"),
            differing,
        )
    return methods


def kinds_of(methods, method, dataset, tag):
    """The kinds of benchmark one prediction is evaluated as."""
    if method not in methods:
        raise ValueError(
            f"{method} isn't in {datamodel.METHODS_FILE.name}, so nothing says "
            "which kinds of benchmark it can be evaluated as; add it there"
        )
    always, differing = methods[method]
    return differing.get((dataset, tag), always)
