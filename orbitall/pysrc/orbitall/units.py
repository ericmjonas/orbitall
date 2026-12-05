"""The project's units and conversion factors, from pint.

Get every unit and conversion factor from here; see `UNITS.md` at the root of
the repo.

    from orbitall import units

    energy = 1.5 * units.hartree
    energy.to(units.eV).magnitude
    units.HARTREE_IN_EV

The units the project uses are named below. Each is pint's, and every number
is worked out by pint when this module loads; none is typed in. To use a unit
that isn't here, add it here.

`import orbitall` doesn't load this module, so code that needs no units
doesn't pay for importing pint.
"""

import pint

# One registry for the whole project: pint refuses to combine quantities from
# two registries.
registry = pint.UnitRegistry()
Quantity = registry.Quantity

# Length
angstrom = registry.angstrom
bohr = registry.bohr

# Energy
eV = registry.eV
hartree = registry.hartree
kcal_per_mol = registry.kcal / registry.mol / registry.avogadro_constant
kJ_per_mol = registry.kJ / registry.mol / registry.avogadro_constant

# Mass, time, charge, temperature
amu = registry.amu
fs = registry.fs
e = registry.elementary_charge
kelvin = registry.kelvin

# Dipole moment
debye = registry.debye

# Constants
boltzmann_constant = registry.boltzmann_constant


def factor(quantity, unit):
    """How many of `unit` one `quantity` is, as a plain number."""
    return (1.0 * quantity).to(unit).magnitude


# Plain numbers, for code that works with bare arrays. "X_IN_Y" is how many Y
# make one X.
HARTREE_IN_EV = factor(hartree, eV)
BOHR_IN_ANGSTROM = factor(bohr, angstrom)
KCAL_PER_MOL_IN_EV = factor(kcal_per_mol, eV)
KJ_PER_MOL_IN_EV = factor(kJ_per_mol, eV)
DEBYE_IN_E_ANGSTROM = factor(debye, e * angstrom)
BOLTZMANN_IN_EV_PER_KELVIN = factor(boltzmann_constant, eV / kelvin)
# Kinetic energy: velocities are stored in Å/fs, so (1/2) m v^2 comes out in
# amu Å^2 / fs^2.
AMU_ANGSTROM2_PER_FS2_IN_EV = factor(amu * angstrom**2 / fs**2, eV)
