# ChatGPT: Relativistic corrections

*ChatGPT's answer to [this question](index.md). Model `gpt-6.2-sol`, asked on 2026-12-01 with `prompt.txt` as it is. It took 58 s to answer (114 input and 2420 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## From Schrödinger to Dirac

The usual electronic Schrödinger equation treats the nuclei as fixed and the electrons as nonrelativistic. Its Hamiltonian, in atomic units, is
$$
H_{\mathrm{NR}} =
\sum_i \left(\frac{\mathbf p_i^2}{2}+V_{\mathrm{nuc}}(\mathbf r_i)\right)
+\sum_{i<j}\frac{1}{r_{ij}},
\qquad
V_{\mathrm{nuc}}(\mathbf r)=-\sum_A\frac{Z_A}{|\mathbf r-\mathbf R_A|}.
$$
Here $\mathbf p=-i\nabla$, and $c=1/\alpha\simeq137.036$, where $\alpha$ is the fine-structure constant. Electron spin enters the nonrelativistic problem through the symmetry of the wavefunction, but $H_{\mathrm{NR}}$ does not act on spin.

For one electron in an electrostatic potential $V$, the relativistic starting point is instead the Dirac Hamiltonian
$$
h_{\mathrm D}=c\,\boldsymbol{\alpha}_{\mathrm D}\cdot\mathbf p+\beta c^2+V.
$$
The matrices $\boldsymbol{\alpha}_{\mathrm D}$ and $\beta$ act on a four-component spinor. To recover a Schrödinger-like equation, one can approximately block-diagonalize $h_{\mathrm D}$, separating its positive-energy electron sector from its negative-energy sector. A Foldy–Wouthuysen expansion of the electron block, after subtracting the rest energy $c^2$, gives through order $c^{-2}$
$$
h_{\mathrm{eff}}
=\frac{\mathbf p^2}{2}+V
\underbrace{-\frac{\mathbf p^4}{8c^2}}_{\text{mass–velocity}}
+\underbrace{\frac{\nabla^2V}{8c^2}}_{\text{Darwin}}
+\underbrace{\frac{\boldsymbol{\sigma}\cdot(\nabla V\times\mathbf p)}{4c^2}}_{\text{spin–orbit}},
$$
where $\boldsymbol{\sigma}$ denotes the Pauli matrices.

- **Mass–velocity.** The $-\mathbf p^4$ term is the first correction in the expansion of the free-particle kinetic energy $\sqrt{c^4+c^2\mathbf p^2}-c^2$. It matters most for electrons with appreciable high-momentum components.
- **Darwin.** The block diagonalization also transforms the potential. Because $\mathbf p$ and $V$ do not commute, it generates the spin-independent term proportional to $\nabla^2V$. For a point nucleus, $\nabla^2(-Z/r)=4\pi Z\delta(\mathbf r)$, so the first-order shift is positive and proportional to the electron density at the nucleus. In the nonrelativistic hydrogenic basis, only $s$ orbitals contribute.
- **Spin–orbit.** The nuclear electric field couples to electron spin through the electron’s motion. For a central potential, the term is $(2c^2r)^{-1}(dV/dr)\,\mathbf L\cdot\mathbf S$, with $\mathbf S=\boldsymbol{\sigma}/2$. It splits levels with the same orbital angular momentum $\ell$ but different total angular momentum $j$. A rest-frame magnetic-field argument explains the coupling qualitatively; Thomas precession supplies the factor of one-half that the naive argument misses.

The first two terms are the leading **scalar relativistic** corrections: they change energies and orbitals without explicitly coupling to spin. For many electrons, the one-electron formula is not the whole story. Reducing the Dirac–Coulomb Hamiltonian also generates two-electron terms, and the **Breit interaction** adds magnetic and leading retardation corrections to the instantaneous Coulomb interaction. The resulting leading-order many-electron corrections are commonly collected in the **Breit–Pauli Hamiltonian**; they include spin–spin, spin–other–orbit, and orbit–orbit terms. Radiative QED effects such as the Lamb shift are separate from this expansion.

## How large are the corrections?

