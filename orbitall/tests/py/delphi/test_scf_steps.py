"""The steps of the SCF loop, each checked on its own."""

import numpy as np
import pytest

from orbitall import delphi


def random_symmetric(size, seed):
    matrix = np.random.default_rng(seed).normal(size=(size, size))
    return matrix + matrix.T


def test_solve_roothaan_solves_the_generalized_eigenproblem(water_matrices):
    S, H, unused = water_matrices
    energies, C = delphi.solve_roothaan(H, S)
    np.testing.assert_allclose(H @ C, S @ C * energies, rtol=0, atol=1e-10)
    np.testing.assert_allclose(C.T @ S @ C, np.eye(len(S)), rtol=0, atol=1e-12)
    assert np.all(np.diff(energies) >= 0), "orbital energies must come lowest first"


def test_solve_roothaan_with_unit_overlap_gives_ordinary_eigenvalues():
    matrix = random_symmetric(6, seed=1)
    energies, vectors = delphi.solve_roothaan(matrix, np.eye(6))
    np.testing.assert_allclose(energies, np.linalg.eigvalsh(matrix), rtol=0, atol=1e-12)
    np.testing.assert_allclose(
        vectors @ np.diag(energies) @ vectors.T, matrix, atol=1e-12
    )


def test_solve_roothaan_refuses_an_overlap_that_is_not_positive_definite():
    with pytest.raises(ArithmeticError, match="linearly dependent"):
        delphi.solve_roothaan(np.eye(3), np.zeros((3, 3)))
    with pytest.raises(ValueError, match="same size"):
        delphi.solve_roothaan(np.eye(3), np.eye(4))


def test_density_matrix_holds_all_the_electrons(water, water_matrices):
    S, H, unused = water_matrices
    unused_energies, C = delphi.solve_roothaan(H, S)
    D = delphi.density_matrix(C, water.n_electrons)
    np.testing.assert_allclose(np.trace(D @ S), water.n_electrons, rtol=1e-12)
    np.testing.assert_allclose(D, D.T, rtol=0, atol=1e-13)
    # Each occupied orbital holds exactly two electrons: D S D = 2 D.
    np.testing.assert_allclose(D @ S @ D, 2 * D, rtol=0, atol=1e-10)
    occupied = C[:, : water.n_electrons // 2]
    np.testing.assert_allclose(D, 2 * occupied @ occupied.T, rtol=0, atol=1e-13)


def test_density_matrix_refuses_what_it_cannot_do():
    C = np.eye(4)
    with pytest.raises(NotImplementedError, match="open shells"):
        delphi.density_matrix(C, 3)
    with pytest.raises(ValueError, match="orbitals"):
        delphi.density_matrix(C, 10)


def test_core_guess_fills_the_lowest_core_orbitals(water, water_matrices):
    S, H, unused = water_matrices
    unused_energies, C = delphi.solve_roothaan(H, S)
    np.testing.assert_allclose(
        delphi.core_guess(H, S, water.n_electrons),
        delphi.density_matrix(C, water.n_electrons),
        rtol=0,
        atol=1e-12,
    )


def test_coulomb_and_exchange_are_the_textbook_sums(water_matrices):
    eri = water_matrices[2]
    D = random_symmetric(len(eri), seed=2)
    J, K = delphi.coulomb_exchange(eri, D)
    np.testing.assert_allclose(J, np.einsum("ijkl,kl->ij", eri, D), rtol=0, atol=1e-11)
    np.testing.assert_allclose(K, np.einsum("ikjl,kl->ij", eri, D), rtol=0, atol=1e-11)


def test_coulomb_and_exchange_are_linear_in_the_density(water_matrices):
    eri = water_matrices[2]
    first = random_symmetric(len(eri), seed=3)
    second = random_symmetric(len(eri), seed=4)
    J_sum, K_sum = delphi.coulomb_exchange(eri, 2 * first - second)
    J_first, K_first = delphi.coulomb_exchange(eri, first)
    J_second, K_second = delphi.coulomb_exchange(eri, second)
    np.testing.assert_allclose(J_sum, 2 * J_first - J_second, rtol=0, atol=1e-10)
    np.testing.assert_allclose(K_sum, 2 * K_first - K_second, rtol=0, atol=1e-10)


def test_coulomb_exchange_accepts_arrays_that_are_not_contiguous(water_matrices):
    eri = water_matrices[2]
    D = random_symmetric(len(eri), seed=5)
    expected = delphi.coulomb_exchange(eri, D)
    actual = delphi.coulomb_exchange(np.asfortranarray(eri), np.asfortranarray(D))
    np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-11)


