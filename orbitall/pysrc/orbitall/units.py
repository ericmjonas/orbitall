"""The project's units and conversion factors, from pint.

Get every unit and conversion factor from here; see `UNITS.md` at the root of
the repo.

    from orbitall import units

    units.Quantity(1.0, "hartree").to("eV").magnitude
    units.angstrom  # any pint unit, by name

`import orbitall` doesn't load this module, so code that needs no units
doesn't pay for importing pint.
"""

import pint

# One registry for the whole project: pint refuses to combine quantities from
# two registries.
registry = pint.UnitRegistry()
Quantity = registry.Quantity


def __getattr__(name):
    """Look up any other name, such as `angstrom` or `eV`, as a pint unit."""
    if name.startswith("__"):
        raise AttributeError(name)
    try:
        return getattr(registry, name)
    except pint.UndefinedUnitError:
        raise AttributeError(f"pint has no unit called {name!r}") from None
