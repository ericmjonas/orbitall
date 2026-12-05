//! Molsim: our own types for molecules.
//!
//! So far there is one, [`AtomState`]. Reading and writing files is Python
//! code, in `orbitall.molsim`; nothing here does any.
//!
//! Units are ASE's, Ångström and atomic mass units, except that velocities
//! are in Å/fs. See `UNITS.md` at the root of the repo. An `AtomState` holds
//! values in those units and converts nothing, so this code needs no
//! physical constants.

pub mod atom_state;

#[cfg(feature = "python")]
pub(crate) mod python;

pub use atom_state::{AtomState, Error, Result};
