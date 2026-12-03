"""Delphi: our own electronic structure program.

It does closed-shell Hartree-Fock. The pieces are separate calls, so you can
write the calculation out yourself:

    from orbitall import delphi

    molecule = delphi.Molecule.from_xyz("water.xyz")
    basis = delphi.Basis(molecule, "def2-svp")
    result = delphi.hartree_fock(molecule, basis)

`hartree_fock` is a short Python loop over those pieces; read it in
`orbitall/delphi/scf.py`. `run` does the same calculation entirely in Rust, from
a config dict.

Every step emits structured events into one stream of JSON lines, from Rust
and Python alike; see `orbitall.delphi.log` for where it goes and how to read
it. Nothing here writes to standard output.
"""

from orbitall.delphi import log
from orbitall.delphi.scf import ScfResult, ScfStep, hartree_fock
from orbitall.native import (
    Basis,
    Diis,
    Molecule,
    core_guess,
    coulomb_exchange,
    density_matrix,
    fock_matrix,
    hf_energy,
    run,
    scf_error,
    solve_roothaan,
)


__all__ = [
    "Basis",
    "Diis",
    "Molecule",
    "ScfResult",
    "ScfStep",
    "core_guess",
    "coulomb_exchange",
    "density_matrix",
    "fock_matrix",
    "hartree_fock",
    "hf_energy",
    "log",
    "run",
    "scf_error",
    "solve_roothaan",
]
