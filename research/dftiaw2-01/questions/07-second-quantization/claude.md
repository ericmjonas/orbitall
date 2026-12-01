# Claude: Second quantization

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-01 in Claude Code, from the same prompt as the other agents. It is
from memory and hasn't been checked against a textbook.*

---

## The short answer

Second quantization is a change of notation, not a new theory. Instead of
writing a many-electron state as an antisymmetric function of $N$ coordinates,
write it as a vector labeled by *which one-electron states are occupied*, and
write every operator in terms of elementary operators that add or remove one
electron. The antisymmetry then lives in the algebra of those operators and
never has to be imposed by hand. For a mathematician: it is the exterior
algebra of the one-electron space, with its natural multiplication and
contraction operators. The name is a historical accident. Nothing is
quantized twice.

## From determinants to occupation numbers

Fix an orthonormal set of $K$ spin orbitals $\phi_1, \dots, \phi_K$,
one-electron functions of position and spin. A Slater determinant is fixed, up
to sign, by the *set* of orbitals in it, so it can be written as a string of
bits, the **occupation numbers**:

$$
|n_1 n_2 \dots n_K\rangle, \qquad n_p \in \{0, 1\}
$$

Fixing the sign needs an ordering convention: the orbitals appear in the
determinant in increasing order of index. The $\binom{K}{N}$ strings with
$\sum_p n_p = N$ are an orthonormal basis of the $N$-electron space
$\bigwedge^N \mathbb{C}^K$. Taking all particle numbers at once gives **Fock
space**,

$$
\mathcal{F} = \bigoplus_{N=0}^{K} \textstyle\bigwedge^N \mathbb{C}^K,
\qquad \dim \mathcal{F} = 2^K
$$

The state with no electrons, $|00\dots0\rangle$, is called the **vacuum** and
written $|0\rangle$. It is a unit vector, not the zero vector.

## Creation and annihilation operators

The **creation operator** $a_p^\dagger$ adds an electron in orbital $p$, and
gives zero if the orbital is already occupied:

$$
a_p^\dagger\,|\dots n_p \dots\rangle = (1 - n_p)\,(-1)^{\sum_{q<p} n_q}\,|\dots 1_p \dots\rangle
$$

The sign counts the occupied orbitals before $p$, and is the sign of the
permutation that puts the new orbital in its place in the determinant. The
**annihilation operator** $a_p$ is the adjoint of $a_p^\dagger$. It removes an
electron from orbital $p$, and gives zero if the orbital is empty. In the
language of exterior algebra, $a_p^\dagger$ is the wedge product with
$\phi_p$ and $a_p$ is contraction with it.

Everything follows from the **anticommutation relations**, where
$\{A, B\} = AB + BA$:

$$
\{a_p, a_q^\dagger\} = \delta_{pq}, \qquad \{a_p, a_q\} = 0, \qquad \{a_p^\dagger, a_q^\dagger\} = 0
$$

These three lines hold all of antisymmetry:

- $(a_p^\dagger)^2 = 0$: no two electrons in the same state. This is the
  Pauli principle.
- $a_p^\dagger a_q^\dagger = -a_q^\dagger a_p^\dagger$: swapping two electrons
  changes the sign.
- Every determinant is a product of creation operators on the vacuum:
  $$
  \frac{1}{\sqrt{N!}}\det\big[\phi_{p_i}(\mathbf{x}_j)\big] \;\longleftrightarrow\; a_{p_1}^\dagger a_{p_2}^\dagger \cdots a_{p_N}^\dagger\,|0\rangle
  $$

The operator $\hat{n}_p = a_p^\dagger a_p$ has eigenvalue $n_p$, and
$\hat{N} = \sum_p a_p^\dagger a_p$ counts the electrons.

## Operators

In the usual ("first-quantized") form, operators are sums over electrons:
$\sum_i \hat{h}(i)$ for the kinetic energy and the attraction to the nuclei,
and $\sum_{i<j} 1/r_{ij}$ for the repulsion. In second quantization, they
become sums over orbitals, weighted by integrals:

$$
\sum_{i=1}^{N} \hat{h}(i) \;\longrightarrow\; \sum_{pq} h_{pq}\, a_p^\dagger a_q,
\qquad
h_{pq} = \int \phi_p^*(\mathbf{x})\,\hat{h}\,\phi_q(\mathbf{x})\,d\mathbf{x}
$$

