# ChatGPT (gpt-6.2-astra): Second quantization

*ChatGPT (gpt-6.2-astra)'s answer to [this question](index.md). Model `gpt-6.2-astra`, asked on 2026-12-01 with `prompt.txt` as it is. It took 51 s to answer (120 input and 2331 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## The basic idea

Second quantization is a way to represent many-electron states and operators in terms of **which one-electron orbitals are occupied**, rather than **which coordinates are assigned to each electron**. It does not quantize anything a second time, and it is not an approximation. At fixed electron number, it is a different language for the same antisymmetric wavefunctions.

Let $\mathcal H$ be the one-electron Hilbert space, including spin. The space for $N$ identical electrons is its antisymmetric tensor power, $\bigwedge^N\mathcal H$. Second quantization uses the larger **fermionic Fock space**
$$
\mathcal F(\mathcal H)=\bigoplus_{N\geq 0}\bigwedge^N\mathcal H.
$$
The zero-electron sector is spanned by the vacuum $|0\rangle$. The advantage of the direct sum is algebraic: adding or removing one electron is a well-defined map between sectors. The ordinary electronic Hamiltonian adds and removes electrons in balanced pairs, so it preserves each $N$-electron sector. Using Fock space does not require assuming that the molecule's electron number fluctuates.

## Orbitals, determinants, and wavefunctions

Choose an ordered orthonormal basis of spin orbitals $\{\chi_p\}$. A spin orbital is a function of $x=(\mathbf r,\sigma)$, the spatial and spin coordinates of one electron. The **creation operator** $a_p^\dagger$ acts by exterior multiplication with $\chi_p$; the **annihilation operator** $a_p$ is its adjoint. They satisfy the canonical anticommutation relations
$$
\{a_p,a_q^\dagger\}=\delta_{pq},\qquad
\{a_p,a_q\}=\{a_p^\dagger,a_q^\dagger\}=0,
\qquad \{A,B\}=AB+BA.
$$
Two consequences encode the essential fermionic physics: $(a_p^\dagger)^2=0$, so a spin orbital cannot be occupied twice, and exchanging two creation operators changes the sign of the state.

For $i_1<\cdots<i_N$, the state
$$
|I\rangle=a_{i_1}^\dagger\cdots a_{i_N}^\dagger|0\rangle
$$
is exactly the normalized Slater determinant whose coordinate wavefunction is
$$
\langle x_1,\ldots,x_N|I\rangle
=\frac{1}{\sqrt{N!}}\det[\chi_{i_k}(x_j)]_{j,k=1}^N.
$$
Thus a determinant, an exterior-product basis vector, and an occupation vector $|n_1,n_2,\ldots\rangle$ with $n_p\in\{0,1\}$ are three descriptions of the same state, given an orbital ordering. In the occupation description, $a_p^\dagger$ changes $n_p=0$ to $1$ with sign $(-1)^{\sum_{q<p}n_q}$, and gives zero if $n_p=1$. The sign is precisely the one needed to restore the chosen ordering.

A general pure $N$-electron state is **not** necessarily one occupation vector. It is a superposition
$$
|\Psi\rangle=\sum_{I:\,|I|=N} C_I |I\rangle,\qquad
\Psi(x_1,\ldots,x_N)=\sum_I C_I \langle x_1,\ldots,x_N|I\rangle.
$$
These are the same wavefunction. With $M$ spin orbitals the sum has $\binom{M}{N}$ possible terms. Restricting the orbital basis or the determinant expansion can be an approximation; translating the expansion into second quantization is not.

## The electronic Hamiltonian

For fixed nuclei, in atomic units, the nonrelativistic electronic Hamiltonian in coordinates is
$$
H_{\rm el}=\sum_{i=1}^N h(i)+\sum_{i<j}\frac{1}{r_{ij}},
\qquad
h(i)=-\frac12\nabla_i^2-\sum_A\frac{Z_A}{|\mathbf r_i-\mathbf R_A|}.
$$
Here $i,j$ label electron coordinates. In the orbital representation it is
$$
H_{\rm el}
=\sum_{pq} h_{pq}\,a_p^\dagger a_q
+\frac14\sum_{pqrs}\langle pq\Vert rs\rangle\,
a_p^\dagger a_q^\dagger a_s a_r,
$$
where $p,q,r,s$ now label **spin orbitals**, not electrons. The integral convention is
$$
\begin{aligned}
h_{pq}&=\langle\chi_p|h|\chi_q\rangle,\\
\langle pq|rs\rangle
&=\int dx_1\,dx_2\,
\chi_p^*(x_1)\chi_q^*(x_2)\frac{1}{r_{12}}
\chi_r(x_1)\chi_s(x_2),\\
\langle pq\Vert rs\rangle&=\langle pq|rs\rangle-\langle pq|sr\rangle.
\end{aligned}
$$
Integration over $x$ includes summation over spin. The factor $1/4$ goes with **antisymmetrized** integrals and unrestricted index sums; with $\langle pq|rs\rangle$ instead, the factor is $1/2$. The nuclear repulsion is a separate scalar added to obtain the fixed-nuclei total energy.

