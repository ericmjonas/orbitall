# Gemini (gemini-4-carbon): When the Born–Oppenheimer approximation breaks down

*Gemini (gemini-4-carbon)'s answer to [this question](index.md). Model `gemini-4-carbon`, asked on 2026-12-01 with `prompt.txt` as it is. It took 4 min 6 s to answer (138 input and 4775 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## Mathematical Origin of the Breakdown

In atomic units ($\hbar = m_e = e = 1$), let $r \in \mathbb{R}^{3N_{\text{el}}}$ denote the electronic coordinates and $R \in \mathbb{R}^{3N_{\text{nuc}}}$ denote mass-weighted nuclear coordinates scaled to a reference nuclear mass $M$. Defining the dimensionless small parameter $\epsilon = \sqrt{m_e / M}$ (typically $10^{-3} \lesssim \epsilon \lesssim 2.3 \times 10^{-2}$), the full molecular Hamiltonian on $L^2(\mathbb{R}^{3N_{\text{nuc}}}) \otimes \mathcal{H}_{\text{el}}$ takes the singularly perturbed form

$$H = -\frac{\epsilon^2}{2} \Delta_R + H_{\text{el}}(R),$$

where the electronic Hamiltonian $H_{\text{el}}(R)$ is a self-adjoint operator on the antisymmetrized electronic Hilbert space $\mathcal{H}_{\text{el}}$ depending parametrically on $R$.

Assume $H_{\text{el}}(R)$ has a discrete orthonormal eigenbasis $\{\Phi_n(\cdot; R)\}_{n \ge 0}$ satisfying

$$H_{\text{el}}(R)\Phi_n(r; R) = E_n(R)\Phi_n(r; R).$$

The eigenvalues $E_n(R)$ are the **potential energy surfaces** (PESs). Because $\{\Phi_n(\cdot; R)\}$ spans $\mathcal{H}_{\text{el}}$ at each $R$, any exact solution to $i\partial_t \Psi = H\Psi$ admits the **Born–Huang expansion**

$$\Psi(r, R, t) = \sum_{n} \chi_n(R, t)\Phi_n(r; R).$$

Projecting $i\partial_t \Psi = H\Psi$ onto $\Phi_m(\cdot; R)$ transforms the scalar PDE on the product space into a coupled system of PDEs (equivalently, a Schrödinger equation on a trivializable Hermitian vector bundle over nuclear configuration space):

$$i\partial_t \boldsymbol{\chi} = \left[ -\frac{\epsilon^2}{2}(\nabla_R + \mathbf{F}(R))^2 + \mathbf{E}(R) \right] \boldsymbol{\chi},$$

where $\mathbf{E}(R) = \operatorname{diag}(E_0(R), E_1(R), \dots)$ and $\mathbf{F}_{mn}(R) = \langle \Phi_m(\cdot; R) \mid \nabla_R \Phi_n(\cdot; R) \rangle_{\mathcal{H}_{\text{el}}}$ is the skew-Hermitian **non-adiabatic coupling vector** (NACV), which acts as a Berry/Wilczek–Zee connection. Expanding the covariant Laplacian explicitly gives

$$i\partial_t \chi_m = \left( -\frac{\epsilon^2}{2}\Delta_R + E_m(R) \right)\chi_m - \frac{\epsilon^2}{2}\sum_n \left( 2\mathbf{F}_{mn}(R)\cdot \nabla_R + G_{mn}(R) \right)\chi_n,$$

with scalar second-derivative couplings $G_{mn}(R) = \langle \Phi_m \mid \Delta_R \Phi_n \rangle_{\mathcal{H}_{\text{el}}}$. The **Born–Oppenheimer (BO) approximation** truncates this system to a single electronic sheet $m$, discarding all $n \neq m$ couplings (and usually the $O(\epsilon^2)$ diagonal correction $-\frac{\epsilon^2}{2}G_{mm}(R)$ as well).

Despite $\epsilon^2 \lesssim 5 \times 10^{-4}$, this asymptotic decoupling fails through four distinct mathematical mechanisms:

### 1. Spectral Gap Closure and Singular Couplings

Differentiating $\langle \Phi_m(R) \mid H_{\text{el}}(R) \mid \Phi_n(R) \rangle_{\mathcal{H}_{\text{el}}} = 0$ for $m \neq n$ yields the off-diagonal Hellmann–Feynman identity:

