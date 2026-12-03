# delphi-01: Hartree–Fock that matches PySCF

The first phase of Delphi, our own density functional theory (DFT) program. It
lives in the `orbitall` package as `orbitall.delphi`: Rust for the numerical
kernels, Python for everything a person reads and drives.

This page is the plan for Delphi and for this phase, and what the phase found.

## Status

Built on 2026-12-03, on Linux. Not yet built or run on macOS.

## Results

Closed-shell Hartree–Fock in def2-SVP works, as a Python loop and as a Rust
driver and program, and matches PySCF.

- **Energies.** For all 24 singlets in the test set (the 22 neutral molecules
  and the two anions), Delphi's total energy is within 2.1e-12 Hartree of
  PySCF's. The tests require 1e-8. The SCF loop takes 10 to 16 steps.
- **Python loop and Rust driver.** They give the same energy at every SCF
  step, to the last digit, for all 24.
- **Integrals.** The overlap, kinetic, nuclear-attraction and
  electron-repulsion integrals agree with PySCF's to better than 1e-13 for
  water. The tests require 1e-10 for six small molecules.
- **Speed.** Benzene, the largest (114 basis functions), takes about 4 seconds.
  The others take well under a second.
- **Tests.** 348 pytest tests and 11 Rust tests pass. Changing the exchange
  term by one part in a million makes 95 of the pytest tests fail.

How to run it is in the package README, `orbitall/README.md`.

### What is not done

- **macOS.** Nothing here has been built or run on macOS. `build.rs` finds
  libcint through `$CONDA_PREFIX` and uses no platform-specific paths, but that
  is untested there.
