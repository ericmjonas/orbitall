"""The self-consistent field (SCF) loop, written out in Python.

Each line of the loop is one call into Delphi's Rust code, so the loop reads
like the textbook method. `hartree_fock` runs it for Hartree-Fock and
`kohn_sham` for a density functional; the functional adds one term, computed
on a grid. `orbitall.delphi.run` does the same steps in Rust and gives the
same numbers at every step. Both emit the same events into Delphi's event
stream; see `orbitall.delphi.log`.
"""

from dataclasses import dataclass, field

import numpy as np

from orbitall import native
from orbitall.delphi import log as delphi_log
from orbitall.delphi.log.records import RunStart, ScfEnd, ScfStep, fields


@dataclass(frozen=True)
class ScfResult:
    """The result of an SCF calculation. Energies are in Hartree."""

    converged: bool
    energy: float  # total energy, with the nuclear repulsion
    nuclear_repulsion_energy: float
    one_electron_energy: float
    two_electron_energy: float  # Coulomb repulsion and exact exchange
    orbital_energies: np.ndarray  # lowest first
    coefficients: np.ndarray  # one orbital per column
    density: np.ndarray
    fock: np.ndarray
    steps: list[ScfStep] = field(default_factory=list)
    method: str = "hf"
    # Only for a density functional:
    xc_energy: float | None = None  # the exchange-correlation energy
    grid_electrons: float | None = None  # the density summed over the grid


def hartree_fock(molecule, basis, **settings):
    """Run closed-shell Hartree-Fock and return an `ScfResult`.

    The settings are those of `self_consistent_field`.
    """
    return self_consistent_field(molecule, basis, "hf", **settings)


def kohn_sham(molecule, basis, method="b3lyp", **settings):
    """Run a closed-shell calculation with a density functional, and return
    an `ScfResult`. `method` is "lda", "pbe" or "b3lyp".

    The settings are those of `self_consistent_field`.
    """
    if not native.has_exchange_correlation(method):
        raise ValueError(f"{method!r} is not a density functional")
    return self_consistent_field(molecule, basis, method, **settings)


def self_consistent_field(
    molecule,
    basis,
    method="hf",
    *,
    max_iterations=100,
    energy_tolerance=1e-10,
    error_tolerance=1e-8,
    diis_vectors=8,
    grid_level=3,
    log=None,
):
    """Run a closed-shell SCF calculation and return an `ScfResult`.

    `method` is "hf" for Hartree-Fock, or a density functional: "lda", "pbe"
    or "b3lyp". A functional is summed over a grid; `grid_level` (0 to 4) says
    how fine it is.

    The calculation has converged when the energy changes by less than
    `energy_tolerance` and the SCF error is below `error_tolerance`. If that
    doesn't happen within `max_iterations`, the result's `converged` is False.
    Either way, the result's energies, `density` and `fock` are the last
    step's, so they belong together.

    It emits the same events and spans as `orbitall.delphi.run`; see
    `orbitall.delphi.log`. If `log` is a path, they're written there too.
    """
    method = method.lower()
    # How much exact exchange the method has: 1 for Hartree-Fock, 0.2 for
    # B3LYP, 0 for LDA and PBE. An unknown method is refused here.
    exact_exchange = native.exact_exchange(method)
    if molecule.multiplicity != 1:
        raise NotImplementedError(
            f"open shells: multiplicity {molecule.multiplicity} (only singlets work so far)"
        )
    if max_iterations < 1:
        raise ValueError(f"max_iterations must be at least 1, got {max_iterations}")
    logger = delphi_log.get_logger()
    n_electrons = molecule.n_electrons
    nuclear_repulsion = molecule.nuclear_repulsion()

    with delphi_log.run(log=log):
        start = RunStart(
            method=method,
            basis=basis.name,
            symbols=molecule.symbols,
            charge=molecule.charge,
            multiplicity=molecule.multiplicity,
            atoms=molecule.n_atoms,
            electrons=n_electrons,
            basis_functions=basis.n_functions,
            max_iterations=max_iterations,
            energy_tolerance=energy_tolerance,
            error_tolerance=error_tolerance,
            diis_vectors=diis_vectors,
        )
        logger.info(RunStart.event, **fields(start))

        # The integrals: everything the loop needs to know about the molecule.
        with delphi_log.span("integrals"):
            S = basis.overlap()
            H = basis.kinetic() + basis.nuclear_attraction()
            eri = basis.eri()

        # A density functional is summed over a grid. Hartree-Fock needs none.
        grid = None
        if native.has_exchange_correlation(method):
            grid = native.Grid(molecule, grid_level)

        with delphi_log.span("guess"):
            D = native.core_guess(H, S, n_electrons)
        diis = native.Diis(diis_vectors)
        steps = []
        converged = False

        with delphi_log.span("scf"):
            for iteration in range(1, max_iterations + 1):
                with delphi_log.span("iteration", level="debug", iteration=iteration):
                    J, K = native.coulomb_exchange(eri, D)
                    if grid is None:
                        xc = None
                        F = native.fock_matrix(H, J, K)  # F = H + J - K / 2
                    else:
                        xc = native.exchange_correlation(method, basis, grid, D)
                        # F = H + J - (exact_exchange / 2) K + V_xc
                        F = native.fock_matrix(H, J, K, exact_exchange, xc.potential)
                    xc_energy = 0.0 if xc is None else xc.energy
                    energy = nuclear_repulsion + native.scf_energy(
                        D, H, J, K, exact_exchange, xc_energy
                    )
                    one_electron_energy = float(np.sum(D * H))
                    density = D  # the density F and the energy were made from

                    error = native.scf_error(
                        F, D, S
                    )  # F D S - S D F: zero at convergence
                    error_size = float(np.max(np.abs(error)))
                    energy_change = energy - (steps[-1].energy if steps else 0.0)
                    step = ScfStep(iteration, energy, energy_change, error_size)
                    steps.append(step)
                    logger.info(ScfStep.event, **fields(step))
                    if (
                        abs(energy_change) < energy_tolerance
                        and error_size < error_tolerance
                    ):
                        converged = True
                        break

                    F_mixed = diis.extrapolate(F, error)
                    orbital_energies, C = native.solve_roothaan(F_mixed, S)
                    D = native.density_matrix(C, n_electrons)

        orbital_energies, C = native.solve_roothaan(F, S)
        two_electron_energy = (
            energy - nuclear_repulsion - one_electron_energy - xc_energy
        )
        end = ScfEnd(
            energy=energy,
            nuclear_repulsion_energy=nuclear_repulsion,
            one_electron_energy=one_electron_energy,
            two_electron_energy=two_electron_energy,
            iterations=len(steps),
            orbital_energies=orbital_energies,
            xc_energy=None if xc is None else xc.energy,
            grid_electrons=None if xc is None else xc.electrons,
        )
        if converged:
            logger.info(ScfEnd.converged_event, **fields(end))
        else:
            logger.warning(ScfEnd.not_converged_event, **fields(end))

    return ScfResult(
        converged=converged,
        energy=energy,
        nuclear_repulsion_energy=nuclear_repulsion,
        one_electron_energy=one_electron_energy,
        two_electron_energy=two_electron_energy,
        orbital_energies=orbital_energies,
        coefficients=C,
        density=density,
        fock=F,
        steps=steps,
        method=method,
        xc_energy=end.xc_energy,
        grid_electrons=end.grid_electrons,
    )
