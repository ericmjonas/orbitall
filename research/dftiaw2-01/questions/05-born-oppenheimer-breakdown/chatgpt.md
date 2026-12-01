# ChatGPT: When the Born–Oppenheimer approximation breaks down

*ChatGPT's answer to [this question](index.md). Model `gpt-6.2-sol`, asked on 2026-12-01 with `prompt.txt` as it is. It took 46 s to answer (111 input and 1948 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## When it breaks down

The Born–Oppenheimer (BO) approximation works when the nuclei can move through the configurations relevant to an experiment while the electrons stay in a single instantaneous electronic state. It breaks down when nuclear motion appreciably mixes electronic states, or when neglected effects of the electronic wavefunction’s dependence on nuclear position matter for the observable—even if the electrons mostly stay on one surface.

The small electron-to-nuclear mass ratio helps, but it is not a uniform guarantee. The decisive quantities are the **electronic energy gaps, the couplings between states, and the nuclear motion through the coupled region**. A conical intersection can defeat the approximation even for heavy nuclei; a small gap can be harmless if symmetry forbids the coupling. In metals, the issue is often a continuum of low-energy electronic excitations rather than a crossing of two identifiable surfaces.

## Where the approximation enters the equations

Write the molecular Hamiltonian as
$$
H=-\sum_A\frac{\hbar^2}{2M_A}\nabla_A^2+H_{\mathrm e}(R),
\qquad
H_{\mathrm e}(R)\phi_n(r;R)=E_n(R)\phi_n(r;R).
$$
Here $r$ and $R$ are electronic and nuclear coordinates, $\nabla_A$ differentiates with respect to the position of nucleus $A$, and the clamped-nuclei operator $H_{\mathrm e}$ includes the nuclear repulsion as a scalar term. Expand the full wavefunction as $\Psi(r,R)=\sum_n\chi_n(R)\phi_n(r;R)$. This expansion is exact in a complete electronic basis. The approximation comes when the nuclear kinetic energy acts on the product: its derivatives act on $\phi_n$ as well as on $\chi_n$.

Projecting onto electronic state $m$, the kinetic-energy terms that couple nuclear amplitudes on different surfaces are
$$
-\sum_A\frac{\hbar^2}{2M_A}\sum_n
\left[2\mathbf d^A_{mn}\cdot\nabla_A+\tau^A_{mn}\right]\chi_n,
\qquad
\mathbf d^A_{mn}=\langle\phi_m|\nabla_A\phi_n\rangle_r,
\quad
\tau^A_{mn}=\langle\phi_m|\nabla_A^2\phi_n\rangle_r .
$$
The simplest single-surface BO approximation drops these terms, including the diagonal derivative terms, and propagates $\chi_n$ on the scalar potential $E_n(R)$. For distinct, nondegenerate states, differentiating the electronic eigenvalue equation gives
$$
\mathbf d^A_{mn}
=\frac{\langle\phi_m|\nabla_A H_{\mathrm e}|\phi_n\rangle_r}{E_n-E_m},
\qquad m\ne n.
$$
Thus the $1/M_A$ prefactor in the nuclear equations does not by itself bound the error: derivative couplings can grow as the gap closes. At a degeneracy, the formula no longer applies, and the individual adiabatic eigenvectors need not admit a smooth choice. The singularity belongs to the representation by individual eigenstates, not to the full molecular Hamiltonian.

For a more intuitive criterion, prescribe a classical nuclear path $R(t)$. In the instantaneous electronic basis, the off-diagonal coupling has magnitude $\hbar|\dot R\cdot\mathbf d_{mn}|$, where the dot product sums over all nuclear coordinates. A local adiabaticity diagnostic is
$$
\frac{\hbar|\dot R\cdot\mathbf d_{mn}|}{|E_n-E_m|}
=
\frac{\hbar|\langle\phi_m|\dot H_{\mathrm e}|\phi_n\rangle_r|}
{|E_n-E_m|^2}\ll 1.
$$
This explains why both a narrow avoided crossing and a fast passage can induce transitions. It is a diagnostic, not a universal bound on the final transition probability: the duration, phase accumulation, and repeated passages also matter. For example, in the ideal Landau–Zener model with a linearly swept diabatic energy difference $st$ and constant coupling $V$, the probability of switching **adiabatic** surfaces in one passage is $\exp[-2\pi |V|^2/(\hbar |s|)]$. The minimum gap is $2|V|$: at fixed sweep rate, a smaller gap makes a surface switch more likely.

## Where it fails in practice

| System or process | What a single BO surface misses | What is done instead |
|---|---|---|
| **UV-excited pyrazine** | Population prepared in the bright $S_2$ state rapidly transfers to the lower $S_1$ state through a conical-intersection region. Propagation confined to $S_2$ cannot describe this internal conversion. | Propagate a nuclear wavepacket on coupled electronic states, often using a smooth *diabatic* basis in which the mixing appears in the potential matrix rather than in singular derivative couplings. |
| **Retinal photoisomerization in rhodopsin** | Light initiates twisting of the retinal chromophore; passage through a region of strong coupling between $S_1$ and $S_0$ returns population to the ground state, where it can form the isomerized product. Neither surface alone captures the process. | Use multistate electronic structure with nonadiabatic dynamics, such as surface hopping or multiple spawning, often treating the surrounding protein with a molecular-mechanics model. |
| **The neutral sodium trimer, $\mathrm{Na}_3$** | The Jahn–Teller-active electronic doublet is degenerate at equilateral geometry. In the ideal two-state picture, an adiabatic electronic eigenvector changes sign on a loop around the conical intersection. A scalar nuclear model with ordinary single-valued boundary conditions misses the compensating geometric phase and can give the wrong vibronic level pattern. | Use a coupled Jahn–Teller Hamiltonian, or, when a one-surface reduction is adequate, include the Berry phase through a geometric vector potential or equivalent boundary conditions. |
| **The Raman $G$ phonon in doped graphene** | A static BO force constant uses the zero-frequency electronic response. The phonon oscillates at a finite frequency, and its coupling to low-energy electron–hole pairs makes that distinction observable in the doping-dependent frequency and linewidth. | Calculate the frequency-dependent electronic contribution to the phonon self-energy rather than using only the static response. |
| **Hydrogen atoms scattering from $\mathrm{Au}(111)$** | A ground-state BO potential can transfer projectile energy to lattice motion but cannot put energy into electronic excitations. The moving atom can excite electron–hole pairs in the metal, opening another energy-loss channel. | Include electronic friction when a reduced dissipative model is adequate, or compute the electronic response explicitly with a time-dependent method. |

## Not every BO correction requires surface hopping

For a well-isolated state, the leading missing terms may be geometric or finite-mass corrections rather than population transfer. Projecting the nuclear kinetic energy onto that state gives a Berry connection and the diagonal Born–Oppenheimer correction, a scalar potential
$$
U_n(R)=\sum_A\frac{\hbar^2}{2M_A}
\left\langle\nabla_A\phi_n\middle|
(1-|\phi_n\rangle\langle\phi_n|)
\middle|\nabla_A\phi_n\right\rangle_r.
$$
Such corrections matter in precision spectroscopy of light molecules such as $\mathrm{H}_2$ and HD, even though their low-lying rovibrational states are well described at leading order on the ground electronic surface. High-accuracy calculations use finite-mass perturbation theory or solve the few-body electron–nuclear problem directly. The practical distinction is whether the observable requires **a corrected single surface, explicit transfer between a few surfaces, or a dynamical response from a continuum of electronic states**.
