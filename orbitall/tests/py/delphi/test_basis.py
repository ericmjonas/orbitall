"""Basis sets: which functions each atom gets."""

from collections import Counter

import numpy as np
import pytest
from orbitall import delphi


def shell_counts(basis, atom):
    """How many s, p, d... shells an atom has, as {angular momentum: count}."""
    return Counter(
        shell["angular_momentum"] for shell in basis.shells() if shell["atom"] == atom
    )


def test_def2_svp_gives_hydrogen_2s1p_and_oxygen_3s2p1d(water_basis):
    assert shell_counts(water_basis, atom=0) == {0: 3, 1: 2, 2: 1}  # oxygen
    assert shell_counts(water_basis, atom=1) == {0: 2, 1: 1}  # hydrogen
    assert shell_counts(water_basis, atom=2) == {0: 2, 1: 1}
    # Spherical functions: 1 per s shell, 3 per p, 5 per d.
    assert water_basis.n_functions == (3 + 2 * 3 + 5) + 2 * (2 + 3)
    assert water_basis.n_shells == 12


def test_shells_are_ordered_by_atom_and_cover_every_function(water_basis):
    shells = water_basis.shells()
    assert [shell["atom"] for shell in shells] == sorted(
        shell["atom"] for shell in shells
    )
    next_function = 0
    for shell in shells:
        assert shell["first_function"] == next_function
        assert len(shell["exponents"]) == len(shell["coefficients"]) > 0
        assert all(exponent > 0 for exponent in shell["exponents"])
        next_function += 2 * shell["angular_momentum"] + 1
    assert next_function == water_basis.n_functions


def test_number_of_functions_matches_pyscf(standard, closed_shell_name):
    basis = delphi.Basis(standard.molecule(closed_shell_name), standard.basis)
    expected = standard.reference(closed_shell_name)["properties"]["calcinfo_nbasis"]
    assert basis.n_functions == expected


def test_basis_name_ignores_case(water, water_basis):
    upper = delphi.Basis(water, "DEF2-SVP")
    assert upper.name == water_basis.name == "def2-svp"
    np.testing.assert_array_equal(upper.overlap(), water_basis.overlap())


def test_unknown_basis_or_element_is_refused(water):
    with pytest.raises(ValueError, match="unknown basis set"):
        delphi.Basis(water, "sto-3g")
    xenon = delphi.Molecule(["Xe"], np.zeros((1, 3)))
    with pytest.raises(ValueError, match="no functions for Xe"):
        delphi.Basis(xenon, "def2-svp")
