"""The `forces` kind: the force on every atom of one structure.

Its columns are described in `orbitall/docs/ABINITEST.md`.
"""

import numpy as np
import pyarrow as pa

from orbitall.abinitest.datamodel import EVALUATION_KEYS, META, named, text
from orbitall.abinitest.kinds.base import Kind, names_of
from orbitall.molsim import codec, schema

# fmt: off
benchmark = pa.schema(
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

# fmt: off
evaluation = pa.schema(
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


def evaluate(reference, predicted, structures):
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
    benchmark=benchmark,
    evaluation=evaluation,
    headline="forces_mae",
    evaluate=evaluate,
)
