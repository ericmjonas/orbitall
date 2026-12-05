# Units

**Get every unit and conversion factor from `orbitall.units`**, which holds the
project's one [pint](https://pint.readthedocs.io) unit registry. Don't type
physical constants or conversion factors into code, and don't take them from
ASE, SciPy or QCElemental. Then every part of the project converts with the
same values.

```python
from orbitall import units

units.Quantity(1.0, "hartree").to("eV").magnitude  # 27.21138624598103
positions = units.Quantity(coordinates, "bohr").to("angstrom").magnitude
force = 0.1 * units.eV / units.angstrom  # any pint unit, by name
```

`import orbitall` doesn't load `orbitall.units`, so code that needs no units
doesn't pay the 0.1 seconds that importing pint takes.

Always use `orbitall.units`, not a registry of your own
(`pint.UnitRegistry()`): pint refuses to combine quantities from two
registries. The registry itself is `orbitall.units.registry`.

Not all existing code does this yet. Delphi's Rust code, for one, has its own
Ångström-per-bohr constant. New code must.

## Which units we store

Molecules and their properties are stored in the units ASE uses: Ångström for
lengths, eV for energies, and what follows from them, such as eV/Å for forces.
Velocities are the exception: they are in Å/fs, not ASE's own velocity unit.
The values of those units come from pint, not from ASE; see below.

Delphi computes in atomic units (bohr and Hartree), as quantum chemistry
programs do.

## pint and ASE give different values

pint 0.26.2 uses the CODATA 2022 constants, the current recommended values.
ASE 3.29.0 uses CODATA 2014 by default, so that old results stay reproducible.
The units have the same names, but their values differ slightly:

| One | In | pint (ours) | ASE | Relative difference |
|---|---|---|---|---|
| Hartree | eV | 27.21138624598103 | 27.211386024367243 | 8.1e-9 |
| bohr | Å | 0.5291772105438828 | 0.5291772105638411 | −3.8e-11 |
| kcal/mol | eV | 0.043364104241800934 | 0.04336410390059322 | 7.9e-9 |
| kJ/mol | eV | 0.010364269656262175 | 0.010364269574711572 | 7.9e-9 |
| Boltzmann's constant | eV/K | 8.617333262145179e-05 | 8.617330337217213e-05 | 3.4e-7 |
| atomic mass unit | kg | 1.66053906892e-27 | 1.66053904e-27 | 1.7e-8 |
| femtosecond | Å √(amu/eV), ASE's time unit | 0.09822694743391455 | 0.09822694788464063 | −4.6e-9 |
| GPa | eV/Å³ | 0.006241509074460764 | 0.006241509125883258 | −8.2e-9 |
| debye | e Å | 0.208194332709356 | 0.20819433442462576 | −8.2e-9 |

Measured on 2026-12-05.

**This matters for total energies.** A total energy of −38,800 eV, typical of
the OMol25 dataset, differs by 0.3 meV between the two conversions from
Hartree. That is more than the 0.13 meV to which
[orca-01](research/orca-01/README.md) reproduced the dataset. Energy
differences and forces are small numbers, so for them the difference is far
below anything we measure.

So:

- **Data that others converted with ASE's values is not in our units exactly.**
  OMol25 is: fairchem converts ORCA's Hartree to eV with ASE. To compare it
  with our own numbers, convert it back to Hartree with ASE's value first, then
  to eV with pint's. Record which conversion a stored dataset used.
- **Don't mix `ase.units` and `orbitall.units` in one calculation.** Code that
  hands numbers to ASE, such as an ASE calculator or its molecular dynamics,
  should convert at that boundary and say so.
- `research/orca-01` compares with OMol25 using ASE's values on purpose, since
  that is how the dataset was made.

## A pint habit to know

pint keeps "per mole" as a dimension, so `kcal/mol` doesn't convert to eV
directly. Divide by Avogadro's constant:

```python
units.Quantity(1.0, "kcal/mol / avogadro_constant").to("eV")
```
