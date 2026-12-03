"""Density functional theory end to end, against PySCF: the Python loop and
the Rust driver."""

import numpy as np
import pytest

from orbitall import delphi

# Both programs converge far tighter than this.
ENERGY_TOLERANCE = 1e-8  # Hartree


def check_energies(standard, name, functional, energies):
    """Compare a total energy and its four parts with PySCF's reference."""
    properties = standard.reference(name, functional)["properties"]
    total, nuclear, one_electron, two_electron, xc = energies
    np.testing.assert_allclose(
        total, properties["scf_total_energy"], rtol=0, atol=ENERGY_TOLERANCE
    )
    np.testing.assert_allclose(
        [nuclear, one_electron, two_electron, xc],
        [
            properties["nuclear_repulsion_energy"],
            properties["scf_one_electron_energy"],
            properties["scf_two_electron_energy"],
            properties["scf_xc_energy"],
        ],
        rtol=0,
        atol=1e-6,
    )
    np.testing.assert_allclose(
        nuclear + one_electron + two_electron + xc, total, rtol=0, atol=1e-9
    )


def test_driver_energy_matches_pyscf(standard, closed_shell_name, functional):
    result = delphi.run(standard.config(closed_shell_name, functional))
    assert result["converged"]
    assert result["method"] == functional
    check_energies(
        standard,
        closed_shell_name,
        functional,
        [
            result["scf_total_energy"],
            result["nuclear_repulsion_energy"],
            result["scf_one_electron_energy"],
            result["scf_two_electron_energy"],
            result["scf_xc_energy"],
        ],
    )
    reference = standard.reference(closed_shell_name, functional)
    np.testing.assert_allclose(
        result["orbital_energies"], reference["extras"]["orbital_energies"], atol=1e-6
    )


def loop_energies(result):
    return [
        result.energy,
        result.nuclear_repulsion_energy,
        result.one_electron_energy,
        result.two_electron_energy,
        result.xc_energy,
    ]


def test_python_loop_b3lyp_energy_matches_pyscf(standard, closed_shell_name):
    molecule = standard.molecule(closed_shell_name)
    result = delphi.kohn_sham(molecule, delphi.Basis(molecule, standard.basis))
    assert result.converged
    assert result.method == "b3lyp"
    check_energies(standard, closed_shell_name, "b3lyp", loop_energies(result))
    np.testing.assert_allclose(
        result.grid_electrons, molecule.n_electrons, rtol=0, atol=1e-4
    )


@pytest.mark.parametrize("method", ["lda", "pbe"])
def test_python_loop_matches_pyscf_for_the_other_functionals(
    standard, small_name, method
):
    molecule = standard.molecule(small_name)
    result = delphi.kohn_sham(molecule, delphi.Basis(molecule, standard.basis), method)
    assert result.converged
    check_energies(standard, small_name, method, loop_energies(result))


def test_driver_takes_the_same_steps_as_the_python_loop(
    standard, small_name, functional
):
    molecule = standard.molecule(small_name)
    loop = delphi.kohn_sham(
        molecule, delphi.Basis(molecule, standard.basis), functional
    )
    driver = delphi.run(standard.config(small_name, functional))
    assert driver["scf_iterations"] == len(loop.steps) == len(driver["steps"])
    for key in ("energy", "energy_change", "error"):
        np.testing.assert_allclose(
            [step[key] for step in driver["steps"]],
            [getattr(step, key) for step in loop.steps],
            rtol=0,
            atol=1e-11,
            err_msg=key,
        )
    np.testing.assert_allclose(
        driver["scf_xc_energy"], loop.xc_energy, rtol=0, atol=1e-11
    )
    np.testing.assert_allclose(
        driver["orbital_energies"], loop.orbital_energies, atol=1e-10
    )


def test_functionals_give_different_energies_in_the_expected_order(
    water, water_basis, water_hf
):
    energies = {
        method: delphi.kohn_sham(water, water_basis, method).energy
        for method in ("lda", "pbe", "b3lyp")
    }
    # For water: LDA is above Hartree-Fock, and PBE and B3LYP are below it.
    assert energies["b3lyp"] < energies["pbe"] < water_hf.energy < energies["lda"]


def test_hartree_fock_has_no_grid_or_functional(water_hf):
    assert water_hf.method == "hf"
    assert water_hf.xc_energy is None and water_hf.grid_electrons is None


def test_kohn_sham_wants_a_functional(water, water_basis):
    with pytest.raises(ValueError, match="'hf' is not a density functional"):
        delphi.kohn_sham(water, water_basis, "hf")
    with pytest.raises(ValueError, match="unknown method"):
        delphi.kohn_sham(water, water_basis, "m06")
    with pytest.raises(NotImplementedError, match="b3lyp5"):
        delphi.self_consistent_field(water, water_basis, "b3lyp5")


def test_a_finer_grid_changes_the_energy_a_little(standard, water, water_basis):
    coarse = delphi.kohn_sham(water, water_basis, "pbe", grid_level=1)
    usual = delphi.kohn_sham(water, water_basis, "pbe")
    difference = abs(coarse.energy - usual.energy)
    assert 1e-9 < difference < 1e-4
    # The driver takes the level from the config.
    driver = delphi.run(standard.config("h2o", "pbe", grid={"level": 1}))
    np.testing.assert_allclose(
        driver["scf_total_energy"], coarse.energy, rtol=0, atol=1e-10
    )
    with pytest.raises(NotImplementedError, match="grid level 7"):
        delphi.run(standard.config("h2o", "pbe", grid={"level": 7}))
    with pytest.raises(ValueError, match="config"):
        delphi.run(standard.config("h2o", "pbe", grid={"levle": 1}))


def test_hartree_fock_result_file_has_no_xc_energy(standard):
    assert "scf_xc_energy" not in delphi.run(standard.hf_config("h2"))
