"""The `absolute_energy` kind: the total energy of one structure.

Its columns are described in `orbitall/docs/ABINITEST.md`.
"""

import pyarrow as pa

from orbitall.abinitest.datamodel import EVALUATION_KEYS, META, named, text
from orbitall.abinitest.kinds.base import Kind, atom_counts, by_structure, names_of
from orbitall.molsim import schema

# fmt: off
benchmark = pa.schema(
    [
        # structure_id: the structure
        text("structure_id"),

        # dataset: the dataset's name
        text("dataset"),

        # tag: the level of theory, or other tag, of the reference values
        text("tag"),

        # energy: the total energy, as molsim's `energy` column defines it
        pa.field("energy", pa.float64(), nullable=False, metadata=schema.META_UNIT_EV),

        # meta: one JSON object, as text
        META,
    ],
    metadata=named("abinitest.benchmark.absolute_energy"),
)
# fmt: on

# fmt: off
evaluation = pa.schema(
    [
        # name, dataset, method, benchmark_tag, prediction_tag, status
        *EVALUATION_KEYS,

        # structure_id: the structure
        text("structure_id"),

        # n_atoms: how many atoms it has
        pa.field("n_atoms", pa.int32(), nullable=False),

        # reference_energy: from the benchmark
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.META_UNIT_EV),

        # predicted_energy: from the prediction
        pa.field("predicted_energy", pa.float64(), metadata=schema.META_UNIT_EV),

        # energy_error: predicted minus reference
        pa.field("energy_error", pa.float64(), metadata=schema.META_UNIT_EV),

        # energy_error_per_atom: energy_error divided by n_atoms
        pa.field("energy_error_per_atom", pa.float64(), metadata=schema.META_UNIT_EV),
    ],
    metadata=named("abinitest.evaluation.absolute_energy"),
)
# fmt: on


def evaluate(reference, predicted, structures):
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


kind = Kind(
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
    benchmark=benchmark,
    evaluation=evaluation,
    headline="energy_error",
    evaluate=evaluate,
)