$$
\sum_{i<j} \frac{1}{r_{ij}} \;\longrightarrow\; \frac{1}{2}\sum_{pqrs} \langle pq | rs \rangle\, a_p^\dagger a_q^\dagger a_s a_r,
\qquad
\langle pq | rs \rangle = \iint \frac{\phi_p^*(\mathbf{x}_1)\,\phi_q^*(\mathbf{x}_2)\,\phi_r(\mathbf{x}_1)\,\phi_s(\mathbf{x}_2)}{|\mathbf{r}_1 - \mathbf{r}_2|}\,d\mathbf{x}_1\,d\mathbf{x}_2
$$

Note the order $a_s a_r$, which is not a misprint. The term $a_p^\dagger a_q$
moves an electron from orbital $q$ to orbital $p$, with amplitude $h_{pq}$.
The two-electron term scatters a pair from orbitals $r, s$ into $p, q$.

So the **electronic Hamiltonian** is

$$
\hat{H} = \sum_{pq} h_{pq}\, a_p^\dagger a_q + \frac{1}{2}\sum_{pqrs} \langle pq | rs \rangle\, a_p^\dagger a_q^\dagger a_s a_r + V_{nn}
$$

Three things to notice:

- **The number of electrons is gone.** The same operator acts on all of Fock
  space and commutes with $\hat{N}$. Its restriction to the $N$-electron
  sector is the Hamiltonian for $N$ electrons.
- **The molecule is in the numbers.** The whole problem is the arrays
  $h_{pq}$ ($K^2$ numbers) and $\langle pq|rs \rangle$ ($K^4$ numbers). A
  quantum chemistry program computes these integrals and then works only
  with them.
- **It is exactly the Galerkin projection.** In a finite set of orbitals,
  this $\hat{H}$ is the same matrix as the first-quantized Hamiltonian in the
  basis of all determinants: the full CI matrix. Second quantization adds no
  approximation. The approximation is the finite basis.

## Why the field uses it

- **Antisymmetry is automatic.** Nobody has to antisymmetrize anything or
  track $N!$ permutations.
- **Matrix elements become algebra.** A matrix element between determinants
  is a vacuum expectation value of a string of operators, such as
  $\langle 0 | a_2 a_1\, a_p^\dagger a_q\, a_1^\dagger a_2^\dagger | 0 \rangle$.
  It is evaluated by moving annihilation operators to the right with the
  anticommutation rules until they hit the vacuum and give zero. *Wick's
  theorem* organizes this into a sum over pairings. The rules for matrix
  elements between determinants (the Slater–Condon rules) come out as
  special cases.
- **Derivations can be automated.** The working equations of coupled cluster
  have hundreds of terms. They are derived by this algebra, usually by
  computer or with diagrams that represent the pairings.
- **Changing the number of electrons is natural.** Ionization, electron
  attachment and Green's functions involve states with $N \pm 1$ electrons,
  and all live in the same space.
- **Energies need only reduced quantities.** For any state $\psi$,
  $$
  E = \sum_{pq} h_{pq}\,\gamma_{pq} + \frac{1}{2}\sum_{pqrs} \langle pq | rs \rangle\,\Gamma_{pqrs} + V_{nn},
  \qquad
  \gamma_{pq} = \langle \psi | a_p^\dagger a_q | \psi \rangle, \quad
  \Gamma_{pqrs} = \langle \psi | a_p^\dagger a_q^\dagger a_s a_r | \psi \rangle
  $$
  These are the one- and two-electron **reduced density matrices**. The
  energy is linear in them, and they are far smaller than $\psi$.

## The methods in this language

Let $i, j$ label orbitals that are occupied in a reference determinant, and
$a, b$ orbitals that are empty ("virtual").

- **Hartree–Fock.** The state is one determinant,
  $|\Phi_0\rangle = \prod_{i} a_i^\dagger |0\rangle$. Changing the orbitals is
  a unitary rotation $e^{\hat{\kappa}}|\Phi_0\rangle$ with
  $\hat{\kappa} = \sum_{ai} \kappa_{ai}\,(a_a^\dagger a_i - a_i^\dagger a_a)$,
  and HF minimizes the energy over $\kappa$.
- **Excitations.** $a_a^\dagger a_i$ moves an electron from an occupied to an
  empty orbital (a *single excitation*). $a_a^\dagger a_b^\dagger a_j a_i$
  moves two (a *double excitation*).
- **Configuration interaction.** A linear combination:
  $$
  |\psi\rangle = \Big(c_0 + \sum_{ia} c_i^a\, a_a^\dagger a_i + \frac{1}{4}\sum_{ijab} c_{ij}^{ab}\, a_a^\dagger a_b^\dagger a_j a_i + \dots\Big)|\Phi_0\rangle
  $$
