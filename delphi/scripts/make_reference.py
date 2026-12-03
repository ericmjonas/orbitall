"""Make reference energies and gradients with PySCF.

For each closed-shell molecule in delphi/data/molecules/, this runs
Hartree-Fock in one basis and writes a QCElemental result file (QCSchema JSON)
to delphi/data/reference/pyscf/hf_<basis>/<molecule>.json.

PySCF is given the basis functions Delphi itself uses, so it needs the
`orbitall` package built. Run it from anywhere, in the project's env:

    python delphi/scripts/make_reference.py --basis def2-svp
    python delphi/scripts/make_reference.py --basis def2-svp h2o nh3

It skips results that already exist, unless you pass --force.

Notes:

- Only singlets are run, with restricted Hartree-Fock. Open-shell molecules are
  skipped until Delphi can run them.
- The result is the gradient of the energy, in Hartree/bohr. Forces are minus
  the gradient. The energy is in the result's properties.
"""

import sys
import time
from pathlib import Path

import click
import numpy as np
import pyscf
import structlog
from pyscf import scf
from qcelemental.models.v2 import AtomicInput, AtomicResult, Molecule

from orbitall import delphi
from orbitall.delphi.reference import pyscf_molecule

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
METHOD = "hf"

# PySCF's settings. The tolerances are far tighter than the 1e-8 Hartree our
# tests compare to.
KEYWORDS = {"conv_tol": 1e-12, "conv_tol_grad": 1e-8, "max_cycle": 200}


def run(path, basis_name):
    """Run PySCF for one molecule file and return a QCElemental result."""
    molecule = Molecule.model_validate_json(path.read_text())
    delphi_molecule = delphi.Molecule.from_qcschema(path)
    mol = pyscf_molecule(delphi_molecule, delphi.Basis(delphi_molecule, basis_name))

    started = time.monotonic()
    mf = scf.RHF(mol)
    mf.conv_tol = KEYWORDS["conv_tol"]
    mf.conv_tol_grad = KEYWORDS["conv_tol_grad"]
    mf.max_cycle = KEYWORDS["max_cycle"]
    mf.kernel()
    if not mf.converged:
        raise RuntimeError(f"{path.stem}: PySCF did not converge")
    gradient = mf.nuc_grad_method().kernel()

    summary = mf.scf_summary
    properties = {
        "calcinfo_natom": mol.natm,
        "calcinfo_nbasis": int(mol.nao),
        "calcinfo_nmo": int(mf.mo_energy.size),
        "calcinfo_nalpha": int(mol.nelec[0]),
        "calcinfo_nbeta": int(mol.nelec[1]),
        "nuclear_repulsion_energy": float(summary["nuc"]),
        "scf_one_electron_energy": float(summary["e1"]),
        "scf_two_electron_energy": float(summary["e2"]),
        "scf_total_energy": float(mf.e_tot),
        "scf_dipole_moment": mf.dip_moment(unit="AU", verbose=0),
        "scf_total_gradient": gradient,
        "scf_iterations": int(mf.cycles),
        "return_energy": float(mf.e_tot),
        "return_gradient": gradient,
    }
    input_data = AtomicInput(
        molecule=molecule,
        specification={
            "driver": "gradient",
            "model": {"method": METHOD, "basis": basis_name},
            "keywords": KEYWORDS,
            "program": "pyscf",
        },
    )
    return AtomicResult(
        input_data=input_data,
        molecule=molecule,
        properties=properties,
        return_result=gradient,
        success=True,
        provenance={
            "creator": "PySCF",
            "version": pyscf.__version__,
            "routine": "delphi/scripts/make_reference.py",
        },
        extras={
            "reference": "RHF",
            "orbital_energies": [float(value) for value in np.sort(mf.mo_energy)],
            "wall_seconds": round(time.monotonic() - started, 2),
        },
    )


@click.command()
@click.option(
    "--basis", required=True, help="A basis set Delphi has, such as def2-svp."
)
@click.option("--force", is_flag=True, help="Recompute results that already exist.")
@click.argument("names", nargs=-1)
def main(basis, force, names):
    """Run Hartree-Fock in BASIS for the molecules NAMES, or for all of them."""
    structlog.configure(logger_factory=structlog.PrintLoggerFactory(file=sys.stderr))
    basis = basis.lower()
    out_dir = DATA_DIR / "reference" / "pyscf" / f"{METHOD}_{basis}"
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = sorted((DATA_DIR / "molecules").glob("*.json"))
    if names:
        missing = set(names) - {path.stem for path in paths}
        if missing:
            raise click.ClickException(
                f"no such molecule: {', '.join(sorted(missing))}"
            )
        paths = [path for path in paths if path.stem in names]
    for path in paths:
        log = structlog.get_logger().bind(
            molecule=path.stem, method=METHOD, basis=basis
        )
        if delphi.Molecule.from_qcschema(path).multiplicity != 1:
            log.info("open shell, skipping")
            continue
        out_path = out_dir / path.name
        if out_path.exists() and not force:
            log.info("exists, skipping")
            continue
        result = run(path, basis)
        out_path.write_text(result.model_dump_json(indent=1) + "\n")
        log.info(
            "wrote reference",
            energy=result.properties.return_energy,
            seconds=result.extras["wall_seconds"],
        )


if __name__ == "__main__":
    main()
