"""The data files are valid QCElemental files and say what we expect."""

import numpy as np

from orbitall import delphi, native
from orbitall.delphi.reference import PYSCF_FUNCTIONALS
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


def test_functional_reference_file_says_how_it_was_made(
    standard, closed_shell_name, functional
):
    path = standard.reference_path(closed_shell_name, functional)
    result = AtomicResult.model_validate_json(path.read_text())
    assert result.success
    specification = result.input_data.specification
    assert (specification.model.method, specification.model.basis) == (
        functional,
        "def2-svp",
    )
    keywords = specification.keywords
    assert keywords["xc"] == PYSCF_FUNCTIONALS[functional]
    assert (keywords["grid_level"], keywords["small_rho_cutoff"]) == (3, 0)
    assert keywords["grid_response"] is True
    assert result.extras["reference"] == "RKS"
    assert result.extras["exact_exchange"] == (0.2 if functional == "b3lyp" else 0)

    # Delphi builds the same grid.
    molecule = standard.molecule(closed_shell_name)
    assert result.extras["grid_points"] == delphi.Grid(molecule).n_points

    properties = result.properties
    assert properties.scf_xc_energy < 0
    np.testing.assert_allclose(
        properties.nuclear_repulsion_energy
        + properties.scf_one_electron_energy
        + properties.scf_two_electron_energy
        + properties.scf_xc_energy,
        properties.scf_total_energy,
        rtol=0,
        atol=1e-9,
    )
    # The functional lowers the energy below Hartree-Fock's, except LDA.
    hartree_fock = standard.reference(closed_shell_name)["properties"]
    if functional != "lda":
        assert properties.scf_total_energy < hartree_fock["scf_total_energy"]
    gradient = np.asarray(result.return_result)
    np.testing.assert_allclose(gradient.sum(axis=0), 0, atol=1e-6)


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


def test_the_benzene_example_reads_the_standard_molecule(standard):
    # Too slow to run in the tests (about half a minute), so check its input.
    path = standard.examples_dir / "benzene-b3lyp.yaml"
    output, stream = native.yaml_paths(path)
    assert (output.name, stream.name) == ("benzene-b3lyp.json", "benzene-b3lyp.jsonl")
    lines = path.read_text().splitlines()
    assert "method: b3lyp  # or lda, pbe, hf" in lines
    [file_line] = [line for line in lines if line.strip().startswith("file:")]
    molecule = (path.parent / file_line.split()[1]).resolve()
    assert molecule == standard.molecule_path("benzene").resolve()


def test_the_long_example_is_benzonitrile(standard):
    # Too slow to run in the tests (about half a minute), so check its input.
    path = standard.examples_dir / "benzonitrile.yaml"
    output, stream = native.yaml_paths(path)
    assert (output.name, stream.name) == ("benzonitrile.json", "benzonitrile.jsonl")
    molecule = delphi.Molecule.from_xyz(standard.examples_dir / "benzonitrile.xyz")
    assert sorted(molecule.symbols) == ["C"] * 7 + ["H"] * 5 + ["N"]
    assert molecule.n_electrons == 54
    assert delphi.Basis(molecule, "def2-svp").n_functions == 137
