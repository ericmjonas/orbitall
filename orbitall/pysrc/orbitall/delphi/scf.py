"""The Hartree-Fock self-consistent field (SCF) loop, written out in Python.

Each line of the loop is one call into Delphi's Rust code, so the loop reads
like the textbook method. `orbitall.delphi.run` does the same steps in Rust and
gives the same numbers at every step.
"""

from dataclasses import dataclass, field

import numpy as np

from orbitall import native
from orbitall.delphi import log


@dataclass(frozen=True)
class ScfStep:
    """One step of the SCF loop."""

    iteration: int  # counts from 1
    energy: float  # total energy, in Hartree
    energy_change: float  # the energy minus the previous step's
    error: float  # the largest absolute value of F D S - S D F


@dataclass(frozen=True)
class ScfResult:
    """The result of an SCF calculation. Energies are in Hartree."""

    converged: bool
    energy: float  # total energy, with the nuclear repulsion
    nuclear_repulsion_energy: float
    one_electron_energy: float
    two_electron_energy: float
    orbital_energies: np.ndarray  # lowest first
    coefficients: np.ndarray  # one orbital per column
    density: np.ndarray
    fock: np.ndarray
    steps: list[ScfStep] = field(default_factory=list)


def hartree_fock(
    molecule,
    basis,
    *,
    max_iterations=100,
    energy_tolerance=1e-10,
    error_tolerance=1e-8,
    diis_vectors=8,
):
    """Run closed-shell Hartree-Fock and return an `ScfResult`.

    The calculation has converged when the energy changes by less than
    `energy_tolerance` and the SCF error is below `error_tolerance`. If that
    doesn't happen within `max_iterations`, the result's `converged` is False.
    """
    if molecule.multiplicity != 1:
        raise NotImplementedError(
            f"open shells: multiplicity {molecule.multiplicity} (only singlets work so far)"
        )
    logger = log.get_logger()
    n_electrons = molecule.n_electrons
    nuclear_repulsion = molecule.nuclear_repulsion()

    # The integrals: everything the loop needs to know about the molecule.
    S = basis.overlap()
    H = basis.kinetic() + basis.nuclear_attraction()
    eri = basis.eri()

    D = native.core_guess(H, S, n_electrons)
    diis = native.Diis(diis_vectors)
    steps = []
    converged = False

    for iteration in range(1, max_iterations + 1):
        J, K = native.coulomb_exchange(eri, D)
        F = native.fock_matrix(H, J, K)  # F = H + J - K / 2
        energy = native.hf_energy(D, H, F) + nuclear_repulsion

        error = native.scf_error(F, D, S)  # F D S - S D F: zero at convergence
        error_size = float(np.max(np.abs(error)))
        energy_change = energy - (steps[-1].energy if steps else 0.0)
        steps.append(ScfStep(iteration, energy, energy_change, error_size))
        logger.info(
            "scf step",
            iteration=iteration,
            energy=energy,
            energy_change=energy_change,
            error=error_size,
        )
        if abs(energy_change) < energy_tolerance and error_size < error_tolerance:
            converged = True
            break

        F_mixed = diis.extrapolate(F, error)
        orbital_energies, C = native.solve_roothaan(F_mixed, S)
        D = native.density_matrix(C, n_electrons)

    orbital_energies, C = native.solve_roothaan(F, S)
    one_electron_energy = float(np.sum(D * H))
    if converged:
        logger.info("scf converged", energy=energy, iterations=len(steps))
    else:
        logger.warning("scf did not converge", energy=energy, iterations=len(steps))
    return ScfResult(
        converged=converged,
        energy=energy,
        nuclear_repulsion_energy=nuclear_repulsion,
        one_electron_energy=one_electron_energy,
        two_electron_energy=energy - nuclear_repulsion - one_electron_energy,
        orbital_energies=orbital_energies,
        coefficients=C,
        density=D,
        fock=F,
        steps=steps,
    )
