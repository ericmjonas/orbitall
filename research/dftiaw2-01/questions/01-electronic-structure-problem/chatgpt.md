# ChatGPT: The fundamental problem of electronic structure theory

*ChatGPT's answer to [this question](index.md). Model `gpt-6.2-sol`, asked on 2026-12-01 with `prompt.txt` as it is (106 input and 1757 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## The fundamental problem

Electronic structure theory asks: **Given the identities and positions of the nuclei and the number of electrons, what are the allowed electronic states, and what energies and observables do they predict?** The ground-state energy as a function of nuclear geometry is especially important: its minima give equilibrium structures, and its derivatives give forces. Excited states are needed for questions such as how a molecule absorbs light.

For a nonrelativistic molecule in the absence of external fields, the Hamiltonian is easy to write down. The difficulty is solving its many-electron eigenvalue problem. An $N$-electron wavefunction depends on $3N$ spatial coordinates and $N$ spin labels, and electron–electron repulsion couples those coordinates. Even if one restricts each electron to a finite set of $M$ one-electron spin orbitals, the full antisymmetric $N$-electron space has dimension $\binom{M}{N}$. The central practical problem is to approximate the solution without representing that entire space.

## The electronic Schrödinger equation

Let $\mathbf R=(\mathbf R_1,\ldots,\mathbf R_K)$ denote the nuclear positions, with nuclear charges $Z_A$, and let $x_i=(\mathbf r_i,\sigma_i)$ denote the position and spin of electron $i$. At fixed $\mathbf R$, the time-independent electronic Schrödinger equation is

$$
\hat H_{\mathrm{el}}(\mathbf R)\,
\Psi_k(x_1,\ldots,x_N;\mathbf R)
=
E_k^{\mathrm{el}}(\mathbf R)\,
\Psi_k(x_1,\ldots,x_N;\mathbf R).
$$

In atomic units, the clamped-nuclei electronic Hamiltonian is

$$
\hat H_{\mathrm{el}}(\mathbf R)
=
-\frac12\sum_{i=1}^{N}\nabla_i^2
-\sum_{i=1}^{N}\sum_{A=1}^{K}
\frac{Z_A}{|\mathbf r_i-\mathbf R_A|}
+\sum_{i<j}^{N}\frac{1}{|\mathbf r_i-\mathbf r_j|}.
$$

The terms are, respectively, electron kinetic energy, electron–nucleus attraction, and electron–electron repulsion. Spin does not appear explicitly in this Hamiltonian, but it matters through the symmetry of the allowed states.

The nuclear repulsion is constant with respect to the electronic coordinates at a fixed geometry:

$$
V_{\mathrm{nn}}(\mathbf R)
=
\sum_{A<B}^{K}
\frac{Z_AZ_B}{|\mathbf R_A-\mathbf R_B|}.
$$

With the convention above, the potential energy surface associated with state $k$ is $U_k(\mathbf R)=E_k^{\mathrm{el}}(\mathbf R)+V_{\mathrm{nn}}(\mathbf R)$. One can equally include $V_{\mathrm{nn}}$ in $\hat H_{\mathrm{el}}$; that shifts the eigenvalues but leaves the eigenfunctions unchanged at fixed $\mathbf R$.

## The Born–Oppenheimer approximation

In the full molecular problem, $\mathbf R$ is a quantum coordinate, not a parameter. The molecular Hamiltonian also contains the nuclear kinetic energy,

$$
\hat T_{\mathrm n}
=
-\sum_{A=1}^{K}\frac{1}{2M_A}\nabla_{\mathbf R_A}^2,
$$

where $M_A$ is measured in electron masses. Because nuclei are much heavier than electrons, it is often useful to solve the electronic problem first at each geometry, then describe the nuclear motion on one of the resulting potential energy surfaces.

More precisely, expand the molecular wavefunction in geometry-dependent electronic states:

$$
\Phi(x,\mathbf R)
=
\sum_k \chi_k(\mathbf R)\Psi_k(x;\mathbf R).
$$

