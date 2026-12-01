# Gemini (gemini-4-carbon): Second quantization

*Gemini (gemini-4-carbon)'s answer to [this question](index.md). Model `gemini-4-carbon`, asked on 2026-12-01 with `prompt.txt` as it is. It took 2 min 20 s to answer (144 input and 5866 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

In electronic structure theory, "second quantization" is something of a historical misnomer. Unlike in quantum field theory, no new physical fields are being quantized. For an applied mathematician, second quantization in quantum chemistry is best understood as **the algebraic reformulation of Galerkin-projected many-electron quantum mechanics in the language of exterior algebras and Fock spaces**.

Rather than representing an $N$-electron state as an antisymmetric function of $N$ spatial-spin coordinates (known as *first quantization*), second quantization lifts the problem from a fixed-$N$ Hilbert space to a direct sum of antisymmetric tensor spaces across all particle numbers, shifting the mathematical burden from multivariate integration and permutation combinatorics to non-commutative operator algebra.

---

## From Wavefunctions to Fock Space

Let $\mathcal{H}_1 = L^2(\mathbb{R}^3 \times \{\uparrow, \downarrow\})$ denote the single-electron Hilbert space, where a coordinate $\mathbf{x} = (\mathbf{r}, \sigma)$ bundles spatial position $\mathbf{r} \in \mathbb{R}^3$ and discrete spin $\sigma \in \{\uparrow, \downarrow\}$, equipped with the standard inner product $\langle f | g \rangle = \sum_\sigma \int_{\mathbb{R}^3} f^*(\mathbf{r}, \sigma) g(\mathbf{r}, \sigma)\, d\mathbf{r}$.

By the Pauli exclusion principle, electrons are fermions: a physical $N$-electron wavefunction $\Psi(\mathbf{x}_1, \dots, \mathbf{x}_N)$ must change sign under the exchange of any two coordinates. Consequently, the $N$-electron Hilbert space is not the full tensor product $\mathcal{H}_1^{\otimes N}$, but its antisymmetric subspace—the $N$-th exterior power:
$$\mathcal{H}_N = \bigwedge^N \mathcal{H}_1 \subset L^2\big((\mathbb{R}^3 \times \{\uparrow, \downarrow\})^N\big).$$

In computational practice, we introduce a finite orthonormal basis $\{\phi_p\}_{p=1}^M \subset \mathcal{H}_1$ of *spin-orbitals*, spanning a subspace $\mathcal{V} \subset \mathcal{H}_1$ of dimension $M > N$. Projecting onto this basis induces an $\binom{M}{N}$-dimensional $N$-electron space $\bigwedge^N \mathcal{V}$, spanned by normalized wedge products of spin-orbitals. In coordinate representation, these basis elements are **Slater determinants**:
$$\Phi_{p_1 \dots p_N}(\mathbf{x}_1, \dots, \mathbf{x}_N) = (\phi_{p_1} \wedge \dots \wedge \phi_{p_N})(\mathbf{x}_1, \dots, \mathbf{x}_N) = \frac{1}{\sqrt{N!}} \det \begin{bmatrix} \phi_{p_1}(\mathbf{x}_1) & \cdots & \phi_{p_N}(\mathbf{x}_1) \\ \vdots & \ddots & \vdots \\ \phi_{p_1}(\mathbf{x}_N) & \cdots & \phi_{p_N}(\mathbf{x}_N) \end{bmatrix},$$
indexed by strictly ordered tuples $1 \le p_1 < p_2 < \dots < p_N \le M$.

Second quantization embeds $\bigwedge^N \mathcal{V}$ into the **fermionic Fock space** $\mathcal{F}(\mathcal{V})$, defined as the full exterior algebra over $\mathcal{V}$:
$$\mathcal{F}(\mathcal{V}) = \bigoplus_{N=0}^M \bigwedge^N \mathcal{V} \cong \mathbb{C}^{2^M},$$
where $\bigwedge^0 \mathcal{V} \cong \mathbb{C}$ is spanned by a unit-norm reference vector $|0\rangle$ called the *true vacuum* (the state with zero electrons). 

