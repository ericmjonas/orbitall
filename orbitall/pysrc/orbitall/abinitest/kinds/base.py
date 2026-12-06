"""What a kind is, and what the kinds share."""

from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class Kind:
    """One kind of benchmark.

    `evaluate(reference, predictions, structures, labels)` sets what a method
    predicted against one row of the benchmark, and gives one row of the
    evaluation:

    - `reference` is the benchmark's row, a `benchmark` object.
    - `predictions` is the method's `Prediction`s, as a dict by structure_id.
    - `structures` is the dataset's `Structure`s, as a dict by structure_id.
    - `labels` is the evaluation's `dataset`, `method`, `benchmark_tag` and
      `prediction_tag`, as a dict to pass on to the `evaluation` class.
    """

    name: str
    description: str
    row: str  # what one row is: "reaction" or "structure"
    key: str  # the column that names a row of the benchmark file
    requires: frozenset  # the prediction columns it reads
    benchmark: type  # the class of a row of its benchmark file
    evaluation: type  # the class of a row of the evaluation it gives
    headline: str  # the evaluation's main number, for summaries
    evaluate: Callable  # see above


def predicted(predictions, structure_id, column):
    """What a method predicted for one structure, such as its `energy`. None
    if it has no row for the structure, or nothing in that column."""
    prediction = predictions.get(structure_id)
    return None if prediction is None else getattr(prediction, column)


def n_atoms(structure_id, structures, predictions):
    """How many atoms a structure has, or None if neither the dataset nor the
    predictions have it."""
    for rows in (structures, predictions):
        if structure_id in rows:
            return rows[structure_id].state.n_atoms
    return None


def name_of(structure_id, structures):
    """A structure's name in its dataset, or its id if the dataset lacks it."""
    structure = structures.get(structure_id)
    return structure_id if structure is None else structure.name
