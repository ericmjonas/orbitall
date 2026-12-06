"""The `forces` kind: the force on every atom of one structure.

Its columns are described in `orbitall/docs/ABINITEST.md`.
"""

from dataclasses import dataclass
from typing import ClassVar

import numpy as np
import pyarrow as pa

from orbitall.abinitest import datamodel
from orbitall.abinitest.datamodel import (
    EVALUATION_KEYS,
    META,
    MISSING,
    OK,
    named,
    text,
    vectors_of,
)
from orbitall.abinitest.kinds.base import Kind, name_of, predicted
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

        # forces: the reference force on each atom
        pa.field("forces", schema.VECTORS_COORDS_3D, nullable=False, metadata=schema.META_UNIT_FORCES),

        # meta: one JSON object, as text
        META,
    ],
    metadata=named("abinitest.benchmark.forces"),
)
# fmt: on


@dataclass(frozen=True, kw_only=True, eq=False)
class Benchmark(datamodel.Row):
    """One row of a forces benchmark file: a structure's reference forces.

    Two of these are never equal with ==, since they hold arrays.
    """

    schema: ClassVar[pa.Schema] = benchmark_schema

    structure_id: str
    dataset: str
    tag: str
    forces: np.ndarray  # eV/Å, N x 3
    meta: dict | None = None

    @classmethod
    def from_pa_row(cls, row):
        return super().from_pa_row({**row, "forces": vectors_of(row["forces"])})


# fmt: off
evaluation_schema = pa.schema(
    [
        # name, dataset, method, benchmark_tag, prediction_tag, status
        *EVALUATION_KEYS,

        # structure_id: the structure
        text("structure_id"),

        # n_atoms: how many atoms it has
        pa.field("n_atoms", pa.int32(), nullable=False),

        # reference_forces: from the benchmark
        pa.field("reference_forces", schema.VECTORS_COORDS_3D, nullable=False, metadata=schema.META_UNIT_FORCES),

        # predicted_forces: from the prediction
        pa.field("predicted_forces", schema.VECTORS_COORDS_3D, metadata=schema.META_UNIT_FORCES),

        # forces_rmse: the root mean square of predicted minus reference, over
        # its 3 x n_atoms components
        pa.field("forces_rmse", pa.float64(), metadata=schema.META_UNIT_FORCES),

        # forces_mae: the mean size of those components
        pa.field("forces_mae", pa.float64(), metadata=schema.META_UNIT_FORCES),

        # forces_max_error: the largest error on one atom, the length of its
        # difference vector
        pa.field("forces_max_error", pa.float64(), metadata=schema.META_UNIT_FORCES),
    ],
    metadata=named("abinitest.evaluation.forces"),
)
# fmt: on


@dataclass(frozen=True, kw_only=True, eq=False)
class Evaluation(datamodel.Evaluation):
    """One row of a forces evaluation: one structure, as one method predicted
    it.

    Two of these are never equal with ==, since they hold arrays.
    """

    schema: ClassVar[pa.Schema] = evaluation_schema

    structure_id: str
    n_atoms: int
    reference_forces: np.ndarray  # eV/Å, N x 3
    predicted_forces: np.ndarray | None = None  # eV/Å, N x 3
    forces_rmse: float | None = None  # eV/Å
    forces_mae: float | None = None  # eV/Å
    forces_max_error: float | None = None  # eV/Å

    @classmethod
    def from_pa_row(cls, row):
        return super().from_pa_row(
            {
                **row,
                "reference_forces": vectors_of(row["reference_forces"]),
                "predicted_forces": vectors_of(row.get("predicted_forces")),
            }
        )


def evaluate(reference, predictions, structures, labels):
    one = reference.structure_id
    common = dict(
        **labels,
        name=name_of(one, structures),
        structure_id=one,
        n_atoms=len(reference.forces),
        reference_forces=reference.forces,
    )
    forces = predicted(predictions, one, "forces")
    if forces is None:
        return Evaluation(**common, status=MISSING)
    difference = forces - reference.forces
    return Evaluation(
        **common,
        status=OK,
        predicted_forces=forces,
        forces_rmse=float(np.sqrt(np.mean(difference**2))),
        forces_mae=float(np.mean(np.abs(difference))),
        forces_max_error=float(np.linalg.norm(difference, axis=1).max()),
    )


kind = Kind(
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
    benchmark=Benchmark,
    evaluation=Evaluation,
    headline="forces_mae",
    evaluate=evaluate,
)
