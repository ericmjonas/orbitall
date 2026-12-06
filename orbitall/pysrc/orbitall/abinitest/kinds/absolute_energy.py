"""The `absolute_energy` kind: the total energy of one structure.

Its columns are described in `orbitall/docs/ABINITEST.md`.
"""

from dataclasses import dataclass
from typing import ClassVar

import pyarrow as pa

from orbitall.abinitest import datamodel
from orbitall.abinitest.datamodel import EVALUATION_KEYS, META, MISSING, OK, named, text
from orbitall.abinitest.kinds.base import Kind, n_atoms, name_of, predicted
from orbitall.molsim import schema

# fmt: off
benchmark_schema = pa.schema(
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


@dataclass(frozen=True, kw_only=True)
class Benchmark(datamodel.Row):
    """One row of an absolute_energy benchmark file: a structure's reference
    total energy."""

    schema: ClassVar[pa.Schema] = benchmark_schema

    structure_id: str
    dataset: str
    tag: str
    energy: float  # eV
    meta: dict | None = None


# fmt: off
evaluation_schema = pa.schema(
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


@dataclass(frozen=True, kw_only=True)
class Evaluation(datamodel.Evaluation):
    """One row of an absolute_energy evaluation: one structure, as one method
    predicted it."""

    schema: ClassVar[pa.Schema] = evaluation_schema

    structure_id: str
    n_atoms: int
    reference_energy: float  # eV
    predicted_energy: float | None = None  # eV
    energy_error: float | None = None  # eV
    energy_error_per_atom: float | None = None  # eV


def evaluate(reference, predictions, structures, labels):
    one = reference.structure_id
    size = n_atoms(one, structures, predictions)
    if size is None:
        raise ValueError(
            f"structure {one} is in the {reference.dataset} benchmark and in "
            "neither its dataset nor the prediction"
        )
    common = dict(
        **labels,
        name=name_of(one, structures),
        structure_id=one,
        n_atoms=size,
        reference_energy=reference.energy,
    )
    energy = predicted(predictions, one, "energy")
    if energy is None:
        return Evaluation(**common, status=MISSING)
    error = energy - reference.energy
    return Evaluation(
        **common,
        status=OK,
        predicted_energy=energy,
        energy_error=error,
        energy_error_per_atom=error / size,
    )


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
    benchmark=Benchmark,
    evaluation=Evaluation,
    headline="energy_error",
    evaluate=evaluate,
)
