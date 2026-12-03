//! Run a whole calculation from a config.
//!
//! This is the same loop as `orbitall.delphi.scf.hartree_fock` in Python, made
//! of the same steps, so the two give the same numbers at every step and emit
//! the same events.

use std::fs;
use std::path::{Path, PathBuf};

use serde::{Deserialize, Serialize};
use tracing::field::valuable;

use super::basis::Basis;
use super::config::Config;
use super::error::{Error, Result};
use super::integrals;
use super::method::Method;
use super::molecule::Molecule;
use super::scf::{self, Diis};
use super::stream;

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
    run_logged(config, None)
}

/// Run the calculation a config describes, and write its events to `log` as
/// JSON lines, if given.
///
/// The calculation is a `run` span with a new `run_id`. Its events are
/// `run started`, `scf step` for each step, and `scf converged` or `scf did
/// not converge` (or `run failed`), with spans for the integrals, the guess, the SCF loop and
/// each of its steps.
pub fn run_logged(config: &Config, log: Option<&Path>) -> Result<ScfResult> {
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

    let run_id = stream::new_run_id();
    let log_sink = match log {
        Some(path) => Some(stream::attach_file(path, Some(run_id.clone()))?),
        None => None,
    };
    let run_span = stream::run_span(&run_id).entered();
    let result = calculate(config, method, &molecule, &basis);
    if let Err(error) = &result {
        tracing::error!(error = %error, "run failed");
    }
    drop(run_span);
    drop(log_sink);
    result
}

fn calculate(
    config: &Config,
    method: Method,
    molecule: &Molecule,
    basis: &Basis,
) -> Result<ScfResult> {
    let n_electrons = molecule.n_electrons();
    tracing::info!(
        method = method.name(),
        basis = basis.name.as_str(),
        symbols = valuable(&molecule.symbols),
        charge = molecule.charge,
        multiplicity = molecule.multiplicity,
        atoms = molecule.n_atoms(),
        electrons = n_electrons,
        basis_functions = basis.n_functions,
        max_iterations = config.scf.max_iterations,
        energy_tolerance = config.scf.energy_tolerance,
        error_tolerance = config.scf.error_tolerance,
        diis_vectors = config.scf.diis_vectors,
        "run started"
    );

    let integrals_span = tracing::info_span!("integrals").entered();
    let overlap = integrals::overlap(basis);
    let core_hamiltonian = integrals::kinetic(basis) + integrals::nuclear_attraction(basis);
    let electron_repulsion = integrals::electron_repulsion(basis);
    drop(integrals_span);
    let nuclear_repulsion = molecule.nuclear_repulsion();

    let mut density = tracing::info_span!("guess")
        .in_scope(|| scf::core_guess(core_hamiltonian.view(), overlap.view(), n_electrons))?;
    let mut diis = Diis::new(config.scf.diis_vectors);
    let mut steps: Vec<ScfStep> = Vec::new();
    let mut converged = false;
    let mut one_electron_energy = 0.0;
    let mut fock = core_hamiltonian.clone();

    let scf_span = tracing::info_span!("scf").entered();
    for iteration in 1..=config.scf.max_iterations {
        let iteration_span = tracing::debug_span!("iteration", iteration).entered();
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
        drop(iteration_span);
    }
    drop(scf_span);

    let (orbital_energies, _) = scf::solve_roothaan(fock.view(), overlap.view())?;
    let orbital_energies = orbital_energies.to_vec();
    let total_energy = steps.last().map_or(f64::NAN, |step| step.energy);
    let two_electron_energy = total_energy - nuclear_repulsion - one_electron_energy;
    if converged {
        tracing::info!(
            energy = total_energy,
            nuclear_repulsion_energy = nuclear_repulsion,
            one_electron_energy,
            two_electron_energy,
            iterations = steps.len(),
            orbital_energies = valuable(&orbital_energies),
            "scf converged"
        );
    } else {
        tracing::warn!(
            energy = total_energy,
            nuclear_repulsion_energy = nuclear_repulsion,
            one_electron_energy,
            two_electron_energy,
            iterations = steps.len(),
            orbital_energies = valuable(&orbital_energies),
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
        scf_two_electron_energy: two_electron_energy,
        calcinfo_natom: molecule.n_atoms(),
        calcinfo_nbasis: basis.n_functions,
        calcinfo_nalpha: n_electrons / 2,
        calcinfo_nbeta: n_electrons / 2,
        orbital_energies,
        steps,
    })
}

/// Where a YAML input file's result and event stream go: the files it names,
/// or else its own name with `.json` and `.jsonl`.
pub fn yaml_paths(input: &Path) -> Result<(PathBuf, PathBuf)> {
    let config = Config::from_yaml_file(input)?;
    Ok(paths_for(&config, input))
}

fn paths_for(config: &Config, input: &Path) -> (PathBuf, PathBuf) {
    let output = config
        .output
        .clone()
        .unwrap_or_else(|| input.with_extension("json"));
    let log = config
        .log
        .clone()
        .unwrap_or_else(|| output.with_extension("jsonl"));
    (output, log)
}

/// Do what the `delphi` program does with a YAML input file: run its
/// calculation, write the result, and write the whole event stream to a file,
/// including a failure.
pub fn run_yaml_file(input: &Path) -> Result<ScfResult> {
    let started = Config::from_yaml_file(input).and_then(|config| {
        let (output, log) = paths_for(&config, input);
        let log_sink = stream::attach_file(&log, None)?;
        Ok((config, output, log_sink))
    });
    let (outcome, log_sink) = match started {
        Ok((config, output, log_sink)) => {
            let outcome = run(&config).and_then(|result| {
                write_result(&result, &output)?;
                tracing::info!(path = %output.display(), "result written");
                Ok(result)
            });
            (outcome, Some(log_sink))
        }
        Err(error) => (Err(error), None),
    };
    // Say so while the stream's file is still attached.
    if let Err(error) = &outcome {
        tracing::error!(error = %error, "calculation failed");
    }
    drop(log_sink);
    outcome
}

/// Write a result to a file, as JSON.
pub fn write_result(result: &ScfResult, path: &Path) -> Result<()> {
    let text = serde_json::to_string_pretty(result)
        .map_err(|error| Error::Numerical(format!("can't write the result as JSON: {error}")))?;
    fs::write(path, text + "\n")
        .map_err(|error| Error::Io(format!("can't write {}: {error}", path.display())))
}