- **DFT.** Only the skeleton exists; see [Room for DFT](#room-for-dft).
- **Open shells.** The six open-shell test molecules have no reference
  results, and Delphi refuses them with "not implemented".
- **Forces.** The reference files hold PySCF's gradients, but Delphi doesn't
  compute forces.
- **Size.** Delphi stores every electron-repulsion integral (n⁴ numbers: 1.4 GB
  for benzene) and computes on one thread. That is fine for the test set and
  no further.

### What changed from the plan

- **libcint: our own declarations, not the `libcint` crate.** Delphi calls four
  libcint functions, so we declare those four ourselves in
  `src/delphi/integrals.rs`.
- **QCElemental: its `v2` models.** Its older models don't work on Python
  3.14. Molecule files are `qcschema_molecule` version 3, and result files are
  `qcschema_atomic_result` version 2.
- **PySCF uses Delphi's basis functions.** The reference script and the tests
  hand PySCF the exponents and coefficients Delphi read, so the two programs
  can't differ in the basis set's digits.
- **Delphi's own result file is plain JSON,** not a QCElemental result. It
  uses QCSchema's names where they exist, such as `scf_total_energy`.
- **A cooldown exception for one crate,** approved on 2026-12-03:
  `pin-project-lite` 0.2.19, which `tracing` needs. It was a day old. Every
  earlier version that `tracing` accepts had been yanked for a soundness bug
  that 0.2.19 fixes. We compared the published crate with the repository's tag
  and read its changes from 0.2.18 before using it. It is 14 days old on
  2026-12-16.

## Goal

Where we're heading: closed-shell B3LYP/def2-SVP energies that match PySCF.

**The goal of delphi-01 is Hartree–Fock, not DFT.** At the end of it:

1. **A Hartree–Fock SCF loop in Python matches PySCF** on the 22 closed-shell
   neutral molecules of our test set, in def2-SVP. The pieces are separate
   calls: create the molecule, build the basis, get the integrals. The
   self-consistent field (SCF) loop is a short Python loop that reads like a
   textbook.
2. **A Rust driver and binary run the same calculation end to end**, and match
   the Python loop and PySCF. They take one config, either as a YAML file or as
   a dict passed in from Python.
3. **The skeleton for DFT is in place, but DFT is not implemented or tested.**
   See [Room for DFT](#room-for-dft).
4. **Nothing writes to standard output.** Python logs through `structlog`, Rust
   through `tracing`.

We compare Hartree–Fock with PySCF first because it needs only the integrals and
the SCF loop. If those are right, a later DFT error can only be in the grid or
the functional.

## Where things go

| Place | What goes there |
|---|---|
| `orbitall/src/delphi/` | Rust kernels and the end-to-end driver |
| `orbitall/src/bin/delphi.rs` | the Rust binary |
| `orbitall/pysrc/orbitall/delphi/` | the Python API and the readable SCF loop |
| `orbitall/tests/py/delphi/` | pytest tests and fixtures |
| `delphi/` (repo root) | design docs, example inputs, geometries, reference data, scripts |
| `research/delphi-01/`, `delphi-02/`, ... | one folder per phase: its plan, and what we tried and found |

Both `delphi/` and each `research/delphi-NN/` are published in the Quarto log
through symlinks, the same way as the other research areas.

## External libraries

We use debugged libraries for everything that is hard to get right, and write
only the parts that connect them. All versions below were checked on conda-forge
or crates.io on 2026-12-03. "Both platforms" means `linux-64` and `osx-arm64`.

| Job | Choice | Why | Availability |
|---|---|---|---|
| Gaussian integrals | **libcint** 6.2.1 (C) | PySCF uses it, so our integrals can match the reference almost bit for bit. Plain C, so it's easy to call from Rust. | conda-forge, both platforms |
| Integrals, second opinion | libint 2.14.1 (C++) | An independent check on libcint, if we want one later. Needs a C++ shim to call from Rust. | conda-forge, both platforms |
| Exchange-correlation functionals | **libxc** 7.1.2 (C) | The standard library; every reference code we compare with uses it or agrees with it. | conda-forge, both platforms. Rust crate `libxc` 0.1.4, or our own thin binding. |
| Basis sets | **basis_set_exchange** 0.12 (Python) | The Basis Set Exchange's own data and parsers. We save the sets we use as JSON in `delphi/data/basis/`, so the Rust binary doesn't need Python. | conda-forge, both platforms |
| Integration grid | Becke partitioning with Lebedev angular points, written by us | No ready library fits: the `numgrid` conda package is Linux-only and isn't on crates.io. The Lebedev points come from a table (the `lebedev_laikov` crate, or a copied table). We test the grid against PySCF's. | to decide in delphi-01 |
| Linear algebra | `ndarray` (already used) plus **faer** 0.24 for the eigenproblem and DIIS's equations | faer is pure Rust, so there is no BLAS/LAPACK linking to get right on two platforms. It has no solver for F C = S C e with symmetric matrices, so Delphi reduces it to an ordinary eigenproblem with faer's Cholesky factorization. | crates.io |
| Config | `serde` with `serde_norway` for YAML, and `pythonize` for dicts | One config struct, filled from YAML or from a Python dict. | crates.io |
| Logging | `tracing` in Rust, `structlog` in Python | See [Logging](#logging). | crates.io, conda-forge |
| Molecule and result files | **QCElemental**'s formats (QCSchema) | A standard JSON format for molecules and results, so we don't invent one. See [Molecules and file formats](#molecules-and-file-formats). | `qcelemental` 0.51.4 on conda-forge, both platforms |
| Reference results | **PySCF** 2.15.1 | It uses libcint and libxc too, so we can compare piece by piece. ORCA 6.1.1, which we run in `orca-01`, is an independent check for later. | conda-forge, both platforms; it installs in our Python 3.14 env |

libxc and the integration grid are only needed for DFT, so delphi-01 doesn't
use them.

Every new package went in under the 14-day cooldown in `SECURITY.md`, with the
one exception described [above](#what-changed-from-the-plan).

## Design

### The pieces, from Python

Each piece is a Rust kernel with a thin Python wrapper that takes and returns
NumPy arrays. This is the loop in `orbitall/delphi/scf.py`, without its logging
and bookkeeping:

```python
from orbitall import delphi

molecule = delphi.Molecule.from_xyz("water.xyz", charge=0, multiplicity=1)
basis = delphi.Basis(molecule, "def2-svp")

S = basis.overlap()
H = basis.kinetic() + basis.nuclear_attraction()
eri = basis.eri()                      # all four-index integrals, small molecules only

D = delphi.core_guess(H, S, molecule.n_electrons)
diis = delphi.Diis()
for iteration in range(100):
    J, K = delphi.coulomb_exchange(eri, D)
    F = delphi.fock_matrix(H, J, K)    # F = H + J - K / 2
    energy = delphi.hf_energy(D, H, F) + molecule.nuclear_repulsion()

    error = delphi.scf_error(F, D, S)  # F D S - S D F: zero at convergence
    if converged(energy, error):
        break

    F_mixed = diis.extrapolate(F, error)
    orbital_energies, C = delphi.solve_roothaan(F_mixed, S)
    D = delphi.density_matrix(C, molecule.n_electrons)
```

`delphi.hartree_fock(molecule, basis)` runs that loop and returns the energy,
its parts, the orbitals and every step.

### Room for DFT

DFT changes one line of that loop: the exchange term `K / 2` is scaled down, and
an exchange-correlation term computed on a grid is added. delphi-01 leaves room
for that without doing it:

- **The method is a named setting**, in the config and the Python API. Only
  `hf` works. Any other name, such as `b3lyp`, fails with a clear "not
  implemented" error.
- **The Fock matrix is built from parts**: the one-electron part, Coulomb, exact
  exchange times a fraction, and an optional exchange-correlation part
  (`fock_matrix`). Hartree–Fock is the case with fraction 1 and no
  exchange-correlation part.
- **The grid and functional modules exist as empty interfaces** (`grid.rs` and
  `xc.rs`), so the layout doesn't change when they're filled in. Calling them
  gives "not implemented".

We don't link libxc, build grids or test any of this in delphi-01.

### The end-to-end Rust driver

`delphi::run(config)` does the same calculation entirely in Rust, calling the
same kernels. It has two front ends:

- the binary: `delphi input.yaml`
- Python: `delphi.run({...})`, with the same fields as the YAML

Results go to an output file (JSON), never to standard output. The program
exits with status 0 if the calculation converged, 2 if it ran but didn't, and 1
for an error. Because the
Python loop and the Rust driver share kernels, a test can require that they
give the same energy at every SCF step. In delphi-01 the driver runs
Hartree–Fock only.

### Logging

- Rust code emits `tracing` events and spans: SCF step, energy, error norm,
  timings.
- As a Python extension, a `tracing` layer hands those events to Python, so they
  come out through `structlog` with everything else.
- The binary writes them as JSON lines to standard error.
- structlog's own default is to print to standard output. So importing
  `orbitall.delphi` points structlog at standard error, unless something has
  already configured it.
- No `print`, `println!` or progress bars. A test runs a calculation and fails
  if anything appears on standard output.

### B3LYP has two definitions

This is for later, but it's decided. Programs disagree on the correlation part
of B3LYP. Gaussian and PySCF use VWN-RPA (libxc `HYB_GGA_XC_B3LYP`); ORCA's
default uses VWN5 (libxc `HYB_GGA_XC_B3LYP5`), and its `B3LYP/G` keyword gives
the Gaussian one. The energies differ by far more than our tolerance.

**Our `b3lyp` will be the VWN-RPA one.** If we add ORCA's, it's `b3lyp5`. A
comparison with ORCA must use `B3LYP/G`.

## Molecules and file formats

We use QCElemental's formats for molecules and for results.

### Giving Delphi a molecule

Both ways make the same `Molecule`:

- **An XYZ file, with charge and multiplicity given separately.** XYZ files are
  in Ångström and have no standard place for charge or multiplicity, so those
  go in the YAML config or the Python call, not in the file's comment line.

  ```yaml
  molecule:
    file: water.xyz
    charge: 0
    multiplicity: 1
  ```

- **A QCElemental molecule file (JSON).** It holds the atoms, the geometry in
  bohr, the charge and the multiplicity in one file. All our test molecules are
  stored this way, and we always write the charge and multiplicity even though
  the format lets you leave them out.

  ```json
  {
    "schema_name": "qcschema_molecule",
    "schema_version": 2,
    "symbols": ["O", "H", "H"],
    "geometry": [0.0, 0.0, 0.2254, 0.0, 1.4423, -0.9015, 0.0, -1.4423, -0.9015],
    "molecular_charge": 1,
    "molecular_multiplicity": 2
  }
  ```

Multiplicity is 2S + 1: 1 for a singlet, 2 for a doublet, 3 for a triplet. ORCA,
Gaussian and QCElemental all use this. PySCF's `spin` is 2S, so we convert when
we call it. The defaults are charge 0 and multiplicity 1, and Delphi refuses a
multiplicity that the number of electrons can't have.

### Reference results

PySCF computes the energy and the gradient for each test molecule, and a script
saves each one as a QCElemental result file: one JSON file per molecule, method
and basis, in `delphi/data/reference/pyscf/`. Each file holds:

- the molecule, the method, the basis and the PySCF settings
- the total energy and its parts (nuclear repulsion, one-electron,
  two-electron), so a test can check one layer at a time
- the gradient in Hartree/bohr; forces are minus the gradient
- the PySCF version and the script that made it

In delphi-01 we make Hartree–Fock/def2-SVP references only, for the 24
singlets, with SCF convergence much tighter than the tolerance we test to.
B3LYP and open-shell references come when Delphi can run them.

### The standard molecules

30 molecules, with geometries taken unchanged from the G2 test set as shipped
with ASE. They are MP2 geometries, so B3LYP forces on them are small but not
zero, which makes a useful test of forces.

| Group | Molecules |
|---|---|
| Closed-shell, neutral (22) | H₂, LiH, CH₄, NH₃, H₂O, HF, CO, N₂, HCN, C₂H₂, C₂H₄, C₂H₆, H₂CO, CH₃OH, H₂O₂, CO₂, F₂, HCl, H₂S, SiH₄, Cl₂, benzene |
| Open-shell, neutral (5) | OH, CH₃, NO (doublets); O₂, CH₂ (triplets) |
| Ions (3) | H₂O⁺ (doublet), OH⁻, CN⁻, each at the neutral molecule's geometry |

delphi-01 runs the 24 singlets: the 22 closed-shell neutral molecules, OH⁻ and
CN⁻. The two anions test that the charge is used. The six open-shell molecules
are for when Delphi handles open shells; for now the tests check that Delphi
refuses them.

## Testing

All numerical checks are pytest tests built on fixtures: the
[standard molecules](#the-standard-molecules), basis sets, and the PySCF
reference results in `delphi/data/reference/`.

We test each layer on its own, so a wrong total energy points to one place. In
delphi-01:

| Layer | Check | Against |
|---|---|---|
| Molecule | reading XYZ and QCElemental files; charge and multiplicity checks | known cases |
| Basis | shells, exponents, normalization | Basis Set Exchange, PySCF |
| Integrals | overlap, kinetic, nuclear, two-electron matrices to about 1e-10 | PySCF (same libcint) |
| Hartree–Fock, Python loop | total energy to 1e-8 Hartree | PySCF |
| Hartree–Fock, Rust driver | total energy to 1e-8 Hartree, and equal to the Python loop step by step | PySCF, the Python loop |
| Config | the same result from a YAML file and from a dict; a DFT method name gives "not implemented" | each other |
| Logging | nothing on standard output | captured output |

Rust unit tests cover pure-Rust logic. Anything that compares numbers with a
reference is a pytest test.

The two programs agree far more closely than these tolerances; see
[Results](#results).

## Phases

Each phase has a folder in `research/`. We only plan one phase ahead.

### delphi-01: Hartree–Fock that matches PySCF

All done, on Linux:

1. The libraries are in the env and build and link: libcint, faer,
   QCElemental, PySCF, the YAML crate, `structlog`.
2. The 30 test molecules are QCElemental files, with PySCF
   Hartree–Fock/def2-SVP references for the 24 singlets.
3. Molecule, basis and integrals are usable from Python and tested against
   PySCF.
4. The Hartree–Fock SCF loop in Python matches PySCF.
5. The Rust driver and binary, configured by YAML or a dict, match both.
6. The DFT skeleton and the logging are in, with their tests.

Still to do for this phase: build and run it on macOS.

### After delphi-01

Not planned yet. The next step is DFT itself: the grid, libxc, and B3LYP against
PySCF. Other candidates are open shells, forces, density fitting, speed and
larger basis sets. We decide when delphi-01 is done.

## Decisions

Made on 2026-12-03:

- **Integrals:** libcint.
- **delphi-01 is Hartree–Fock**, with the Rust driver and a DFT skeleton; no DFT yet.
- **B3LYP**, when we get to it: the VWN-RPA definition.
- **Reference program:** PySCF.
- **File formats:** QCElemental's, for molecules and results.
- **Basis:** def2-SVP, with spherical functions.
- **Closed-shell only** to start.
- **Test set:** the 30 [standard molecules](#the-standard-molecules).

Still open:

1. **`delphi/` at the repo root.** We read "~/delphi under the root of the
   project" as `<repo>/delphi/`.
