# Claude: A taxonomy of electronic structure methods

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-01 in Claude Code, from the same prompt as the other agents. The
cost scalings and accuracy figures are from memory and haven't been checked.*

---

## How to sort the methods

Three questions sort almost every method:

1. **What is the unknown?** The wavefunction $\psi$ (a function of $3N$
   variables), the electron density $\rho(\mathbf{r})$ (3 variables), or
   something in between, such as a Green's function.
2. **Is one Slater determinant a good starting point?** If so, the problem is
   *single-reference*, and the rest of $\psi$ is a small correction called
   *dynamic correlation*. If several determinants matter equally (stretched
   bonds, many transition-metal compounds), there is *static correlation* too,
   and the problem is *multi-reference*.
3. **How does the cost grow?** Below, $N$ stands for the size of the system:
   electrons and basis functions, grown together.

A fourth choice is separate from all of these: the **basis set**, the finite
set of one-electron functions (Gaussians for molecules, plane waves for
solids) in which everything is expanded. Every method below has a basis-set
error on top of its own.

| Family | Methods | Unknown | Cost | Typical use |
|---|---|---|---|---|
| Mean field | HF | one determinant | $N^3$ to $N^4$ | starting point |
| Density functional | DFT | density, through orbitals | $N^3$ to $N^4$ | nearly everything |
| Single-reference correlation | MP2, CCSD, CCSD(T) | corrections to HF | $N^5$, $N^6$, $N^7$ | accurate energies, small molecules |
| Local correlation | DLPNO-CCSD(T) and others | the same, compressed | about $N$ | accurate energies, large molecules |
| Multi-reference | CASSCF, CASPT2, NEVPT2, MRCI | many determinants | exponential in the active space | bond breaking, metals, excited states |
| Near-exact solvers | DMRG, selected CI, FCIQMC | compressed full CI | high; depends on the system | benchmarks, big active spaces |
| Quantum Monte Carlo | VMC, DMC, AFQMC | sampled $\psi$ | $N^3$ to $N^4$, large prefactor | benchmarks, solids |
| Excited states | TDDFT, EOM-CC, ADC, GW/BSE | response of a ground state | from DFT-like to $N^6$ | spectra, photochemistry |
| Approximate | semiempirical, tight binding | parametrized Hamiltonian | $N^3$, tiny prefactor | screening, very large systems |

## Mean field: Hartree–Fock (HF)

HF minimizes the energy over single Slater determinants. Each electron then
feels only the average field of the others. The orbitals $\phi_i$ satisfy
$\hat{F}[\{\phi_j\}]\,\phi_i = \varepsilon_i \phi_i$, where the Fock operator
$\hat{F}$ depends on its own eigenfunctions. In a basis this is a nonlinear
generalized eigenvalue problem, $\mathbf{F}(\mathbf{C})\,\mathbf{C} = \mathbf{S}\,\mathbf{C}\,\boldsymbol{\varepsilon}$,
solved by fixed-point iteration (the *self-consistent field*, SCF). HF gets
about 99% of the total energy and treats antisymmetry exactly (*exchange*),
but has no correlation. Its bond energies are poor, and it is mainly the
starting point for everything in the next three sections.

## Density functional theory (DFT)

Kohn–Sham DFT solves a problem of the same shape as HF, with orbitals for a
fictitious system of non-interacting electrons that has the same density as
the real one:

