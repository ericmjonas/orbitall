//! The Delphi program: run the calculation a YAML file describes.
//!
//!     delphi input.yaml
//!
//! The result goes to the file named by `output` in the YAML, or to the input
//! file's name with `.json` in place of its extension. The event stream goes,
//! as JSON lines, to the file named by `log`, or next to the result with
//! `.jsonl` in place of its extension. Standard error shows readable progress.
//! Nothing goes to standard output.
//!
//! Exit status: 0 if the calculation converged, 1 for an error, 2 if it ran
//! but didn't converge.

use std::env;
use std::path::PathBuf;
use std::process::ExitCode;

use orbitall::delphi::driver::run_yaml_file;
use orbitall::delphi::stream::{self, StderrMode};

const USAGE: &str = "usage: delphi <input.yaml>";

fn main() -> ExitCode {
    stream::install();
    stream::set_stderr(StderrMode::Text);

    let arguments: Vec<String> = env::args().skip(1).collect();
    let input = match arguments.as_slice() {
        [input] if !input.starts_with('-') => PathBuf::from(input),
        _ => {
            tracing::error!("{USAGE}");
            return ExitCode::from(1);
        }
    };
    match run_yaml_file(&input) {
        Ok(result) if result.converged => ExitCode::SUCCESS,
        Ok(_) => ExitCode::from(2),
        Err(_) => ExitCode::from(1),
    }
}