$$\mathbf{F}_{mn}(R) = \frac{\langle \Phi_m(R) \mid (\nabla_R H_{\text{el}}(R)) \mid \Phi_n(R) \rangle_{\mathcal{H}_{\text{el}}}}{E_n(R) - E_m(R)} \quad (m \neq n).$$

Similarly, completeness implies $G_{mn}$ contains terms scaling as $|E_n(R) - E_m(R)|^{-2}$. In particular, for real-valued eigenstates ($\mathbf{F}_{mm} = \mathbf{0}$), the diagonal Born–Oppenheimer correction is

$$-\frac{\epsilon^2}{2}G_{mm}(R) = \frac{\epsilon^2}{2}\sum_{n \neq m} |\mathbf{F}_{mn}(R)|^2 \propto \frac{\epsilon^2}{|E_n(R) - E_m(R)|^2}.$$

Whenever two surfaces approach degeneracy ($E_n(R) - E_m(R) \to 0$) without the numerator vanishing by symmetry, $\mathbf{F}_{mn}$ develops a pole and $-\frac{\epsilon^2}{2}G_{mm}$ becomes a non-integrable inverse-square singular potential. In metals, where the discrete spectrum $\{E_n(R)\}$ collapses into a gapless continuum at the Fermi level, the denominator vanishes identically across a continuous manifold of states.

### 2. Semiclassical Scaling and High Nuclear Velocity

Even when the gap $\Delta E_{nm} = |E_n - E_m|$ is strictly positive, the coupling operator contains $\epsilon^2 \mathbf{F}_{mn} \cdot \nabla_R$, which acts on rapidly oscillating nuclear wavefunctions. For nuclei with $O(1)$ kinetic energy, WKB wavepackets take the form $\chi_n(R, t) \sim a_n(R, \epsilon t) e^{iS(R, \epsilon t)/\epsilon}$. Rescaling to the natural nuclear timescale $\tau = \epsilon t$:

* Nuclear momentum is $\nabla_R S = O(1)$, corresponding to physical nuclear velocity $\mathbf{v} = \frac{dR}{dt} = \epsilon \frac{dR}{d\tau} = O(\epsilon)$.
* The off-diagonal advection term scales as $-\epsilon^2 \mathbf{F}_{mn} \cdot \nabla_R \chi_n \sim -i\epsilon (\mathbf{F}_{mn} \cdot \nabla_R S)\chi_n = -i(\mathbf{F}_{mn} \cdot \mathbf{v})\chi_n$.

Along a classical nuclear path $R(\tau)$ in the interaction picture, electronic state amplitudes $c_m(\tau)$ satisfy

$$\frac{dc_m}{d\tau} = -\sum_{n \neq m} \left( \mathbf{F}_{mn}(R(\tau)) \cdot \frac{dR}{d\tau} \right) \exp\!\left( \frac{i}{\epsilon} \int_0^\tau (E_m - E_n)\,ds \right) c_n(\tau).$$

Notice that the prefactor $\mathbf{F}_{mn} \cdot \frac{dR}{d\tau}$ is $O(1)$, *not* $O(\epsilon^2)$! Adiabaticity survives solely via stationary phase: rapid phase oscillation at frequency $\Delta E_{mn}/\epsilon$ suppresses transitions. Near a local avoided crossing with minimum gap $\delta$ and differential slope $\alpha$, asymptotic evaluation yields the **Landau–Zener transition probability**

$$P_{\text{LZ}} = \exp\!\left( -\frac{\pi \delta^2}{2 \alpha |\mathbf{v}|} \right) = \exp\!\left( -\frac{\pi \delta^2}{2 \epsilon \alpha |dR/d\tau|} \right).$$

More generally, adiabaticity is governed by the dimensionless **Massey parameter**

$$\xi = \frac{\Delta E_{mn}}{|\mathbf{v} \cdot \mathbf{F}_{mn}|}.$$

The BO approximation holds when $\xi \gg 1$ and breaks down ($\xi \lesssim 1$, $P_{\text{LZ}} \sim O(1)$) whenever either the gap shrinks to $\delta \lesssim O(\epsilon^{1/2}) = O((m_e/M)^{1/4})$ at thermal/chemical velocities, *or* the nuclear velocity $|\mathbf{v}|$ approaches electronic velocities ($O(1)$ in atomic units).

