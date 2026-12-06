"""The kinds of benchmark.

A kind says what a benchmark file holds, what it needs of a prediction, how
to set a prediction against it, and what the evaluation it gives holds. Each
kind is one module here, with the same four names:

- `benchmark`: the schema of its benchmark file
- `evaluation`: the schema of the evaluation it gives
- `evaluate`: the function that sets a prediction against a benchmark
- `kind`: the `Kind` that names them and describes it

To add a kind, add a module and list it in `KINDS` below. Nothing else in
abinitest knows about any one kind.

Which methods are evaluated as which kinds is in a methods file, which
`load_methods` reads. Ours is `abinitest/methods.yaml` at the root of the repo.
"""

from pathlib import Path

import yaml

from orbitall.abinitest import datamodel
from orbitall.abinitest.kinds import absolute_energy, forces, relative_energy
from orbitall.abinitest.kinds.base import Kind

__all__ = [
    "KINDS",
    "Kind",
    "absolute_energy",
    "forces",
    "get",
    "kinds_of",
    "load_methods",
    "relative_energy",
]

KINDS = {
    module.kind.name: module.kind
    for module in (relative_energy, absolute_energy, forces)
}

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


# Which methods are evaluated as which kinds.


def check_kinds(kinds, where):
    if not isinstance(kinds, list) or set(kinds) - set(KINDS):
        raise ValueError(
            f"{where}: kinds must be a list of {sorted(KINDS)}, not {kinds!r}"
        )
    return frozenset(kinds)


def load_methods(path):
    """Which kinds of benchmark each method is evaluated as, from a YAML file.

    It gives {method: (kinds, {(dataset, tag): kinds})}: what the method can
    always be evaluated as, and the predictions that differ.
    """
    content = Path(path).read_text(encoding="utf-8")
    methods = {}
    for method, entry in (yaml.safe_load(content) or {}).items():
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
            f"{method} isn't in the methods file, so nothing says which kinds "
            "of benchmark it can be evaluated as; add it there"
        )
    always, differing = methods[method]
    return differing.get((dataset, tag), always)
