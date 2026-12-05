"""The columns of molsim's Parquet schemas, defined once.

Each `Column` fixes a name's meaning, unit, shape and Arrow type. A file can't
choose its own units: `forces` is always minus the gradient, in eV/Å, one row
of three numbers per atom. Units are strings that `orbitall.units` (pint) can
read. See `UNITS.md` at the root of the repo.

`state()` gives the columns of one `AtomState`, under a prefix. `SINGLEPOINT`
and `MORE_PROPERTIES` are the result columns. `orbitall.molsim.schema` builds
the schemas from these.
"""

from dataclasses import dataclass, replace

import pyarrow as pa


def per_atom(kind):
    """A list with one entry per atom (or per orbital), none of them null."""
    return pa.list_(pa.field("element", kind, nullable=False))


def fixed(count):
    """A fixed number of float64s, none of them null."""
    return pa.list_(pa.field("element", pa.float64(), nullable=False), count)


VECTOR = fixed(3)
VECTORS = per_atom(VECTOR)  # N x 3
FLOATS = per_atom(pa.float64())


@dataclass(frozen=True)
class Column:
    """One column: what its name means.

    `shape` says how long each row's value is: "natoms", "natoms,3",
    "hessian" (the upper triangle of a 3N x 3N matrix), "orbitals" (any
    length), "3", "3,3", or None for a single value. `state` is the prefix of
    the `AtomState` whose atoms the shape counts.
    """

    name: str
    kind: pa.DataType
    doc: str
    unit: str | None = None
    shape: str | None = None
    required: bool = False
    state: str = ""
    # Whether it is one of the four columns every AtomState has.
    core: bool = False

    @property
    def field(self):
        metadata = {}
        if self.unit:
            metadata["unit"] = self.unit
        if self.shape:
            metadata["shape"] = self.shape
        return pa.field(
            self.name, self.kind, nullable=not self.required, metadata=metadata or None
        )

    def with_prefix(self, prefix, required=None):
        """The same column for the state with this prefix: `final_energy`."""
        return replace(
            self,
            name=prefix + self.name,
            state=prefix,
            required=self.required if required is None else required,
        )


STATE = [
    Column(
        "atomicnos",
        per_atom(pa.uint8()),
        "Atomic numbers.",
        shape="natoms",
        required=True,
        core=True,
    ),
    Column("positions", VECTORS, "Positions.", "angstrom", "natoms,3", True, core=True),
    Column("charge", pa.int32(), "The total charge.", "e", required=True, core=True),
    Column(
        "multiplicity",
        pa.int32(),
        "2S + 1: 1 for a singlet, 2 for a doublet.",
        required=True,
        core=True,
    ),
    Column("velocities", VECTORS, "Velocities.", "angstrom / fs", "natoms,3"),
    Column(
        "masses",
        FLOATS,
        "Masses. Null means nobody chose them, not standard atomic weights.",
        "amu",
        "natoms",
    ),
]

META = Column(
    "meta",
    pa.string(),
    "One JSON object for the row: its name, where it came from, the program and "
    "method that computed it. No required keys.",
)

SINGLEPOINT = [
    Column(
        "energy",
        pa.float64(),
        "The total energy as the method defines it, with the nuclear repulsion "
        "and any dispersion term. Nothing subtracted.",
        "eV",
        required=True,
    ),
    Column(
        "forces",
        VECTORS,
        "Minus the gradient of `energy`.",
        "eV / angstrom",
        "natoms,3",
        True,
    ),
]


def scalar(name, doc, unit=None, kind=None):
    return Column(name, kind or pa.float64(), doc, unit)


def each_atom(name, doc, unit=None):
    return Column(name, FLOATS, doc, unit, "natoms")


def each_orbital(name, doc, unit=None):
    return Column(name, FLOATS, doc, unit, "orbitals")


CHARGE_SCHEMES = ["mulliken", "lowdin", "nbo", "hirshfeld", "mbis"]
SPIN_SCHEMES = ["mulliken", "lowdin", "nbo"]
ENERGY_PARTS = {
    "nuclear_repulsion_energy": "The repulsion between the nuclei.",
    "one_electron_energy": "The one-electron (core Hamiltonian) energy.",
    "two_electron_energy": "The Coulomb repulsion and exact exchange.",
    "xc_energy": "The functional's exchange-correlation energy.",
    "vv10_energy": "The VV10 nonlocal correlation energy.",
    "dispersion_energy": "A dispersion correction added to the functional.",
}

