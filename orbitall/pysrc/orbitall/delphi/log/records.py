"""The records that are both emitted into the event stream and read back.

Each record is defined once, here. The code that does a calculation emits it:

    logger.info(ScfStep.event, **fields(step))

and a reader of the stream gets the same object back:

    step = parse(ScfStep, event)

The Rust driver emits the same events with the same fields; a test requires
it. Energies are in Hartree.
"""

import dataclasses
from dataclasses import dataclass


@dataclass(frozen=True)
class RunStart:
    """What a calculation was asked to do."""

    event = "run started"

    method: str
    basis: str
    symbols: list[str]
    charge: int
    multiplicity: int  # 2S + 1
    atoms: int
    electrons: int
    basis_functions: int
    max_iterations: int
    energy_tolerance: float
    error_tolerance: float
    diis_vectors: int


@dataclass(frozen=True)
class GridBuilt:
    """The integration grid of a calculation with a density functional."""

    event = "grid built"

    grid_level: int  # 0 to 4; a higher level has more points
    points: int


@dataclass(frozen=True)
class ScfStep:
    """One step of the SCF loop."""

    event = "scf step"

    iteration: int  # counts from 1
    energy: float  # total energy
    energy_change: float  # the energy minus the previous step's
    error: float  # the largest absolute value of F D S - S D F


@dataclass(frozen=True)
class ScfEnd:
    """Where the SCF loop ended up. The event is `scf converged` or
    `scf did not converge`."""

    converged_event = "scf converged"
    not_converged_event = "scf did not converge"

    energy: float  # total energy, with the nuclear repulsion
    nuclear_repulsion_energy: float
    one_electron_energy: float
    two_electron_energy: float
    iterations: int
    orbital_energies: list[float]  # lowest first
    # Only for a density functional:
    xc_energy: float | None = None  # the exchange-correlation energy
    grid_electrons: float | None = None  # the density summed over the grid


def is_optional(field):
    return field.default is not dataclasses.MISSING


def fields(record):
    """A record's fields as a dict, in order, to emit as an event's fields.
    An optional field that is None is left out."""
    return {
        field.name: getattr(record, field.name)
        for field in dataclasses.fields(record)
        if not (is_optional(field) and getattr(record, field.name) is None)
    }


def parse(record_type, event):
    """Make a record from an event's fields, ignoring the event's other keys.
    Returns None if a field is missing, unless the field is optional."""
    values = {}
    for field in dataclasses.fields(record_type):
        if field.name in event:
            values[field.name] = event[field.name]
        elif not is_optional(field):
            return None
    return record_type(**values)
