"""What a kind is, and what the kinds share."""

from collections.abc import Callable
from dataclasses import dataclass

import pyarrow as pa
import pyarrow.compute as pc


@dataclass(frozen=True)
class Kind:
    """One kind of benchmark.

    `evaluate(reference, predicted, structures)` takes the three tables and
    gives the evaluation's columns as a dict: `name`, `status` and the kind's
    own columns. The caller adds the rest of the keys.
    """

    name: str
    description: str
    row: str  # what one row is: "reaction" or "structure"
    key: str  # the column that names a row of the benchmark file
    requires: frozenset  # the prediction columns it reads
    benchmark: pa.Schema  # the schema of its benchmark file
    evaluation: pa.Schema  # the schema of the evaluation it gives
    headline: str  # the evaluation's main number, for summaries
    evaluate: Callable  # see above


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