Because a canonical ordering $1, \dots, M$ of the spin-orbitals has been fixed, every basis determinant $\phi_{p_1} \wedge \dots \wedge \phi_{p_N}$ is uniquely identified by specifying which of the $M$ spin-orbitals are present. This yields the **occupation number representation**:
$$|n_1, n_2, \dots, n_M\rangle \in \mathcal{F}(\mathcal{V}), \qquad n_p \in \{0, 1\},$$
where $n_p = 1$ if $\phi_p$ appears in the wedge product and $0$ otherwise, with total electron count $N = \sum_{p=1}^M n_p$. These $2^M$ *occupation number vectors* (ONVs) form an orthonormal basis for $\mathcal{F}(\mathcal{V})$.

---

## Creation and Annihilation Operators

To navigate between sectors of $\mathcal{F}(\mathcal{V})$, we define linear operators $a_p^\dagger, a_p : \mathcal{F}(\mathcal{V}) \to \mathcal{F}(\mathcal{V})$ for each $p \in \{1, \dots, M\}$. Geometrically:

1. The **creation operator** $a_p^\dagger : \bigwedge^N \mathcal{V} \to \bigwedge^{N+1} \mathcal{V}$ is the exterior (wedge) product with $\phi_p$: $a_p^\dagger |\Psi\rangle = \phi_p \wedge |\Psi\rangle$.
2. The **annihilation operator** $a_p : \bigwedge^N \mathcal{V} \to \bigwedge^{N-1} \mathcal{V}$ is its Hermitian adjoint—geometrically, the interior product (contraction) $\iota_{\phi_p}$ dual to $\phi_p \wedge (\cdot)$.

On an occupation number vector, their action is explicitly:
$$a_p^\dagger |n_1, \dots, n_p, \dots, n_M\rangle = (1 - n_p)(-1)^{\sum_{k=1}^{p-1} n_k} |n_1, \dots, 1_p, \dots, n_M\rangle,$$
$$a_p |n_1, \dots, n_p, \dots, n_M\rangle = n_p (-1)^{\sum_{k=1}^{p-1} n_k} |n_1, \dots, 0_p, \dots, n_M\rangle.$$
The sign factor $(-1)^{\sum_{k < p} n_k}$ keeps track of the permutations required to move $\phi_p$ from the front of the wedge product into its canonical position $p$. Notice that trying to create an electron in an already occupied orbital ($n_p = 1$) or annihilate one from an empty orbital ($n_p = 0$) yields zero.

From these definitions, one immediately verifies the **canonical anticommutation relations (CAR)**:
$$\{a_p, a_q^\dagger\} = \delta_{pq} I, \qquad \{a_p, a_q\} = 0, \qquad \{a_p^\dagger, a_q^\dagger\} = 0,$$
where $\{A, B\} = AB + BA$ is the anticommutator. Any Slater determinant can now be written purely algebraically by acting on the vacuum:
$$|\Phi_{p_1 \dots p_N}\rangle = a_{p_1}^\dagger a_{p_2}^\dagger \cdots a_{p_N}^\dagger |0\rangle.$$
Antisymmetry is baked directly into the algebra: swapping two indices flips the sign because $a_p^\dagger a_q^\dagger = -a_q^\dagger a_p^\dagger$, and repeating an index vanishes because $(a_p^\dagger)^2 = 0$. Furthermore, the Hermitian operator $\hat{n}_p = a_p^\dagger a_p$ measures orbital occupancy ($\hat{n}_p |\mathbf{n}\rangle = n_p |\mathbf{n}\rangle$), and $\hat{N} = \sum_{p=1}^M a_p^\dagger a_p$ is the total particle-number operator.

---

## Why Electronic Structure Theory Uses Second Quantization

In principle, every calculation in a finite basis could be carried out in first quantization using $\mathbb{R}^{3N}$ integrals over determinants. Quantum chemistry strongly prefers second quantization for four main reasons:

