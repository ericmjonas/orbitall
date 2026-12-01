# Claude: The fundamental problem of electronic structure theory

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-01 in Claude Code, from the same prompt as the other agents. The
references at the end are from memory and haven't been checked against the
papers.*

---

## The problem in one paragraph

A molecule is a set of $M$ nuclei, with charges $Z_A$ at positions
$\mathbf{R}_A \in \mathbb{R}^3$, and $N$ electrons. Electronic structure theory
asks for the lowest eigenvalues, and the matching eigenfunctions, of one
explicitly known linear operator: the electronic Hamiltonian
$\hat{H}_{\mathrm{el}}$, acting on antisymmetric functions of the $N$ electron
coordinates. Nothing about the model is uncertain. The operator has no
adjustable parameters, and the same operator describes water, a protein and a
piece of silicon. The whole difficulty is computational: the unknown is a
function on $\mathbb{R}^{3N}$, it has to be antisymmetric, and chemistry needs
its eigenvalue to about one part in $10^5$ or better.

## The molecular Hamiltonian

We use atomic units, where $\hbar = m_e = e = 4\pi\varepsilon_0 = 1$. The unit of
energy is the hartree ($1\,E_h \approx 27.211$ eV $\approx 627.5$ kcal/mol) and
the unit of length is the bohr ($a_0 \approx 0.529$ Å). Write $\mathbf{r}_i$ for
electron positions and $M_A$ for nuclear masses, in units of the electron mass.
Leaving out relativity, the Hamiltonian of the whole molecule is

$$
\hat{H} =
\underbrace{-\sum_{A=1}^{M} \frac{1}{2M_A}\nabla_{\mathbf{R}_A}^2}_{\hat{T}_n}
\underbrace{-\sum_{i=1}^{N} \frac{1}{2}\nabla_{\mathbf{r}_i}^2}_{\hat{T}_e}
\underbrace{-\sum_{i=1}^{N}\sum_{A=1}^{M} \frac{Z_A}{|\mathbf{r}_i-\mathbf{R}_A|}}_{\hat{V}_{ne}}
+\underbrace{\sum_{i<j} \frac{1}{|\mathbf{r}_i-\mathbf{r}_j|}}_{\hat{V}_{ee}}
+\underbrace{\sum_{A<B} \frac{Z_A Z_B}{|\mathbf{R}_A-\mathbf{R}_B|}}_{V_{nn}}
$$

It is two Laplacians plus Coulomb's law for every pair of charges. The
time-independent Schrödinger equation $\hat{H}\Psi = E\Psi$ is an eigenvalue
problem for a second-order elliptic operator in $3(N+M)$ dimensions.

## The Born–Oppenheimer approximation

The lightest nucleus, a proton, is 1836 times heavier than an electron, and a
carbon nucleus is about 22,000 times heavier. So the operator has a small
parameter, $1/M_A$, in front of the nuclear Laplacian. This is a problem with
two time scales: electrons are fast, nuclei are slow, and the fast variables
can be solved for first with the slow ones held fixed.

**Step 1: clamp the nuclei.** Drop $\hat{T}_n$ and treat
$\mathbf{R} = (\mathbf{R}_1,\dots,\mathbf{R}_M)$ as parameters. What remains is
the **electronic Hamiltonian**

$$
\hat{H}_{\mathrm{el}}(\mathbf{R}) =
-\frac{1}{2}\sum_{i=1}^{N}\nabla_{\mathbf{r}_i}^2
-\sum_{i=1}^{N}\sum_{A=1}^{M}\frac{Z_A}{|\mathbf{r}_i-\mathbf{R}_A|}
+\sum_{i<j}\frac{1}{|\mathbf{r}_i-\mathbf{r}_j|}
+V_{nn}(\mathbf{R})
$$

and the **electronic Schrödinger equation**

$$
\hat{H}_{\mathrm{el}}(\mathbf{R})\,\psi_k(\mathbf{r};\mathbf{R}) = E_k(\mathbf{R})\,\psi_k(\mathbf{r};\mathbf{R}),
\qquad k = 0, 1, 2, \dots
$$

This is the equation the field is named for. $V_{nn}$ is just a constant here.

**Step 2: let the nuclei move on the result.** The eigenvalue $E_k(\mathbf{R})$,
as a function of the nuclear positions, is a **potential energy surface**. In
the Born–Oppenheimer approximation the nuclei move in this potential:

