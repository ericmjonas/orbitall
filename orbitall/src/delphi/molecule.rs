//! A molecule: atoms, positions, charge and multiplicity.
//!
//! Positions are stored in bohr. Multiplicity is 2S + 1: 1 for a singlet, 2 for
//! a doublet, 3 for a triplet.

use std::fs;
use std::path::Path;

use ndarray::Array2;
use serde::Deserialize;

use super::error::{Error, Result};

/// Ångström per bohr (CODATA 2022). Used to read XYZ files.
pub const ANGSTROM_PER_BOHR: f64 = 0.529_177_210_544;

/// Atoms closer than this, in bohr, count as being at the same position.
const MIN_DISTANCE: f64 = 1e-6;

/// Element symbols in order of atomic number, starting with hydrogen.
const SYMBOLS: [&str; 86] = [
    "H", "He", "Li", "Be", "B", "C", "N", "O", "F", "Ne", "Na", "Mg", "Al", "Si", "P", "S", "Cl",
    "Ar", "K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As",
    "Se", "Br", "Kr", "Rb", "Sr", "Y", "Zr", "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd", "In",
    "Sn", "Sb", "Te", "I", "Xe", "Cs", "Ba", "La", "Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb",
    "Dy", "Ho", "Er", "Tm", "Yb", "Lu", "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg", "Tl",
    "Pb", "Bi", "Po", "At", "Rn",
];

/// The atomic number of an element symbol, in any letter case.
pub fn atomic_number(symbol: &str) -> Result<u32> {
    SYMBOLS
        .iter()
        .position(|known| known.eq_ignore_ascii_case(symbol))
        .map(|index| index as u32 + 1)
        .ok_or_else(|| Error::Input(format!("unknown element symbol: {symbol:?}")))
}

#[derive(Debug, Clone, PartialEq)]
pub struct Molecule {
    /// Element symbols, such as "O" and "H".
    pub symbols: Vec<String>,
    pub atomic_numbers: Vec<u32>,
    /// Positions in bohr, one row per atom.
    pub coordinates: Array2<f64>,
    pub charge: i32,
    pub multiplicity: u32,
}

/// The fields we read from a QCElemental (QCSchema) molecule file. It writes
/// the charge and multiplicity as floats.
#[derive(Deserialize)]
struct QcschemaMolecule {
    symbols: Vec<String>,
    geometry: Vec<f64>,
    molecular_charge: Option<f64>,
    molecular_multiplicity: Option<f64>,
}

fn whole_number(value: f64, what: &str) -> Result<i64> {
    if value.fract() == 0.0 && value.abs() < 1e9 {
        Ok(value as i64)
    } else {
        Err(Error::Input(format!(
            "{what} must be a whole number, got {value}"
        )))
    }
}

impl Molecule {
    /// Make a molecule from symbols and positions in bohr (one row per atom).
    pub fn new(
        symbols: Vec<String>,
        coordinates: Array2<f64>,
        charge: i32,
        multiplicity: u32,
    ) -> Result<Molecule> {
        if symbols.is_empty() {
            return Err(Error::Input("a molecule needs at least one atom".into()));
        }
        if coordinates.dim() != (symbols.len(), 3) {
            return Err(Error::Input(format!(
                "{} atoms need coordinates of shape ({}, 3), got {:?}",
                symbols.len(),
                symbols.len(),
                coordinates.dim()
            )));
        }
        if coordinates.iter().any(|value| !value.is_finite()) {
            return Err(Error::Input("coordinates must be finite numbers".into()));
        }
        for first in 0..symbols.len() {
            for second in 0..first {
                let difference = &coordinates.row(first) - &coordinates.row(second);
                if difference.dot(&difference).sqrt() < MIN_DISTANCE {
                    return Err(Error::Input(format!(
                        "atoms {} and {} are at the same position",
                        second + 1,
                        first + 1
                    )));
                }
            }
        }
        let atomic_numbers = symbols
            .iter()
            .map(|symbol| atomic_number(symbol))
            .collect::<Result<Vec<u32>>>()?;
        // Store symbols the standard way: "cl" and "CL" become "Cl".
        let symbols = atomic_numbers
            .iter()
            .map(|&number| SYMBOLS[number as usize - 1].to_string())
            .collect();

        let protons: i64 = atomic_numbers.iter().map(|&number| number as i64).sum();
        let electrons = protons - charge as i64;
        if electrons < 0 {
            return Err(Error::Input(format!(
                "charge {charge} removes more electrons than the molecule has ({protons})"
            )));
        }
        if multiplicity == 0 {
            return Err(Error::Input(
                "multiplicity is 2S + 1, so it must be at least 1".into(),
            ));
        }
        let unpaired = multiplicity as i64 - 1;
        if unpaired > electrons || (electrons - unpaired) % 2 != 0 {
            return Err(Error::Input(format!(
                "{electrons} electrons can't have multiplicity {multiplicity}"
            )));
        }

        Ok(Molecule {
            symbols,
            atomic_numbers,
            coordinates,
            charge,
            multiplicity,
        })
    }

