//! Delphi: our own electronic structure program.
//!
//! It does closed-shell Hartree-Fock. The pieces are separate so that Python
//! can drive them one at a time: [`molecule`], [`basis`], [`integrals`] and
//! the SCF steps in [`scf`]. [`driver`] runs a whole calculation from a
//! [`config`]. [`grid`] and [`xc`] are the interfaces for density functionals,
//! which aren't implemented yet.
//!
//! Nothing here writes to standard output. Every step reports what it did as
//! `tracing` events and spans, which [`stream`] writes as JSON lines.

pub mod basis;
pub mod config;
pub mod driver;
pub mod error;
pub mod grid;
pub mod integrals;
pub mod linalg;
pub mod method;
pub mod molecule;
pub mod scf;
pub mod stream;
pub mod xc;

#[cfg(feature = "python")]
pub(crate) mod python;

pub use basis::{Basis, Shell};
pub use config::Config;
pub use driver::{ScfResult, run};
pub use error::{Error, Result};
pub use method::Method;
pub use molecule::Molecule;