$$
\left[\hat{T}_n + E_k(\mathbf{R})\right]\chi(\mathbf{R}) = E\,\chi(\mathbf{R})
$$

Often the nuclei are simply treated as classical particles with forces
$-\nabla_{\mathbf{R}} E_0$.

**What is neglected.** The electronic eigenfunctions form a basis for each
$\mathbf{R}$, so the exact wavefunction can be expanded as
$\Psi(\mathbf{r},\mathbf{R}) = \sum_k \chi_k(\mathbf{R})\,\psi_k(\mathbf{r};\mathbf{R})$
(the Born–Huang expansion). Putting this into $\hat{H}\Psi = E\Psi$ and
projecting onto $\psi_k$ gives coupled equations for the $\chi_k$. The
couplings come from $\hat{T}_n$ acting on the $\mathbf{R}$-dependence of
$\psi_l$, and the main one involves

$$
\langle \psi_k | \nabla_{\mathbf{R}_A} \psi_l \rangle
= \frac{\langle \psi_k | (\nabla_{\mathbf{R}_A}\hat{H}_{\mathrm{el}}) | \psi_l \rangle}{E_l(\mathbf{R}) - E_k(\mathbf{R})},
\qquad k \neq l,
$$

multiplied by $1/M_A$. The Born–Oppenheimer approximation sets these couplings
to zero. Two things follow from the formula:

- The error is small because of the $1/M_A$. Born and Oppenheimer's own
  expansion parameter is $\kappa = (m_e/M)^{1/4} \approx 0.1$: electronic
  energies are order 1, vibrational energies order $\kappa^2$, and rotational
  energies order $\kappa^4$.
- The approximation fails where two surfaces come close, since the denominator
  goes to zero. This happens in photochemistry (conical intersections), in
  some electron-transfer reactions and in metals. Ground-state chemistry near
  equilibrium is usually safe.

Almost every idea of undergraduate chemistry lives on the surface
$E_0(\mathbf{R})$. A molecular structure is a local minimum. A bond length is a
coordinate of that minimum. Vibrational frequencies come from its Hessian. A
reaction is a path from one minimum to another, and the transition state is a
saddle point with one negative Hessian eigenvalue. The reaction rate depends
on the barrier height $\Delta E^\ddagger$ roughly as $e^{-\Delta E^\ddagger/k_B T}$.

## The electronic problem as mathematics

For fixed nuclei, $\hat{H}_{\mathrm{el}}$ is well behaved in the abstract:

- **Self-adjoint and bounded below.** The Coulomb singularities are mild enough
  that $\hat{H}_{\mathrm{el}}$ is self-adjoint on $H^2(\mathbb{R}^{3N})$ and
  bounded below (Kato, 1951).
- **Spectrum.** The essential spectrum is $[\Sigma, \infty)$, where $\Sigma$
  is the ground-state energy of the same system with one electron removed (the
  HVZ theorem). A neutral molecule or a positive ion has infinitely many
  eigenvalues below $\Sigma$ (Zhislin). These are the bound states, and the
  lowest, $E_0$, is the ground state.
- **Variational principle.** The ground-state energy is a minimum of the
  Rayleigh quotient over the admissible functions:
  $$
  E_0 = \min_{\psi \neq 0} \frac{\langle \psi | \hat{H}_{\mathrm{el}} | \psi \rangle}{\langle \psi | \psi \rangle}
  $$
  Most methods in the field are Galerkin or Rayleigh–Ritz methods of some
  kind: choose a family of trial functions and minimize.
- **Regularity.** Away from the points where two particles meet, $\psi$ is
  analytic. Where they meet, it has a kink, fixed by Kato's **cusp
  conditions**. Averaged over a small sphere around the meeting point, with
  $r$ the distance between the two particles,
  $$
  \left.\frac{\partial \bar{\psi}}{\partial r}\right|_{r=0} = -Z_A\,\psi(r=0)
  \ \text{(electron and nucleus)},
  \qquad
  \left.\frac{\partial \bar{\psi}}{\partial r}\right|_{r=0} = \tfrac{1}{2}\,\psi(r=0)
  \ \text{(two electrons)}.
  $$
  The kinetic energy has to cancel the $1/r$ singularity, and this is how it
  does it. Far from the molecule, $\psi$ decays exponentially.

So existence is not the issue. The issue is computing $E_0$.

## Spin and antisymmetry

