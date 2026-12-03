//! Tell Cargo where to find the C libraries Delphi links: libcint for
//! integrals and libxc for density functionals.
//!
//! They come from conda-forge, so they're in the active env's `lib` folder. To use
//! another folder, set `DELPHI_LIB_DIR`.

use std::env;
use std::path::PathBuf;

fn main() {
    println!("cargo:rerun-if-env-changed=DELPHI_LIB_DIR");
    println!("cargo:rerun-if-env-changed=CONDA_PREFIX");

    let lib_dir = match (env::var_os("DELPHI_LIB_DIR"), env::var_os("CONDA_PREFIX")) {
        (Some(dir), _) => PathBuf::from(dir),
        (None, Some(prefix)) => PathBuf::from(prefix).join("lib"),
        (None, None) => panic!(
            "can't find libcint and libxc: activate the project's conda env, \
             or set DELPHI_LIB_DIR to the folder that holds them"
        ),
    };
    let lib_dir = lib_dir.display();

    println!("cargo:rustc-link-search=native={lib_dir}");
    println!("cargo:rustc-link-lib=dylib=cint");
    println!("cargo:rustc-link-lib=dylib=xc");
    // So the built program and Python module find the libraries when they run.
    println!("cargo:rustc-link-arg=-Wl,-rpath,{lib_dir}");
}
