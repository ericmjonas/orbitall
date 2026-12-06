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


def element(kind):
    """What a list holds: values of one type, none of them null."""
    return pa.field("element", kind, nullable=False)


# One x, y, z.
COORDS_3D_F64 = pa.list_(element(pa.float64()), 3)
# One x, y, z per atom: N x 3.
VECTORS_COORDS_3D = pa.list_(element(COORDS_3D_F64))
# A 3 x 3 matrix, row by row.
MATRIX_3X3_F64 = pa.list_(element(pa.float64()), 9)
# One value per atom, or per orbital.
F64_LIST = pa.list_(element(pa.float64()))
UINT8_LIST = pa.list_(element(pa.uint8()))

META_UNIT_ANGSTROM = {"unit": "angstrom"}
META_UNIT_EV = {"unit": "eV"}
META_UNIT_CHARGE = {"unit": "e"}
META_UNIT_FORCES = {"unit": "eV / angstrom"}


def state_fields(prefix="", optional=False):
    """The fields of one `AtomState`, with names that start with `prefix`.

    Use a prefix such as "final_" to hold several states in one row. If
    `optional`, a row may have no such state, and all the fields can be null.
    """
    return [
        pa.field(prefix + "atomicnos", UINT8_LIST, nullable=optional),
        pa.field(
            prefix + "positions",
            VECTORS_COORDS_3D,
            nullable=optional,
            metadata=META_UNIT_ANGSTROM,
        ),
        # The total charge.
        pa.field(
            prefix + "charge", pa.int32(), nullable=optional, metadata=META_UNIT_CHARGE
        ),
        # 2S + 1: 1 for a singlet, 2 for a doublet.
        pa.field(prefix + "multiplicity", pa.int32(), nullable=optional),
        pa.field(
            prefix + "velocities", VECTORS_COORDS_3D, metadata={"unit": "angstrom / fs"}
        ),
        # Null means nobody chose them, not standard atomic weights.
        pa.field(prefix + "masses", F64_LIST, metadata={"unit": "amu"}),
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
        pa.field("energy", pa.float64(), nullable=False, metadata=META_UNIT_EV),
        # Minus the gradient of `energy`.
        pa.field(
            "forces",
            VECTORS_COORDS_3D,
            nullable=False,
            metadata=META_UNIT_FORCES,
        ),
    ],
    metadata=named("molsim.singlepoint"),
)

properties = pa.schema(
    [
        *singlepoint,
        # The upper triangle of the 3N x 3N matrix of second derivatives of
        # `energy` in Cartesian coordinates, row by row: 3N(3N + 1)/2 numbers.
        # Not mass-weighted. Coordinates are x, y, z of atom 1, then atom 2.
        pa.field("hessian", F64_LIST, metadata={"unit": "eV / angstrom ** 2"}),
        # Of nuclei and electrons, about the origin of `positions`.
        pa.field("dipole", COORDS_3D_F64, metadata={"unit": "e * angstrom"}),
        # 3 x 3, row by row: the sum of charge x r x r about the same origin.
        # Not traceless.
        pa.field("quadrupole", MATRIX_3X3_F64, metadata={"unit": "e * angstrom ** 2"}),
        # 3 x 3, row by row. Static.
        pa.field(
            "polarizability",
            MATRIX_3X3_F64,
            metadata={"unit": "e ** 2 * angstrom ** 2 / eV"},
        ),
        # Partial charges, one per atom, by scheme. There is no bare
        # `charges`: it would be one letter from `charge`, the total.
        pa.field("mulliken_charges", F64_LIST, metadata=META_UNIT_CHARGE),
        pa.field("lowdin_charges", F64_LIST, metadata=META_UNIT_CHARGE),
        pa.field("nbo_charges", F64_LIST, metadata=META_UNIT_CHARGE),
        pa.field("hirshfeld_charges", F64_LIST, metadata=META_UNIT_CHARGE),
        pa.field("mbis_charges", F64_LIST, metadata=META_UNIT_CHARGE),
        # Unpaired electrons on each atom, by scheme.
        pa.field("mulliken_spins", F64_LIST),
        pa.field("lowdin_spins", F64_LIST),
        pa.field("nbo_spins", F64_LIST),
        # <S^2>. Its ideal value is S(S + 1).
        pa.field("s_squared", pa.float64()),
        # One per orbital, lowest first. The beta ones are null for a
        # restricted calculation.
        pa.field("orbital_energies_alpha", F64_LIST, metadata=META_UNIT_EV),
        pa.field("orbital_energies_beta", F64_LIST, metadata=META_UNIT_EV),
        pa.field("orbital_occupations_alpha", F64_LIST),
        pa.field("orbital_occupations_beta", F64_LIST),
        # For data that has these but not every orbital energy.
        pa.field("homo_energy_alpha", pa.float64(), metadata=META_UNIT_EV),
        pa.field("homo_energy_beta", pa.float64(), metadata=META_UNIT_EV),
        pa.field("lumo_energy_alpha", pa.float64(), metadata=META_UNIT_EV),
        pa.field("lumo_energy_beta", pa.float64(), metadata=META_UNIT_EV),
        # Parts of `energy`.
        pa.field("nuclear_repulsion_energy", pa.float64(), metadata=META_UNIT_EV),
        pa.field("one_electron_energy", pa.float64(), metadata=META_UNIT_EV),
        pa.field("two_electron_energy", pa.float64(), metadata=META_UNIT_EV),
        pa.field("xc_energy", pa.float64(), metadata=META_UNIT_EV),
        pa.field("vv10_energy", pa.float64(), metadata=META_UNIT_EV),
        pa.field("dispersion_energy", pa.float64(), metadata=META_UNIT_EV),
        # Diagnostics.
        pa.field("scf_converged", pa.bool_()),
        pa.field("n_scf_steps", pa.int32()),
        pa.field("n_basis", pa.int32()),
        pa.field("n_ecp_electrons", pa.int32()),
        # The density summed over the integration grid. How far it is from
        # the true count shows how good the grid is.
        pa.field("integrated_electrons", pa.float64()),
    ],
    metadata=named("molsim.properties"),
)