The description so far is missing one piece of physics, which isn't in the
Hamiltonian at all. It is a constraint on the space the Hamiltonian acts on.

Each electron has a two-valued internal coordinate, its **spin**
$s \in \{\uparrow, \downarrow\}$. Write $\mathbf{x} = (\mathbf{r}, s)$. The
wavefunction is a function $\psi(\mathbf{x}_1, \dots, \mathbf{x}_N)$, and
because electrons are identical fermions, it must change sign when any two
electrons are swapped:

$$
\psi(\dots, \mathbf{x}_i, \dots, \mathbf{x}_j, \dots) = -\,\psi(\dots, \mathbf{x}_j, \dots, \mathbf{x}_i, \dots)
$$

In other words, $\psi \in \bigwedge^N L^2(\mathbb{R}^3 \times \{\uparrow,\downarrow\})$,
the antisymmetric subspace of the $N$-fold tensor product. This is the
**Pauli principle**. In non-relativistic quantum mechanics it is a postulate,
justified by experiment and by relativistic quantum field theory.
$\hat{H}_{\mathrm{el}}$ commutes with permutations of the electrons, so it maps
this subspace to itself. The fundamental problem is the eigenvalue problem
restricted to it.

The restriction changes the answer completely:

- **Without it, the ground state would be wrong.** The lowest eigenfunction of
  a Schrödinger operator on the full space is positive, and so symmetric under
  permutations. That is the ground state for bosons, with every electron in
  the same lowest state. Its energy is far below the true one. The fermionic
  ground state is, on the full space, a highly excited state.
- **It gives the periodic table.** Setting $\mathbf{x}_i = \mathbf{x}_j$ shows
  that $\psi$ vanishes when two electrons with the same spin are at the same
  point. In an orbital picture, no two electrons can be in the same
  one-electron state, so electrons fill successively higher states. This is
  the origin of shells, valence and chemical periodicity.
- **It makes matter stable and extensive.** With antisymmetry, the ground-state
  energy of $N$ electrons and their nuclei is bounded below by $-CN$ (Dyson
  and Lenard; Lieb and Thirring). Without it, the energy falls faster than
  linearly in $N$, and bulk matter would not have an energy per particle.
- **It rules out a positive wavefunction.** The function must have nodes, on a
  surface that isn't known in advance. This is the "sign problem" that keeps
  Monte Carlo methods from being exact and efficient for fermions.

**Slater determinants.** The simplest antisymmetric functions are
antisymmetrized products of one-electron functions $\phi_i(\mathbf{x})$, called
spin orbitals:

$$
\Phi(\mathbf{x}_1,\dots,\mathbf{x}_N) = \frac{1}{\sqrt{N!}}\,\det\!\big[\phi_i(\mathbf{x}_j)\big]_{i,j=1}^{N}
$$

If $\{\phi_p\}$ is an orthonormal basis of the one-electron space, the
determinants built from all choices of $N$ basis functions are an orthonormal
basis of the antisymmetric $N$-electron space. Minimizing the energy over a
single determinant is the **Hartree–Fock** method. Expanding $\psi$ in all
determinants from a finite set of orbitals is **full configuration
interaction** (full CI), the exact Galerkin solution in that basis.

## Why it is hard

1. **Dimension.** $\psi$ is a function of $3N$ variables, and a water molecule
   has $N = 10$. Full CI makes the cost concrete. With $K$ spatial orbitals,
   $N_\uparrow$ spin-up and $N_\downarrow$ spin-down electrons, the number of
   determinants is $\binom{K}{N_\uparrow}\binom{K}{N_\downarrow}$. For water
   with a modest $K = 100$, that is $\binom{100}{5}^2 \approx 5.7 \times 10^{15}$.
   It grows exponentially with the size of the molecule.

2. **Accuracy.** Chemistry depends on energy differences, such as reaction
   energies and barriers. Rates and equilibrium constants depend on them
   exponentially: at room temperature, an error of 1.4 kcal/mol changes a rate
   by a factor of 10. The usual target, "chemical accuracy", is 1 kcal/mol,
   about $1.6 \times 10^{-3}\,E_h$. The total energy of benzene is about
   $-232\,E_h$. So we need small differences of large numbers, good to about
   one part in $10^5$, and methods have to rely on errors cancelling between
   similar systems.

3. **Correlation.** Hartree–Fock typically gets about 99% of the total energy.
   The rest is called the **correlation energy**, and it is much larger than
   chemical accuracy, often as large as the energy differences we want. It
   comes from electrons avoiding each other in ways a single determinant
   can't describe.

