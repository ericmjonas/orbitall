# ChatGPT: Second quantization

*ChatGPT's answer to [this question](index.md). Model `gpt-6.2-sol`, asked on 2026-12-01 with `prompt.txt` as it is. It took 49 s to answer (120 input and 2393 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## What second quantization is

In electronic structure theory, **second quantization is a way to represent antisymmetric many-electron wavefunctions and the operators that act on them**. Instead of writing a wavefunction as a function of electron coordinates, one chooses a set of one-electron orbitals and describes the state in terms of which orbitals are occupied. Creation and annihilation operators change those occupations, with signs that enforce fermionic antisymmetry.

The name can be misleading: no additional physical quantization is needed. For a fixed number of electrons and a fixed orbital basis, the coordinate and occupation-number descriptions are mathematically equivalent. The difference is that in the coordinate description, antisymmetry is a property imposed on the wavefunction; in second quantization, it is built into the operator algebra.

## From wavefunctions to Slater determinants

Let $\{\chi_p\}_{p=1}^M$ be an orthonormal basis of **spin orbitals**, functions of a spatial coordinate and a spin variable, collectively denoted by $x$. The $N$-electron space in this basis is the exterior power $\bigwedge^N \mathbb C^M$. Second quantization embeds it in the fermionic Fock space

$$
\mathcal F = \bigoplus_{n=0}^M \bigwedge^n \mathbb C^M.
$$

The creation operator $a_p^\dagger$ adds an electron in spin orbital $p$, and its adjoint $a_p$ removes one. They satisfy the canonical anticommutation relations

$$
\{a_p,a_q^\dagger\}=\delta_{pq}I,\qquad
\{a_p,a_q\}=\{a_p^\dagger,a_q^\dagger\}=0.
$$

In particular, $(a_p^\dagger)^2=0$: a spin orbital cannot be occupied twice. With $|0\rangle$ the vacuum and $p_1<\cdots<p_N$, the occupation state

$$
|p_1\cdots p_N\rangle
= a_{p_1}^\dagger\cdots a_{p_N}^\dagger|0\rangle
$$

is exactly the normalized Slater determinant whose coordinate wavefunction is

$$
\Phi_{p_1\cdots p_N}(x_1,\ldots,x_N)
= \frac{1}{\sqrt{N!}}\det[\chi_{p_j}(x_i)]_{i,j=1}^N.
$$

Swapping two creation operators changes the sign, just as swapping two columns of the determinant does. Equivalently, one can store a determinant as a bit string $(n_1,\ldots,n_M)$. When creation or annihilation at orbital $p$ is allowed, its sign is $(-1)^{\sum_{q<p}n_q}$, the sign picked up by passing the operator through the occupied orbitals that precede $p$.

A general $N$-electron wavefunction is a linear combination of determinants,

$$
|\Psi\rangle = \sum_{\substack{I\subseteq\{1,\ldots,M\}\\|I|=N}} C_I|\Phi_I\rangle.
$$

Thus an occupation bit string describes a **basis state**, not a general quantum state. And although individual creation and annihilation operators connect different electron-number sectors, the usual electronic Hamiltonian preserves $N$. Fock space is useful even when the calculation stays entirely in one sector.

## The electronic Hamiltonian

For fixed nuclei, the nonrelativistic molecular Hamiltonian in atomic units is

$$
\hat H = E_{\mathrm{nn}}+\sum_{i=1}^N h(i)
+\sum_{i<j}\frac{1}{|\mathbf r_i-\mathbf r_j|},
\qquad
h(i)=-\frac12\nabla_i^2-\sum_A\frac{Z_A}{|\mathbf r_i-\mathbf R_A|},
$$

where $E_{\mathrm{nn}}$ is the constant nuclear repulsion energy. In an orthonormal spin-orbital basis, define

$$
h_{pq}=\int \chi_p^*(x)h\chi_q(x)\,dx,
$$

$$
v_{pqrs}=
\iint \chi_p^*(x_1)\chi_q^*(x_2)
\frac{1}{|\mathbf r_1-\mathbf r_2|}
\chi_r(x_1)\chi_s(x_2)\,dx_1\,dx_2,
\qquad
\langle pq\Vert rs\rangle=v_{pqrs}-v_{pqsr}.
$$

Integration over $x$ includes a sum over spin. With this index convention, the Hamiltonian projected into the orbital basis is

$$
\boxed{
\hat H =
E_{\mathrm{nn}}I
+\sum_{pq}h_{pq}a_p^\dagger a_q
+\frac14\sum_{pqrs}\langle pq\Vert rs\rangle
a_p^\dagger a_q^\dagger a_s a_r.
}
$$

With the unantisymmetrized integrals $v_{pqrs}$, the two-body prefactor is $1/2$ instead of $1/4$. The one-body term removes an electron from $q$ and places it in $p$; the two-body term removes electrons from $r,s$ and places them in $p,q$. These are statements about orbital occupations, not about tracking labeled electrons.

