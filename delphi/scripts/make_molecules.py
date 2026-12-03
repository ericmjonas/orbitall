"""Write the standard test molecules to delphi/data/molecules/.

Each one is a QCElemental molecule file (QCSchema JSON): symbols, geometry in
bohr, charge and multiplicity.

The geometries come from ASE's copy of the G2 test set (MP2(full)/6-31G(d)
geometries). We don't optimize or change them. The three ions use the neutral
molecule's geometry, so they aren't at their own minimum.

Run it from anywhere, in the project's env:

    python delphi/scripts/make_molecules.py
"""

import sys
from pathlib import Path

import ase
import qcelemental
import structlog
from ase.build import molecule
from qcelemental.models.v2 import Molecule

MOLECULE_DIR = Path(__file__).resolve().parent.parent / "data" / "molecules"

# (file name, name in ASE's G2 set, charge, multiplicity, note).
# Multiplicity is 2S + 1: 1 for a singlet, 2 for a doublet, 3 for a triplet.
MOLECULES = [
    # Closed-shell, neutral
    ("h2", "H2", 0, 1, ""),
    ("lih", "LiH", 0, 1, ""),
    ("ch4", "CH4", 0, 1, ""),
    ("nh3", "NH3", 0, 1, ""),
    ("h2o", "H2O", 0, 1, ""),
    ("hf", "HF", 0, 1, ""),
    ("co", "CO", 0, 1, ""),
    ("n2", "N2", 0, 1, ""),
    ("hcn", "HCN", 0, 1, ""),
    ("c2h2", "C2H2", 0, 1, ""),
    ("c2h4", "C2H4", 0, 1, ""),
    ("c2h6", "C2H6", 0, 1, ""),
    ("h2co", "H2CO", 0, 1, ""),
    ("ch3oh", "CH3OH", 0, 1, ""),
    ("h2o2", "H2O2", 0, 1, ""),
    ("co2", "CO2", 0, 1, ""),
    ("f2", "F2", 0, 1, ""),
    ("hcl", "HCl", 0, 1, ""),
    ("h2s", "SH2", 0, 1, ""),
    ("sih4", "SiH4", 0, 1, ""),
    ("cl2", "Cl2", 0, 1, ""),
    ("benzene", "C6H6", 0, 1, ""),
    # Open-shell, neutral
    ("oh", "OH", 0, 2, ""),
    ("ch3", "CH3", 0, 2, ""),
    ("no", "NO", 0, 2, ""),
    ("o2", "O2", 0, 3, ""),
    ("ch2-triplet", "CH2_s3B1d", 0, 3, ""),
    # Ions, at the neutral molecule's geometry
    ("h2o-cation", "H2O", 1, 2, "At the geometry of neutral H2O."),
    ("oh-anion", "OH", -1, 1, "At the geometry of neutral OH."),
    ("cn-anion", "CN", -1, 1, "At the geometry of neutral CN."),
]


def qcelemental_molecule(name, g2_name, charge, multiplicity, note):
    atoms = molecule(g2_name)
    unpaired = int(round(atoms.get_initial_magnetic_moments().sum()))
    if charge == 0 and unpaired != multiplicity - 1:
        raise ValueError(
            f"{name}: multiplicity {multiplicity} but G2 has {unpaired} unpaired"
        )
    angstrom_per_bohr = qcelemental.constants.bohr2angstroms
    comment = f"G2 test set geometry (MP2(full)/6-31G(d)), ASE name {g2_name}."
    # QCElemental checks that the charge and multiplicity are possible.
    return Molecule(
        name=name,
        comment=f"{comment} {note}".strip(),
        symbols=atoms.get_chemical_symbols(),
        geometry=(atoms.get_positions() / angstrom_per_bohr).round(12),
        molecular_charge=charge,
        molecular_multiplicity=multiplicity,
        # Keep the atoms where they are: don't recenter or rotate.
        fix_com=True,
        fix_orientation=True,
        # QCElemental writes its own provenance, so ours goes in extras.
        extras={
            "g2_name": g2_name,
            "geometry_from": f"ASE {ase.__version__}",
            "made_by": "delphi/scripts/make_molecules.py",
            "angstrom_per_bohr": angstrom_per_bohr,
        },
    )


def main():
    structlog.configure(logger_factory=structlog.PrintLoggerFactory(file=sys.stderr))
    log = structlog.get_logger()
    MOLECULE_DIR.mkdir(parents=True, exist_ok=True)
    for name, g2_name, charge, multiplicity, note in MOLECULES:
        data = qcelemental_molecule(name, g2_name, charge, multiplicity, note)
        path = MOLECULE_DIR / f"{name}.json"
        path.write_text(data.model_dump_json(indent=1) + "\n")
        log.info("wrote molecule", name=name, atoms=len(data.symbols), path=str(path))


if __name__ == "__main__":
    main()
