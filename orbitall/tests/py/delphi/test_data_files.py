"""The data files are valid QCElemental files and say what we expect."""

import numpy as np

from orbitall import delphi, native
from qcelemental.models.v2 import AtomicResult, Molecule


def test_molecule_file_is_valid_and_reads_the_same_in_delphi(standard, molecule_name):
    molecule = Molecule.model_validate_json(
        standard.molecule_path(molecule_name).read_text()
    )
    assert molecule.name == molecule_name
    ours = standard.molecule(molecule_name)
    assert list(molecule.symbols) == ours.symbols
    np.testing.assert_array_equal(molecule.geometry, ours.coordinates)
    assert molecule.molecular_charge == ours.charge
    assert molecule.molecular_multiplicity == ours.multiplicity


def test_reference_file_is_a_valid_result_for_its_molecule(standard, closed_shell_name):
    path = standard.molecule_path(closed_shell_name)
    reference_path = path.parents[1] / "reference" / "pyscf" / "hf_def2-svp" / path.name
    result = AtomicResult.model_validate_json(reference_path.read_text())
    assert result.success
    assert result.provenance.creator == "PySCF"
    specification = result.input_data.specification
    assert (specification.model.method, specification.model.basis) == ("hf", "def2-svp")
    assert specification.driver == "gradient"

    molecule = standard.molecule(closed_shell_name)
    np.testing.assert_array_equal(result.molecule.geometry, molecule.coordinates)
    assert result.molecule.molecular_multiplicity == 1
    # The result is the gradient: one row per atom, and no net force.
    gradient = np.asarray(result.return_result)
    assert gradient.shape == (molecule.n_atoms, 3)
    np.testing.assert_allclose(gradient.sum(axis=0), 0, atol=1e-8)
    np.testing.assert_array_equal(gradient, result.properties.return_gradient)
    assert result.properties.return_energy == result.properties.scf_total_energy < 0


def test_the_sets_have_the_planned_sizes(standard):
    folder = standard.molecule_path("h2o").parent
    molecules = {
        path.stem: standard.molecule(path.stem) for path in folder.glob("*.json")
    }
    assert len(molecules) == 30
    singlets = {
        name for name, molecule in molecules.items() if molecule.multiplicity == 1
    }
    assert len(singlets) == 24
    ions = {
        name: molecule.charge for name, molecule in molecules.items() if molecule.charge
    }
    assert ions == {"h2o-cation": 1, "oh-anion": -1, "cn-anion": -1}
    assert molecules["o2"].multiplicity == molecules["ch2-triplet"].multiplicity == 3


def test_the_long_example_is_benzonitrile(standard):
    # Too slow to run in the tests (about half a minute), so check its input.
    path = standard.examples_dir / "benzonitrile.yaml"
    output, stream = native.yaml_paths(path)
    assert (output.name, stream.name) == ("benzonitrile.json", "benzonitrile.jsonl")
    molecule = delphi.Molecule.from_xyz(standard.examples_dir / "benzonitrile.xyz")
    assert sorted(molecule.symbols) == ["C"] * 7 + ["H"] * 5 + ["N"]
    assert molecule.n_electrons == 54
    assert delphi.Basis(molecule, "def2-svp").n_functions == 137
