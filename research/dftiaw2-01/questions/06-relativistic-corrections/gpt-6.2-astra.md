# ChatGPT (gpt-6.2-astra): Relativistic corrections

*ChatGPT (gpt-6.2-astra)'s answer to [this question](index.md). Model `gpt-6.2-astra`, asked on 2026-12-01 with `prompt.txt` as it is. It took 1 min 2 s to answer (114 input and 2223 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## What is being corrected?

In the usual clamped-nuclei approximation, the electronic Schrödinger equation is $H_0\Psi=E\Psi$, with

$$
H_0=\sum_i\left[\frac{\mathbf p_i^2}{2m}+V_{\rm nuc}(\mathbf r_i)\right]
+\sum_{i<j}\frac{k}{r_{ij}},
\qquad
V_{\rm nuc}(\mathbf r)=-\sum_A\frac{Z_Ak}{|\mathbf r-\mathbf R_A|},
\qquad
k=\frac{e^2}{4\pi\epsilon_0}.
$$

Here $m$ is the electron mass, $Z_A$ is the charge number of nucleus $A$, and $r_{ij}$ is an electron-electron distance. Electron spin is already present in the state space and in the requirement of antisymmetry, but $H_0$ contains no explicit spin operators.

Relativity changes both the **one-electron dynamics** and the **interaction between electrons**. The leading changes are of order $1/c^2$. Chemists often separate *scalar relativistic* effects, which shift energies and change the shapes of orbitals even without a preferred spin direction, from *spin-orbit* effects, which couple spin to orbital motion and can split or mix electronic levels.

## The one-electron corrections

For an electron in an electrostatic potential energy $V$, the relativistic starting point is the Dirac Hamiltonian,

$$
H_D=c\boldsymbol{\alpha}_D\cdot\mathbf p+\beta mc^2+V,
$$

where $\boldsymbol{\alpha}_D$ and $\beta$ are Dirac matrices. A Foldy–Wouthuysen transformation approximately separates the positive-energy (electron) and negative-energy sectors. In the electron sector, subtracting the rest energy and expanding through order $1/c^2$ gives the two-component Hamiltonian

$$
H_{\rm eff}=
\frac{\mathbf p^2}{2m}+V
-\frac{\mathbf p^4}{8m^3c^2}
+\frac{\hbar^2}{8m^2c^2}\nabla^2 V
+\frac{1}{2m^2c^2}\mathbf S\cdot(\nabla V\times\mathbf p),
\qquad
\mathbf S=\frac{\hbar}{2}\boldsymbol{\sigma}.
$$

The last three terms have distinct interpretations:

- **Mass–velocity.** The negative $\mathbf p^4$ term is the next term in the expansion of $\sqrt{m^2c^4+c^2\mathbf p^2}-mc^2$. It lowers the energy most for states with substantial high-momentum components.
- **Darwin.** The $\nabla^2 V$ term is a spin-independent consequence of reducing the Dirac equation to an electron-only equation. For a point nucleus, $V=-Zk/r$ gives $\nabla^2V=4\pi Zk\,\delta(\mathbf r)$. The shift is therefore positive and proportional to the electron density at the nucleus; for nonrelativistic atomic orbitals, only $s$ orbitals have nonzero density there. It partly offsets the mass–velocity shift.
- **Spin-orbit.** In a central potential the last term becomes $(2m^2c^2r)^{-1}(dV/dr)\,\mathbf L\cdot\mathbf S$. A useful physical picture is the coupling of the electron magnetic moment to the magnetic field seen by an electron moving through an electric field; the coefficient includes the Thomas-precession factor. States with the same orbital angular momentum $\ell>0$ but total angular momentum $j=\ell\pm\tfrac12$ can consequently have different energies.

For several electrons, summing these operators with $V=V_{\rm nuc}$ gives only the **one-electron** part of the correction. The Coulomb repulsion is itself an approximation to electromagnetic interaction. Reducing the relativistic Coulomb interaction and including the leading magnetic and retardation interaction (the **Breit interaction**) gives additional two-electron terms: orbit–orbit, spin–spin, two-electron spin-orbit, and contact terms. The full leading expansion is called the **Breit–Pauli Hamiltonian**. Radiative effects such as electron self-energy and vacuum polarization are a further layer from quantum electrodynamics (QED), not terms in the one-electron Dirac expansion above.

## How large are the effects?

The expansion parameter is roughly $v^2/c^2$. For a hydrogenic inner-shell electron, $v/c\sim Z\alpha$, where $\alpha=k/(\hbar c)\simeq1/137$. Since the nonrelativistic binding energy is of order $mc^2(Z\alpha)^2$, the leading relativistic shift is of order $mc^2(Z\alpha)^4$. More precisely, for a point nucleus of infinite mass, the hydrogenic Dirac result through this order gives

