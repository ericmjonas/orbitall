//! Delphi's error type.

use std::fmt;

/// Why a Delphi call failed.
#[derive(Debug, Clone, PartialEq)]
pub enum Error {
    /// The input is wrong: a bad file, an impossible multiplicity, an unknown
    /// element, a mismatched array shape.
    Input(String),
    /// The input is valid, but Delphi can't do it yet.
    NotImplemented(String),
    /// A numerical routine failed.
    Numerical(String),
    /// A file couldn't be read or written.
    Io(String),
}

pub type Result<T> = std::result::Result<T, Error>;

impl fmt::Display for Error {
    fn fmt(&self, formatter: &mut fmt::Formatter<'_>) -> fmt::Result {
        match self {
            Error::Input(message) => write!(formatter, "{message}"),
            Error::NotImplemented(message) => write!(formatter, "not implemented: {message}"),
            Error::Numerical(message) => write!(formatter, "numerical error: {message}"),
            Error::Io(message) => write!(formatter, "{message}"),
        }
    }
}

impl std::error::Error for Error {}