### 3. Conical Intersections and Topological Obstructions

By the **von Neumann–Wigner theorem**, for a real symmetric (spinless, time-reversal invariant) electronic Hamiltonian, forcing two eigenvalues of a local $2 \times 2$ effective block $\begin{pmatrix} h_{11}(R) & h_{12}(R) \\ h_{12}(R) & h_{22}(R) \end{pmatrix}$ to coincide requires two independent real conditions: $h_{11}(R) - h_{22}(R) = 0$ and $h_{12}(R) = 0$.

Consequently, exact degeneracies in polyatomic molecules are not rare accidents: they form smooth submanifolds ("seams") of **codimension 2** in $\mathbb{R}^{3N_{\text{nuc}}}$. In the 2D branching plane orthogonal to the seam, $E_\pm(R)$ splits linearly in $|R - R_{\text{CI}}|$, forming a double cone—a **conical intersection** (CI). Furthermore, parallel transport of a real eigenstate $\Phi_m(\cdot; R)$ around any closed loop encircling the seam yields a nontrivial $\mathbb{Z}_2$ holonomy ($\Phi_m \mapsto -\Phi_m$, a Berry phase of $\pi$). Because the total wavefunction $\Psi(r, R)$ must be single-valued, $\chi_m(R)$ is forced to change sign around the loop (inducing nodal lines), violating standard single-surface BO dynamics even for low-energy wavepackets that never reach the intersection energy.

### 4. Nuclear Quantum Delocalization ($\epsilon$ Not Small Enough)

For light nuclei (hydrogen isotopes, muons), $\epsilon$ is large enough that nuclear de Broglie wavelengths (~0.2–0.5 Å) are comparable to the length scale over which $\Phi_m(\cdot; R)$ rearranges, invalidating localized semiclassical expansions and coupling nuclear tunneling directly to electronic reorganization.

---

## Specific Molecules, Materials, and Processes

### Photochemistry and Ultrafast Relaxation via Conical Intersections

In chemistry, electronic excitation energies are typically 2–6 eV, whereas thermal nuclear energies are ~0.025 eV. Conical intersections act as topological funnels converting electronic energy directly into nuclear kinetic energy ("internal conversion") on femtosecond ($10^{-15}\text{ s}$) timescales—orders of magnitude faster than radiative fluorescence ($10^{-9}\text{ s}$).

* **Vision (Retinal in Rhodopsin):** Photon absorption promotes the 11-*cis* retinal chromophore from its ground state ($S_0$) to its first excited state ($S_1$). Wavepackets reach an $S_1/S_0$ conical intersection along a C=C bond torsion coordinate in ~80–200 fs, completing isomerization to all-*trans* retinal with ~65% quantum efficiency.
* **Photostability of DNA and RNA:** Nucleobases (adenine, thymine, guanine, cytosine) strongly absorb mutagenic UV light. Rather than undergoing destructive bond cleavage, accessible conical intersections along ring-puckering coordinates funnel $>99\%$ of excited populations back to $S_0$ as harmless vibrational heat in $<1\text{ ps}$.
* **Prototype Small Molecules:** Torsional twisting in photoexcited **ethylene** ($\text{C}_2\text{H}_4$), photodissociation of **ozone** ($\text{O}_3$), and the ground-state **$\text{H} + \text{H}_2 \to \text{H}_2 + \text{H}$** exchange reaction, where an $D_{3h}$ equilateral-triangle conical intersection induces measurable geometric-phase interference in state-to-state reactive scattering cross-sections even at energies strictly *below* the intersection.

### Symmetry-Enforced Degeneracies (Jahn–Teller and Renner–Teller Effects)

When molecular point-group symmetry forces an electronic eigenspace to have dimension $d \ge 2$ at a symmetric geometry $R_0$, the **Jahn–Teller theorem** guarantees (for non-linear molecules) that $\nabla_R H_{\text{el}}(R_0)$ has non-zero off-diagonal elements along asymmetric vibrational modes, creating a symmetry-enforced conical intersection at $R_0$ and spontaneously distorting the equilibrium geometry.