1. **Elimination of combinatorial permutation bookkeeping.** Evaluating matrix elements $\langle \Phi_I | \hat{O} | \Phi_J \rangle$ in first quantization requires summing over $N!$ coordinate permutations to derive the *Slater–Condon rules*. In second quantization, any matrix element reduces to a vacuum expectation value $\langle 0 | a_{p_N} \cdots a_{p_1} \hat{O} a_{q_1}^\dagger \cdots a_{q_N}^\dagger | 0 \rangle$, which can be evaluated mechanically—and even by symbolic computer algebra—using the anticommutation relations and **Wick's theorem**.
2. **Independence of operator representation from $N$.** In first quantization, the Hamiltonian for a neutral molecule ($N$ electrons) and its anion ($N+1$ electrons) are differential operators on completely different spaces. In second quantization, a single operator on $\mathcal{F}(\mathcal{V})$ describes *all* $N$-sectors simultaneously. This makes ionization, electron attachment, and thermodynamic scaling ($N \to \infty$, known in chemistry as *size-extensivity*) transparent.
3. **Separation of analytical integration from linear algebra.** All spatial calculus is isolated into precomputing finite-dimensional tensors of one- and two-electron integrals ($O(M^2)$ and $O(M^4)$ floats). Once those tensors are assembled, solving the Schrödinger equation becomes pure tensor algebra and discrete operator theory.
4. **Clean parametrization of Lie groups and manifolds.** Unitary basis changes in $\mathcal{V}$ lift naturally to Fock space via exponentials of anti-Hermitian one-body operators: if $\tilde{\phi}_p = \sum_q \phi_q U_{qp}$ with $U = e^\kappa$ ($\kappa^\dagger = -\kappa$), then the transformed state in Fock space is simply $\exp\big(\sum_{pq} \kappa_{pq} a_p^\dagger a_q\big)|\Psi\rangle$.

---

## The Electronic Hamiltonian

Under the Born–Oppenheimer approximation, the $K$ atomic nuclei (with charges $Z_A$ at fixed positions $\mathbf{R}_A \in \mathbb{R}^3$) are treated as classical point charges. In atomic units ($\hbar = m_e = e = 4\pi\varepsilon_0 = 1$), the first-quantized $N$-electron Hamiltonian is
$$H_{\text{1st}} = \sum_{i=1}^N \underbrace{\left( -\frac{1}{2} \nabla_{\mathbf{r}_i}^2 - \sum_{A=1}^K \frac{Z_A}{\|\mathbf{r}_i - \mathbf{R}_A\|} \right)}_{h(\mathbf{r}_i)} + \sum_{1 \le i < j \le N} \frac{1}{\|\mathbf{r}_i - \mathbf{r}_j\|} + E_{\text{nuc}},$$
where $E_{\text{nuc}} = \sum_{A < B} \frac{Z_A Z_B}{\|\mathbf{R}_A - \mathbf{R}_B\|}$ is a scalar constant.

When Galerkin-projected onto $\mathcal{F}(\mathcal{V})$, any symmetric $k$-body operator maps to a linear combination of products of $k$ creation and $k$ annihilation operators. Specifically, the second-quantized electronic Hamiltonian is
$$H = \sum_{p,q=1}^M h_{pq} a_p^\dagger a_q + \frac{1}{2} \sum_{p,q,r,s=1}^M g_{pqrs} a_p^\dagger a_q^\dagger a_s a_r + E_{\text{nuc}} I.$$
Here, the scalar coefficients are the **one-electron** and **two-electron integrals** over the spin-orbital basis:
$$h_{pq} = \int \phi_p^*(\mathbf{x}_1) h(\mathbf{r}_1) \phi_q(\mathbf{x}_1) \, d\mathbf{x}_1,$$
$$g_{pqrs} = \iint \frac{\phi_p^*(\mathbf{x}_1) \phi_q^*(\mathbf{x}_2) \phi_r(\mathbf{x}_1) \phi_s(\mathbf{x}_2)}{\|\mathbf{r}_1 - \mathbf{r}_2\|} \, d\mathbf{x}_1 \, d\mathbf{x}_2,$$
where $\int d\mathbf{x}$ denotes spatial integration paired with spin summation. 