## Why the field uses it

The main advantage is that **the algebra exposes the structure of the many-electron problem**. A one-body operator can change at most one occupied orbital in a determinant, and a two-body operator can change at most two. Consequently, Hamiltonian matrix elements vanish between determinants that differ by more than two orbital substitutions. This is the selection rule behind the Slater–Condon rules; anticommutation supplies the remaining signs and exchange terms.

The same operator language also makes it easy to express approximations relative to a reference determinant, organize terms by excitation rank, and evaluate matrix elements by algebraic contractions rather than by expanding determinants in electron coordinates. It does **not** remove the combinatorial difficulty: the full $N$-electron space still has dimension $\binom{M}{N}$. Much of electronic structure theory is about exploiting the Hamiltonian's structure without storing a vector in that full space.

## What common methods look like

Below, $i,j$ label occupied spin orbitals of a reference determinant $|\Phi_0\rangle$, and $a,b$ label unoccupied, or *virtual*, spin orbitals. A single excitation is $a_a^\dagger a_i|\Phi_0\rangle$; a double excitation is $a_a^\dagger a_b^\dagger a_j a_i|\Phi_0\rangle$.

**Hartree–Fock (HF)** restricts the wavefunction to one determinant and varies its occupied orbital subspace to minimize the energy. The determinant expectation value is

$$
E_{\mathrm{HF}}
=E_{\mathrm{nn}}+\sum_i h_{ii}
+\frac12\sum_{ij}\langle ij\Vert ij\rangle.
$$

The minimization yields self-consistent equations involving the Fock matrix $f_{pq}=h_{pq}+\sum_i\langle pi\Vert qi\rangle$. The direct and exchange contributions are both contained in the antisymmetrized integrals. HF optimizes the determinant itself; it does not optimize a linear combination of determinants.

**Configuration interaction (CI)** uses a linear expansion in determinants built from a chosen orbital basis. In operator notation,

$$
|\Psi_{\mathrm{CI}}\rangle=(c_0+C_1+C_2+\cdots)|\Phi_0\rangle,
$$

where $C_k$ is a linear combination of $k$-fold excitation operators. CISD retains the reference, singles, and doubles and diagonalizes the Hamiltonian in that subspace. Full CI retains every determinant, giving the exact eigenstates of the Hamiltonian *within the chosen finite orbital basis*.

**Møller–Plesset perturbation theory (MP)** uses the HF Fock operator to define an unperturbed problem and treats the remaining interaction perturbatively. For a canonical HF reference with orbital energies $\varepsilon_p$, the second-order correction is

$$
E_{\mathrm{MP2}}^{(2)}
=\frac14\sum_{ijab}
\frac{|\langle ab\Vert ij\rangle|^2}
{\varepsilon_i+\varepsilon_j-\varepsilon_a-\varepsilon_b}.
$$

Only double excitations contribute: the Hamiltonian does not connect the reference directly to higher excitations, and stationarity of the HF determinant makes its Hamiltonian couplings to singles vanish.

**Coupled cluster (CC)** uses an exponential rather than a linear excitation expansion:

$$
|\Psi_{\mathrm{CC}}\rangle=e^T|\Phi_0\rangle,\qquad
T=T_1+T_2+\cdots,
$$

$$
T_1=\sum_{ia}t_i^a a_a^\dagger a_i,\qquad
T_2=\frac14\sum_{ijab}t_{ij}^{ab}a_a^\dagger a_b^\dagger a_j a_i.
$$

CCSD truncates $T$ at singles and doubles, but does not truncate the wavefunction at doubles: for example, $T_2^2/2$ generates products of two double excitations. The amplitudes are determined by projecting the similarity-transformed Hamiltonian:

$$
\langle\Phi_\mu|e^{-T}\hat H e^T|\Phi_0\rangle=0
\quad\text{for each retained single or double excitation } \mu.
$$

The energy is the reference projection $\langle\Phi_0|e^{-T}\hat H e^T|\Phi_0\rangle$. Unlike CI diagonalization, these projected equations are not a variational minimization of the wavefunction's energy.

**Kohn–Sham density functional theory (DFT)** is different in kind. Its auxiliary noninteracting system has a one-body operator of the form $\sum_{pq} f^{\mathrm{KS}}_{pq}[\rho]a_p^\dagger a_q$, and its occupied orbitals determine the density $\rho$. But its determinant is not an approximation to the interacting wavefunction in the same sense as an HF or CI wavefunction. The ground-state energy is computed from a density functional, with exchange and correlation represented by an exchange–correlation functional rather than by explicit determinant excitations.

In short, second quantization supplies the common language, not the approximation. HF restricts the state to one optimized determinant; CI uses a linear determinant expansion; MP organizes corrections by perturbation order; and CC uses an exponential excitation expansion. The same creation and annihilation operators make those differences explicit.
