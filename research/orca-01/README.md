# orca-01: the ORCA settings behind OMol25

What exact ORCA input was Meta's Open Molecules 2025 (OMol25) dataset run with?
We worked it out from the paper and Meta's published code, then checked it by
rerunning OMol25 structures in ORCA and comparing with the dataset's energies
and forces.

## Answer

**The input below reproduces OMol25 with our ORCA.** Over 21 structures, from
3 to 51 atoms, 19 agree with the dataset to within 0.13 meV in total energy and
0.24 meV/Å in every force component. The other two are slow, loosely converged
SCF cases, explained [below](#the-two-exceptions).

**We ran a different ORCA version.** The paper says OMol25 used ORCA 6.0.0. We
have ORCA 6.1.1. We saw no sign that this matters: the results agree at the
level above, and usually even the number of SCF steps is the same. We could not
run 6.0.0 itself, and we have not seen one of OMol25's own input or output
files (see [What we haven't checked](#what-we-havent-checked)).

```text
! wB97M-V def2-TZVPD EnGrad RIJCOSX def2/J NoUseSym DIIS NOSOSCF NormalConv DEFGRID3 ALLPOP
%pal nprocs 12 end
%maxcore <memory per core in MB>
%scf Convergence Tight maxiter 300 end
%scf THRESH 1e-12 TCUT 1e-13 end
%elprop Dipole true Quadrupole true end
%output Print[P_ReducedOrbPopMO_L] 1 Print[P_ReducedOrbPopMO_M] 1 Print[P_BondOrder_L] 1 Print[P_BondOrder_M] 1 Print[P_Fockian] 1 Print[P_OrbEn] 2 end
%basis GTOName "def2-tzvpd.bas" end
%nbo NBOKEYLIST = "$NBO NPA NBO E2PERT 0.1 $END" end
*xyz <charge> <multiplicity>
...
*
```

Three things change from one structure to the next:

- **Restricted or unrestricted.** A singlet is run restricted (RKS) by default.
  Singlets that contain a metal, or where bonds may be breaking, are run
  unrestricted, with a guess that breaks spin symmetry. Add `UKS` to the first
  line, and this block:

  ```text
  %scf rotate {<HOMO>, <LUMO>, 20, 1, 1} end end
  ```

  `<LUMO>` is half the number of electrons left after removing those in ECPs,
  and `<HOMO>` is one less (ORCA counts orbitals from 0). Any other
  multiplicity is unrestricted automatically, with no rotation. The dataset
  records which was used in each structure's `unrestricted` field.
- **NBO.** The `%nbo` block needs the separate NBO 7 program. Without it, add
  `NONBO NONPA` to the first line and leave the block out. This does not change
  energies or forces. The paper says NBO charges were computed only for
  structures of up to 70 atoms.
- **Cores and memory.** `nprocs` and `maxcore` don't affect the results. Meta's
  default was 12 cores, with `maxcore` estimated from the number of basis
  functions.

The line `%basis GTOName "def2-tzvpd.bas"` loads a basis-set file that Meta
publishes. It is the same as ORCA 6.1.1's built-in def2-TZVPD, so it can be
left out ([details](#the-basis-set-file)).

## Sources

- **The paper**, Levine et al., "The Open Molecules 2025 (OMol25) Dataset,
  Evaluations, and Models", [arXiv:2505.08762](https://arxiv.org/abs/2505.08762)
  (we read the TeX source of v2: section 2.7 and appendix "Calculation
  Details"). It gives ORCA 6.0.0, ωB97M-V/def2-TZVPD with ECPs, RI-J and COSX,
  `tight` convergence, `DEFGRID3` ("a pruned grid with 590 angular points for
  exchange-correlation and 302 for the final COSX grid"), `thresh` 1e-12 and
  `tcut` 1e-13, the LibXC version of the functional, and unrestricted singlets
  with a 20° HOMO–LUMO rotation "in the β space".
- **Meta's code**,
  [`fairchem.data.omol.orca.calc`](https://github.com/facebookresearch/fairchem/blob/75b2a18f0f43db1f25864363e6ad4da18781c119/packages/fairchem-data/fairchem-data-omol/src/fairchem/data/omol/orca/calc.py)
  (commit `75b2a18`, 2026-12-01). The dataset's documentation says to use it "to
  write compatible ORCA inputs". The input above is what it writes. The version
  first released, in May 2025, had no `THRESH`/`TCUT` line, no basis file and no
  `P_Fockian` or `P_OrbEn` printing; a commit in August 2025 added them.
- **Reference data.** The official dataset on Hugging Face
  ([facebook/OMol25](https://huggingface.co/facebook/OMol25)) needs an approved
  account. We used ColabFit's open copy of the validation split,
  [colabfit/OMol25_validation](https://huggingface.co/datasets/colabfit/OMol25_validation)
  (CC BY 4.0). Besides energy and forces, each row has the charge, spin, whether
  it was unrestricted, the number of SCF steps, ⟨S²⟩, the VV10 energy, the
  integrated electron count, and ORCA's warnings. These let us check much more
  than the energy.

## Method

`fetch_reference.py` downloads 400 validation structures (200 with up to 14
atoms, 200 with 40 to 60). We picked 16 small ones to cover the cases that
could behave differently: neutral and charged, restricted and unrestricted
singlets, a broken-symmetry singlet, doublets and quintets, and elements with
ECPs (Rb, Ag, Cd, In, I, Ho, Lu, Hf, Pb), from several of OMol25's source
datasets. We then added five with about 50 atoms.

`omol_orca.py` writes the input for a named variant, runs ORCA 6.1.1, and
compares with the dataset. Energies and forces are converted with ASE's unit
values (CODATA 2014), as fairchem does. Runs used 4 or 12 cores, without NBO.

## Results

Differences are ours minus the dataset's. "Max ΔF" is the largest difference in
any force component. "Electrons" is the difference in the integrated electron
count, which shows whether the integration grid is the same.

<!-- Made by results_table.py; paste its output between these comments. -->
| Structure | Formula | Atoms | Charge | Mult. | Kind | From | ΔE (meV) | Max ΔF (meV/Å) | Electrons | ⟨S²⟩, ours / dataset | SCF steps, ours / dataset |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `data0077_5897` | FeI2 | 3 | +0 | 5 | UKS | ml_elytes | 0.048 | 0.02 | 7e-12 | 6.0118 / 6.0118 | 18 / 18 |
| `data0074_15484` | F2HoP | 4 | +2 | 5 | UKS | electrolytes_reactivity | -0.016 | 0.15 | -1e-09 | 6.2540 / 6.2545 | 51 / 51 |
| `data0075_38` | F2In2 | 4 | +4 | 1 | RKS | ml_elytes | 0.006 | 0.09 | 1e-10 |  | 66 / 51 |
| `data0019_17441` | CH3FO | 6 | +0 | 1 | UKS | ani1xbb | 0.033 | 0.08 | 1e-09 | 0.0000 / 0.0000 | 19 / 19 |
| `data0005_19205` | CH2BrNO2 | 7 | +0 | 1 | UKS | ani1xbb | -0.007 | 0.08 | 2e-09 | 0.8105 / 0.8105 | 54 / 54 |
| `data0006_1302` | H2INO2P | 7 | -1 | 1 | UKS | ani1xbb | 0.129 | 0.17 | 2e-08 | 0.0000 / 0.0000 | 16 / 16 |
| `data0020_27857` | CH3AlNS | 7 | -1 | 1 | RKS | electrolytes | -0.008 | 0.16 | -1e-10 |  | 16 / 16 |
| `data0007_3038` | C2H3AgO2 | 8 | +1 | 2 | UKS | electrolytes_reactivity | -0.070 | 0.13 | 2e-11 | 0.7527 / 0.7527 | 15 / 15 |
| `data0017_25594` | F5OS2 | 8 | -1 | 1 | RKS | orbnet_denali | 0.006 | 0.10 | 8e-08 |  | 15 / 15 |
| `data0042_27753` | H4O2SSi | 8 | +0 | 1 | RKS | orbnet_denali | 0.039 | 0.06 | 4e-09 |  | 12 / 12 |
| `data0016_25277` | CH4N2O4P | 12 | -1 | 1 | UKS | ani1xbb | -0.077 | 0.15 | 5e-10 | 0.0000 / 0.0000 | 18 / 18 |
| `data0045_30860` | CH7AlBLuO2 | 13 | +2 | 1 | RKS | electrolytes | -0.075 | 0.16 | -2e-10 |  | 35 / 35 |
| `data0073_31313` | N2O6PbS4 | 13 | +0 | 1 | UKS | electrolytes_reactivity | 0.001 | 0.08 | -2e-11 | 0.0000 / 0.0000 | 41 / 41 |
| `data0039_32715` | C2H7ClN2S2 | 14 | +0 | 1 | RKS | ani2x | -0.025 | 0.23 | -2e-10 |  | 13 / 13 |
| `data0051_22600` | C2H8BHfNO | 14 | +4 | 1 | RKS | electrolytes | 1.127 | 11.94 | 4e-08 |  | 218 / 219 |
| `data0070_21334` | CdFO8Rb2S2 | 14 | -1 | 1 | RKS | ml_elytes | -0.064 | 0.13 | -3e-09 |  | 14 / 2 |
| `data0033_10093` | C15H17B2F4MgN5O4S | 49 | +2 | 1 | UKS | metal_organics | 0.001 | 2.72 | -2e-09 | 1.0876 / 1.0876 | 33 / 6 |
| `data0073_139` | C20H25N2ORe | 49 | +1 | 4 | UKS | tm_react | -0.019 | 0.10 | 7e-10 | 3.7782 / 3.7782 | 36 / 36 |
| `data0005_7073` | C21H18N6O5 | 50 | +0 | 1 | RKS | pmechdb | -0.017 | 0.21 | -1e-08 |  | 16 / 16 |
| `data0036_10253` | C13H27ClF2InN3O3 | 50 | +0 | 1 | RKS | electrolytes | -0.080 | 0.22 | 4e-09 |  | 14 / 14 |
| `data0032_23861` | C17H21N6O6P | 51 | +0 | 1 | RKS | orbnet_denali | 0.083 | 0.20 | -1e-08 |  | 14 / 14 |
<!-- end of table -->

### What each setting does to the agreement

Each row changes one thing from the input above. The numbers are over the same
seven small structures, which all converge quickly.

| Variant | Median \|ΔE\| (meV) | Max \|ΔE\| (meV) | Median max ΔF (meV/Å) | Largest max ΔF (meV/Å) | Same SCF step count |
|---|---|---|---|---|---|
| The input above | 0.039 | 0.129 | 0.10 | 0.18 | 7 of 7 |
| Without the basis file and extra printing | 0.039 | 0.129 | 0.10 | 0.18 | 7 of 7 |
| Without `THRESH 1e-12 TCUT 1e-13` | 0.023 | 0.039 | 1.17 | 1.58 | 3 of 7 |
| `DEFGRID2` instead of `DEFGRID3` | 0.90 | 4.69 | 4.10 | 18.7 | 7 of 7 |
| `Convergence VeryTight` instead of `Tight` | 0.009 | 0.021 | 0.11 | 0.22 | 0 of 7 |
| No `Convergence` keyword | 0.039 | 0.129 | 0.10 | 0.18 | 7 of 7 |
| def2-TZVPP instead of def2-TZVPD | 45.9 | 319 | 40.1 | 137 | 6 of 7 |

- **The thresholds are part of the real input**, although the first released
  code lacked them. Without them, forces are off by about 1 meV/Å and SCF step
  counts stop matching. ORCA 6.1.1's own defaults with tight convergence are
  `Thresh 2.5e-11` and `TCut 2.5e-12`.
- **`DEFGRID3` is confirmed.** With `DEFGRID2`, the integrated electron count
  differs from the dataset's by up to 4e-4; with `DEFGRID3`, by at most 8e-8.
- **`Convergence Tight` is what ORCA does anyway** for a gradient calculation,
  so removing the keyword changes nothing. `VeryTight` gives slightly different
  energies and one or more extra SCF steps, so the dataset wasn't run with it.
- **The basis file and extra printing make no difference**, to every digit
  shown.
- The residual differences, about 0.04 meV and 0.1 meV/Å, are no larger with
  `VeryTight` than with `Tight`. So they are not SCF convergence noise in our
  runs. They may come from the ORCA version, the number of cores, or
  convergence noise in the dataset's runs. We can't tell which.

### Unrestricted singlets

Three singlets that the dataset ran unrestricted, run three ways:

| Structure | Dataset ⟨S²⟩ | With `UKS` and rotation | `UKS`, no rotation | `RKS` |
|---|---|---|---|---|
| CH2BrNO2 | 0.8105 | ΔE −0.007 meV, ⟨S²⟩ 0.8105, 54 steps (dataset 54) | ΔE +570 meV, ⟨S²⟩ 0, 19 steps | ΔE +570 meV |
| CH3FO | 0 | ΔE 0.033 meV, 19 steps (dataset 19) | ΔE 0.075 meV, 11 steps | ΔE 0.075 meV |
| CH4N2O4P⁻ | 0 | ΔE −0.077 meV, 18 steps (dataset 18) | ΔE −0.065 meV, 13 steps | ΔE −0.065 meV |

When the molecule has a broken-symmetry solution, only the rotated guess finds
it, and the energy differs by 0.57 eV. When it doesn't, all three give the same
energy, but only the rotated guess gives the dataset's SCF step count. So the
rotation was applied as fairchem's code writes it.

### The two exceptions

Both come from how the SCF is allowed to stop, not from a wrong setting. Under
`NormalConv` (see below), ORCA accepts the SCF once the energy has stopped
changing, even if the DIIS error is still above its target of 5e-7. When
convergence is slow, that leaves the density, and so the forces, less converged
than the energy.

- **C2H8BHfNO⁴⁺** differs by 1.1 meV and 12 meV/Å. Its SCF took 218 steps (the
  dataset's took 219) and stopped with the DIIS error at 7e-4. It is a +4 ion
  and an unusual structure. Neither run is well converged.
- **C15H17B2F4MgN5O4S²⁺** agrees in energy to 0.001 meV and in ⟨S²⟩ (1.0876,
  a broken-symmetry singlet), but its forces differ by up to 2.7 meV/Å. Our SCF
  took 33 steps and stopped with the DIIS error at 8e-6. The dataset's took 6
  steps, and its file path contains `restart5to6`, so it started from orbitals
  saved by an earlier run and was probably better converged than ours.

This tells us something about the dataset: where the SCF converges slowly, its
forces can carry errors of a few meV/Å, and occasionally around 10.

### The basis set file

`compare_basis.py` compares Meta's `def2-tzvpd.bas` with the def2-TZVPD built
into ORCA 6.1.1, for elements 1 to 83. Every shell has the same exponents and
contraction ratios. The file's header is ORCA's own basis printout, so it looks
like an export from ORCA 6.0, published so that later ORCA versions can't change
the basis. We compared the orbital basis only, not the ECP section; structures
with ECP elements agree as well as the others.

## What the settings mean

**First line**

| Keyword | Meaning |
|---|---|
| `wB97M-V` | The ωB97M-V functional: a range-separated hybrid meta-GGA. Exact exchange is 15% at short range, rising to 100% at long range, with range parameter 0.3 bohr⁻¹. "-V" is the VV10 nonlocal correlation term, which accounts for dispersion. ORCA uses the LibXC version, and says so in a warning. |
| `def2-TZVPD` | The basis set: triple-zeta with polarization and diffuse functions. Diffuse functions matter for anions. For Rb and heavier elements, ORCA adds the matching def2 effective core potentials (ECPs), which replace 28 core electrons for Rb–Xe and the lanthanides, 46 for Cs–La, and 60 for Hf–Bi. |
| `EnGrad` | Compute the energy and its gradient (the forces) for this one structure. |
| `RIJCOSX` | Two approximations that make hybrid functionals affordable. RI-J fits the electron density with an auxiliary basis to speed up the Coulomb term. COSX computes exact exchange by numerical integration on a grid. |
| `def2/J` | The auxiliary basis for RI-J. |
| `NoUseSym` | Don't use molecular point-group symmetry. |
| `DIIS` | Use DIIS to accelerate SCF convergence. |
| `NOSOSCF` | Don't switch to the approximate second-order SCF method near convergence. |
| `NormalConv` | Check convergence in ORCA's normal mode: the SCF is accepted once the changes in total energy and one-electron energy are below their thresholds, even if the density and DIIS error are not. |
| `DEFGRID3` | ORCA's finest preset for integration grids. For exchange-correlation it uses Lebedev grids of up to 590 angular points per radial shell, with adaptive pruning. For COSX it uses three grids of up to 110, 194 and 302 points: the smaller ones during the SCF, and the largest for the final energy and gradient. The paper chose it because coarser grids left energies and forces slightly inconsistent with each other. |
| `ALLPOP` | Print every population analysis, which is where the dataset's Mulliken and Löwdin charges and spins come from. |

**Blocks**

| Setting | Meaning |
|---|---|
| `Convergence Tight` | The SCF stops when the energy change is below 1e-8 Eh (and the one-electron energy change below 1e-5 Eh). The targets for the density (1e-7 maximum, 5e-9 RMS) and DIIS error (5e-7) aren't enforced under `NormalConv`. |
| `maxiter 300` | Allow up to 300 SCF steps. |
| `THRESH 1e-12` | Neglect two-electron integrals estimated to be smaller than this, in Eh. |
| `TCUT 1e-13` | Neglect products of primitive Gaussians whose contribution is smaller than this. Both thresholds are tighter than ORCA's defaults, mainly to make convergence reliable with diffuse functions. |
| `rotate {i, j, 20, 1, 1}` | Before the SCF, mix orbitals `i` and `j` of the initial guess by 20°, in the beta spin set (the last two numbers select the spin set of each orbital: 0 for alpha, 1 for beta). Mixing the beta HOMO and LUMO makes the alpha and beta orbitals differ, so the SCF can reach a broken-symmetry solution, as in a breaking bond. |
| `%elprop` | Compute dipole and quadrupole moments. |
| `%output Print[...]` | Print orbital populations per molecular orbital, bond orders, the Fock matrix and orbital energies. |
| `%nbo` | Run NBO 7 for natural population charges and bonding analysis. |

Two more things happen without being asked for, and ORCA reports both as
warnings, which the dataset records:

- VV10 is included self-consistently, because that is needed for analytic
  gradients.
- ORCA's fallback second-order SCF solver (TRAH) is turned off, because it
  doesn't work with self-consistent VV10. With `NOSOSCF` too, DIIS is the only
  SCF method, which is why difficult cases take hundreds of steps.

## What we haven't checked

- **ORCA 6.0.0 itself.** We only have 6.1.1. The change logs for
  [6.0.1](https://www.faccts.de/docs/orca/6.0/manual/contents/detailedchangelog.html)
  and [6.1](https://www.faccts.de/docs/orca/6.1/manual/contents/appendix/detailedchangelog.html)
  list nothing that affects this kind of calculation, and the agreement
  supports that, but it is not a test of 6.0.0.
- **An original input file.** Meta released the raw ORCA files (`orca.inp`,
  `orca.out` and more) for the 4M training split through
  [Argonne's Materials Data Facility](https://www.materialsdatafacility.org/spotlight/omol25).
  Access needs a request that a person approves. One `orca.tar.zst` would
  confirm the input text and the version string.
- **Large structures.** OMol25 goes up to 350 atoms; our largest has 51. Each
  50-atom structure takes about 45 minutes on 12 cores here.
- **Restarts.** Two of our structures have far fewer SCF steps in the dataset
  than in our runs (2 against 14, and 6 against 33) with the same energy, so
  those runs started from saved orbitals. The paper says jobs could be
  interrupted and resumed, and one file path contains `restart5to6`, which may
  mean orbitals from an ORCA 5 run. We don't know how restarts were done.
- **NBO.** We don't have NBO 7, so we didn't run that part.

## Rerun it

On Linux, in the `orbitall` env. ORCA 6.1.1 is read from `/opt/software` (set
`ORCA_DIR` to change it), and the parallel binaries need OpenMPI 4.1 in an env
called `orca-mpi`:

```sh
MAMBA_EXCLUDE_NEWER=14d micromamba create -n orca-mpi -c conda-forge "openmpi>=4.1,<4.2"
python fetch_reference.py                                  # data/reference_rows.json
python omol_orca.py run current $(cat data/test_set.txt)   # run and compare
python omol_orca.py run current $(cat data/medium_set.txt)
python compare_basis.py
```

The ORCA build here is for Linux x86-64. On macOS, use a macOS build of ORCA
6.1.1 and its matching OpenMPI. `JOBS`, `NPROCS` and `MAXCORE` set how many
runs go at once, the cores for each, and the memory per core in MB. A run that
has already finished isn't run again.

## The runs

Every run is kept in `runs/<variant>/<structure>/`, where the variant is a name
from `VARIANTS` in `omol_orca.py` (`current` is the input above) and the
structure is its name in the validation split, without `OMol25_validation_`:

| File | Contents |
|---|---|
| `orca.inp` | The input we ran. Where it names `def2-tzvpd.bas`, that is `data/fairchem-def2-tzvpd.bas`. |
| `orca.out.gz` | ORCA's full output, gzipped. **Not in Git** (see below). Read it with `gzip -dc orca.out.gz`. With the Fock matrix printed, a 50-atom output is about 35 MB before compression. |
| `orca.engrad` | The energy and gradient, in Eh and Eh/bohr. |
| `orca.property.txt` | ORCA's property file: energies, populations and multipole moments. |
| `orca_stderr` | Messages from ORCA and MPI. The `mca_btl_openib` lines are harmless. |

`results/<variant>.json` has each variant's differences from the dataset.

The 85 `orca.out.gz` files are 56 MB together, which is too much for Git, so
they are stored outside the repo. `runs/logs.sha256` lists each one with its
SHA-256. To check a copy, put the files back in their run folders and, from
`runs/`, run `shasum -a 256 -c logs.sha256`. After new runs, update the list
with `python omol_orca.py checksums`.

`python omol_orca.py compare <variant>` reads the logs, and rewrites
`results/<variant>.json`. Without the logs it finds no results, so put them
back first.

Files:

- `fetch_reference.py`: downloads the reference structures.
- `omol_orca.py`: the input variants, the runner and the comparison.
- `results_table.py`: makes the results table above.
- `compare_basis.py`: the basis-set comparison.
- `data/fairchem-def2-tzvpd.bas`: Meta's basis file, from fairchem (MIT
  license).
- `data/reference_rows.json`: the 400 reference structures, as downloaded
  (CC BY 4.0, from ColabFit's copy of OMol25).
- `data/*_set.txt`: the structures we ran.