*Note on index ordering:* Pay close attention to the reversed order $a_s a_r$ relative to $g_{pqrs}$ in the two-body term. Using the CAR ($a_p^\dagger a_q^\dagger a_s a_r = a_p^\dagger a_r a_q^\dagger a_s - \delta_{qr} a_p^\dagger a_s$), this normal-ordered arrangement automatically subtracts unphysical electron self-interaction ($i = j$) and ensures that the restriction of $H$ to $\bigwedge^N \mathcal{V}$ reproduces the exact Galerkin projection of $H_{\text{1st}}$ for every $N$. Also notice that $H$ commutes with $\hat{N}$ ($[H, \hat{N}] = 0$), meaning it is block-diagonal across particle-number sectors.

*(Note: In the exact limit $M \to \infty$ where $\{\phi_p\}_{p=1}^\infty$ is a complete basis for $\mathcal{H}_1$, this $H$ is unitarily equivalent to $H_{\text{1st}}$ on $\bigoplus_N \bigwedge^N \mathcal{H}_1$. In finite basis sets $M < \infty$, it is a strict variational projection; however, note that projecting a two-body operator onto $\mathcal{V}$ and writing it in second quantization is equivalent to projecting directly onto $\bigwedge^N \mathcal{V}$.)*

---

## Common Electronic Structure Methods in Second Quantization

To solve the eigenvalue problem $H |\Psi\rangle = E |\Psi\rangle$ inside the $N$-electron sector $\bigwedge^N \mathcal{V}$, most methods begin by selecting a reference Slater determinant $|\Phi_0\rangle$ (a "Fermi vacuum") and partitioning the $M$ spin-orbitals into two sets:

* **Occupied orbitals** (indexed by $i, j, k, l$): the $N$ orbitals with $n_i = 1$ in $|\Phi_0\rangle$.
* **Virtual / unoccupied orbitals** (indexed by $a, b, c, d$): the $M - N$ orbitals with $n_a = 0$ in $|\Phi_0\rangle$.
* **General orbitals** (indexed by $p, q, r, s$): any of the $M$ orbitals.

Acting with $a_a^\dagger a_i$ on $|\Phi_0\rangle$ annihilates an electron in occupied orbital $i$ and creates one in virtual orbital $a$, producing a *singly excited* determinant $|\Phi_i^a\rangle$. Similarly, $a_a^\dagger a_b^\dagger a_j a_i |\Phi_0\rangle$ produces a *doubly excited* determinant $|\Phi_{ij}^{ab}\rangle$, and so on. Every basis determinant in $\bigwedge^N \mathcal{V}$ is reachable from $|\Phi_0\rangle$ by applying an excitation string of degree at most $N$.

### 1. Hartree–Fock (HF): Grassmannian Optimization

Hartree–Fock seeks the single Slater determinant $|\Phi\rangle \in \bigwedge^N \mathcal{V}$ that minimizes the Rayleigh quotient $\langle \Phi | H | \Phi \rangle$. Geometrically, the set of single Slater determinants (up to global phase) is isomorphic to the Grassmannian manifold $\mathrm{Gr}(N, M)$ of $N$-dimensional subspaces of $\mathcal{V}$.

In second quantization, **Thouless's theorem** provides a local chart around $|\Phi_0\rangle$ on this Grassmannian: any determinant not orthogonal to $|\Phi_0\rangle$ (or any determinant at all, if we use a unitary parametrization) can be written via an orbital rotation:
$$|\Phi(\boldsymbol{\kappa})\rangle = e^{\hat{\kappa}} |\Phi_0\rangle, \qquad \hat{\kappa} = \sum_{a, i} \left( \kappa_{ai} a_a^\dagger a_i - \kappa_{ai}^* a_i^\dagger a_a \right).$$
Because $\hat{\kappa}^\dagger = -\hat{\kappa}$, $e^{\hat{\kappa}}$ is unitary on $\mathcal{F}(\mathcal{V})$ and rotates the underlying one-particle basis while preserving single-determinant structure. Minimizing $E(\boldsymbol{\kappa}) = \langle \Phi_0 | e^{-\hat{\kappa}} H e^{\hat{\kappa}} | \Phi_0 \rangle$ and expanding via the Baker–Campbell–Hausdorff (BCH) formula $e^{-\hat{\kappa}} H e^{\hat{\kappa}} = H + [H, \hat{\kappa}] + \frac{1}{2}[[H, \hat{\kappa}], \hat{\kappa}] + \dots$ yields the stationary gradient condition at $\boldsymbol{\kappa} = \mathbf{0}$:
$$\langle \Phi_0 | [H, a_a^\dagger a_i] | \Phi_0 \rangle = 0 \quad \forall i, a.$$
Known as **Brillouin's theorem**, this states that the optimal HF determinant has zero Hamiltonian coupling to all singly excited determinants. Evaluating the commutator algebraically reduces this stationarity condition to a nonlinear $M \times M$ generalized eigenvalue problem $F(\mathbf{C})\mathbf{C} = \mathbf{C}\boldsymbol{\varepsilon}$ for the **Fock matrix** $F_{pq} = h_{pq} + \sum_{i=1}^N (g_{piqi} - g_{piiq})$.