When $\hat T_{\mathrm n}$ acts on this expansion, it differentiates both $\chi_k$ and $\Psi_k$. The derivatives of the electronic states generate terms that couple the nuclear amplitudes on different surfaces. In the simplest Born–Oppenheimer approximation, one keeps a single electronic state and neglects the terms arising from those electronic derivatives, giving

$$
\bigl[\hat T_{\mathrm n}+U_k(\mathbf R)\bigr]\chi_k(\mathbf R)
=
E_{\mathrm{mol}}\chi_k(\mathbf R).
$$

Thus Born–Oppenheimer does **not** mean that nuclei never move or must be treated classically. It means that their motion is approximately governed by a single electronic surface. This is often accurate near the equilibrium geometry of a molecule with a well-separated electronic ground state. Near small electronic energy gaps, especially conical intersections, the neglected couplings can become essential.

## Antisymmetry, spin, and exchange

Electrons are indistinguishable fermions, so interchanging any two complete electron coordinates must change the sign of the wavefunction:

$$
\Psi(\ldots,x_i,\ldots,x_j,\ldots)
=
-\Psi(\ldots,x_j,\ldots,x_i,\ldots).
$$

The exchange is of **both position and spin**, not position alone. For example, a two-electron spin singlet has an antisymmetric spin factor, so its spatial factor is symmetric. The Hamiltonian commutes with electron permutations, but that symmetry alone does not select the physical states: fermionic statistics require restricting the eigenvalue problem to the antisymmetric sector.

A Slater determinant of orthonormal spin orbitals $\phi_1,\ldots,\phi_N$ enforces this restriction:

$$
\Psi(x_1,\ldots,x_N)
=
\frac{1}{\sqrt{N!}}\det[\phi_j(x_i)]_{i,j=1}^{N}.
$$

Putting two electrons into the same spin orbital would duplicate a column and make the determinant vanish. Two electrons *can* occupy the same spatial orbital if their spin orbitals differ. Antisymmetry also changes the probability of finding same-spin electrons near one another, even without Coulomb repulsion. This is an **exchange** effect, not an additional force in the Hamiltonian.

## Why one determinant is usually not enough

For fixed nuclei, the ground-state problem has the variational formulation

$$
E_0^{\mathrm{el}}(\mathbf R)
=
\inf_{\substack{\|\Psi\|_2=1\\ \Psi\ \mathrm{antisymmetric}}}
\langle\Psi,\hat H_{\mathrm{el}}(\mathbf R)\Psi\rangle,
$$

where the infimum is over states with finite energy. Different electronic structure methods make this minimization tractable in different ways:

- **Hartree–Fock** restricts the search to a single Slater determinant and optimizes its orbitals self-consistently. It includes exchange within that determinant but cannot describe all the ways electrons adjust their motion to one another. The energy lowering from the Hartree–Fock minimum to the exact ground-state energy for the same Hamiltonian is the *correlation energy*.
- **Configuration interaction** expands the wavefunction in determinants. Keeping every determinant gives the exact result *within the chosen one-electron basis*, but the combinatorial growth makes this feasible only for small spaces. Coupled-cluster methods use a different parametrization and often achieve high accuracy when one determinant is a good starting point. When several configurations are comparably important, as can happen during bond breaking, a multireference description is often needed.
- **Density functional theory** takes the ground-state electron density $n(\mathbf r)$, rather than the many-electron wavefunction, as its basic variable. In principle the exact ground-state energy follows from an exact density functional. In practice, Kohn–Sham calculations introduce auxiliary orbitals and approximate the exchange–correlation functional. Those orbitals are not, in general, the molecule’s many-electron excited states.

It is useful to separate three sources of error: the **physical model** (for example, neglecting relativistic effects or nonadiabatic nuclear motion), the **finite basis** used to represent the electronic variables, and the **many-electron approximation** used to solve the resulting problem. Enlarging the basis reduces basis error, but it does not turn Hartree–Fock into a correlated method or repair a breakdown of the Born–Oppenheimer approximation.
