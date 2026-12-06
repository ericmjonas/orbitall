"""The `relative_energy` kind: the energy of a reaction.

Its columns are described in `orbitall/docs/ABINITEST.md`.
"""

import pyarrow as pa

from orbitall.abinitest.datamodel import EVALUATION_KEYS, META, named, text
from orbitall.abinitest.kinds.base import Kind, atom_counts, by_structure
from orbitall.molsim import schema

# One structure in a reaction, and how many times it counts: 1 for a product,
# -1 for a reactant.
# fmt: off
TERM = pa.struct(
    [
        # structure_id: the structure
        pa.field("structure_id", pa.string(), nullable=False),

        # coefficient: how many times it counts
        pa.field("coefficient", pa.float64(), nullable=False),
    ]
)
# fmt: on

# fmt: off
benchmark = pa.schema(
    [
        # name: the reaction's name within its dataset
        text("name"),

        # dataset: the dataset's name
        text("dataset"),

        # tag: the level of theory, or other tag, of the reference values
        text("tag"),

        # terms: the reaction's structures, each with its coefficient
        pa.field("terms", pa.list_(schema.element(TERM)), nullable=False),

        # reference_energy: the sum of coefficient x energy over the terms
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.META_UNIT_EV),

        # meta: one JSON object, as text
        META,
    ],
    metadata=named("abinitest.benchmark.relative_energy"),
)
# fmt: on

# fmt: off
evaluation = pa.schema(
    [
        # name, dataset, method, benchmark_tag, prediction_tag, status
        *EVALUATION_KEYS,

        # reference_energy: from the benchmark
        pa.field("reference_energy", pa.float64(), nullable=False, metadata=schema.META_UNIT_EV),

        # predicted_energy: the sum of coefficient x predicted energy over the
        # reaction's terms
        pa.field("predicted_energy", pa.float64(), metadata=schema.META_UNIT_EV),

        # energy_error: predicted minus reference
        pa.field("energy_error", pa.float64(), metadata=schema.META_UNIT_EV),

        # n_structures: how many structures the reaction has
        pa.field("n_structures", pa.int32(), nullable=False),

        # n_atoms: their atoms in all
        pa.field("n_atoms", pa.int32()),
    ],
    metadata=named("abinitest.evaluation.relative_energy"),
)
# fmt: on


def evaluate(reference, predicted, structures):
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


kind = Kind(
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
    benchmark=benchmark,
    evaluation=evaluation,
    headline="energy_error",
    evaluate=evaluate,
)