$$
\frac{\Delta E_{nj}}{|E_n^{(0)}|}
=-\frac{(Z\alpha)^2}{n^2}
\left(\frac{n}{j+\tfrac12}-\frac34\right).
$$

For the $1s$ level this is a fractional increase in binding of $(Z\alpha)^2/4$: about $1.3\times10^{-5}$ in hydrogen, but about $8\%$ as a leading-order estimate for hydrogenlike gold ($Z=79$). For the latter, $Z\alpha\simeq0.58$, so treating the relativistic dynamics without truncating at $1/c^2$ is preferable.

**This is a core-electron estimate, not a percentage correction to a gold bond energy.** Core binding energies largely cancel between a molecule and its separated atoms. What matters for chemistry is how relativity changes the *valence* orbitals and the energy differences between competing configurations. Penetrating orbitals sample the strong field near a heavy nucleus even when their average radius is large. In heavy atoms, $s$ and $p_{1/2}$ orbitals typically contract and become more tightly bound; changes in screening can indirectly expand and destabilize $d$ and $f$ orbitals.

## Examples that distinguish the effects

- **Sodium D lines: spin-orbit splitting.** The yellow lines near $589.0$ and $589.6$ nm are transitions from $3p\,{}^2P_{3/2}$ and $3p\,{}^2P_{1/2}$ to the same $3s\,{}^2S_{1/2}$ level. Their separation is only about $17\ \mathrm{cm}^{-1}$ ($2.1$ meV). Small on the scale of a chemical bond, it is conspicuous in a spectrum; a spin-independent atomic Hamiltonian does not split those two upper levels.
- **Gold: a change in optical absorption.** Relativistic stabilization of the $6s$ orbital and indirect destabilization of the $5d$ orbitals reduce the separation between the corresponding bands in the metal. Absorption from occupied $5d$ bands into the $6sp$ conduction band then removes blue light, contributing decisively to the yellow appearance of reflected light. This is primarily an orbital-energy effect, not simply an atomic fine-structure doublet.
- **Mercury: a change in bonding.** Relativistic contraction and stabilization of the filled $6s^2$ shell make those electrons less available for metallic bonding. This contributes to mercury's weak cohesion and unusually low melting point. Predicting the melting point itself requires comparing the thermodynamics of the solid and liquid; it is not an atomic orbital energy shift.
- **Hydrogen Lamb shift: the limit of the Dirac description.** The point-Coulomb Dirac energies depend on $n$ and $j$, leaving $2s_{1/2}$ and $2p_{1/2}$ degenerate. Their observed separation of about $1058$ MHz is chiefly radiative. Solving the Dirac equation more accurately does not recover a QED effect absent from the Hamiltonian.

## How calculations include relativity

1. **Perturbation theory for light elements.** Compute nonrelativistic wavefunctions and evaluate Breit–Pauli matrix elements. For a well-isolated level the first-order shift is an expectation value; for degenerate or nearly degenerate levels one diagonalizes the correction in the relevant subspace. The negative $\mathbf p^4$ term makes the truncated kinetic energy unbounded below, so the expansion is *not* a Hamiltonian to minimize variationally over unrestricted wavefunctions.
2. **Scalar relativistic Hamiltonians for structures and energetics.** Douglas–Kroll–Hess, exact two-component (X2C), and related methods construct electron-only Hamiltonians without using the bare truncated kinetic-energy polynomial. Their spin-free variants capture the dominant radial and energetic changes and can be used with familiar Hartree–Fock, density-functional, or correlated wavefunction methods. “Exact” in X2C refers to decoupling the chosen one-electron Dirac problem, not to an exact many-electron solution.
3. **Explicit spin-orbit treatment for splittings and mixing.** One can include spin-orbit coupling directly in a two-component spinor calculation or compute scalar relativistic states first and then diagonalize a spin-orbit Hamiltonian in their span. The second route is economical when a modest set of states suffices; the first avoids having to select such a set when mixing is strong.
4. **Relativistic effective core potentials for economy.** A fitted potential replaces the nucleus and inner electrons as seen by the explicit valence electrons. It can encode scalar effects alone or provide spin-orbit terms as well. This is common for heavy-element molecules when valence chemistry, rather than the density at the nucleus, is the target.
5. **Four-component calculations for demanding work.** A standard all-electron reference is the Dirac–Coulomb Hamiltonian projected onto electronic states (the *no-pair* approximation), usually with a finite nuclear charge distribution for heavy nuclei. Breit and, when warranted by the accuracy target, QED corrections can be added.

The practical criterion is the **observable**, not atomic number alone: a scalar treatment may capture the main relativistic change in a heavy-element bond length, yet miss the very interaction responsible for a resolved doublet in a much lighter atom.
