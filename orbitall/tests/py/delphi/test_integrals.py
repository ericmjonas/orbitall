"""Integrals: against PySCF, and the properties any correct integrals have."""

import numpy as np
import pytest
from orbitall import delphi
from orbitall.delphi.reference import pyscf_molecule

# Delphi and PySCF both call libcint, so they agree almost to the last digit.
TOLERANCE = {"rtol": 0, "atol": 1e-10}


@pytest.fixture
def pair(standard, small_name):
    """A Delphi basis and the matching PySCF molecule, for each small molecule."""
    molecule = standard.molecule(small_name)
    basis = delphi.Basis(molecule, standard.basis)
    return basis, pyscf_molecule(molecule, basis)


def test_overlap_matches_pyscf(pair):
    basis, pyscf_mol = pair
    np.testing.assert_allclose(
        basis.overlap(), pyscf_mol.intor("int1e_ovlp"), **TOLERANCE
    )


def test_kinetic_matches_pyscf(pair):
    basis, pyscf_mol = pair
    np.testing.assert_allclose(
        basis.kinetic(), pyscf_mol.intor("int1e_kin"), **TOLERANCE
    )


def test_nuclear_attraction_matches_pyscf(pair):
    basis, pyscf_mol = pair
    np.testing.assert_allclose(
        basis.nuclear_attraction(), pyscf_mol.intor("int1e_nuc"), **TOLERANCE
    )


def test_electron_repulsion_matches_pyscf(pair):
    basis, pyscf_mol = pair
    np.testing.assert_allclose(basis.eri(), pyscf_mol.intor("int2e"), **TOLERANCE)


def test_basis_functions_are_normalized(water_basis):
    np.testing.assert_allclose(np.diag(water_basis.overlap()), 1.0, rtol=0, atol=1e-12)


def test_one_electron_matrices_are_symmetric(water_basis):
    for matrix in (
        water_basis.overlap(),
        water_basis.kinetic(),
        water_basis.nuclear_attraction(),
    ):
        assert matrix.shape == (water_basis.n_functions, water_basis.n_functions)
        np.testing.assert_allclose(matrix, matrix.T, rtol=0, atol=1e-13)


def test_overlap_and_kinetic_are_positive_definite_and_attraction_negative(water_basis):
    assert np.linalg.eigvalsh(water_basis.overlap()).min() > 0
    assert np.linalg.eigvalsh(water_basis.kinetic()).min() > 0
    assert np.linalg.eigvalsh(water_basis.nuclear_attraction()).max() < 0


def test_electron_repulsion_has_its_eightfold_symmetry(water_matrices):
    eri = water_matrices[2]
    for swapped in ("jikl", "ijlk", "klij", "lkji"):
        np.testing.assert_allclose(
            eri, np.einsum(f"ijkl->{swapped}", eri), rtol=0, atol=1e-13, err_msg=swapped
        )


def test_repulsion_of_a_density_with_itself_is_positive(water_matrices):
    eri = water_matrices[2]
    density = np.random.default_rng(0).normal(size=eri.shape[:2])
    density = density + density.T
    assert np.einsum("ij,ijkl,kl->", density, eri, density) > 0


def test_integrals_do_not_change_when_the_molecule_moves(water, water_basis):
    moved = delphi.Molecule(water.symbols, water.coordinates + [1.5, -2.0, 0.7])
    moved_basis = delphi.Basis(moved, water_basis.name)
    for name in ("overlap", "kinetic", "nuclear_attraction"):
        np.testing.assert_allclose(
            getattr(moved_basis, name)(),
            getattr(water_basis, name)(),
            rtol=0,
            atol=1e-10,
            err_msg=name,
        )
