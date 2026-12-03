"""Delphi: our own electronic structure program.

It does closed-shell Hartree-Fock and density functional theory (LDA, PBE and
B3LYP). The pieces are separate calls, so you can write the calculation out
yourself:

    from orbitall import delphi

    molecule = delphi.Molecule.from_xyz("water.xyz")
    basis = delphi.Basis(molecule, "def2-svp")
    result = delphi.hartree_fock(molecule, basis)
    result = delphi.kohn_sham(molecule, basis, "b3lyp")

Both are one short Python loop over those pieces; read it in
`orbitall/delphi/scf.py`. `run` does the same calculation entirely in Rust, from
a config dict.

Every step emits structured events into one stream of JSON lines, from Rust
and Python alike; see `orbitall.delphi.log` for where it goes and how to read
it. Nothing here writes to standard output.
"""

from orbitall.delphi import log
from orbitall.delphi.scf import (
    ScfResult,
    ScfStep,
    hartree_fock,
    kohn_sham,
    self_consistent_field,
)
from orbitall.native import (
    Basis,
    Diis,
    ExchangeCorrelation,
    Grid,
    Molecule,
    core_guess,
    coulomb_exchange,
    density_matrix,
    exact_exchange,
    exchange_correlation,
    fock_matrix,
    functional_values,
    has_exchange_correlation,
    hf_energy,
    lebedev_grid,
    run,
    scf_energy,
    scf_error,
    solve_roothaan,
)


__all__ = [
    "Basis",
    "Diis",
    "ExchangeCorrelation",
    "Grid",
    "Molecule",
    "ScfResult",
    "ScfStep",
    "core_guess",
    "coulomb_exchange",
    "density_matrix",
    "exact_exchange",
    "exchange_correlation",
    "fock_matrix",
    "functional_values",
    "hartree_fock",
    "has_exchange_correlation",
    "hf_energy",
    "kohn_sham",
    "lebedev_grid",
    "log",
    "run",
    "scf_energy",
    "scf_error",
    "self_consistent_field",
    "solve_roothaan",
]
