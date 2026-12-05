//! The state of a molecule: its atoms, where they are and how they move, and
//! its total charge and multiplicity.

use std::fmt;

/// The highest atomic number we accept: oganesson.
pub const MAX_ATOMIC_NUMBER: u8 = 118;

/// Why a state couldn't be made or changed.
#[derive(Debug, Clone, PartialEq)]
pub struct Error(pub String);

pub type Result<T> = std::result::Result<T, Error>;

impl fmt::Display for Error {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        write!(formatter, "{}", self.0)
    }
}

impl std::error::Error for Error {}

fn invalid<T>(message: String) -> Result<T> {
    Err(Error(message))
}

/// The state of a molecule. It is enough to start a calculation on, or to
/// continue a molecular dynamics run from.
///
/// Every state is checked when it's made and when it's changed, so one that
/// exists is valid: all its arrays have one entry per atom, every number is
/// finite, and the multiplicity is one its electrons can have.
#[derive(Debug, Clone, PartialEq)]
pub struct AtomState {
    atomicnos: Vec<u8>,
    positions: Vec<[f64; 3]>,
    velocities: Option<Vec<[f64; 3]>>,
    masses: Option<Vec<f64>>,
    charge: i32,
    multiplicity: u32,
}

fn check_vectors(what: &str, vectors: &[[f64; 3]], atoms: usize) -> Result<()> {
    if vectors.len() != atoms {
        return invalid(format!(
            "{atoms} atoms need {atoms} {what}, got {}",
            vectors.len()
        ));
    }
    if vectors.iter().flatten().any(|value| !value.is_finite()) {
        return invalid(format!("{what} must be finite numbers"));
    }
    Ok(())
}

impl AtomState {
    /// Make a state with no velocities and no masses.
    ///
    /// `positions` are in Ångström. `charge` is the total charge, in units of
    /// the elementary charge. `multiplicity` is 2S + 1: 1 for a singlet, 2
    /// for a doublet.
    pub fn new(
        atomicnos: Vec<u8>,
        positions: Vec<[f64; 3]>,
        charge: i32,
        multiplicity: u32,
    ) -> Result<AtomState> {
        if atomicnos.is_empty() {
            return invalid("a state needs at least one atom".into());
        }
        if let Some(&number) = atomicnos
            .iter()
            .find(|&&number| number == 0 || number > MAX_ATOMIC_NUMBER)
        {
            return invalid(format!(
                "atomic number {number} is not an element (1 to {MAX_ATOMIC_NUMBER})"
            ));
        }
        check_vectors("positions", &positions, atomicnos.len())?;

        let protons: i64 = atomicnos.iter().map(|&number| i64::from(number)).sum();
        let electrons = protons - i64::from(charge);
        if electrons < 0 {
            return invalid(format!(
                "charge {charge} removes more electrons than the molecule has ({protons})"
            ));
        }
        if multiplicity == 0 {
            return invalid("multiplicity is 2S + 1, so it must be at least 1".into());
        }
        let unpaired = i64::from(multiplicity) - 1;
        if unpaired > electrons || (electrons - unpaired) % 2 != 0 {
            return invalid(format!(
                "{electrons} electrons can't have multiplicity {multiplicity}"
            ));
        }

        Ok(AtomState {
            atomicnos,
            positions,
            velocities: None,
            masses: None,
            charge,
            multiplicity,
        })
    }

    /// The same state with these velocities, in Å/fs, or with none.
    pub fn with_velocities(mut self, velocities: Option<Vec<[f64; 3]>>) -> Result<AtomState> {
        self.set_velocities(velocities)?;
        Ok(self)
    }

    /// The same state with these masses, in atomic mass units, or with none.
    pub fn with_masses(mut self, masses: Option<Vec<f64>>) -> Result<AtomState> {
        self.set_masses(masses)?;
        Ok(self)
    }

    /// Atomic numbers, one per atom.
    pub fn atomicnos(&self) -> &[u8] {
        &self.atomicnos
    }

    /// Positions in Ångström, one per atom.
    pub fn positions(&self) -> &[[f64; 3]] {
        &self.positions
    }

    /// Velocities in Å/fs, one per atom, if the state has them.
    pub fn velocities(&self) -> Option<&[[f64; 3]]> {
        self.velocities.as_deref()
    }

    /// Masses in atomic mass units, one per atom, if someone chose them.
    /// None doesn't mean standard atomic weights: it means nobody said.
    pub fn masses(&self) -> Option<&[f64]> {
        self.masses.as_deref()
    }

    /// The total charge, in units of the elementary charge.
    pub fn charge(&self) -> i32 {
        self.charge
    }

    /// The multiplicity, 2S + 1.
    pub fn multiplicity(&self) -> u32 {
        self.multiplicity
    }

    pub fn n_atoms(&self) -> usize {
        self.atomicnos.len()
    }

    /// The number of electrons: the atomic numbers' sum, less the charge.
    pub fn n_electrons(&self) -> usize {
        let protons: i64 = self.atomicnos.iter().map(|&number| i64::from(number)).sum();
        (protons - i64::from(self.charge)) as usize
    }

    /// Move the atoms. `positions` are in Ångström, one per atom.
    pub fn set_positions(&mut self, positions: Vec<[f64; 3]>) -> Result<()> {
        check_vectors("positions", &positions, self.n_atoms())?;
        self.positions = positions;
        Ok(())
    }

    /// Set the velocities, in Å/fs, or remove them.
    pub fn set_velocities(&mut self, velocities: Option<Vec<[f64; 3]>>) -> Result<()> {
        if let Some(velocities) = &velocities {
            check_vectors("velocities", velocities, self.n_atoms())?;
        }
        self.velocities = velocities;
        Ok(())
    }

    /// Set the masses, in atomic mass units, or remove them.
    pub fn set_masses(&mut self, masses: Option<Vec<f64>>) -> Result<()> {
        if let Some(masses) = &masses {
            let atoms = self.n_atoms();
            if masses.len() != atoms {
                return invalid(format!(
                    "{atoms} atoms need {atoms} masses, got {}",
                    masses.len()
                ));
            }
            if masses.iter().any(|mass| !mass.is_finite() || *mass <= 0.0) {
                return invalid("masses must be finite and greater than zero".into());
            }
        }
        self.masses = masses;
        Ok(())
    }
}
