"""Basis functions evaluated at points in space, against PySCF's."""

import numpy as np
import pytest

from orbitall import delphi
from orbitall.delphi.reference import pyscf_molecule


def some_points(molecule, count=400, seed=0):
    """Points scattered around a molecule's atoms, near and far."""
    random = np.random.default_rng(seed)
    atoms = random.integers(molecule.n_atoms, size=count)
    spread = 10 ** random.uniform(-2, 0.7, size=(count, 1))
    points = molecule.coordinates[atoms] + spread * random.normal(size=(count, 3))
    # Include the nuclei themselves.
    return np.vstack([points, molecule.coordinates])


def check_against_pyscf(molecule):
    basis = delphi.Basis(molecule, "def2-svp")
    points = some_points(molecule)
    theirs = pyscf_molecule(molecule, basis).eval_gto("GTOval_sph_deriv1", points)
    values = basis.values(points)
    gradients = basis.gradients(points)
    assert values.shape == (len(points), basis.n_functions)
    assert gradients.shape == (3, len(points), basis.n_functions)
    np.testing.assert_allclose(values, theirs[0], rtol=0, atol=1e-10)
    np.testing.assert_allclose(gradients, theirs[1:4], rtol=0, atol=1e-10)
    return basis


def test_values_and_gradients_match_pyscf(standard, small_name):
    check_against_pyscf(standard.molecule(small_name))


def test_f_functions_match_pyscf():
    # None of the standard molecules has f functions. Zinc does in def2-SVP.
    zinc = delphi.Molecule(
        ["Zn", "H", "H"], np.array([[0.0, 0, 0], [0.4, -0.9, 2.7], [-1.1, 0.6, -2.6]])
    )
    basis = check_against_pyscf(zinc)
    assert max(shell["angular_momentum"] for shell in basis.shells()) == 3


def test_gradients_are_the_slopes_of_the_values(water, water_basis):
    points = some_points(water, count=50)
    gradients = water_basis.gradients(points)
    step = 1e-5
    for axis in range(3):
        shift = np.zeros(3)
        shift[axis] = step
        slope = (
            water_basis.values(points + shift) - water_basis.values(points - shift)
        ) / (2 * step)
        np.testing.assert_allclose(gradients[axis], slope, rtol=1e-6, atol=1e-6)


def test_values_integrate_to_the_overlap_matrix(water, water_basis):
    grid = delphi.Grid(water)
    values = water_basis.values(grid.points)
    overlap = values.T @ (grid.weights[:, None] * values)
    np.testing.assert_allclose(overlap, water_basis.overlap(), rtol=0, atol=1e-5)


def test_points_must_have_three_columns(water_basis):
    with pytest.raises(ValueError, match="3 columns"):
        water_basis.values(np.zeros((5, 2)))
    assert water_basis.values(np.zeros((0, 3))).shape == (0, water_basis.n_functions)
