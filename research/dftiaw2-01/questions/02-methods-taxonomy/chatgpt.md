# ChatGPT: A taxonomy of electronic structure methods

*ChatGPT's answer to [this question](index.md). Model `gpt-6.2-sol`, asked on 2026-12-01 with `prompt.txt` as it is (168 input and 1375 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## What is being solved?

In the Born–Oppenheimer approximation, the nuclei are fixed and the electronic problem is $H_{\mathrm e}\Psi_k=E_k\Psi_k$. The electron–electron interaction prevents the electrons from being solved for independently. Most methods below approximate the ground state; others target excited states, ionization energies, or response properties. For orbital-based wavefunction methods, there are two separate approximations to track: the choice of one-electron basis and the treatment of the many-electron problem within that basis.

## Mean-field and density methods

- **Hartree–Fock (HF).** Minimize the energy over single Slater determinants, the antisymmetrized products of one-electron orbitals. This gives self-consistent one-electron equations with exchange from antisymmetry, but it misses correlation beyond what a single determinant can represent. HF is often the starting point for correlated wavefunction methods.
- **Kohn–Sham density functional theory (DFT).** Use auxiliary noninteracting orbitals to reproduce the interacting ground-state density $n(\mathbf r)$. In principle the exact exchange–correlation functional gives the exact ground-state energy; in practice that functional is approximated. Semilocal functionals use the density and related local quantities, while hybrids mix in some HF-like exchange. The auxiliary determinant is not an approximation to the interacting wavefunction in the same sense as the HF determinant.

## Correlated wavefunction methods

- **Configuration interaction (CI) and full CI (FCI).** Expand $\Psi$ in Slater determinants and diagonalize the Hamiltonian in their span. FCI includes every determinant in the chosen orbital basis and is exact *within that basis*, but the dimension grows combinatorially. Truncated CI, such as CISD (single and double excitations from a reference), is variational but does not generally give additive energies for separated fragments.
- **Møller–Plesset perturbation theory (MP2, MP3, …).** Expand the energy perturbatively around the HF mean-field problem. MP2 keeps the second-order correction, which accounts for correlation through double excitations. It is relatively inexpensive, but small orbital-energy gaps can make the correction unreliable, and higher orders need not improve it.
- **Coupled cluster (CCSD, CCSD(T)).** Write $\Psi=e^T\Phi_0$, where $T$ excites electrons out of a reference determinant. CCSD retains single and double excitation operators in $T$; the exponential also generates products of those excitations. CCSD(T) adds a perturbative estimate of the effect of connected triple excitations. It is a benchmark for molecules well described by one determinant, not for cases where several determinants are comparably important.
- **Local correlation (DLPNO-CCSD(T), LNO-CCSD(T), and related methods).** Exploit the fact that much of the correlation in molecules is spatially local. DLPNO methods use localized occupied orbitals, screen weakly interacting pairs, and compress the virtual orbital space separately for each retained pair using pair natural orbitals. This makes much larger systems tractable, at the cost of additional approximations controlled by numerical thresholds.

## Strong correlation and compact many-electron representations

- **Multireference methods (CASSCF, CASPT2, NEVPT2, MRCI).** When several determinants matter at leading order, as in bond breaking or near degeneracies, a single-reference correction can fail. CASSCF performs FCI within a selected *active space* while optimizing the orbitals. CASPT2 and NEVPT2 then add correlation outside that space perturbatively; multireference CI (MRCI) instead expands and diagonalizes a CI space built from multiple reference configurations.
- **Selected CI and density matrix renormalization group (DMRG).** These make large determinant or active spaces more tractable in different ways. Selected CI adaptively retains important determinants, often estimating the omitted contributions perturbatively. DMRG represents the wavefunction as a matrix product state; its efficiency depends on how much entanglement the representation must capture for a given orbital ordering.
- **Quantum Monte Carlo (QMC).** Use stochastic sampling rather than explicit enumeration of determinants. Variational Monte Carlo estimates the energy of a trial wavefunction; diffusion Monte Carlo projects toward the ground state in imaginary time, usually with a fixed-node constraint to control the fermion sign problem. Auxiliary-field QMC instead samples a projection expressed through auxiliary fields, often with a trial-state-dependent constraint.

## Excited states, spectra, and response

- **Time-dependent DFT (TDDFT).** The usual linear-response formulation finds excitation energies and transition strengths from the response of the Kohn–Sham system to a weak time-dependent perturbation. It is widely used for optical spectra, though standard frequency-independent kernels can miss genuine double excitations and often struggle with long-range charge transfer.
- **Wavefunction excited-state methods (EOM-CC, ADC).** Equation-of-motion coupled cluster (EOM-CC) finds excitation or electron addition/removal energies by diagonalizing a similarity-transformed Hamiltonian in a truncated space. Algebraic diagrammatic construction (ADC) instead builds a perturbation-based matrix representation of an electronic propagator.
- **Many-body Green’s functions ($GW$, Bethe–Salpeter equation).** $GW$ approximates the electronic self-energy using the one-particle Green’s function $G$ and screened Coulomb interaction $W$, giving quasiparticle addition and removal energies. The Bethe–Salpeter equation adds the interaction between an excited electron and the hole it leaves behind to describe neutral excitations, especially in solids.

## Approaches that combine levels of theory

- **Embedding and composite methods.** Embedding treats a selected region or orbital subspace with a higher-level solver while approximating its environment at lower cost; examples include wavefunction-in-DFT embedding and density matrix embedding theory. Composite methods instead combine results from several calculations, for example by adding a coupled-cluster correction computed in a small basis to an energy computed in a larger basis at a cheaper level.