def test_coulomb_exchange_refuses_mismatched_shapes(water_matrices):
    with pytest.raises(ValueError, match="shape"):
        delphi.coulomb_exchange(water_matrices[2], np.eye(3))


def test_fock_matrix_is_built_from_its_parts():
    H, J, K, V_xc = (random_symmetric(5, seed) for seed in range(4))
    np.testing.assert_allclose(delphi.fock_matrix(H, J, K), H + J - K / 2, atol=1e-14)
    np.testing.assert_allclose(
        delphi.fock_matrix(H, J, K, exact_exchange=0.0), H + J, atol=1e-14
    )
    # A hybrid functional: a fifth of the exact exchange, plus V_xc.
    np.testing.assert_allclose(
        delphi.fock_matrix(H, J, K, exact_exchange=0.2, exchange_correlation=V_xc),
        H + J - 0.1 * K + V_xc,
        atol=1e-14,
    )
    with pytest.raises(ValueError, match="same size"):
        delphi.fock_matrix(H, J, np.eye(3))


def test_hf_energy_is_half_the_trace_of_density_times_h_plus_f():
    D, H, F = (random_symmetric(5, seed) for seed in range(3))
    np.testing.assert_allclose(
        delphi.hf_energy(D, H, F), 0.5 * np.sum(D * (H + F)), rtol=1e-13
    )


def test_scf_error_is_the_commutator(water_matrices):
    S = water_matrices[0]
    F = random_symmetric(len(S), seed=6)
    D = random_symmetric(len(S), seed=7)
    error = delphi.scf_error(F, D, S)
    np.testing.assert_allclose(error, F @ D @ S - S @ D @ F, rtol=0, atol=1e-11)
    np.testing.assert_allclose(error, -error.T, rtol=0, atol=1e-11)


def test_scf_error_vanishes_at_self_consistency(water_matrices, water_hf):
    S = water_matrices[0]
    error = delphi.scf_error(water_hf.fock, water_hf.density, S)
    np.testing.assert_allclose(error, 0, atol=1e-8)
    # A density that isn't self-consistent has a clear error.
    guess = delphi.core_guess(water_matrices[1], S, 10)
    assert np.abs(delphi.scf_error(water_hf.fock, guess, S)).max() > 1e-3


def test_diis_returns_the_first_matrix_unchanged():
    diis = delphi.Diis()
    F = random_symmetric(4, seed=8)
    np.testing.assert_array_equal(diis.extrapolate(F, random_symmetric(4, seed=9)), F)
    assert diis.n_vectors == 1


def test_diis_finds_the_mix_with_zero_error():
    # Errors e and -e/3 cancel when mixed 1/4 to 3/4.
    diis = delphi.Diis()
    F_first, F_second, e = (random_symmetric(4, seed) for seed in (10, 11, 12))
    diis.extrapolate(F_first, e)
    mixed = diis.extrapolate(F_second, -e / 3)
    np.testing.assert_allclose(
        mixed, 0.25 * F_first + 0.75 * F_second, rtol=0, atol=1e-12
    )


def test_diis_forgets_all_but_the_newest_matrices():
    diis = delphi.Diis(max_vectors=3)
    for seed in range(6):
        diis.extrapolate(random_symmetric(4, seed), random_symmetric(4, seed + 100))
    assert diis.n_vectors == 3


@pytest.mark.parametrize("max_vectors", [0, 1])
def test_diis_can_be_turned_off(max_vectors):
    diis = delphi.Diis(max_vectors=max_vectors)
    for seed in range(3):
        F = random_symmetric(4, seed)
        np.testing.assert_array_equal(
            diis.extrapolate(F, random_symmetric(4, seed + 50)), F
        )


def test_diis_survives_errors_that_cannot_be_told_apart():
    # Two equal errors make DIIS's equations singular. It must still answer.
    diis = delphi.Diis()
    F_first, F_second, e = (random_symmetric(4, seed) for seed in (13, 14, 15))
    diis.extrapolate(F_first, e)
    mixed = diis.extrapolate(F_second, e)
    assert np.all(np.isfinite(mixed))
