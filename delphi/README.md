# Delphi

Delphi is our own density functional theory (DFT) program. Its code is in the
`orbitall` package, as `orbitall.delphi`: Rust for the numerical kernels, Python
for everything a person reads and drives. This folder holds its examples, data
and scripts.

The work happens in phases, each with its own folder in `research/`. The plan
and the first results are in [delphi-01](/research/delphi-01/README.md).

## What it does today

Closed-shell Hartree–Fock in the def2-SVP basis, for hydrogen to krypton. DFT
itself isn't implemented yet: asking for a functional such as `b3lyp`, or for a
molecule that isn't a singlet, gives a "not implemented" error.

For the 24 singlets among our 30 test molecules, Delphi's total energy is within
2.1e-12 Hartree of PySCF's. It has been built and tested on Linux only, not yet
on macOS.

Delphi stores every electron-repulsion integral and runs on one thread, so it
is for small molecules: benzene takes about 4 seconds and 1.4 GB.

## Run a calculation

Build the package first; see `orbitall/README.md`. There are three ways to run
the same calculation, and they give the same numbers.

**From Python, piece by piece.** `hartree_fock` is a short Python loop you can
read in `orbitall/pysrc/orbitall/delphi/scf.py`:

```python
from orbitall import delphi

molecule = delphi.Molecule.from_xyz("delphi/examples/water.xyz", charge=0, multiplicity=1)
basis = delphi.Basis(molecule, "def2-svp")
result = delphi.hartree_fock(molecule, basis)
result.energy      # -75.96016..., in Hartree
```

**From Python, all in Rust.** `run` takes the settings as a dict:

```python
result = delphi.run(
    {"molecule": {"file": "delphi/examples/water.xyz"}, "method": "hf", "basis": "def2-svp"}
)
result["scf_total_energy"]
```

**As a program.** `delphi` takes the same settings as a YAML file, such as
[`examples/water.yaml`](examples/water.yaml):

```yaml
molecule:
  file: water.xyz
  charge: 0
  multiplicity: 1
method: hf
basis: def2-svp
```

```sh
cd orbitall
cargo build --locked --bin delphi
target/debug/delphi ../delphi/examples/water.yaml    # writes water.json next to it
```

XYZ files are in Ångström; everything else is in atomic units (bohr and
Hartree). Multiplicity is 2S + 1: 1 for a singlet, 2 for a doublet. A molecule
can also be a QCElemental molecule file (`.json`), which holds its own charge
and multiplicity.

Delphi never writes to standard output. In Python it logs through structlog;
the program logs JSON lines to standard error.

## What's here

- `examples/`: an example input for the `delphi` program, `water.yaml`, and
  its molecule, `water.xyz`.
- `data/basis/`: basis sets from the Basis Set Exchange, in its JSON format.
  Delphi's Rust code reads these when it's built.
- `data/molecules/`: the 30 standard test molecules, as QCElemental molecule
  files (QCSchema JSON). Geometries are in bohr, from the G2 test set.
- `data/reference/pyscf/hf_def2-svp/`: PySCF's Hartree–Fock energy and
  gradient for each singlet, as QCElemental result files.
- `scripts/`: the scripts that made the data.

## Remake the data

In the project's env, with the `orbitall` package built:

```sh
python delphi/scripts/make_basis.py def2-svp
python delphi/scripts/make_molecules.py
python delphi/scripts/make_reference.py --basis def2-svp --force
```

Rebuild the package after changing a basis set file, because the file is built
into the Rust code. The scripts log to standard error and write nothing to
standard output.

In a reference file, `return_result` is the gradient of the energy in
Hartree/bohr, one row per atom; forces are minus the gradient. The energy and
its parts are under `properties`. Positions are in bohr, and multiplicity is
2S + 1.

This folder is published in the project log: every `.md` file here becomes a
page under `delphi/` on the log site. For how that works, see "Research pages"
in `log/README.md`.
