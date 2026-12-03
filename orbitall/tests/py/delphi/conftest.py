"""Fixtures for the Delphi tests: the standard molecules and PySCF's results."""

import json
import subprocess
from pathlib import Path

import pytest

from orbitall import delphi

PACKAGE_DIR = Path(__file__).resolve().parents[3]
DATA_DIR = PACKAGE_DIR.parent / "delphi" / "data"
EXAMPLES_DIR = PACKAGE_DIR.parent / "delphi" / "examples"
MOLECULE_DIR = DATA_DIR / "molecules"
REFERENCE_DIR = DATA_DIR / "reference" / "pyscf" / "hf_def2-svp"
BASIS = "def2-svp"

ALL_MOLECULES = sorted(path.stem for path in MOLECULE_DIR.glob("*.json"))
# The molecules PySCF has Hartree-Fock results for: the singlets.
CLOSED_SHELL = sorted(path.stem for path in REFERENCE_DIR.glob("*.json"))
OPEN_SHELL = sorted(set(ALL_MOLECULES) - set(CLOSED_SHELL))
# Small molecules, for tests that compare whole arrays of integrals.
SMALL = ["h2", "lih", "h2o", "ch4", "hcl", "oh-anion"]


class Standard:
    """The standard test molecules and PySCF's Hartree-Fock results for them."""

    basis = BASIS
    examples_dir = EXAMPLES_DIR

    def molecule_path(self, name):
        return MOLECULE_DIR / f"{name}.json"

    def molecule(self, name):
        return delphi.Molecule.from_qcschema(self.molecule_path(name))

    def reference(self, name):
        """PySCF's result for a molecule, as a dict."""
        return json.loads((REFERENCE_DIR / f"{name}.json").read_text())

    def hf_config(self, name, **extra):
        """A config dict for Hartree-Fock on one of the molecules."""
        return {
            "molecule": {"file": str(self.molecule_path(name))},
            "method": "hf",
            "basis": BASIS,
            **extra,
        }


def pytest_generate_tests(metafunc):
    """Run a test once per molecule when it asks for one of these arguments."""
    groups = {
        "molecule_name": ALL_MOLECULES,
        "closed_shell_name": CLOSED_SHELL,
        "open_shell_name": OPEN_SHELL,
        "small_name": SMALL,
    }
    for argument, names in groups.items():
        if argument in metafunc.fixturenames:
            metafunc.parametrize(argument, names)


@pytest.fixture(scope="session")
def standard():
    return Standard()


@pytest.fixture(scope="session")
def water(standard):
    return standard.molecule("h2o")


@pytest.fixture(scope="session")
def water_basis(water):
    return delphi.Basis(water, BASIS)


@pytest.fixture(scope="session")
def water_matrices(water_basis):
    """Water's overlap S, core Hamiltonian H and repulsion integrals."""
    S = water_basis.overlap()
    H = water_basis.kinetic() + water_basis.nuclear_attraction()
    return S, H, water_basis.eri()


@pytest.fixture(scope="session")
def water_hf(water, water_basis):
    """Converged Hartree-Fock for water, from the Python loop."""
    return delphi.hartree_fock(water, water_basis)


@pytest.fixture(scope="session")
def delphi_binary():
    """Build the `delphi` program and return its path."""
    build = subprocess.run(
        ["cargo", "build", "--locked", "--bin", "delphi", "--message-format=json"],
        cwd=PACKAGE_DIR,
        capture_output=True,
        text=True,
        check=True,
    )
    for line in build.stdout.splitlines():
        message = json.loads(line)
        if message.get("reason") == "compiler-artifact" and message.get("executable"):
            if message["target"]["name"] == "delphi":
                return Path(message["executable"])
    raise RuntimeError("cargo did not report where it built delphi")
