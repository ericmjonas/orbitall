//! Run a whole calculation from a config.
//!
//! This is the same loop as `orbitall.delphi.scf.hartree_fock` in Python, made
//! of the same steps, so the two give the same numbers at every step.

use std::fs;
use std::path::Path;

use serde::{Deserialize, Serialize};

use super::basis::Basis;
use super::config::Config;
use super::error::{Error, Result};
use super::integrals;
use super::method::Method;
use super::scf::{self, Diis};

/// One step of the SCF loop.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct ScfStep {
    /// Counts from 1.
    pub iteration: usize,
    /// The total energy, in Hartree.
    pub energy: f64,
    /// The energy minus the previous step's. For the first step, the energy.
    pub energy_change: f64,
    /// The largest absolute value of the SCF error F D S - S D F.
    pub error: f64,
}

/// The result of a calculation. Energies are in Hartree. Where QCSchema has a
/// name for a value, the field uses it.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
pub struct ScfResult {
    pub method: String,
    pub basis: String,
    pub converged: bool,
    pub scf_iterations: usize,
    pub scf_total_energy: f64,
    pub nuclear_repulsion_energy: f64,
    pub scf_one_electron_energy: f64,
    pub scf_two_electron_energy: f64,
    pub calcinfo_natom: usize,
    pub calcinfo_nbasis: usize,
    pub calcinfo_nalpha: usize,
    pub calcinfo_nbeta: usize,
    /// Lowest first.
    pub orbital_energies: Vec<f64>,
    pub steps: Vec<ScfStep>,
}

/// Run the calculation a config describes. This doesn't write the result
/// anywhere; see `write_result`.
pub fn run(config: &Config) -> Result<ScfResult> {
    let method = Method::parse(&config.method)?;
    let molecule = config.molecule.build()?;
    if molecule.multiplicity != 1 {
        return Err(Error::NotImplemented(format!(
            "open shells: multiplicity {} (only singlets work so far)",
            molecule.multiplicity
        )));
    }
    if method.has_exchange_correlation() {
        return Err(Error::NotImplemented(format!(
            "method {:?}: density functionals",
            method.name()
        )));
    }
    let basis = Basis::new(&molecule, &config.basis)?;
    let n_electrons = molecule.n_electrons();
    tracing::info!(
        method = method.name(),
        basis = basis.name.as_str(),
        atoms = molecule.n_atoms(),
        electrons = n_electrons,
        basis_functions = basis.n_functions,
        "starting calculation"
    );

    let overlap = integrals::overlap(&basis);
    let core_hamiltonian = integrals::kinetic(&basis) + integrals::nuclear_attraction(&basis);
    let electron_repulsion = integrals::electron_repulsion(&basis);
    let nuclear_repulsion = molecule.nuclear_repulsion();
    tracing::info!("computed integrals");

    let mut density = scf::core_guess(core_hamiltonian.view(), overlap.view(), n_electrons)?;
    let mut diis = Diis::new(config.scf.diis_vectors);
    let mut steps: Vec<ScfStep> = Vec::new();
    let mut converged = false;
    let mut one_electron_energy = 0.0;
    let mut fock = core_hamiltonian.clone();

    for iteration in 1..=config.scf.max_iterations {
        let (coulomb, exchange) = scf::coulomb_exchange(electron_repulsion.view(), density.view())?;
        fock = scf::fock_matrix(
            core_hamiltonian.view(),
            coulomb.view(),
            exchange.view(),
            method.exact_exchange(),
            None,
        )?;
        let energy = scf::hf_energy(density.view(), core_hamiltonian.view(), fock.view())?
            + nuclear_repulsion;
        one_electron_energy = (&density * &core_hamiltonian).sum();
        let error = scf::scf_error(fock.view(), density.view(), overlap.view())?;
        let error_size = scf::max_abs(error.view());
        let energy_change = energy - steps.last().map_or(0.0, |step| step.energy);
        tracing::info!(
            iteration,
            energy,
            energy_change,
            error = error_size,
            "scf step"
        );
        steps.push(ScfStep {
            iteration,
            energy,
            energy_change,
            error: error_size,
        });
        if energy_change.abs() < config.scf.energy_tolerance
            && error_size < config.scf.error_tolerance
        {
            converged = true;
            break;
        }
        let extrapolated = diis.extrapolate(fock.view(), error.view())?;
        let (_, coefficients) = scf::solve_roothaan(extrapolated.view(), overlap.view())?;
        density = scf::density_matrix(coefficients.view(), n_electrons)?;
    }

    let (orbital_energies, _) = scf::solve_roothaan(fock.view(), overlap.view())?;
    let total_energy = steps.last().map_or(f64::NAN, |step| step.energy);
    if converged {
        tracing::info!(
            energy = total_energy,
            iterations = steps.len(),
            "scf converged"
        );
    } else {
        tracing::warn!(
            energy = total_energy,
            iterations = steps.len(),
            "scf did not converge"
        );
    }

    Ok(ScfResult {
        method: method.name().to_string(),
        basis: basis.name.clone(),
        converged,
        scf_iterations: steps.len(),
        scf_total_energy: total_energy,
        nuclear_repulsion_energy: nuclear_repulsion,
        scf_one_electron_energy: one_electron_energy,
        scf_two_electron_energy: total_energy - nuclear_repulsion - one_electron_energy,
        calcinfo_natom: molecule.n_atoms(),
        calcinfo_nbasis: basis.n_functions,
        calcinfo_nalpha: n_electrons / 2,
        calcinfo_nbeta: n_electrons / 2,
        orbital_energies: orbital_energies.to_vec(),
        steps,
    })
}

/// Write a result to a file, as JSON.
pub fn write_result(result: &ScfResult, path: &Path) -> Result<()> {
    let text = serde_json::to_string_pretty(result)
        .map_err(|error| Error::Numerical(format!("can't write the result as JSON: {error}")))?;
    fs::write(path, text + "\n")
        .map_err(|error| Error::Io(format!("can't write {}: {error}", path.display())))
}
