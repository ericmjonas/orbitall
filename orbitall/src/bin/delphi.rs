//! The Delphi program: run the calculation a YAML file describes.
//!
//!     delphi input.yaml
//!
//! The result goes to the file named by `output` in the YAML, or to the input
//! file's name with `.json` in place of its extension. Progress goes to
//! standard error, as one JSON object per line. Nothing goes to standard
//! output.
//!
//! Exit status: 0 if the calculation converged, 1 for an error, 2 if it ran
//! but didn't converge.

use std::env;
use std::path::PathBuf;
use std::process::ExitCode;

use orbitall::delphi::driver::{run, write_result};
use orbitall::delphi::{Config, Result};

const USAGE: &str = "usage: delphi <input.yaml>";

fn run_file(input: &PathBuf) -> Result<bool> {
    let config = Config::from_yaml_file(input)?;
    let output = config
        .output
        .clone()
        .unwrap_or_else(|| input.with_extension("json"));
    let result = run(&config)?;
    write_result(&result, &output)?;
    tracing::info!(output = %output.display(), "wrote result");
    Ok(result.converged)
}

fn main() -> ExitCode {
    tracing_subscriber::fmt()
        .json()
        .with_writer(std::io::stderr)
        .init();

    let arguments: Vec<String> = env::args().skip(1).collect();
    let input = match arguments.as_slice() {
        [input] if !input.starts_with('-') => PathBuf::from(input),
        _ => {
            tracing::error!("{USAGE}");
            return ExitCode::from(1);
        }
    };
    match run_file(&input) {
        Ok(true) => ExitCode::SUCCESS,
        Ok(false) => ExitCode::from(2),
        Err(error) => {
            tracing::error!(error = %error, "calculation failed");
            ExitCode::from(1)
        }
    }
}
