# delphi-03: DFT that matches PySCF

The third phase of Delphi, our own density functional theory (DFT) program.
This is the phase that adds DFT itself: an integration grid, functionals from
libxc, and closed-shell B3LYP/def2-SVP energies that match PySCF.

This page is the plan and what we built. Earlier phases:
[delphi-01](../delphi-01/README.md) (Hartree–Fock) and
[delphi-02](../delphi-02/README.md) (the event stream).

## Status

Planned and built on 2026-12-03, on Linux. Not yet built or run on macOS.

## Results

Closed-shell LDA, PBE and B3LYP in def2-SVP work, as the Python loop and as the
Rust driver and program, and match PySCF 2.15.1.

- **Energies.** For all 24 singlets and all three functionals, the Rust
  driver's total energy is within 1.7e-12 Hartree of PySCF's. The tests
  require 1e-8. The SCF loop takes 5 to 19 steps.
- **Python loop and Rust driver.** They take the same steps and give the same
  energies, and emit the same events.
- **The grid is PySCF's.** For the six small molecules at the default level,
  and for water at every level, the points are the same and the weights agree
  to 1e-12 or better. Water has 33,698 points and benzene 143,556.
- **Basis functions on the grid** agree with PySCF's to about 1e-13, values and
  gradients, including the f functions of zinc.
- **The functional's energy and matrix for a fixed density** agree with PySCF's
  to about 1e-14.
- **The grid counts the electrons** to between 5e-8 (HCl) and 3e-5 (benzene).
- **Speed.** Benzene takes 21 to 37 seconds, depending on the functional;
  Hartree–Fock takes 4. Summing the functional over benzene's grid takes about
  2 seconds per SCF step. Water takes about a second.
- **Tests.** All 833 pytest tests and 23 Rust tests pass. The suite now takes
  about 2 minutes on 24 cores, up from 24 seconds, because it runs DFT on
  every singlet.

How to run it is in `delphi/README.md`.

### What is not done

- **macOS.** libxc is linked the same way as libcint, and neither has been
  tried there.
- **A DFT energy with f functions.** The f functions are tested on the grid,
  for zinc, but no test runs a whole calculation with them.
- **Speed.** There is no screening and one thread; see
  [Size and speed](#size-and-speed).
- Open shells, forces, other functionals and a comparison with ORCA were never
  part of this phase.

### What changed from the plan

- **PySCF drops no grid points.** The plan guessed that it dropped points with
  tiny weights. It doesn't: its `cutoff` setting is for something else. It
  only pads the list with points of weight zero, which we leave out.
- **Grid levels 0 to 4** are built in, not only level 3. Level 5 and above
  need larger Lebedev grids than the table we saved.
- **The stream gains one event, not new fields on old ones.** A calculation
  with a functional emits `grid built` (the level and the number of points).
  The final event gains `xc_energy` and `grid_electrons`; `scf step` is
  unchanged. Hartree–Fock's events are exactly as before.
- **The loop is `delphi.self_consistent_field(molecule, basis, method)`.**
  `hartree_fock` and `kohn_sham` both call it.
- **The Python loop isn't tested on every molecule with every functional.** It
  runs all 24 singlets with B3LYP, and the six small molecules with LDA and
  PBE. The Rust driver runs all 72, and the two are compared step by step on
  the small molecules with all three.
- **The reference gradients include the grid's movement** (PySCF's
  `grid_response`), so they are true derivatives of the energy. Delphi doesn't
  compute forces yet.

The rest of this page is the plan as written before building, corrected where
the list above says so.

## Goal

At the end of delphi-03:

1. **Closed-shell LDA, PBE and B3LYP energies in def2-SVP match PySCF** on the
   24 singlets of the test set.
2. **Each new piece is tested against PySCF on its own**: the grid, the basis
   functions on the grid, the functional's values, and the
   exchange-correlation energy and matrix for a fixed density. A wrong total
   energy then points to one place, as in delphi-01.
3. **The Python loop and the Rust driver both do DFT** and still take the same
   steps, with the same events.

Not in this phase: open shells, forces, density fitting, meta-GGA and
range-separated functionals, dispersion corrections, speed, and a comparison
with ORCA.

## What DFT adds

Hartree–Fock's Fock matrix is `F = H + J - K / 2`. A density functional
changes it to

```
F = H + J - (a / 2) K + V_xc
```

where `a` is the fraction of exact exchange (0 for LDA and PBE, 0.2 for B3LYP)
and `V_xc` is the exchange-correlation matrix. The energy gains an
exchange-correlation energy `E_xc` and its exchange part is scaled by `a`.
`fock_matrix` already takes `a` and `V_xc`; what is missing is computing
`E_xc` and `V_xc`.

They are integrals over space of a function of the electron density, done as a
sum over grid points. One SCF step does this:

1. Evaluate the density, and for PBE and B3LYP its gradient, at every grid
   point, from the density matrix and the basis functions' values there.
2. Hand those to libxc, which returns the energy density and its derivatives
   at every point.
3. Sum them with the grid's weights to get `E_xc` and `V_xc`.