    /// Read the text of an XYZ file, whose positions are in Ångström.
    ///
    /// XYZ has no standard place for charge or multiplicity, so the caller
    /// gives them.
    pub fn from_xyz_str(text: &str, charge: i32, multiplicity: u32) -> Result<Molecule> {
        let mut lines = text.lines();
        let count_line = lines
            .next()
            .ok_or_else(|| Error::Input("XYZ text is empty".into()))?;
        let count: usize = count_line.trim().parse().map_err(|_| {
            Error::Input(format!(
                "XYZ line 1 must be the number of atoms, got {count_line:?}"
            ))
        })?;
        lines.next(); // the comment line

        let mut symbols = Vec::with_capacity(count);
        let mut coordinates = Array2::zeros((count, 3));
        for atom in 0..count {
            let line_number = atom + 3;
            let line = lines.next().ok_or_else(|| {
                Error::Input(format!(
                    "XYZ says {count} atoms but has only {atom} atom lines"
                ))
            })?;
            let fields: Vec<&str> = line.split_whitespace().collect();
            if fields.len() < 4 {
                return Err(Error::Input(format!(
                    "XYZ line {line_number} must be 'symbol x y z', got {line:?}"
                )));
            }
            symbols.push(fields[0].to_string());
            for axis in 0..3 {
                let value: f64 = fields[axis + 1].parse().map_err(|_| {
                    Error::Input(format!(
                        "XYZ line {line_number}: {:?} is not a number",
                        fields[axis + 1]
                    ))
                })?;
                coordinates[[atom, axis]] = value / ANGSTROM_PER_BOHR;
            }
        }
        if lines.any(|line| !line.trim().is_empty()) {
            return Err(Error::Input(format!(
                "XYZ says {count} atoms but has more atom lines"
            )));
        }
        Molecule::new(symbols, coordinates, charge, multiplicity)
    }

    /// Read the text of a QCElemental (QCSchema) molecule file. Positions are
    /// in bohr. A missing charge is 0 and a missing multiplicity is 1.
    pub fn from_qcschema_str(text: &str) -> Result<Molecule> {
        Molecule::from_qcschema_str_with(text, None, None)
    }

    /// Read the text of a QCSchema molecule file, as `from_qcschema_str`
    /// does, but with a given charge or multiplicity in place of the file's.
    pub fn from_qcschema_str_with(
        text: &str,
        charge: Option<i32>,
        multiplicity: Option<u32>,
    ) -> Result<Molecule> {
        let data: QcschemaMolecule = serde_json::from_str(text)
            .map_err(|error| Error::Input(format!("not a QCSchema molecule: {error}")))?;
        let atoms = data.symbols.len();
        if data.geometry.len() != 3 * atoms {
            return Err(Error::Input(format!(
                "{atoms} atoms need {} geometry values, got {}",
                3 * atoms,
                data.geometry.len()
            )));
        }
        let coordinates = Array2::from_shape_vec((atoms, 3), data.geometry)
            .map_err(|error| Error::Input(error.to_string()))?;
        // The file's own values are only checked if they're used.
        let charge = match charge {
            Some(charge) => charge,
            None => whole_number(data.molecular_charge.unwrap_or(0.0), "molecular_charge")? as i32,
        };
        let multiplicity = match multiplicity {
            Some(multiplicity) => multiplicity,
            None => {
                let multiplicity = whole_number(
                    data.molecular_multiplicity.unwrap_or(1.0),
                    "molecular_multiplicity",
                )?;
                if multiplicity < 1 {
                    return Err(Error::Input(
                        "molecular_multiplicity must be at least 1".into(),
                    ));
                }
                multiplicity as u32
            }
        };
        Molecule::new(data.symbols, coordinates, charge, multiplicity)
    }

    /// Read a molecule file: `.xyz`, or `.json` for a QCSchema molecule.
    ///
    /// For XYZ, a charge or multiplicity that isn't given is 0 or 1. For
    /// QCSchema, a given value replaces the one in the file.
    pub fn from_file(
        path: &Path,
        charge: Option<i32>,
        multiplicity: Option<u32>,
    ) -> Result<Molecule> {
        let text = fs::read_to_string(path)
            .map_err(|error| Error::Io(format!("can't read {}: {error}", path.display())))?;
        let extension = path
            .extension()
            .and_then(|extension| extension.to_str())
            .unwrap_or("")
            .to_ascii_lowercase();
        match extension.as_str() {
            "xyz" => Molecule::from_xyz_str(&text, charge.unwrap_or(0), multiplicity.unwrap_or(1)),
            "json" => Molecule::from_qcschema_str_with(&text, charge, multiplicity),
            _ => Err(Error::Input(format!(
                "{}: molecule files must end in .xyz or .json",
                path.display()
            ))),
        }
    }

    pub fn n_atoms(&self) -> usize {
        self.symbols.len()
    }

    pub fn n_electrons(&self) -> usize {
        let protons: i64 = self
            .atomic_numbers
            .iter()
            .map(|&number| number as i64)
            .sum();
        (protons - self.charge as i64) as usize
    }

    /// The repulsion energy between the nuclei, in Hartree.
    pub fn nuclear_repulsion(&self) -> f64 {
        let mut energy = 0.0;
        for first in 0..self.n_atoms() {
            for second in 0..first {
                let distance = (0..3)
                    .map(|axis| {
                        let difference =
                            self.coordinates[[first, axis]] - self.coordinates[[second, axis]];
                        difference * difference
                    })
                    .sum::<f64>()
                    .sqrt();
                energy +=
                    (self.atomic_numbers[first] * self.atomic_numbers[second]) as f64 / distance;
            }
        }
        energy
    }
}