### 2. Configuration Interaction (CI): Linear Rayleigh–Ritz

Once the Hartree–Fock orbitals are found, we fix $|\Phi_0\rangle = |\Phi_{\text{HF}}\rangle$. **Full Configuration Interaction (FCI)** is the exact diagonalization of $H$ in the full $\binom{M}{N}$-dimensional subspace $\bigwedge^N \mathcal{V}$ via the linear expansion:
$$|\Psi_{\text{FCI}}\rangle = \left( c_0 I + \sum_{i,a} c_i^a a_a^\dagger a_i + \sum_{\substack{i<j \\ a<b}} c_{ij}^{ab} a_a^\dagger a_b^\dagger a_j a_i + \dots \right) |\Phi_0\rangle = (c_0 I + C_1 + C_2 + \dots + C_N) |\Phi_0\rangle.$$

Because $\binom{M}{N}$ grows combinatorially, practical **truncated CI** restricts the linear subspace—for instance, **CISD** (CI Singles and Doubles) retains only $(I + C_1 + C_2)|\Phi_0\rangle$ and solves the resulting $O(N^2 M^2)$-dimensional Hermitian eigenvalue problem via Davidson's algorithm (a preconditioned Krylov-subspace method).

Second quantization immediately exposes a fatal flaw in truncated CI: **lack of size-consistency**. Consider two non-interacting molecules $A$ and $B$ separated by an infinite distance, so $H = H_A + H_B$ with $[H_A, H_B] = 0$ (as their orbital sets are disjoint). The exact composite wavefunction must factorize as $|\Psi_{AB}\rangle = (I + C_1^A + C_2^A)|\Phi_0^A\rangle \otimes (I + C_1^B + C_2^B)|\Phi_0^B\rangle$. Expanding the product generates $C_2^A C_2^B$—a *quadruple* excitation on the combined system—which lies outside the CISD variational space of $AB$. Thus, $E_{\text{CISD}}(AB) > E_{\text{CISD}}(A) + E_{\text{CISD}}(B)$, leading to macroscopic errors that worsen as $N$ grows.

### 3. Coupled Cluster (CC): Nonlinear Petrov–Galerkin

Coupled Cluster resolves the size-consistency failure of truncated CI without increasing asymptotic storage cost by replacing the linear parameterization with an **exponential ansatz**:
$$|\Psi_{\text{CC}}\rangle = e^T |\Phi_0\rangle, \qquad T = T_1 + T_2 + \dots + T_k,$$
where the *cluster operators* are pure excitation operators (antisymmetrized in their indices):
$$T_1 = \sum_{i,a} t_i^a a_a^\dagger a_i, \qquad T_2 = \frac{1}{4} \sum_{i,j,a,b} t_{ij}^{ab} a_a^\dagger a_b^\dagger a_j a_i.$$
When truncated at $T = T_1 + T_2$, the method is **CCSD** (Coupled Cluster Singles and Doubles). Because $[T^A, T^B] = 0$ for disjoint subsystems, $e^{T^A + T^B} = e^{T^A} e^{T^B}$, automatically generating the disconnected quadruple excitations $\frac{1}{2} T_2^2$ and restoring exact size-extensivity.