Read each operator product from right to left. The one-body term removes an electron from $q$ and places it in $p$. The two-body term removes electrons from $r,s$ and places them in $q,p$, with the signs supplied by anticommutation. Consequently, a Hamiltonian matrix element between two determinants vanishes if reaching one from the other requires more than two orbital replacements. This is the structural content of the Slater–Condon rules and a practical reason to use the formalism: the operator tells you which matrix entries can be nonzero without ever expanding a coordinate determinant.

## How common wavefunction methods look

Choose a reference determinant $|\Phi\rangle$. Conventionally $i,j$ label its occupied spin orbitals and $a,b$ its unoccupied, or *virtual*, spin orbitals. A single and a double replacement are represented by
$$
|\Phi_i^a\rangle=a_a^\dagger a_i|\Phi\rangle,\qquad
|\Phi_{ij}^{ab}\rangle=a_a^\dagger a_b^\dagger a_j a_i|\Phi\rangle.
$$
Several methods can now be distinguished by what they optimize or approximate:

- **Hartree–Fock (HF)** optimizes the orbitals of a *single* determinant. Its electronic energy is
  $$
  E_{\rm HF}=\min_{\{\chi_i\}\ {\rm orthonormal}}
  \left[\sum_i h_{ii}+\frac12\sum_{ij}\langle ij\Vert ij\rangle\right].
  $$
  The direct and exchange contributions are already combined in the antisymmetrized integral. At a stationary HF determinant the occupied–virtual block of the Fock matrix $f_{pq}=h_{pq}+\sum_i\langle pi\Vert qi\rangle$ vanishes.

- **Configuration interaction (CI)** fixes the orbitals and optimizes a *linear combination* of determinants, solving $\sum_J\langle I|H_{\rm el}|J\rangle C_J=E C_I$. Full CI uses every determinant in the chosen $N$-electron basis and is exact within that basis. CISD keeps only the reference, singles, and doubles relative to it. Although the Hamiltonian connects determinants only one or two replacements apart, repeated connections can reach higher replacements, so CISD is generally not exact.

- **Møller–Plesset perturbation theory** expands about HF rather than diagonalizing the determinant Hamiltonian. For canonical HF spin orbitals with orbital energies $\epsilon_p$, the second-order correction is
  $$
  E_{\rm MP2}^{(2)}
  =\frac14\sum_{ijab}
  \frac{|\langle ab\Vert ij\rangle|^2}
  {\epsilon_i+\epsilon_j-\epsilon_a-\epsilon_b}.
  $$
  Only doubles appear because the HF stationarity condition eliminates reference-to-single couplings, and the two-body Hamiltonian cannot couple the reference directly to triples or higher replacements.

- **Coupled cluster (CC)** uses an *exponential* rather than a linear ansatz:
  $$
  |\Psi_{\rm CC}\rangle=e^T|\Phi\rangle,\qquad
  T_1=\sum_{ia}t_i^a a_a^\dagger a_i,\qquad
  T_2=\frac14\sum_{ijab}t_{ij}^{ab}a_a^\dagger a_b^\dagger a_j a_i.
  $$
  CCSD sets $T=T_1+T_2$. Its amplitudes solve $\langle\Phi_\mu|e^{-T}H_{\rm el}e^T|\Phi\rangle=0$ for single and double replacements $\mu$, and the energy is $\langle\Phi|e^{-T}H_{\rm el}e^T|\Phi\rangle$. Unlike CISD, CCSD includes higher replacements generated by products such as $T_2^2/2$; it does not assign those higher replacements independent amplitudes.

## Where density functional theory fits

Kohn–Sham density functional theory uses the same orbital language but is not a truncation of the interacting determinant expansion. Its basic variable is the electron density. In second quantization the density is a one-body expectation,
$$
n(\mathbf r)=\sum_{\sigma,pq}\chi_p^*(\mathbf r,\sigma)\chi_q(\mathbf r,\sigma)
\langle\Psi|a_p^\dagger a_q|\Psi\rangle.
$$
The Kohn–Sham construction seeks this density using an auxiliary noninteracting system. When that system is represented by a single determinant, its density is just the sum of occupied orbital densities. The auxiliary determinant is not asserted to be the interacting wavefunction; the exchange–correlation functional accounts for energy contributions not captured by the other terms of the Kohn–Sham energy.

The unifying benefit of second quantization is that **antisymmetry is handled once, in the operator algebra**. One can then formulate orbital optimization, determinant diagonalization, perturbation expansions, or exponential excitation ansätze using the same one- and two-electron integrals. The formalism does not remove the combinatorial size of the exact wavefunction; it makes the structure on which the approximations rely explicit.
