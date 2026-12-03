//! Delphi: our own electronic structure program.
//!
//! It does closed-shell Hartree-Fock and density functional theory. The
//! pieces are separate so that Python can drive them one at a time:
//! [`molecule`], [`basis`], [`integrals`] and the SCF steps in [`scf`]. A
//! density functional adds an integration [`grid`] and, in [`xc`], libxc's
//! functionals summed over it. [`driver`] runs a whole calculation from a
//! [`config`].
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
pub use grid::Grid;
pub use method::Method;
pub use molecule::Molecule;