So there are four new pieces: the grid, the basis functions on the grid, the
call to libxc, and the sums that join them.

## Decisions

All seven were taken as recommended.

1. **Copy PySCF's default grid exactly.** This is the main decision. The
   energy depends on the grid by more than our tolerance: for water with
   B3LYP, PySCF's own level 3 and level 4 grids differ by 6e-8 Hartree. So
   matching PySCF to 1e-8 means using its grid, not just a good one. The recipe is fixed and written down in
   [The grid](#the-grid). The cost is that our grid is PySCF's design, not
   ours; a different grid can be added later as a named choice.
2. **Tolerances.** Grid points and weights to 1e-10. `E_xc` for a fixed
   density to 1e-10 Hartree. Total energies to 1e-8 Hartree, the same as for
   Hartree–Fock. These are what the tests require; what we reach goes in
   Results.
3. **libxc through our own declarations**, not the `libxc` crate. Delphi needs
   about six of its functions. This is what delphi-01 did for libcint.
4. **The Lebedev points come from a table we save as JSON**, written by a
   script from PySCF's own table, and built into the Rust code like the basis
   set. No new crate, and the points are PySCF's to the last digit.
5. **Method names:** `lda`, `pbe`, `b3lyp`, with the meanings in
   [Functionals](#functionals). `b3lyp5` (ORCA's B3LYP) is left as "not
   implemented".
6. **One Python loop for both.** `scf.py` gets one loop that takes a method
   name. `delphi.hartree_fock(molecule, basis)` stays, as the `hf` case, and
   `delphi.kohn_sham(molecule, basis, "b3lyp")` is the DFT case. The loop
   still reads like the textbook, with one more line.
7. **No screening yet.** Every basis function is evaluated at every grid
   point. That is slow but simple and has nothing to get wrong. See
   [Size and speed](#size-and-speed).

## External libraries

No new packages are needed.

| Job | Choice | Availability |
|---|---|---|
| Functionals | **libxc** 7.1.2 (C) | Already in the env, as the conda package `libxc-c`, because PySCF needs it. Its headers are there too. We add it to `environment.yml` by name, since Delphi now links it. conda-forge has it for both platforms. |
| Lebedev points | PySCF's table, saved as JSON | PySCF is already in the env. |
| Reference results | **PySCF** 2.15.1 | Already in the env. It was built against the same libxc 7.1.2. |

`build.rs` links libxc the same way it links libcint, through `$CONDA_PREFIX`
or `DELPHI_LIB_DIR`.

Because Delphi and PySCF call the same libxc, a difference between them can't
come from the functional's formula, only from what we hand it and how we sum
what it returns.

## Design

### The grid

PySCF's default grid, level 3, is built like this. Each item is something we
implement and test:

- **Around each atom, radial shells times angular points.** The radial points
  are Treutler and Ahlrichs's (their M4 mapping of Chebyshev points). The
  angular points are Lebedev's.
- **How many of each depends on the atom's row** of the periodic table. At
  level 3: 50 radial shells and 302 angular points for H and He, 75 and 302
  for Li to Ne, 80 and 434 for Na to Ar, 90 and 434 for K to Kr.
- **Pruning.** Shells near the nucleus and far from it get fewer angular
  points, by NWChem's rule.
- **Becke partitioning** shares space between the atoms, so each point's
  weight is scaled by how much of it belongs to its own atom. PySCF uses
  Becke's original scheme, with the atoms' sizes adjusted by Treutler and
  Ahlrichs's rule from the Bragg radii.
- **No points are dropped.** PySCF pads the list with a few points of weight
  zero, to make its length a multiple of 8. We leave those out.

Water gets 33,698 points this way and benzene 143,556.

`Grid::new(molecule, level)` already exists as an empty interface; it gets
filled in. From Python it is `delphi.Grid(molecule)`, with `points` and
`weights` as NumPy arrays.

PySCF's order of points and its zero-weight padding don't affect any sum, so
the grid test compares the sorted points that have a weight, and we don't
promise the same order.

### Basis functions on the grid

libcint computes integrals, not function values, so this is our own code: the
value of every basis function at every point, and for PBE and B3LYP its three
derivatives. It must use libcint's conventions for the order and sign of the
spherical functions, or the density matrix won't match them. def2-SVP needs s,
p and d functions for the main-group elements, and f for scandium to zinc.

From Python: `basis.values(points)` and `basis.gradients(points)`. The test
compares them with PySCF's `eval_gto` for the six small molecules.

### Functionals

Each method name means one fixed set of libxc functionals:

| Name | libxc functionals | Exact exchange | PySCF's name |
|---|---|---|---|
| `lda` | Slater exchange (`LDA_X`, 1) + VWN5 correlation (`LDA_C_VWN`, 7) | 0 | `lda,vwn` |
| `pbe` | `GGA_X_PBE` (101) + `GGA_C_PBE` (130) | 0 | `pbe,pbe` |
| `b3lyp` | `HYB_GGA_XC_B3LYP` (402), the VWN-RPA definition decided in delphi-01 | 0.2 | `b3lyp` |

In PySCF, plain `lda` means exchange only, so the reference script names the
functionals in full and never relies on a short name meaning the same thing in
both programs.

The exact-exchange fraction is read from libxc, not written into our code.

`xc.rs` wraps libxc for closed shells: given the density and its gradient at
each point, it returns the energy density and its derivatives. From Python it
is one call, tested against PySCF's `eval_xc` on made-up densities, which
needs no grid or molecule.

### Energy and matrix

`exchange_correlation(method, basis, grid, density)` already exists as an
empty interface and returns `E_xc` and `V_xc`. It works through the grid in
batches of points so memory stays small.

The test fixes the density: it takes PySCF's converged density matrix, and
compares our `E_xc` and `V_xc` with PySCF's for that same matrix. This checks
the grid, the basis values, libxc and the sums together, without the SCF loop.

### The loop, the driver and the stream

The loop gains one call and one term:

```python
J, K = delphi.coulomb_exchange(eri, D)
xc = delphi.exchange_correlation(method, basis, grid, D)  # new
F = delphi.fock_matrix(H, J, K, exact_exchange, xc.potential)
energy = nuclear_repulsion + delphi.scf_energy(D, H, J, K, exact_exchange, xc.energy)
```

`hf_energy(D, H, F)` can't be used for DFT, because `E_xc` isn't half of
`D · V_xc`. So the energy is computed from its parts, and Hartree–Fock becomes
the case with no `xc`.

The Rust driver does the same steps. In the event stream:

- There is a `grid` span, next to `integrals` and `guess`, and a `grid built`
  event with the grid's level and size.
- The final event gains `xc_energy` and `grid_electrons`. The result file
  gains `scf_xc_energy`, QCSchema's name for it.
- The report renderers show the new values.

The Python loop and the driver must still emit the same events, which the
delphi-02 tests check.

### Size and speed

Without screening, benzene has 114 basis functions and about 144,000 grid
points, so each SCF step evaluates 16 million function values and builds
`V_xc` from them. In batches that needs little memory. It takes about 2
seconds per step; making it fast is a later phase.

## Reference results

`delphi/scripts/make_reference.py` gains a method argument and writes one
folder per method, next to the Hartree–Fock one:
`delphi/data/reference/pyscf/b3lyp_def2-svp/`, and the same for `lda` and
`pbe`. Each file also holds the exchange-correlation energy and the grid
level, and the settings we rely on:

- grid level 3, with PySCF's defaults for everything in [The grid](#the-grid)
- `small_rho_cutoff = 0`, written out even though it is PySCF's default, so
  PySCF never drops grid points during the calculation
- the functional named in full
- Delphi's own basis functions, as in delphi-01

## Testing

| Layer | Check | Against |
|---|---|---|
| Lebedev table | each order's weights sum to 1 and integrate low spherical harmonics exactly | known values |
| Grid | sorted points and weights to 1e-10; the number of points | PySCF |
| Grid | the density integrates to the number of electrons, to about 1e-5 | known value |
| Basis on the grid | values and gradients to 1e-10, six small molecules | PySCF `eval_gto` |
| Functionals | energy density and derivatives on made-up densities | PySCF `eval_xc` |
| `E_xc` and `V_xc` | for PySCF's converged density, to 1e-10 | PySCF |
| DFT, Python loop | total energy to 1e-8 Hartree, 24 singlets, three functionals | PySCF |
| DFT, Rust driver | total energy to 1e-8, and equal to the Python loop step by step | PySCF, the Python loop |
| Config | `lda`, `pbe`, `b3lyp` run; `b3lyp5` gives "not implemented" | known cases |
| Stream | both routes emit the same events, with `xc_energy` | each other |

Hartree–Fock's tests must still pass unchanged.

## Steps

All done, on Linux:

1. Link libxc from `build.rs`, declare its functions, and test the functionals
   against PySCF's `eval_xc`.
2. Save the Lebedev table and build the grid; test it against PySCF's.
3. Evaluate basis functions and their gradients on the grid; test against
   PySCF's `eval_gto`.
4. Compute `E_xc` and `V_xc`, LDA first and then the gradient terms; test
   against PySCF for a fixed density.
5. Make the PySCF references for the three functionals.
6. Add the functionals to `Method`, and DFT to the Python loop; test total
   energies against PySCF.
7. Add DFT to the Rust driver, the event stream and the reports; test that it
   matches the Python loop step by step.
8. Write up the results here and in the log, and update `delphi/README.md` and
   `orbitall/README.md`.

Steps 1, 2 and 3 don't depend on each other.

## Risks

As written before building; see [Results](#results) for how each turned out.

- **1e-8 may not be reachable at once.** PySCF skips basis functions and
  densities below small cutoffs when it integrates. With the same grid and
  libxc these should matter below 1e-9, but we haven't measured it. *They
  don't matter: the energies agree to 1.7e-12.*
- **Sign and order of the spherical functions**, especially d and f. Step 3's
  test covers d on the small molecules; an f test needs a molecule with a
  transition metal or a hand-made basis, since none of the 30 has f functions.
  *Tested with zinc.*
- **macOS** is still untested, for libxc as for libcint.
