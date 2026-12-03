"""The Hartree-Fock loop in Python, against PySCF and against physics."""

import numpy as np
import pytest

from orbitall import delphi

# Both programs converge far tighter than this.
ENERGY_TOLERANCE = 1e-8  # Hartree


@pytest.fixture
def hf(standard, closed_shell_name):
    """Delphi's result and PySCF's, for each closed-shell molecule."""
    molecule = standard.molecule(closed_shell_name)
    result = delphi.hartree_fock(molecule, delphi.Basis(molecule, standard.basis))
    return result, standard.reference(closed_shell_name)


def test_energy_matches_pyscf(hf):
    result, reference = hf
    assert result.converged
    np.testing.assert_allclose(
        result.energy,
        reference["properties"]["scf_total_energy"],
        rtol=0,
        atol=ENERGY_TOLERANCE,
    )


def test_energy_parts_match_pyscf(hf):
    result, reference = hf
    properties = reference["properties"]
    np.testing.assert_allclose(
        [
            result.nuclear_repulsion_energy,
            result.one_electron_energy,
            result.two_electron_energy,
        ],
        [
            properties["nuclear_repulsion_energy"],
            properties["scf_one_electron_energy"],
            properties["scf_two_electron_energy"],
        ],
        rtol=0,
        atol=1e-6,
    )
    np.testing.assert_allclose(
        result.nuclear_repulsion_energy
        + result.one_electron_energy
        + result.two_electron_energy,
        result.energy,
        rtol=0,
        atol=1e-10,
    )


def test_orbital_energies_match_pyscf(hf):
    result, reference = hf
    np.testing.assert_allclose(
        result.orbital_energies,
        reference["extras"]["orbital_energies"],
        rtol=0,
        atol=1e-6,
    )


def test_converged_result_is_self_consistent(water, water_matrices, water_hf):
    S, H, eri = water_matrices
    D = water_hf.density
    np.testing.assert_allclose(np.trace(D @ S), water.n_electrons, rtol=1e-12)
    # The density's own Fock matrix gives back the same orbitals and density.
    J, K = delphi.coulomb_exchange(eri, D)
    F = delphi.fock_matrix(H, J, K)
    np.testing.assert_allclose(F, water_hf.fock, rtol=0, atol=1e-12)
    unused_energies, C = delphi.solve_roothaan(F, S)
    np.testing.assert_allclose(
        delphi.density_matrix(C, water.n_electrons), D, rtol=0, atol=1e-7
    )


def test_steps_record_the_path_to_convergence(water_hf):
    steps = water_hf.steps
    assert [step.iteration for step in steps] == list(range(1, len(steps) + 1))
    assert steps[-1].energy == water_hf.energy
    np.testing.assert_allclose(
        [step.energy_change for step in steps[1:]],
        np.diff([step.energy for step in steps]),
    )
    assert abs(steps[-1].energy_change) < 1e-10
    assert steps[-1].error < 1e-8 < steps[0].error


def test_converged_energy_is_below_the_starting_guess(water_hf):
    # Hartree-Fock is variational: the converged density has the lowest energy.
    assert water_hf.energy < water_hf.steps[0].energy


def test_energy_does_not_depend_on_where_the_molecule_is(standard, water, water_hf):
    angle = 0.7
    rotation = np.array(
        [
            [np.cos(angle), -np.sin(angle), 0.0],
            [np.sin(angle), np.cos(angle), 0.0],
            [0.0, 0.0, 1.0],
        ]
    )
    moved = delphi.Molecule(
        water.symbols, water.coordinates @ rotation.T + [3.0, -1.0, 2.0]
    )
    result = delphi.hartree_fock(moved, delphi.Basis(moved, standard.basis))
    np.testing.assert_allclose(result.energy, water_hf.energy, rtol=0, atol=1e-9)


def test_xyz_input_gives_the_same_energy_as_the_qcschema_file(standard, water_hf):
    # The example file holds the same geometry to 6 decimals in Angstrom.
    molecule = delphi.Molecule.from_xyz(standard.examples_dir / "water.xyz")
    result = delphi.hartree_fock(molecule, delphi.Basis(molecule, standard.basis))
    np.testing.assert_allclose(result.energy, water_hf.energy, rtol=0, atol=1e-6)


def test_without_diis_the_loop_reaches_the_same_energy_in_more_steps(
    water, water_basis, water_hf
):
    plain = delphi.hartree_fock(water, water_basis, diis_vectors=0, max_iterations=200)
    assert plain.converged
    np.testing.assert_allclose(plain.energy, water_hf.energy, rtol=0, atol=1e-9)
    assert len(plain.steps) > len(water_hf.steps)


def test_running_out_of_steps_is_reported_not_hidden(water, water_basis, water_hf):
    result = delphi.hartree_fock(water, water_basis, max_iterations=3)
    assert not result.converged
    assert len(result.steps) == 3
    assert abs(result.energy - water_hf.energy) > 1e-6


def test_looser_tolerances_stop_sooner(water, water_basis, water_hf):
    loose = delphi.hartree_fock(
        water, water_basis, energy_tolerance=1e-5, error_tolerance=1e-3
    )
    assert loose.converged
    assert len(loose.steps) < len(water_hf.steps)
    np.testing.assert_allclose(loose.energy, water_hf.energy, rtol=0, atol=1e-5)


def test_open_shell_molecules_are_not_implemented(standard, open_shell_name):
    molecule = standard.molecule(open_shell_name)
    with pytest.raises(NotImplementedError, match="open shells"):
        delphi.hartree_fock(molecule, delphi.Basis(molecule, standard.basis))
