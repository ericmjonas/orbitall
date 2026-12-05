"""Molsim's Parquet schemas, as plain pyarrow schemas.

There are three, and each includes the one before it:

- `state`: the columns of one `AtomState`, and `meta`.
- `singlepoint`: those, and `energy` and `forces`.
- `properties`: those, and every other property, each optional.

A column's name fixes its meaning, unit, shape and sign. Units are ASE's (Å,
eV, atomic mass units), except velocities, which are in Å/fs; see `UNITS.md`
at the root of the repo. Each field carries its unit as metadata, as a string
`orbitall.units.Quantity` can read. Missing values are null, never NaN.

`N` below is the number of atoms in the row. The tables in `docs/molsim.md`
list these columns by hand: when you change one here, change its row there.
"""

import json

import pyarrow as pa

VERSION = "1.0.0"


def each(kind):
    """A list of values, none of them null: one per atom, or per orbital."""
    return pa.list_(pa.field("element", kind, nullable=False))


def fixed(count):
    """Exactly `count` float64s, none of them null."""
    return pa.list_(pa.field("element", pa.float64(), nullable=False), count)


ATOMICNOS = each(pa.uint8())  # N
FLOATS = each(pa.float64())  # N, or one per orbital
VECTORS = each(fixed(3))  # N x 3

ANGSTROM = {"unit": "angstrom"}
EV = {"unit": "eV"}
CHARGE = {"unit": "e"}


def state_fields(prefix=""):
    """The fields of one `AtomState`, with names that start with `prefix`.

    Use a prefix such as "final_" to hold several states in one row.
    """
    return [
        pa.field(prefix + "atomicnos", ATOMICNOS, nullable=False),
        pa.field(prefix + "positions", VECTORS, nullable=False, metadata=ANGSTROM),
        # The total charge.
        pa.field(prefix + "charge", pa.int32(), nullable=False, metadata=CHARGE),
        # 2S + 1: 1 for a singlet, 2 for a doublet.
        pa.field(prefix + "multiplicity", pa.int32(), nullable=False),
        pa.field(prefix + "velocities", VECTORS, metadata={"unit": "angstrom / fs"}),
        # Null means nobody chose them, not standard atomic weights.
        pa.field(prefix + "masses", FLOATS, metadata={"unit": "amu"}),
    ]


def named(name):
    """The file metadata that says which schema a file follows."""
    return {"molsim": json.dumps({"schema": name, "version": VERSION})}


state = pa.schema(
    [
        *state_fields(),
        # One JSON object per row, as text: its name, where it came from, the
        # program and method that computed it. No required keys.
        pa.field("meta", pa.string()),
    ],
    metadata=named("molsim.state"),
)

singlepoint = pa.schema(
    [
        *state,
        # The total energy as the method defines it, with the nuclear
        # repulsion and any dispersion term. Nothing subtracted.
        pa.field("energy", pa.float64(), nullable=False, metadata=EV),
        # Minus the gradient of `energy`.
        pa.field("forces", VECTORS, nullable=False, metadata={"unit": "eV / angstrom"}),
    ],
    metadata=named("molsim.singlepoint"),
)

properties = pa.schema(
    [
        *singlepoint,
        # The upper triangle of the 3N x 3N matrix of second derivatives of
        # `energy` in Cartesian coordinates, row by row: 3N(3N + 1)/2 numbers.
        # Not mass-weighted. Coordinates are x, y, z of atom 1, then atom 2.
        pa.field("hessian", FLOATS, metadata={"unit": "eV / angstrom ** 2"}),
        # Of nuclei and electrons, about the origin of `positions`.
        pa.field("dipole", fixed(3), metadata={"unit": "e * angstrom"}),
        # 3 x 3, row by row: the sum of charge x r x r about the same origin.
        # Not traceless.
        pa.field("quadrupole", fixed(9), metadata={"unit": "e * angstrom ** 2"}),
        # 3 x 3, row by row. Static.
        pa.field(
            "polarizability", fixed(9), metadata={"unit": "e ** 2 * angstrom ** 2 / eV"}
        ),
        # Partial charges, one per atom, by scheme. There is no bare
        # `charges`: it would be one letter from `charge`, the total.
        pa.field("mulliken_charges", FLOATS, metadata=CHARGE),
        pa.field("lowdin_charges", FLOATS, metadata=CHARGE),
        pa.field("nbo_charges", FLOATS, metadata=CHARGE),
        pa.field("hirshfeld_charges", FLOATS, metadata=CHARGE),
        pa.field("mbis_charges", FLOATS, metadata=CHARGE),
        # Unpaired electrons on each atom, by scheme.
        pa.field("mulliken_spins", FLOATS),
        pa.field("lowdin_spins", FLOATS),
        pa.field("nbo_spins", FLOATS),
        # <S^2>. Its ideal value is S(S + 1).
        pa.field("s_squared", pa.float64()),
        # One per orbital, lowest first. The beta ones are null for a
        # restricted calculation.
        pa.field("orbital_energies_alpha", FLOATS, metadata=EV),
        pa.field("orbital_energies_beta", FLOATS, metadata=EV),
        pa.field("orbital_occupations_alpha", FLOATS),
        pa.field("orbital_occupations_beta", FLOATS),
        # For data that has these but not every orbital energy.
        pa.field("homo_energy_alpha", pa.float64(), metadata=EV),
        pa.field("homo_energy_beta", pa.float64(), metadata=EV),
        pa.field("lumo_energy_alpha", pa.float64(), metadata=EV),
        pa.field("lumo_energy_beta", pa.float64(), metadata=EV),
        # Parts of `energy`.
        pa.field("nuclear_repulsion_energy", pa.float64(), metadata=EV),
        pa.field("one_electron_energy", pa.float64(), metadata=EV),
        pa.field("two_electron_energy", pa.float64(), metadata=EV),
        pa.field("xc_energy", pa.float64(), metadata=EV),
        pa.field("vv10_energy", pa.float64(), metadata=EV),
        pa.field("dispersion_energy", pa.float64(), metadata=EV),
        # Diagnostics.
        pa.field("scf_converged", pa.bool_()),
        pa.field("n_scf_steps", pa.int32()),
        pa.field("n_basis", pa.int32()),
        pa.field("n_ecp_electrons", pa.int32()),
        # The density summed over the integration grid. How far it is from
        # the true count shows how good the grid is.
        pa.field("integrated_electrons", pa.float64()),
        pa.field("warnings", each(pa.string())),
    ],
    metadata=named("molsim.properties"),
)