MORE_PROPERTIES = [
    Column(
        "hessian",
        FLOATS,
        "The upper triangle of the second derivatives of `energy` in Cartesian "
        "coordinates, row by row. Not mass-weighted. Coordinates are x, y, z of "
        "atom 1, then atom 2.",
        "eV / angstrom ** 2",
        "hessian",
    ),
    Column(
        "dipole",
        VECTOR,
        "The dipole of nuclei and electrons, about the origin of `positions`.",
        "e * angstrom",
        "3",
    ),
    Column(
        "quadrupole",
        fixed(9),
        "The sum of charge x r x r about the same origin, row by row. Not traceless.",
        "e * angstrom ** 2",
        "3,3",
    ),
    Column(
        "polarizability",
        fixed(9),
        "The static dipole polarizability, row by row.",
        "e ** 2 * angstrom ** 2 / eV",
        "3,3",
    ),
    *[
        each_atom(f"{scheme}_charges", f"Partial charges, by the {scheme} scheme.", "e")
        for scheme in CHARGE_SCHEMES
    ],
    *[
        each_atom(
            f"{scheme}_spins",
            f"Unpaired electrons on each atom, by the {scheme} scheme.",
        )
        for scheme in SPIN_SCHEMES
    ],
    scalar("s_squared", "<S^2>. Its ideal value is S(S + 1)."),
    each_orbital("orbital_energies_alpha", "Orbital energies, lowest first.", "eV"),
    each_orbital(
        "orbital_energies_beta",
        "The same for beta spin. Null for a restricted calculation.",
        "eV",
    ),
    each_orbital("orbital_occupations_alpha", "Electrons in each orbital."),
    each_orbital(
        "orbital_occupations_beta",
        "The same for beta spin. Null for a restricted calculation.",
    ),
    scalar("homo_energy_alpha", "The highest occupied orbital's energy.", "eV"),
    scalar("homo_energy_beta", "The same for beta spin.", "eV"),
    scalar("lumo_energy_alpha", "The lowest unoccupied orbital's energy.", "eV"),
    scalar("lumo_energy_beta", "The same for beta spin.", "eV"),
    *[scalar(name, doc, "eV") for name, doc in ENERGY_PARTS.items()],
    scalar("scf_converged", "Whether the SCF loop converged.", kind=pa.bool_()),
    scalar("n_scf_steps", "How many SCF steps were taken.", kind=pa.int32()),
    scalar("n_basis", "The number of basis functions.", kind=pa.int32()),
    scalar(
        "n_ecp_electrons",
        "Electrons replaced by effective core potentials.",
        kind=pa.int32(),
    ),
    scalar(
        "integrated_electrons",
        "The density summed over the integration grid. How far it is from the "
        "true count shows how good the grid is.",
    ),
    Column(
        "warnings",
        per_atom(pa.string()),
        "The program's warnings.",
    ),
]

BY_NAME = {
    column.name: column for column in [*STATE, META, *SINGLEPOINT, *MORE_PROPERTIES]
}


def state(prefix="", optional=False):
    """The columns of one `AtomState`, under a prefix such as "final_".

    If `optional`, a row may have no such state: then all its columns are
    null in that row.
    """
    return [
        column.with_prefix(prefix, required=column.required and not optional)
        for column in STATE
    ]


def column(name, prefix="", required=False):
    """A column by name, for a schema of your own.

    With a prefix it belongs to the state with that prefix: `final_energy`,
    whose shape is counted against `final_atomicnos`. Whether it must be
    filled in is the schema's choice, so it is optional unless you say so.
    """
    if name not in BY_NAME:
        raise KeyError(f"molsim has no column called {name!r}")
    return BY_NAME[name].with_prefix(prefix, required=required)


def describe_kind(kind):
    """A column's type in a few words, for the documentation."""
    while pa.types.is_list(kind) or pa.types.is_fixed_size_list(kind):
        kind = kind.value_type
    return {"string": "text", "double": "float64"}.get(str(kind), str(kind))


def markdown_table(column_list):
    """A Markdown table of some columns, for `docs/molsim.md`."""
    lines = [
        "| Column | Type | Shape | Unit | Required | Meaning |",
        "|---|---|---|---|---|---|",
    ]
    for item in column_list:
        shape = item.shape or ("any" if pa.types.is_list(item.kind) else "1")
        cells = [
            f"`{item.name}`",
            describe_kind(item.kind),
            shape.replace(",", " × "),
            f"`{item.unit}`" if item.unit else "",
            "yes" if item.required else "",
            item.doc.replace("|", "\\|"),
        ]
        lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


# The tables in docs/molsim.md, by the name in their marker comment.
DOCUMENTED = {
    "state": [*STATE, META],
    "singlepoint": SINGLEPOINT,
    "properties": MORE_PROPERTIES,
}


def update_document(text):
    """A document's text with each marked table replaced by the current one.

    A table sits between `<!-- columns: NAME -->` and `<!-- end columns -->`.
    """
    for name, column_list in DOCUMENTED.items():
        start = f"<!-- columns: {name} -->"
        end = "<!-- end columns -->"
        before, found, rest = text.partition(start)
        if not found:
            raise ValueError(f"the document has no {start} marker")
        after = rest.partition(end)[2]
        text = f"{before}{start}\n{markdown_table(column_list)}\n{end}{after}"
    return text


if __name__ == "__main__":
    import sys
    from pathlib import Path

    for name in sys.argv[1:]:
        path = Path(name)
        path.write_text(
            update_document(path.read_text(encoding="utf-8")), encoding="utf-8"
        )
