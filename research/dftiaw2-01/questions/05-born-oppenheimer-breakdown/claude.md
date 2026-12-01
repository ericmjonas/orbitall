# Claude: When the Born–Oppenheimer approximation breaks down

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-01 in Claude Code, from the same prompt as the other agents. The
examples and numbers are from memory and haven't been checked against papers.*

---

## The short answer

The Born–Oppenheimer (BO) approximation says that the nuclei move on a single
electronic energy surface $E_k(\mathbf{R})$. It breaks down when two
electronic states come close in energy compared with how fast the nuclei are
moving. Then the electrons can't adjust instantly, and the molecule jumps
between surfaces. This is rare for stable molecules in their ground state,
and it is the rule in photochemistry, in electron transfer and at metal
surfaces.

## Why it fails: the mathematics

Expand the exact wavefunction in the electronic eigenfunctions
$\psi_k(\mathbf{r};\mathbf{R})$ at each nuclear geometry (the Born–Huang
expansion):

$$
\Psi(\mathbf{r},\mathbf{R}) = \sum_k \chi_k(\mathbf{R})\,\psi_k(\mathbf{r};\mathbf{R})
$$

Putting this into the full Schrödinger equation and projecting onto $\psi_k$
gives coupled equations for the nuclear functions $\chi_k$:

$$
\left[\hat{T}_n + E_k(\mathbf{R})\right]\chi_k
- \sum_{l}\sum_A \frac{1}{2M_A}\left[\,2\,\mathbf{d}^A_{kl}\cdot\nabla_{\mathbf{R}_A} + g^A_{kl}\right]\chi_l = E\,\chi_k
$$

with the *derivative couplings*

$$
\mathbf{d}^A_{kl}(\mathbf{R}) = \langle \psi_k | \nabla_{\mathbf{R}_A} \psi_l \rangle,
\qquad
g^A_{kl}(\mathbf{R}) = \langle \psi_k | \nabla^2_{\mathbf{R}_A} \psi_l \rangle .
$$

The BO approximation drops every term with $l \neq k$. Differentiating the
electronic eigenvalue equation gives the key formula:

$$
\mathbf{d}^A_{kl} = \frac{\langle \psi_k | (\nabla_{\mathbf{R}_A}\hat{H}_{\mathrm{el}}) | \psi_l \rangle}{E_l(\mathbf{R}) - E_k(\mathbf{R})},
\qquad k \neq l
$$

So the neglected terms are small for two reasons, and each can fail:

- **The factor $1/M_A$.** It fails for light particles: hydrogen most of all,
  and exotic systems where the "nucleus" is a muon or a positron.
- **The energy gap in the denominator.** It fails wherever two surfaces
  approach, and the coupling diverges where they touch.

The coupling acts on $\nabla\chi_l$, which is the nuclear momentum, so speed
matters too. A semiclassical measure is the *Massey parameter*: for nuclei
moving at speed $v$ through a region of size $a$ where the gap is $\Delta E$,

$$
\xi = \frac{\Delta E\; a}{\hbar\, v}
$$

and BO is good when $\xi \gg 1$. For a one-dimensional avoided crossing with
coupling $H_{12}$ between two states whose slopes differ by $\Delta F$, the
**Landau–Zener formula** gives the probability of jumping to the other
surface in one passage:

$$
P_{\text{jump}} = \exp\!\left(-\frac{2\pi H_{12}^2}{\hbar\, v\, |\Delta F|}\right)
$$

A typical gap in a stable closed-shell molecule is several eV, and a
vibrational quantum is 0.05 to 0.4 eV, which is why BO usually works.

## Conical intersections

Two electronic surfaces of the same symmetry can be exactly degenerate, but
this takes two conditions on the nuclear coordinates (for a real symmetric
$2\times 2$ matrix, equal diagonal elements and zero off-diagonal element).
In a diatomic molecule there is one coordinate, so such states don't cross
(the *non-crossing rule*). In a molecule with $F$ internal coordinates, they
cross on a set of dimension $F-2$, called the *seam*. Near a point on the
seam, in the two directions that lift the degeneracy, the surfaces form a
double cone:

$$
E_\pm(x,y) \approx E_0 \pm \sqrt{a^2x^2 + b^2y^2}
$$

At the tip, the derivative coupling diverges like $1/\rho$, where $\rho$ is
the distance from the seam, and BO fails completely. There is a topological
effect too: carried around a loop that encloses the seam, the real electronic
wavefunction changes sign (the *geometric phase*, or Berry phase), so the
nuclear wavefunction must change sign to compensate.

Conical intersections are the funnels of photochemistry. A molecule excited
by light slides down the upper surface to the cone and passes to the lower
one in tens to hundreds of femtoseconds, without emitting light.

- **Vision.** Retinal in rhodopsin isomerizes in about 200 fs through a
  conical intersection. This is the first step of seeing.
- **DNA and UV light.** The DNA bases return to the ground state in under a
  picosecond after absorbing UV, which turns the energy into heat before it
  can do chemical damage.
- **Small molecules.** Ethylene twisting about its double bond, NO$_2$,
  benzene, and H$_3$, where the geometric phase matters in the H + H$_2$
  reaction.