$$
\left[-\tfrac{1}{2}\nabla^2 + v_{\mathrm{ext}}(\mathbf{r}) + \int \frac{\rho(\mathbf{r}')}{|\mathbf{r}-\mathbf{r}'|}\,d\mathbf{r}' + v_{\mathrm{xc}}[\rho](\mathbf{r})\right]\phi_i = \varepsilon_i\,\phi_i,
\qquad \rho = \sum_{i=1}^{N} |\phi_i|^2
$$

All the many-electron physics is in the *exchange–correlation* functional
$E_{\mathrm{xc}}[\rho]$, whose derivative is $v_{\mathrm{xc}}$. It exists
exactly in principle but has to be approximated. The approximations form a
hierarchy by what they depend on: the density alone (LDA), its gradient (GGA,
such as PBE), the kinetic-energy density (meta-GGA, such as SCAN), a fraction
of HF exchange (hybrids, such as B3LYP and PBE0), and an MP2-like term (double
hybrids). An added *dispersion correction* (D3, D4) supplies the weak
long-range attraction that most functionals miss. DFT includes correlation at
about the cost of HF, with typical errors of a few kcal/mol, which is why it
is the default method. Its weakness is that it can't be improved
systematically: there is no parameter to turn that makes it converge to the
exact answer.

## Single-reference wavefunction methods

These start from the HF determinant $\Phi_0$ and add determinants in which
electrons are moved ("excited") from occupied orbitals $i, j$ to empty
("virtual") orbitals $a, b$.

**MP2 (second-order Møller–Plesset perturbation theory).** Treat the
difference between the true Hamiltonian and the sum of Fock operators as a
perturbation. The first correction to the HF energy comes at second order and
has a closed form:

$$
E^{(2)} = -\frac{1}{4}\sum_{ijab} \frac{|\langle ij \| ab \rangle|^2}{\varepsilon_a + \varepsilon_b - \varepsilon_i - \varepsilon_j}
$$

Here $\langle ij \| ab \rangle$ are antisymmetrized two-electron integrals. MP2
costs $N^5$ and has no iterations. It is the cheapest method with real
correlation, and it describes dispersion, though it tends to overestimate it.
It fails when the denominators are small, which means small orbital-energy
gaps: metals and multi-reference cases.

**Configuration interaction (CISD).** Minimize the energy over linear
combinations of $\Phi_0$ and all singly and doubly excited determinants. It is
variational and conceptually simplest, but the error grows with system size
(it isn't *size-extensive*: two distant molecules don't get twice the energy
of one), so it is rarely used alone.

**Coupled cluster: CCSD and CCSD(T).** Use an exponential ansatz,
$\psi = e^{\hat{T}}\Phi_0$ with $\hat{T} = \hat{T}_1 + \hat{T}_2$, where
$\hat{T}_1$ and $\hat{T}_2$ create single and double excitations with unknown
amplitudes. The exponential generates products of excitations, which fixes
the size-extensivity problem of CI. The amplitudes solve a set of polynomial
equations, obtained by projection rather than minimization, at $N^6$ cost.
CCSD(T) adds the effect of triple excitations by perturbation theory, at
$N^7$. For single-reference molecules it reaches about 1 kcal/mol or better
when the basis set is large enough, and it is called the "gold standard". The
series can be continued (CCSDT, CCSDT(Q)) toward the exact answer at rapidly
growing cost.

**Reaching the basis-set limit.** Correlated methods converge slowly with the
basis because of the electron–electron cusp. Two standard fixes are
extrapolation from a sequence of basis sets and *explicitly correlated* (F12)
methods, which put the distance $r_{12}$ between electrons into the
wavefunction. Composite recipes (Gn, Wn, HEAT) combine several calculations to
estimate a high-level result in a large basis.

## Local correlation: DLPNO-CCSD(T) and its relatives

Correlation between electrons falls off quickly with distance (like $r^{-6}$
for distant pairs), but the canonical HF orbitals are spread over the whole
molecule, which hides this. Local methods first rotate the occupied orbitals
into localized ones, then treat each *pair* of them separately: distant pairs
are dropped or handled cheaply, and each remaining pair gets its own small,
tailored set of virtual orbitals, the *pair natural orbitals* (PNOs). These
are the leading eigenvectors of an approximate pair density matrix, so this
is a low-rank compression with truncation thresholds. The result,
DLPNO-CCSD(T) ("domain-based local PNO"), costs close to linearly in system
size and recovers about 99.9% of the canonical correlation energy, which
makes coupled cluster possible for hundreds of atoms. PNO-LCCSD(T) and
LNO-CCSD(T) are similar methods from other groups. The price is one more
controlled error, set by the thresholds.

## Multi-reference methods

When no single determinant dominates, perturbation theory and coupled cluster
built on one determinant fail. The remedy is to choose a small set of
*active* orbitals, where the difficulty lives, and treat them exactly.

- **CASSCF** (complete active space SCF): do full CI among $n$ electrons in
  $m$ active orbitals, written CAS($n$,$m$), and optimize the orbitals at the
  same time. The cost is exponential in $m$, with a practical limit of about
  18 orbitals. It captures static correlation but very little dynamic
  correlation, so its energies aren't accurate by themselves.
- **CASPT2 and NEVPT2**: second-order perturbation theory on top of the
  CASSCF wavefunction. This is the multi-reference analogue of MP2 and the
  usual workhorse.
- **MRCI**: single and double excitations from every determinant in the
  active space. Accurate and expensive, with the same size-extensivity
  problem as CISD, usually patched with a correction (MRCI+Q).
- **Multi-reference coupled cluster**: exists in several competing forms, and
  none is yet routine.

Choosing the active space takes chemical judgment, and this is the main
practical difficulty.

## Near-exact solvers

These approximate full CI itself, and are used for benchmarks or as the
solver for an active space too large for CASSCF.

- **DMRG** (density matrix renormalization group): write the CI coefficient
  tensor as a *matrix product state*, known in mathematics as a tensor train,
  and optimize it one site at a time. The bond dimension controls accuracy.
  It works best when the orbitals can be ordered along a chain so that
  entanglement is local, and handles 50 or more active orbitals.
- **Selected CI** (CIPSI, heat-bath CI): build the determinant expansion
  adaptively, adding the determinants that perturbation theory says matter
  most, then correct for the rest with perturbation theory.
- **FCIQMC**: sample the CI coefficient vector with a population of signed
  random walkers, so that it never has to be stored in full.

## Quantum Monte Carlo

- **Variational Monte Carlo (VMC)**: choose a flexible trial function, usually
  determinants times a *Jastrow factor* that depends explicitly on distances
  between electrons, and evaluate and minimize its energy by Monte Carlo
  integration in $3N$ dimensions.
- **Diffusion Monte Carlo (DMC)**: the imaginary-time equation
  $\partial_\tau \psi = -(\hat{H} - E)\psi$ is a diffusion equation with
  sources and sinks, and its long-time solution is the ground state. Simulate
  it with random walkers. Because of antisymmetry, the walkers have to be
  confined by the nodes of a trial function (the *fixed-node approximation*),
  and this is the only uncontrolled error.
- **Auxiliary-field QMC (AFQMC)**: a random walk in the space of Slater
  determinants rather than electron positions, with a similar constraint.

These methods scale as a low power of $N$ and parallelize well, but the
prefactor is large and every result has a statistical error bar.

## Excited states and response

- **TDDFT** (time-dependent DFT): in its usual linear-response form, find the
  frequencies at which the Kohn–Sham density responds resonantly to a
  perturbation. These are the excitation energies, and they come from a
  matrix eigenvalue problem (the Casida equations). It costs about as much as
  DFT and is the default for UV–visible spectra. With standard functionals it
  does badly for charge-transfer states and can't describe double
  excitations.
- **Wavefunction analogues**: CIS (crude), ADC(2) and CC2 (the excited-state
  relatives of MP2), and EOM-CCSD, which diagonalizes the similarity-transformed
  Hamiltonian $e^{-\hat{T}}\hat{H}e^{\hat{T}}$.
- **Multi-reference methods** handle excited states naturally, and are needed
  near conical intersections.

## Green's function methods and embedding

These come mostly from solid-state physics.

- **GW** computes the energies for adding or removing an electron (band
  structures, ionization energies) from the one-particle Green's function
  $G$ and the screened interaction $W$. It usually starts from DFT orbitals.
- **Bethe–Salpeter equation (BSE)**: built on GW, it gives optical excitations
  in solids and large molecules.
- **RPA** (random phase approximation): a correlation energy from the same
  machinery, used as a top rung of DFT.
- **Embedding** (DMFT, DMET, and QM/MM): treat a small region with an
  expensive method and its surroundings with a cheap one, with a
  self-consistency condition joining them.

## Cheaper than DFT

- **Semiempirical and tight-binding methods** (PM6, DFTB, GFN2-xTB): keep the
  form of an HF or DFT calculation in a minimal basis, but neglect or
  parametrize most integrals. They are 100 to 1000 times faster than DFT and
  less reliable. They are used for screening and for very large systems.
- **Force fields and machine-learned potentials** are not electronic structure
  methods. They fit the potential energy surface $E_0(\mathbf{R})$ directly,
  usually to DFT or coupled-cluster data, and are the main consumers of such
  data.

## Newer and stranger

- **Neural-network wavefunctions** (FermiNet, PauliNet and successors): VMC
  with a neural network as the antisymmetric trial function. Very accurate
  for small systems, and expensive.
- **Machine-learned density functionals**: fit $E_{\mathrm{xc}}$ to accurate
  reference data.
- **Quantum computing**: phase estimation would give full-CI energies in
  polynomial time on a fault-tolerant machine, given a good starting state.
  Variational algorithms (VQE) aim at today's hardware. Neither yet beats
  classical methods on a problem of chemical interest.
- **Orbital-free DFT**: minimize over $\rho$ directly with an approximate
  kinetic-energy functional. It scales linearly, but is accurate only for
  simple metals.

## Things that apply to every method

Some choices cut across this taxonomy and can be combined with most methods:
the basis set; *density fitting* (also called RI), a low-rank factorization of
the two-electron integrals that speeds up nearly everything; relativistic
corrections (effective core potentials, X2C, DKH) for heavy elements; models
of the surrounding solvent; and periodic boundary conditions for solids.

## One-paragraph summary

HF is the mean-field starting point. DFT adds approximate correlation at the
same cost and is the default. MP2, CCSD and CCSD(T) are a systematic ladder of
corrections to HF, and local approximations such as DLPNO make the top of
that ladder affordable for large molecules. Multi-reference methods take over
when one determinant is not a good start, and DMRG, selected CI and quantum
Monte Carlo are the tools for near-exact answers. Excited states have their
own versions of each (TDDFT, EOM-CC, CASPT2). In practice, most work is DFT
for structures plus, where it matters, coupled cluster for energies.