4. **Singularities.** Because of the electron–electron cusp, expansions in
   products of smooth orbitals converge slowly: the error in the correlation
   energy falls only algebraically as the one-electron basis grows.

5. **Worst-case complexity.** Ground-state problems of this general type are
   QMA-hard, so no efficient algorithm is expected for every case, even on a
   quantum computer. Practical methods work because real molecules have
   structure: most are close to a single determinant, and interactions are
   mostly local.

## What the field does about it

Every practical method is a compromise between cost and accuracy:

- **Wavefunction methods** start from Hartree–Fock and improve it
  systematically: perturbation theory, coupled cluster, truncated CI. They
  converge to the right answer, but the cost grows as a high power of $N$
  ($N^7$ for the standard accurate method, CCSD(T)).
- **Density functional theory** (DFT) changes the unknown. Hohenberg and Kohn
  showed that the ground-state energy can be written as a minimum over the
  electron density $\rho(\mathbf{r})$, a function of 3 variables instead of
  $3N$:
  $$
  E_0 = \min_{\rho}\left\{ F[\rho] + \int v(\mathbf{r})\,\rho(\mathbf{r})\,d\mathbf{r} \right\},
  \qquad v(\mathbf{r}) = -\sum_A \frac{Z_A}{|\mathbf{r}-\mathbf{R}_A|}
  $$
  The functional $F$ is universal, meaning it is the same for every molecule.
  But it isn't known in a form that can be computed, and evaluating it exactly
  is as hard as the original problem. DFT in practice means choosing an
  approximate $F$. It costs about as much as Hartree–Fock and is far more
  accurate, which is why it is the most used method.
- **Stochastic and tensor methods** (quantum Monte Carlo, DMRG) attack the
  $3N$-dimensional problem directly and are limited by the sign problem or by
  entanglement.

## What the model leaves out

The electronic Schrödinger equation is itself an approximation. It leaves out
relativity, which matters for heavy elements and for spin–orbit effects; the
quantum motion of the nuclei and the couplings dropped above; and the
molecule's surroundings and temperature. For the light elements of organic
chemistry, these corrections are usually smaller than the error in solving
the electronic problem.

## Summary

For fixed nuclear positions $\mathbf{R}$, find the lowest eigenvalue
$E_0(\mathbf{R})$ of

$$
\hat{H}_{\mathrm{el}} = -\frac{1}{2}\sum_i \nabla_i^2 - \sum_{i,A}\frac{Z_A}{|\mathbf{r}_i-\mathbf{R}_A|} + \sum_{i<j}\frac{1}{|\mathbf{r}_i-\mathbf{r}_j|} + V_{nn}
$$

on antisymmetric functions of $N$ space–spin coordinates, to about
$10^{-3}\,E_h$, at a cost that grows as a low power of $N$. The operator is
known exactly. The obstacles are the dimension, the antisymmetry and the
accuracy that chemistry demands.

## References

From memory; check each one before citing it.

- M. Born and R. Oppenheimer, "Zur Quantentheorie der Molekeln", *Annalen der
  Physik* 389, 457 (1927).
- M. Born and K. Huang, *Dynamical Theory of Crystal Lattices* (Oxford, 1954).
- T. Kato, "Fundamental properties of Hamiltonian operators of Schrödinger
  type", *Trans. Amer. Math. Soc.* 70, 195 (1951).
- T. Kato, "On the eigenfunctions of many-particle systems in quantum
  mechanics", *Comm. Pure Appl. Math.* 10, 151 (1957). The cusp conditions.
- P. Hohenberg and W. Kohn, "Inhomogeneous electron gas", *Phys. Rev.* 136,
  B864 (1964).
- E. H. Lieb and R. Seiringer, *The Stability of Matter in Quantum Mechanics*
  (Cambridge, 2010).
- A. Szabo and N. S. Ostlund, *Modern Quantum Chemistry* (Dover, 1996). The
  standard first textbook.
- T. Helgaker, P. Jørgensen and J. Olsen, *Molecular Electronic-Structure
  Theory* (Wiley, 2000).
- E. Cancès, M. Defranceschi, W. Kutzelnigg, C. Le Bris and Y. Maday,
  "Computational quantum chemistry: a primer", in *Handbook of Numerical
  Analysis*, vol. X (Elsevier, 2003). Written for mathematicians.
