"""The `relative_energy` kind: the energy of a reaction.

Its columns are described in `orbitall/docs/ABINITEST.md`.
"""

from dataclasses import dataclass
from typing import ClassVar

import pyarrow as pa

from orbitall.abinitest import datamodel
from orbitall.abinitest.datamodel import EVALUATION_KEYS, META, MISSING, OK, named, text
from orbitall.abinitest.kinds.base import Kind, n_atoms, predicted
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


@dataclass(frozen=True)
class Term:
    """One structure in a reaction, and how many times it counts."""

    structure_id: str
    coefficient: float


# fmt: off
benchmark_schema = pa.schema(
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


@dataclass(frozen=True, kw_only=True)
class Benchmark(datamodel.Row):
    """One row of a relative_energy benchmark file: a reaction and its
    reference energy."""

    schema: ClassVar[pa.Schema] = benchmark_schema

    name: str
    dataset: str
    tag: str
    terms: tuple[Term, ...]
    reference_energy: float  # eV
    meta: dict | None = None

    def to_pa_row(self):
        row = super().to_pa_row()
        row["terms"] = [
            {"structure_id": term.structure_id, "coefficient": term.coefficient}
            for term in self.terms
        ]
        return row

    @classmethod
    def from_pa_row(cls, row):
        terms = tuple(Term(**term) for term in row["terms"])
        return super().from_pa_row({**row, "terms": terms})


# fmt: off
evaluation_schema = pa.schema(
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


@dataclass(frozen=True, kw_only=True)
class Evaluation(datamodel.Evaluation):
    """One row of a relative_energy evaluation: one reaction, as one method
    predicted it."""

    schema: ClassVar[pa.Schema] = evaluation_schema

    reference_energy: float  # eV
    predicted_energy: float | None = None  # eV
    energy_error: float | None = None  # eV
    n_structures: int
    n_atoms: int | None = None


def evaluate(reference, predictions, structures, labels):
    ids = [term.structure_id for term in reference.terms]
    energies = [predicted(predictions, one, "energy") for one in ids]
    sizes = [n_atoms(one, structures, predictions) for one in ids]
    common = dict(
        **labels,
        name=reference.name,
        reference_energy=reference.reference_energy,
        n_structures=len(reference.terms),
        n_atoms=None if None in sizes else sum(sizes),
    )
    # A reaction is missing if any of its structures is.
    if None in energies:
        return Evaluation(**common, status=MISSING)
    energy = sum(
        term.coefficient * part for term, part in zip(reference.terms, energies)
    )
    return Evaluation(
        **common,
        status=OK,
        predicted_energy=energy,
        energy_error=energy - reference.reference_energy,
    )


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
    benchmark=Benchmark,
    evaluation=Evaluation,
    headline="energy_error",
    evaluate=evaluate,
)