* **Transition-Metal Complexes and Organic Radicals:** Octahedral copper(II) complexes such as $[\text{Cu}(\text{H}_2\text{O})_6]^{2+}$ (tetragonal elongation/pseudorotation), the **benzene radical cation** ($\text{C}_6\text{H}_6^+$), and **fullerene anions** ($\text{C}_{60}^{n-}$), where dynamic Jahn–Teller coupling drives high-$T_c$ superconductivity in alkali-doped fullerides ($\text{K}_3\text{C}_{60}$).
* **Linear Triatomics (Renner–Teller Effect):** Molecules like $\text{CO}_2^+$ or $\text{NH}_2$, where electronic orbital angular momentum couples to degenerate bending vibrations, splitting surfaces quadratically rather than linearly.

### Gapless Extended Systems: Metals, Graphene, and Superconductors

In crystalline solids with partially filled bands, the spectral gap at the Fermi surface is zero. Lattice vibrations (**phonons**) continuously excite low-energy electron–hole pairs.

* **BCS Superconductivity:** In conventional superconductors ($\text{Pb}$, $\text{Nb}$, $\text{MgB}_2$, and high-pressure superhydrides like $\text{LaH}_{10}$), retarded electron–phonon coupling creates an effective attractive interaction between electrons near the Fermi surface, binding them into Cooper pairs. In the strict BO limit ($\epsilon \to 0$), the critical temperature vanishes ($T_c \propto M^{-1/2} \propto \epsilon$, the **isotope effect**).
* **Doped Graphene and Carbon Nanotubes:** Near graphene's Dirac cones, optical phonon frequencies ($\hbar\omega_{\text{ph}} \approx 0.2\text{ eV}$) exceed typical nuclear relaxation rates relative to electronic Fermi-surface dynamics. Gate-tuning the Fermi level reveals sharp **Kohn anomalies** in Raman G-band frequencies that static BO density-functional perturbation theory gets qualitatively wrong because the electrons cannot relax adiabatically during a phonon oscillation.
* **Molecule–Metal Surface Scattering:** When vibrationally excited nitric oxide, $\text{NO}(v=15)$, scatters off a gold $\text{Au}(111)$ surface, it loses over 1 eV of vibrational energy in $<1\text{ ps}$ via direct non-adiabatic excitation of metallic electron–hole pairs ("electronic friction").

### Light Nuclei, PCET, and Energetic Collisions

* **Proton-Coupled Electron Transfer (PCET):** In enzymes such as **soybean lipoxygenase** and **Photosystem II**, an electron and a proton tunnel concertedly between distinct donor and acceptor sites. Because the proton ($\epsilon \approx 0.023$) tunnels across ~0.3 Å while the electronic wavefunction abruptly shifts localization, neither particle is fast relative to the other.
* **Exotic Species and High-Energy Collisions:** Positronium hydride ($\text{PsH}$, where a positron replaces a nucleus so $\epsilon = 1$), muonic molecules ($\epsilon \approx 0.07$), and keV–MeV proton–molecule collisions (radiation therapy, astrophysical plasmas) where $|\mathbf{v}| \sim O(1)$ drives massive non-adiabatic ionization.

---

## What Is Done Instead

Because solving the full $(3N_{\text{el}} + 3N_{\text{nuc}})$-dimensional linear Schrödinger PDE directly is intractable beyond 3–4 particles, modern chemical physics and condensed-matter theory rely on five classes of mathematical reformulations:

### 1. Quasi-Diabatization (Change of Gauge)

On a $d$-dimensional subspace of strongly coupled electronic states, one seeks a smooth unitary frame rotation $\widetilde{\Phi}_n(r; R) = \sum_{m=1}^d \Phi_m(r; R) U_{mn}(R)$ to eliminate the singular connection:

$$\widetilde{\mathbf{F}}(R) = U^\dagger(R)\mathbf{F}(R)U(R) + U^\dagger(R)\nabla_R U(R) \approx \mathbf{0}.$$

Geometrically, $\widetilde{\mathbf{F}} \equiv \mathbf{0}$ is solvable locally if and only if the curvature 2-form $\mathcal{F} = d\mathbf{F} + \mathbf{F}\wedge\mathbf{F}$ vanishes on the truncated $d$-dimensional subbundle. In nuclear dimensions $\ge 2$, projection onto a finite subspace generically induces non-zero curvature (**Mead–Truhlar theorem**), so *strictly* diabatic bases do not exist. Instead, **quasi-diabatic** schemes (e.g., Köppel–Domcke–Cederbaum vibronic models, Nakamura–Truhlar) remove the singular longitudinal poles near conical intersections, trading singular derivative operators $\mathbf{F}_{mn}\cdot\nabla_R$ for smooth off-diagonal potential matrix elements $W_{mn}(R) = (U^\dagger \mathbf{E} U)_{mn}$ and single-valued boundary conditions.