- **Coupled cluster.** The same operators in an exponential:
  $$
  |\psi\rangle = e^{\hat{T}}|\Phi_0\rangle, \qquad
  \hat{T} = \sum_{ia} t_i^a\, a_a^\dagger a_i + \frac{1}{4}\sum_{ijab} t_{ij}^{ab}\, a_a^\dagger a_b^\dagger a_j a_i
  $$
  The amplitudes solve
  $\langle \Phi_{ij}^{ab} | e^{-\hat{T}} \hat{H} e^{\hat{T}} | \Phi_0 \rangle = 0$.
  Because $\hat{H}$ has at most four operators per term, the commutator
  expansion of $e^{-\hat{T}} \hat{H} e^{\hat{T}}$ stops after four nested
  commutators, so the equations are polynomials of degree four in the
  amplitudes.
- **Perturbation theory (MP2).** Split $\hat{H}$ into
  $\hat{F} = \sum_p \varepsilon_p\, a_p^\dagger a_p$, which is diagonal on
  determinants, and a remainder treated as the perturbation.
- **DMRG** treats each orbital as a site of a chain, with the occupation
  numbers as the local state.
- **Quantum computing.** Fock space for $K$ spin orbitals has dimension
  $2^K$, the same as $K$ qubits, and occupation numbers map to qubit states.
  The *Jordan–Wigner transformation* writes the operators as
  $$
  a_p = \Big(\prod_{q<p} Z_q\Big)\,\frac{X_p + iY_p}{2}
  $$
  with Pauli matrices $X, Y, Z$. The product of $Z$'s is the same sign factor
  as in the definition of $a_p^\dagger$ above.

Kohn–Sham DFT is the exception. It works with orbitals and the density
directly and has little use for this formalism.

## Two refinements

- **The Fermi vacuum.** Correlated methods use the HF determinant
  $|\Phi_0\rangle$ as the reference instead of the empty vacuum. Removing an
  electron from an occupied orbital then counts as creating a *hole*.
  Operators are reordered relative to $|\Phi_0\rangle$ (*normal ordering*),
  which splits $\hat{H}$ into the HF energy, the Fock operator and a
  remainder that describes correlation.
- **Spin-free operators.** $\hat{H}$ contains no spin, so one can sum over
  spin and use $\hat{E}_{pq} = \sum_{\sigma} a_{p\sigma}^\dagger a_{q\sigma}$,
  with $p, q$ now spatial orbitals. These satisfy
  $[\hat{E}_{pq}, \hat{E}_{rs}] = \delta_{qr}\hat{E}_{ps} - \delta_{ps}\hat{E}_{rq}$,
  the commutation relations of the generators of the unitary group, which
  gives efficient ways to build states of definite total spin.

## Where the name comes from

Without choosing a basis, one can define operators that create an electron at
a point, $\hat{\psi}^\dagger(\mathbf{x}) = \sum_p \phi_p^*(\mathbf{x})\,a_p^\dagger$.
The Hamiltonian is then

$$
\hat{H} = \int \hat{\psi}^\dagger(\mathbf{x})\,\hat{h}\,\hat{\psi}(\mathbf{x})\,d\mathbf{x}
+ \frac{1}{2}\iint \hat{\psi}^\dagger(\mathbf{x}_1)\,\hat{\psi}^\dagger(\mathbf{x}_2)\,\frac{1}{r_{12}}\,\hat{\psi}(\mathbf{x}_2)\,\hat{\psi}(\mathbf{x}_1)\,d\mathbf{x}_1\,d\mathbf{x}_2
$$

The one-electron part looks like the energy expression
$\int \psi^* \hat{h} \psi$ for a one-electron wavefunction, with the
wavefunction replaced by an operator, as if the wavefunction had itself been
quantized. Hence "second" quantization. In quantum field theory that reading
is meaningful. In quantum chemistry it is the same $N$-electron Schrödinger
equation in a better notation.

## Summary

| First quantization | Second quantization |
|---|---|
| antisymmetric function $\psi(\mathbf{x}_1, \dots, \mathbf{x}_N)$ | vector in Fock space |
| Slater determinant | $a_{p_1}^\dagger \cdots a_{p_N}^\dagger \lvert 0 \rangle$, or a bit string |
| antisymmetry imposed on $\psi$ | anticommutation of the operators |
| operators are sums over electrons | operators are sums over orbitals, with integrals as coefficients |
| $N$ is fixed in the notation | $N$ is the eigenvalue of $\hat{N}$ |