For a hydrogen-like ion, the characteristic electron speed is $v/c\sim Z\alpha/n$. The leading relativistic energy corrections are of relative order $(Z\alpha)^2$ at fixed quantum numbers, although the coefficient depends on the state. More precisely, for a point nucleus of infinite mass the Dirac energy, with the rest energy removed, expands as
$$
E_{nj} =
-\frac{Z^2}{2n^2}
-\frac{Z^4\alpha^2}{2n^3}
\left(\frac{1}{j+1/2}-\frac{3}{4n}\right)
+\cdots
$$
in hartrees. For the $1s$ state, the leading correction increases the binding energy by a fraction $(Z\alpha)^2/4$: about $0.05\%$ for hydrogen-like carbon and $8\%$ for hydrogen-like gold. The latter is a leading-order estimate, not a precision result.

These numbers are not percentage corrections to the bond energies of carbon or gold. In a many-electron atom, shielding matters, but even a valence orbital can sample the nearly unscreened nuclear potential if it penetrates the core. Relativity generally contracts and stabilizes penetrating $s$ orbitals and, in a spin-dependent description, can strongly stabilize $p_{1/2}$ orbitals. The resulting change in screening can indirectly expand or destabilize $d$ and $f$ shells. Much of the large core-energy correction cancels when taking chemical energy differences; changes in **relative valence energies and orbital shapes** are what matter for bonding.

## Where the effects matter

- **Gold’s color.** Scalar relativity changes the relative energies of the $5d$ and $6s$-derived bands, lowering the onset of interband absorption into the visible, to roughly $2.4\,\mathrm{eV}$. Gold therefore absorbs more blue light and reflects a yellowish spectrum. In silver, the analogous onset is in the ultraviolet. The quantitative explanation is a band-structure calculation, not an isolated-atom transition.
- **Mercury’s low melting point.** Relativistic stabilization and contraction of the filled $6s$ shell reduce its participation in Hg–Hg bonding. Simulations that compare relativistic and nonrelativistic descriptions find melting temperatures lower by about $100\,\mathrm K$ when relativity is included. This is a change in the free-energy balance between solid and liquid, not a direct prediction from the atomic $6s$ shift alone.
- **Iodine fine structure.** In atomic iodine, spin–orbit coupling splits the $5p^5\,{}^2P$ term into a $J=3/2$ ground level and a $J=1/2$ excited level about $0.94\,\mathrm{eV}$ higher. That is large on a chemical energy scale. A scalar calculation cannot reproduce this splitting, regardless of how accurately it treats electron correlation.

## How calculations include relativity

- **Perturbation theory.** For light atoms and molecules, one can evaluate Breit–Pauli matrix elements using nonrelativistic wavefunctions. For degenerate or nearly degenerate states, the relevant correction matrix is diagonalized in that state space rather than applied as a separate shift to each state. The truncated $-\mathbf p^4$ term is not suitable for unrestricted variational minimization: it would drive the energy to $-\infty$ at large momentum.
- **Scalar-relativistic and two-component Hamiltonians.** Douglas–Kroll–Hess (DKH) and exact two-component (X2C) methods decouple the electron and negative-energy sectors without simply truncating the Hamiltonian at order $c^{-2}$. Scalar variants omit explicit spin–orbit coupling and are often used for structures and energetics. When spin–orbit coupling matters, it can be included in a two-component calculation from the outset or by diagonalizing a spin–orbit Hamiltonian over a set of scalar-relativistic states. X2C’s “exact” refers to the decoupling of the chosen Dirac matrix, not to an exact treatment of electron correlation or of all two-electron relativistic effects.
- **Relativistic effective core potentials.** These replace the nucleus and selected core electrons with a fitted potential that reproduces relativistic effects on the valence electrons. They reduce computational cost substantially for heavy elements and are available in scalar and spin–orbit forms.
- **Four-component calculations.** For demanding heavy-element spectroscopy or properties sensitive to the density near a nucleus, one can retain four-component spinors and use a positive-energy, or *no-pair*, Dirac–Coulomb Hamiltonian. Breit terms and a finite nuclear charge distribution can be included where needed. In reduced-component calculations, property operators must also be transformed consistently; using the transformed wavefunction with an untransformed operator can miss important near-nuclear effects.

Relativity and electron correlation are distinct. In practice, the relativistic Hamiltonian is the starting point for a method such as density functional theory, coupled cluster, or a multireference calculation. The practical choice is whether the observable requires only scalar shifts, explicit spin–orbit coupling, or the smaller relativistic effects needed for high-precision work.