### 2. Tensor-Network Wavepacket Dynamics (MCTDH)

For molecules up to ~20–50 nuclear degrees of freedom on coupled quasi-diabatic surfaces, the coupled nuclear PDE is solved numerically using **Multi-Configuration Time-Dependent Hartree (MCTDH)** and its multilayer generalization (**ML-MCTDH**). Mathematically, ML-MCTDH restricts $\boldsymbol{\chi}(R, t)$ to a low-rank **hierarchical Tucker / tree tensor-network manifold** and evolves both the core tensors and 1D basis functions via the Dirac–Frenkel time-dependent variational principle, mitigating the exponential curse of dimensionality.

### 3. Adaptive Gaussian Bases and Mixed Quantum–Classical Trajectories

For larger molecules ($10^2\text{--}10^4$ degrees of freedom) where precomputing global PESs is impossible, electronic structure is evaluated "on the fly" along localized trajectories:

* **Ab Initio Multiple Spawning (AIMS):** Expands $\chi_m(R, t)$ in an adaptive linear combination of frozen coherent states (Gaussian wavepackets) moving along classical paths. Whenever a Gaussian enters a region of large $|\mathbf{v} \cdot \mathbf{F}_{mn}|$, the basis dynamically expands ("spawns" child Gaussians on state $n$), converging systematically toward exact quantum nuclear dynamics.
* **Fewest Switches Surface Hopping (FSSH):** Models the nuclear probability density via a **piecewise deterministic Markov process (PDMP)**. Classical trajectories evolve on a single active surface $-\nabla_R E_m(R)$ while integrating a coherent ODE for electronic amplitudes $c_n(t)$; trajectories jump stochastically between surfaces $m \to n$ at rates proportional to $\operatorname{Re}(\overline{c_m}c_n \mathbf{v}\cdot\mathbf{F}_{mn})/|c_m|^2$, rescaling momentum along $\mathbf{F}_{mn}$ to conserve total energy.
* **Molecular Dynamics with Electronic Friction (MDEF):** For molecules at metal surfaces, integrating out the gapless continuum of metallic electron–hole excitations under a weak-coupling Markovian closure yields a generalized Langevin equation for the nuclei, adding a state-dependent friction tensor $\Lambda(R)$ (built from $\mathbf{F}_{mn}$ near the Fermi energy) and fluctuating thermal noise to the adiabatic forces.

### 4. Exact Factorization

Rather than expanding in a sum over eigenstates, **Exact Factorization** writes the full wavefunction as a *single* product $\Psi(r, R, t) = \chi(R, t)\Phi_R(r, t)$ subject to the partial normalization gauge condition $\int |\Phi_R(r, t)|^2\,dr = 1$ for all $(R, t)$. Projecting onto the $U(1)$ fiber bundle yields exact coupled *nonlinear* PDEs featuring a unique time-dependent vector potential and a single time-dependent scalar potential energy surface—eliminating conical-intersection seams in favor of smooth dynamical steps and enabling trajectory approximations that naturally capture nuclear wavepacket decoherence.

### 5. Multicomponent Electronic Structure and Many-Body Green's Functions

* **Nuclear–Electronic Orbital (NEO) Methods:** For PCET and hydrogen tunneling, transferring protons are removed from the clamped nuclear coordinate vector $R$ and placed into the quantum subsystem alongside the electrons, solving coupled multicomponent Hartree–Fock, DFT, or coupled-cluster equations simultaneously for electrons and quantum protons.
* **Migdal–Eliashberg and Non-Adiabatic Linear Response:** In gapless crystals and superconductors, electrons and quantized phonons are treated via coupled Dyson equations for many-body Green's functions. Retaining the explicit frequency dependence $\omega$ of the electron–phonon self-energy $\Sigma(\mathbf{k}, \omega)$ captures retardation, dynamical Kohn anomalies, and superconducting pairing instabilities.