Notice, however, that $T$ contains *only* excitation operators ($a_a^\dagger a_i$) and not their adjoint de-excitation operators ($a_i^\dagger a_a$). Consequently, $T^\dagger \neq -T$, so $e^T$ is **not unitary**, and minimizing the variational Rayleigh quotient $\frac{\langle \Phi_0 | e^{T^\dagger} H e^T | \Phi_0 \rangle}{\langle \Phi_0 | e^{T^\dagger} e^T | \Phi_0 \rangle}$ is intractable because the series for $e^{T^\dagger} H e^T$ does not terminate before degree $N$.

Instead, CC applies a **Petrov–Galerkin** projection to the similarity-transformed Schrödinger equation $e^{-T} H e^T |\Phi_0\rangle = E |\Phi_0\rangle$:
$$E_{\text{CC}} = \langle \Phi_0 | e^{-T} H e^T | \Phi_0 \rangle,$$
$$\langle \Phi_\mu | e^{-T} H e^T | \Phi_0 \rangle = 0 \quad \forall |\Phi_\mu\rangle \in \{ |\Phi_i^a\rangle, |\Phi_{ij}^{ab}\rangle \}.$$

Here, second quantization delivers a remarkable algebraic simplification. Consider the BCH expansion of the non-Hermitian similarity-transformed Hamiltonian $\bar{H} = e^{-T} H e^T$:
$$e^{-T} H e^T = H + [H, T] + \frac{1}{2!}[[H, T], T] + \frac{1}{3!}[[[H, T], T], T] + \frac{1}{4!}[[[[H, T], T], T], T].$$
This infinite series **terminates exactly at the fourth nested commutator**, regardless of $N$ or $M$. Why? Every excitation operator in $T$ commutes with every other ($[a_a^\dagger a_i, a_b^\dagger a_j] = 0$), so non-zero commutators in $[H, T]$ can only arise by contracting creation/annihilation operators in $T$ against the general operators $a_p^\dagger, a_q$ inside $H$. Since $H$ is at most a two-body operator (containing at most four general Fermion operators), four nested commutators exhaust all possible contractions; the fifth commutator vanishes identically. Thus, the CCSD residual equations reduce to a closed system of quartic polynomial equations in the amplitudes $\{t_i^a, t_{ij}^{ab}\}$, solvable in $O(N^2 M^4)$ operations per Newton/quasi-Newton iteration.

### 4. Reduced Density Matrices (RDMs): Convex Relaxation

Finally, second quantization reveals why wavefunctions contain vastly more information than needed to compute energies. Taking the expectation value of $H$ for *any* normalized $N$-electron state $|\Psi\rangle$ yields:
$$\langle \Psi | H | \Psi \rangle = \sum_{p,q=1}^M h_{pq} \gamma_{pq} + \frac{1}{2} \sum_{p,q,r,s=1}^M g_{pqrs} \Gamma_{pqrs} + E_{\text{nuc}},$$
where $\gamma_{pq} = \langle \Psi | a_p^\dagger a_q | \Psi \rangle$ is the **one-body reduced density matrix (1-RDM)** and $\Gamma_{pqrs} = \langle \Psi | a_p^\dagger a_q^\dagger a_s a_r | \Psi \rangle$ is the **two-body reduced density matrix (2-RDM)**.

The energy is purely a linear functional of an $M^2 \times M^2$ matrix $\Gamma$. One might therefore try to bypass the $\binom{M}{N}$-dimensional wavefunction altogether and minimize this linear functional directly over $\Gamma$. The catch—known as the **$N$-representability problem**—is characterizing the convex hull of 2-RDMs that actually correspond to valid antisymmetric $N$-electron density operators. Necessary positivity constraints take the form of linear matrix inequalities on expectation values of positive operators in Fock space (such as $\langle \Psi | A^\dagger A | \Psi \rangle \ge 0$ and $\langle \Psi | A A^\dagger | \Psi \rangle \ge 0$ for two-body operators $A$), turning variational lower-bound electronic structure theory into large-scale semidefinite programming.
