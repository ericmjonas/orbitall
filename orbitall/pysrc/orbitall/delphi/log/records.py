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


def fields(record):
    """A record's fields as a dict, in order, to emit as an event's fields."""
    return {
        field.name: getattr(record, field.name) for field in dataclasses.fields(record)
    }


def parse(record_type, event):
    """Make a record from an event's fields, ignoring the event's other keys.
    Returns None if a field is missing."""
    names = [field.name for field in dataclasses.fields(record_type)]
    if any(name not in event for name in names):
        return None
    return record_type(**{name: event[name] for name in names})
