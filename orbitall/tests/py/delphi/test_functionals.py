"""The functionals, which are libxc's, and the sums over the grid that turn
them into an energy and a matrix. Both against PySCF, which uses libxc too."""

import numpy as np
import pytest

from orbitall import delphi
from orbitall.delphi.reference import PYSCF_FUNCTIONALS


def made_up_densities(count=400, seed=0):
    """Densities and squared gradients over many orders of magnitude, with
    zero and next to zero."""
    random = np.random.default_rng(seed)
    density = np.concatenate([10 ** random.uniform(-12, 2, count), [0.0, 1e-30]])
    gradient_squared = np.concatenate([10 ** random.uniform(-12, 3, count), [0.0, 0.0]])
    return density, gradient_squared


def assert_same(ours, theirs):
    # Both call the same libxc. They differ only by rounding, because PySCF is
    # given the gradient and squares it, and we give its square.
    np.testing.assert_allclose(ours, theirs, rtol=1e-9, atol=1e-12)


def test_functional_values_match_pyscf(functional):
    from pyscf import dft

    density, gradient_squared = made_up_densities()
    name = PYSCF_FUNCTIONALS[functional]
    if functional == "lda":
        energy, d_density, d_gradient = delphi.functional_values(functional, density)
        assert d_gradient is None
        their_energy, (their_d_density, *_) = dft.libxc.eval_xc(name, density, deriv=1)[
            :2
        ]
    else:
        energy, d_density, d_gradient = delphi.functional_values(
            functional, density, gradient_squared
        )
        # PySCF takes the gradient itself; put all of it along x.
        zero = np.zeros_like(density)
        their_input = np.array([density, np.sqrt(gradient_squared), zero, zero])
        their_energy, (their_d_density, their_d_gradient, *_) = dft.libxc.eval_xc(
            name, their_input, deriv=1
        )[:2]
        assert_same(d_gradient, their_d_gradient)
    assert_same(energy, their_energy)
    assert_same(d_density, their_d_density)


def test_lda_exchange_is_the_textbook_formula():
    # Slater exchange per electron is -(3/4) (3 rho / pi)^(1/3). VWN adds the
    # correlation, which is small and negative.
    density = np.array([0.01, 0.3, 2.0])
    energy, _, _ = delphi.functional_values("lda", density)
    exchange = -0.75 * (3 * density / np.pi) ** (1 / 3)
    assert np.all(energy < exchange)
    assert np.all(energy > 1.3 * exchange)


def test_exact_exchange_comes_from_libxc():
    assert delphi.exact_exchange("hf") == 1
    assert delphi.exact_exchange("lda") == delphi.exact_exchange("pbe") == 0
    np.testing.assert_allclose(delphi.exact_exchange("B3LYP"), 0.2, atol=1e-15)
    assert not delphi.has_exchange_correlation("hf")
    assert delphi.has_exchange_correlation("pbe")


def test_bad_functional_input_is_refused():
    density = np.array([0.1, 0.2])
    with pytest.raises(ValueError, match="needs the density's gradient"):
        delphi.functional_values("pbe", density)
    with pytest.raises(ValueError, match="2 densities need 2 gradients"):
        delphi.functional_values("b3lyp", density, np.array([0.1]))
    with pytest.raises(ValueError, match="no exchange-correlation functional"):
        delphi.functional_values("hf", density)
    with pytest.raises(ValueError, match="unknown method"):
        delphi.functional_values("m06", density)
    with pytest.raises(NotImplementedError, match="b3lyp5"):
        delphi.exact_exchange("b3lyp5")


def test_energy_and_matrix_match_pyscf_for_its_own_density(
    standard, small_name, functional
):
    # PySCF's converged density, handed to both programs. This checks the
    # grid, the basis functions on it, libxc and the sums, without Delphi's
    # SCF loop.
    mol, calculation = standard.pyscf(small_name, functional)
    calculation.kernel()
    density = calculation.make_rdm1()
    their_electrons, their_energy, their_matrix = calculation._numint.nr_rks(
        mol, calculation.grids, PYSCF_FUNCTIONALS[functional], density
    )

    molecule = standard.molecule(small_name)
    basis = delphi.Basis(molecule, standard.basis)
    ours = delphi.exchange_correlation(
        functional, basis, delphi.Grid(molecule), density
    )
    np.testing.assert_allclose(ours.energy, their_energy, rtol=0, atol=1e-10)
    np.testing.assert_allclose(ours.potential, their_matrix, rtol=0, atol=1e-10)
    np.testing.assert_allclose(ours.electrons, their_electrons, rtol=0, atol=1e-10)
    np.testing.assert_allclose(ours.electrons, molecule.n_electrons, rtol=0, atol=1e-4)
    np.testing.assert_array_equal(ours.potential, ours.potential.T)


def test_matrix_is_the_slope_of_the_energy(water, water_basis, water_hf):
    # V_xc is the derivative of E_xc with respect to the density matrix:
    # moving the density by a small symmetric matrix d changes the energy by
    # sum(V * d).
    grid = delphi.Grid(water, 1)
    density = water_hf.density
    random = np.random.default_rng(0)
    change = random.normal(size=density.shape)
    change = 1e-5 * (change + change.T)
    for functional in ("lda", "pbe", "b3lyp"):
        here = delphi.exchange_correlation(functional, water_basis, grid, density)
        ahead = delphi.exchange_correlation(
            functional, water_basis, grid, density + change
        )
        behind = delphi.exchange_correlation(
            functional, water_basis, grid, density - change
        )
        np.testing.assert_allclose(
            (ahead.energy - behind.energy) / 2,
            (here.potential * change).sum(),
            rtol=1e-6,
        )


def test_density_must_fit_the_basis(water, water_basis):
    with pytest.raises(ValueError, match="need a density of shape"):
        delphi.exchange_correlation(
            "lda", water_basis, delphi.Grid(water, 0), np.eye(3)
        )
