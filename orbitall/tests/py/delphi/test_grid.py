"""The integration grid: the Lebedev table, and the whole grid against PySCF's."""

import numpy as np
import pytest

from orbitall import delphi
from orbitall.delphi.reference import pyscf_molecule

LEBEDEV_SIZES = [1, 6, 14, 26, 38, 50, 74, 86, 110, 146, 170, 194, 230, 266, 302, 350]
LEBEDEV_SIZES += [434, 590]


def sorted_by_position(points, weights):
    order = np.lexsort([points[:, axis].round(8) for axis in (2, 1, 0)])
    return points[order], weights[order]


def pyscf_grid(molecule, level):
    """PySCF's grid for a Delphi molecule, without the points of weight zero
    it pads the list with."""
    from pyscf import dft

    grids = dft.gen_grid.Grids(
        pyscf_molecule(molecule, delphi.Basis(molecule, "def2-svp"))
    )
    grids.level = level
    grids.build()
    real = grids.atm_idx >= 0
    return grids.coords[real], grids.weights[real]


@pytest.mark.parametrize("count", LEBEDEV_SIZES)
def test_lebedev_points_are_on_the_unit_sphere_and_weights_sum_to_one(count):
    grid = delphi.lebedev_grid(count)
    assert grid.shape == (count, 4)
    # The grid of one point is the exception: its point is the center.
    radius = 0 if count == 1 else 1
    np.testing.assert_allclose(np.linalg.norm(grid[:, :3], axis=1), radius, atol=1e-13)
    np.testing.assert_allclose(grid[:, 3].sum(), 1, atol=1e-13)


@pytest.mark.parametrize("count", [count for count in LEBEDEV_SIZES if count >= 14])
def test_lebedev_grid_averages_polynomials_over_the_sphere(count):
    x, y, z, weight = delphi.lebedev_grid(count).T
    # The averages over a sphere of x^2, x^4 and x^2 y^2, and of odd powers.
    for values, expected in [
        (x**2, 1 / 3),
        (z**4, 1 / 5),
        (x**2 * y**2, 1 / 15),
        (x * y, 0),
        (z**3, 0),
    ]:
        np.testing.assert_allclose((weight * values).sum(), expected, atol=1e-13)


def test_there_is_no_lebedev_grid_of_other_sizes():
    with pytest.raises(ValueError, match="no built-in Lebedev grid of 100 points"):
        delphi.lebedev_grid(100)


def test_grid_is_pyscfs_default_grid(standard, small_name):
    molecule = standard.molecule(small_name)
    grid = delphi.Grid(molecule)
    assert grid.level == 3
    points, weights = sorted_by_position(grid.points, grid.weights)
    their_points, their_weights = sorted_by_position(*pyscf_grid(molecule, 3))
    assert grid.n_points == len(weights) == len(their_weights)
    np.testing.assert_allclose(points, their_points, rtol=0, atol=1e-10)
    np.testing.assert_allclose(weights, their_weights, rtol=0, atol=1e-10)


@pytest.mark.parametrize("level", [0, 1, 2, 4])
def test_other_levels_match_pyscf_and_grow(water, level):
    grid = delphi.Grid(water, level)
    points, weights = sorted_by_position(grid.points, grid.weights)
    their_points, their_weights = sorted_by_position(*pyscf_grid(water, level))
    np.testing.assert_allclose(points, their_points, rtol=0, atol=1e-10)
    np.testing.assert_allclose(weights, their_weights, rtol=0, atol=1e-10)
    if level > 0:
        assert grid.n_points > delphi.Grid(water, level - 1).n_points


def test_grid_integrates_a_gaussian_on_every_atom(water):
    # The integral of exp(-r^2) over all space is pi^(3/2), wherever it sits.
    grid = delphi.Grid(water)
    for center in water.coordinates:
        distance_squared = ((grid.points - center) ** 2).sum(axis=1)
        integral = (grid.weights * np.exp(-distance_squared)).sum()
        np.testing.assert_allclose(integral, np.pi**1.5, rtol=1e-6)


def test_grid_counts_the_electrons(standard, water, water_basis):
    mol, calculation = standard.pyscf("h2o", "hf")
    calculation.kernel()
    density = calculation.make_rdm1()
    grid = delphi.Grid(water)
    values = water_basis.values(grid.points)
    electrons = (grid.weights * ((values @ density) * values).sum(axis=1)).sum()
    np.testing.assert_allclose(electrons, water.n_electrons, rtol=0, atol=1e-5)


def test_levels_and_elements_the_grid_does_not_have_are_refused(water):
    with pytest.raises(NotImplementedError, match="grid level 5"):
        delphi.Grid(water, 5)
    iodine = delphi.Molecule(["I", "H"], np.array([[0.0, 0, 0], [0, 0, 3.0]]))
    with pytest.raises(NotImplementedError, match="elements after krypton"):
        delphi.Grid(iodine)
