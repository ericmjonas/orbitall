//! The electronic structure method: Hartree-Fock, or a density functional.

use super::error::{Error, Result};
use super::xc::Functional;

/// Functionals we plan to support but don't yet. Asking for one gives a "not
/// implemented" error instead of "unknown method".
const PLANNED_FUNCTIONALS: [&str; 1] = ["b3lyp5"];

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
pub enum Method {
    HartreeFock,
    /// The local density approximation: Slater exchange with the VWN5
    /// correlation of Vosko, Wilk and Nusair.
    Lda,
    /// The PBE generalized-gradient functional of Perdew, Burke and
    /// Ernzerhof.
    Pbe,
    /// The B3LYP hybrid functional, as Gaussian and PySCF define it (with
    /// VWN-RPA correlation). ORCA's default B3LYP is a different one.
    B3lyp,
}

impl Method {
    /// Read a method name, in any letter case.
    pub fn parse(name: &str) -> Result<Method> {
        let lowercase = name.to_ascii_lowercase();
        match lowercase.as_str() {
            "hf" => Ok(Method::HartreeFock),
            "lda" => Ok(Method::Lda),
            "pbe" => Ok(Method::Pbe),
            "b3lyp" => Ok(Method::B3lyp),
            planned if PLANNED_FUNCTIONALS.contains(&planned) => Err(Error::NotImplemented(
                format!("method {name:?}; the ones implemented are hf, lda, pbe and b3lyp"),
            )),
            _ => Err(Error::Input(format!(
                "unknown method {name:?}; the ones implemented are hf, lda, pbe and b3lyp"
            ))),
        }
    }

    pub fn name(&self) -> &'static str {
        match self {
            Method::HartreeFock => "hf",
            Method::Lda => "lda",
            Method::Pbe => "pbe",
            Method::B3lyp => "b3lyp",
        }
    }

    /// The libxc functionals that make up the method's exchange-correlation
    /// part, by libxc's numbers (see its `xc_funcs.h`). They are added up.
    /// Empty for Hartree-Fock.
    pub fn libxc_functionals(&self) -> &'static [i32] {
        match self {
            Method::HartreeFock => &[],
            // XC_LDA_X and XC_LDA_C_VWN
            Method::Lda => &[1, 7],
            // XC_GGA_X_PBE and XC_GGA_C_PBE
            Method::Pbe => &[101, 130],
            // XC_HYB_GGA_XC_B3LYP
            Method::B3lyp => &[402],
        }
    }

    /// The fraction of exact (Hartree-Fock) exchange in the Fock matrix: 1 for
    /// Hartree-Fock, less for a hybrid functional, 0 for a pure one. For a
    /// functional, libxc says what it is.
    pub fn exact_exchange(&self) -> f64 {
        match self {
            Method::HartreeFock => 1.0,
            _ => {
                Functional::new(*self)
                    .expect("libxc has every functional Delphi names")
                    .exact_exchange
            }
        }
    }

    /// Whether the method has an exchange-correlation part, which needs an
    /// integration grid.
    pub fn has_exchange_correlation(&self) -> bool {
        !self.libxc_functionals().is_empty()
    }
}