## The Jahn–Teller effect

A nonlinear molecule in a degenerate electronic state, at a symmetric
geometry, sits exactly on a conical intersection forced by symmetry. The
energy falls linearly as the molecule distorts, so the symmetric geometry is
never the minimum. This is the Jahn–Teller theorem.

- **Copper(II) complexes.** Six-coordinate Cu$^{2+}$ is almost never a
  regular octahedron: two bonds are longer than the other four.
- **Ions made by removing or adding an electron** in a symmetric molecule:
  CH$_4^+$, the benzene cation, C$_{60}^-$.
- **Linear molecules** have the analogous Renner–Teller effect, as in NH$_2$.

Around the distorted minima, the motion mixes the electronic states and the
vibrations, and a single-surface description is wrong.

## Avoided crossings and electron transfer

When two states of different character cross and are weakly coupled, the
adiabatic surfaces have a narrow avoided crossing, and Landau–Zener applies.

- **Alkali halides.** In NaI and LiF the ionic state (Na$^+$I$^-$) and the
  covalent state (Na + I) cross at a large distance. A dissociating NaI
  molecule reaches the crossing and partly jumps on each pass. This was one
  of the first reactions watched in real time with femtosecond lasers.
- **Electron transfer.** An electron moving between a donor and an acceptor,
  as in the proteins of respiration and photosynthesis, is a transition
  between two weakly coupled surfaces. In Marcus theory the rate is
  proportional to $|H_{12}|^2$, which is the opposite limit from BO.
- **Spin-forbidden processes.** Transitions between singlet and triplet
  surfaces (intersystem crossing, phosphorescence) are jumps too, coupled by
  spin–orbit interaction rather than by nuclear motion.

## Metals and surfaces

A metal has no gap: electronic excitations of arbitrarily small energy exist,
so the gap condition fails by definition.

- **Molecules hitting metal surfaces.** A vibrationally excited NO molecule
  scattering from gold loses many vibrational quanta at once to
  electron–hole pairs. On an insulator, it loses almost none. Hydrogen atoms
  hitting metals lose energy the same way.
- **Electron–phonon coupling.** The interaction between lattice vibrations
  and electrons, which BO neglects, gives metals their electrical resistance
  and causes conventional superconductivity.
- **Graphene.** The measured shift of a phonon frequency with doping
  disagrees with the BO prediction and agrees with a non-adiabatic
  calculation.

## Light nuclei and high precision

For hydrogen, the $1/M$ terms are measurable even on a single, isolated
surface.

- **The diagonal correction.** The term $g_{kk}/2M$ shifts the energy of
  H$_2$ by roughly 100 cm$^{-1}$. It matters when calculations are compared
  with spectroscopy at the 1 cm$^{-1}$ level or better.
- **HD has a dipole moment.** In the BO approximation HD and H$_2$ have the
  same electronic wavefunction, so HD has no dipole. The measured dipole is
  tiny (under $10^{-3}$ D) but not zero, and is entirely a BO failure.
- **Proton-coupled electron transfer**, where a proton and an electron move
  together and the proton has to be treated as a quantum particle on the
  same footing as the electrons.

Proton tunneling and zero-point energy are not BO failures. They are quantum
effects of the nuclei moving on one BO surface, and are often confused with
them.

## Highly excited electrons

BO assumes that the electrons are fast. An electron in a Rydberg state, far
from the molecular core, orbits more slowly than the molecule vibrates or
rotates, so the assumption is reversed. Such states exchange energy freely
with the nuclear motion, and the molecule can ionize or fall apart as a
result.

## What is done instead

- **Several surfaces at once.** Compute the surfaces and couplings that
  matter, usually with multi-reference methods, since single-reference
  methods fail near degeneracies, and solve the coupled nuclear equations.
  It helps to change to a *diabatic* basis, a rotation of the electronic
  states chosen so that the singular derivative couplings become smooth
  potential couplings.
- **Quantum dynamics** on the coupled surfaces (MCTDH and related methods)
  for small molecules or reduced models.
- **Mixed quantum–classical dynamics.** Classical nuclei that hop
  stochastically between surfaces (*surface hopping*) or move on an average
  surface (*Ehrenfest dynamics*). This is the practical tool for
  photochemistry in large molecules.
- **Electronic friction.** At metal surfaces, the electrons act on the
  nuclei as a friction force plus noise, in a Langevin equation.
- **Rate theories** for weak coupling: Marcus theory and Fermi's golden rule.
- **Perturbative corrections** for high-precision work: add the diagonal
  correction and effective nuclear masses.
- **No separation at all.** Treat selected nuclei, usually protons, as
  quantum particles alongside the electrons (multicomponent methods), or use
  explicitly correlated wavefunctions for all particles in systems with
  three or four bodies.

## How to tell in advance

BO is safe when the state of interest stays several vibrational quanta away
from every other state along the whole path. Be suspicious when the molecule
is electronically excited, when a bond is breaking between fragments that
could carry different charges, when the molecule is highly symmetric with
partly filled degenerate orbitals, when a metal is involved, or when the
comparison is with spectroscopy at high resolution.
