//! The electronic structure method: Hartree-Fock now, density functionals
//! later.

use super::error::{Error, Result};

/// Density functionals we plan to support. Asking for one gives a "not
/// implemented" error instead of "unknown method".
const PLANNED_FUNCTIONALS: [&str; 4] = ["lda", "pbe", "b3lyp", "b3lyp5"];

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Method {
    HartreeFock,
}

impl Method {
    /// Read a method name, in any letter case. Only "hf" works so far.
    pub fn parse(name: &str) -> Result<Method> {
        let lowercase = name.to_ascii_lowercase();
        if lowercase == "hf" {
            Ok(Method::HartreeFock)
        } else if PLANNED_FUNCTIONALS.contains(&lowercase.as_str()) {
            Err(Error::NotImplemented(format!(
                "method {name:?}: density functionals aren't implemented yet; only \"hf\" is"
            )))
        } else {
            Err(Error::Input(format!(
                "unknown method {name:?}; the only one implemented is \"hf\""
            )))
        }
    }

    pub fn name(&self) -> &'static str {
        match self {
            Method::HartreeFock => "hf",
        }
    }

    /// The fraction of exact (Hartree-Fock) exchange in the Fock matrix: 1 for
    /// Hartree-Fock, less for a hybrid functional, 0 for a pure one.
    pub fn exact_exchange(&self) -> f64 {
        match self {
            Method::HartreeFock => 1.0,
        }
    }

    /// Whether the method has an exchange-correlation part, which needs an
    /// integration grid.
    pub fn has_exchange_correlation(&self) -> bool {
        match self {
            Method::HartreeFock => false,
        }
    }
}
