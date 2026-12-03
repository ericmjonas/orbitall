//! The settings for one calculation.
//!
//! The same `Config` is read from a YAML file by the `delphi` program and from
//! a dict by Python's `orbitall.delphi.run`.

use std::fs;
use std::path::{Path, PathBuf};

use ndarray::Array2;
use serde::{Deserialize, Serialize};

use super::error::{Error, Result};
use super::grid;
use super::molecule::Molecule;

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct Config {
    pub molecule: MoleculeConfig,
    /// The method name, such as "hf".
    pub method: String,
    /// The basis set name, such as "def2-svp".
    pub basis: String,
    #[serde(default)]
    pub scf: ScfConfig,
    /// The integration grid, for methods with a density functional.
    #[serde(default)]
    pub grid: GridConfig,
    /// Where to write the result, as JSON.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub output: Option<PathBuf>,
    /// Where to write the event stream, as JSON lines. If it isn't given, it
    /// goes next to `output`, with `.jsonl` in place of its extension.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub log: Option<PathBuf>,
}

/// A molecule, given either as a file or as symbols and a geometry.
#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[serde(deny_unknown_fields)]
pub struct MoleculeConfig {
    /// An `.xyz` file, or a `.json` QCSchema molecule file.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub file: Option<PathBuf>,
    /// Element symbols, one per atom. Use with `geometry` instead of `file`.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub symbols: Option<Vec<String>>,
    /// Positions in bohr: x, y and z of each atom in turn, as in QCSchema.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub geometry: Option<Vec<f64>>,
    /// The total charge. If it isn't given, it is the file's, or 0.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub charge: Option<i32>,
    /// The multiplicity, 2S + 1. If it isn't given, it is the file's, or 1.
    #[serde(default, skip_serializing_if = "Option::is_none")]
    pub multiplicity: Option<u32>,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[serde(deny_unknown_fields, default)]
pub struct ScfConfig {
    /// Give up after this many steps.
    pub max_iterations: usize,
    /// Converged when the energy changes by less than this, in Hartree, ...
    pub energy_tolerance: f64,
    /// ... and the largest value of the SCF error F D S - S D F is below this.
    pub error_tolerance: f64,
    /// How many Fock matrices DIIS remembers. 0 turns DIIS off.
    pub diis_vectors: usize,
}

#[derive(Debug, Clone, PartialEq, Serialize, Deserialize)]
#[serde(deny_unknown_fields, default)]
pub struct GridConfig {
    /// How fine the grid is: 0 to 4. A higher level has more points.
    pub level: u32,
}

impl Default for GridConfig {
    fn default() -> GridConfig {
        GridConfig {
            level: grid::DEFAULT_LEVEL,
        }
    }
}

impl ScfConfig {
    /// Refuse settings the SCF loop can't run with.
    pub fn check(&self) -> Result<()> {
        if self.max_iterations == 0 {
            return Err(Error::Input(
                "config: scf.max_iterations must be at least 1, got 0".into(),
            ));
        }
        Ok(())
    }
}

/// Where the event stream goes when the config doesn't say: next to the
/// result, with `.jsonl` in place of its extension.
pub fn default_log_path(output: &Path) -> PathBuf {
    output.with_extension("jsonl")
}

/// Whether two paths name the same file, however each is spelled.
fn same_file(first: &Path, second: &Path) -> bool {
    first == second
        || matches!(
            (fs::canonicalize(first), fs::canonicalize(second)),
            (Ok(first), Ok(second)) if first == second
        )
}

impl Default for ScfConfig {
    fn default() -> ScfConfig {
        ScfConfig {
            max_iterations: 100,
            energy_tolerance: 1e-10,
            error_tolerance: 1e-8,
            diis_vectors: 8,
        }
    }
}

impl Config {
    /// Read a config from YAML text.
    pub fn from_yaml_str(text: &str) -> Result<Config> {
        serde_norway::from_str(text).map_err(|error| Error::Input(format!("config: {error}")))
    }

    /// Read a config from a YAML file. Relative paths in it are taken from the
    /// file's own folder.
    pub fn from_yaml_file(path: &Path) -> Result<Config> {
        let text = fs::read_to_string(path)
            .map_err(|error| Error::Io(format!("can't read {}: {error}", path.display())))?;
        let mut config = Config::from_yaml_str(&text)?;
        let folder = path.parent().unwrap_or(Path::new(""));
        if let Some(file) = &config.molecule.file {
            config.molecule.file = Some(folder.join(file));
        }
        if let Some(output) = &config.output {
            config.output = Some(folder.join(output));
        }
        if let Some(log) = &config.log {
            config.log = Some(folder.join(log));
        }
        Ok(config)
    }

    /// Where the event stream goes: `log`, or else next to `output`. None if
    /// neither is given.
    pub fn log_path(&self) -> Option<PathBuf> {
        self.log
            .clone()
            .or_else(|| self.output.as_deref().map(default_log_path))
    }

    /// Refuse to write the result (`output`) or the event stream (`log`) over
    /// the molecule file, over `input` (the YAML file, if there is one), or
    /// over each other. Call this before opening either: opening empties it.
    pub fn check_outputs(
        &self,
        input: Option<&Path>,
        output: Option<&Path>,
        log: Option<&Path>,
    ) -> Result<()> {
        let written = [("output", output), ("log", log)];
        let read = [
            ("the molecule file", self.molecule.file.as_deref()),
            ("the input file", input),
        ];
        for (setting, target) in written {
            let Some(target) = target else { continue };
            for (what, source) in read {
                if source.is_some_and(|source| same_file(target, source)) {
                    return Err(Error::Input(format!(
                        "config: `{setting}` would overwrite {what}, {}: set `{setting}` to another file",
                        target.display()
                    )));
                }
            }
        }
        if let (Some(output), Some(log)) = (output, log)
            && same_file(output, log)
        {
            return Err(Error::Input(format!(
                "config: `output` and `log` are the same file, {}",
                output.display()
            )));
        }
        Ok(())
    }
}

impl MoleculeConfig {
    /// Make the molecule this config describes.
    pub fn build(&self) -> Result<Molecule> {
        match (&self.file, &self.symbols, &self.geometry) {
            (Some(file), None, None) => Molecule::from_file(file, self.charge, self.multiplicity),
            (None, Some(symbols), Some(geometry)) => {
                if geometry.len() != 3 * symbols.len() {
                    return Err(Error::Input(format!(
                        "{} atoms need {} geometry values, got {}",
                        symbols.len(),
                        3 * symbols.len(),
                        geometry.len()
                    )));
                }
                let coordinates = Array2::from_shape_vec((symbols.len(), 3), geometry.clone())
                    .map_err(|error| Error::Input(error.to_string()))?;
                Molecule::new(
                    symbols.clone(),
                    coordinates,
                    self.charge.unwrap_or(0),
                    self.multiplicity.unwrap_or(1),
                )
            }
            _ => Err(Error::Input(
                "config: give the molecule as either `file`, or `symbols` and `geometry`".into(),
            )),
        }
    }
}
