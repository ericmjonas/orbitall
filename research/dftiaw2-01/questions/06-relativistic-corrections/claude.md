# Claude: Relativistic corrections

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-01 in Claude Code, from the same prompt as the other agents. The
examples and numbers are from memory and haven't been checked against papers.*

---

## The short answer

The Schrödinger equation is the limit of infinite speed of light. In atomic
units the speed of light is $c = 1/\alpha \approx 137$, and an electron in the
innermost shell of an atom with nuclear charge $Z$ moves at a speed of about
$Z$. So the inner electrons of gold ($Z = 79$) move at more than half the
speed of light, and the non-relativistic equation is wrong for them. The
errors grow roughly as $(Z/c)^2$. They can be ignored for most chemistry of
the first two or three rows of the periodic table, they are noticeable for
the transition metals, and they are essential from about the fifth row down.
In practice they are included by replacing the inner electrons with a fitted
potential, or by using a modified one-electron Hamiltonian.

## Where they come from: the Dirac equation

The relativistic equation for one electron in a potential $V$ is the Dirac
equation,

$$
\hat{h}_D\,\psi = E\,\psi,
\qquad
\hat{h}_D = c\,\boldsymbol{\alpha}\cdot\hat{\mathbf{p}} + \beta c^2 + V,
$$

where $\hat{\mathbf{p}} = -i\nabla$, and $\boldsymbol{\alpha} = (\alpha_x, \alpha_y, \alpha_z)$
and $\beta$ are constant $4\times 4$ matrices built from the Pauli spin
matrices $\boldsymbol{\sigma}$. Three things are different from the
Schrödinger equation:

- **It is first order**, and $\psi$ has four components. Write it as a
  *large* and a *small* two-component part, $\psi = (\psi_L, \psi_S)$.
- **Spin is built in.** The two components of $\psi_L$ are the two spin
  directions. In the non-relativistic theory, spin is added by hand.
- **The spectrum is unbounded below.** Besides the states near $+c^2$ that
  describe electrons, there is a continuum below $-c^2$. So the ground state
  is not a minimum, and naive variational methods collapse. Basis sets must
  respect the relation between the two parts (*kinetic balance*),
  $\psi_S \approx \frac{1}{2c}(\boldsymbol{\sigma}\cdot\hat{\mathbf{p}})\,\psi_L$.

For electron energies close to $+c^2$, eliminating $\psi_S$ and expanding in
$1/c^2$ gives the Schrödinger Hamiltonian plus three corrections (the *Pauli
Hamiltonian*):

$$
\hat{h} \approx \underbrace{\frac{\hat{p}^2}{2} + V}_{\text{Schrödinger}}
\;\underbrace{-\,\frac{\hat{p}^4}{8c^2}}_{\text{mass–velocity}}
\;+\;\underbrace{\frac{1}{8c^2}\,\nabla^2 V}_{\text{Darwin}}
\;+\;\underbrace{\frac{1}{4c^2}\,\boldsymbol{\sigma}\cdot\big(\nabla V \times \hat{\mathbf{p}}\big)}_{\text{spin–orbit}}
$$

- **Mass–velocity:** the electron gets heavier as it speeds up, which lowers
  its kinetic energy.
- **Darwin:** the electron's position is smeared over a distance of about
  $1/c$, so it feels an averaged potential. For a nucleus,
  $\nabla^2 V = 4\pi Z\,\delta(\mathbf{r})$, so this affects only $s$
  orbitals, which are nonzero at the nucleus.
- **Spin–orbit:** the electron's spin couples to its orbital motion. For a
  spherical potential it becomes
  $\frac{1}{2c^2}\frac{1}{r}\frac{dV}{dr}\,\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$,
  which for a nucleus grows as $Z/r^3$.

The first two are called **scalar relativistic** effects: they keep spin as a
separate label, and the calculation has the same structure as before.
Spin–orbit coupling mixes the two spin directions and makes the wavefunction
complex, which costs more.

These three operators are too singular to use variationally, so the expansion
is only good for first-order perturbation theory on light atoms.

For many electrons there is no closed, exact relativistic Hamiltonian. The
standard choice is the Dirac operator for each electron plus the Coulomb
repulsion (the *Dirac–Coulomb* Hamiltonian), sometimes with the *Breit*
correction to the electron–electron interaction, which accounts for magnetic
interactions and the finite speed of the force. This is an approximation to
quantum electrodynamics (QED), in which the negative-energy states are
projected out.

## How large they are

A $1s$ electron has speed $v \approx Z$, so $v/c \approx Z/137$:

| Atom | $Z$ | $v/c$ for $1s$ | Shrinkage of the $1s$ orbital |
|---|---|---|---|
| Carbon | 6 | 0.04 | 0.1% |
| Copper | 29 | 0.21 | 2% |
| Silver | 47 | 0.34 | 6% |
| Gold | 79 | 0.58 | 18% |

The last column is $1 - \sqrt{1 - (v/c)^2}$: the relativistic mass increase
shrinks the orbital radius by this fraction.

Chemistry happens in the outer orbitals, and they are affected in three
ways:

1. **$s$ and $p$ orbitals contract and drop in energy**, in every shell, not
   only the innermost. Every $s$ orbital has some density at the nucleus,
   where the electron is fast.
2. **$d$ and $f$ orbitals expand and rise in energy.** They rarely come near
   the nucleus, and the contracted $s$ and $p$ shells screen the nuclear
   charge from them better.
3. **Spin–orbit coupling splits** each $p$, $d$ and $f$ shell into two
   levels. The splitting of the valence $p$ shell is about 0.1 eV in
   chlorine, 0.9 eV in iodine, and 1 to 3 eV in the sixth-row elements from
   thallium to astatine.

In gold, the first effect lowers the $6s$ orbital by about 2 eV. For
comparison, a chemical bond is a few eV.

For light elements the corrections to chemical energy differences are small
but not always negligible: a few tenths of a kcal/mol for typical molecules
of first- and second-row elements. They are part of every calculation that
aims at better than 1 kcal/mol.

## When they matter: classic examples

- **The color of gold.** Relativity lowers the $6s$ band and raises the $5d$
  band, which narrows the gap between them until gold absorbs blue light.
  Without relativity, gold would look like silver.
- **Mercury is a liquid.** The contracted, stable $6s^2$ pair in mercury
  bonds only weakly to neighboring atoms. Simulations without relativity
  give a melting point above room temperature, against the true $-39$ °C.
- **The lead–acid battery.** Calculations attribute most of its 2.1 V to
  relativistic effects in lead. The lighter analogue, tin, makes no such
  battery.
- **The inert pair.** Thallium, lead and bismuth prefer oxidation states two
  below their group's maximum (Tl$^+$, Pb$^{2+}$, Bi$^{3+}$), because the
  $6s$ electrons are held too tightly to take part in bonding.
- **The chemistry of gold.** Gold has the highest electron affinity of any
  metal, and forms a negative ion Au$^-$ in the salt CsAu. Bonds to gold are
  shorter than bonds to silver, though gold is the heavier atom.
- **Phosphorescence and OLEDs.** Spin–orbit coupling is what lets a molecule
  pass between singlet and triplet states. The iridium and platinum
  complexes in phone displays emit light from triplet states efficiently
  for this reason.
- **Semiconductors and topological insulators.** Spin–orbit coupling splits
  the top of the valence band in GaAs by 0.34 eV, lowers the band gap of the
  lead halide perovskites used in solar cells by about 1 eV, and is the
  origin of topological insulators such as Bi$_2$Se$_3$.
- **Bond energies with heavy atoms.** A free iodine or bromine atom is
  stabilized by spin–orbit coupling much more than the same atom in a
  closed-shell molecule, so every computed bond energy to these atoms needs
  this correction. For iodine it is about 7 kcal/mol.
- **NMR and other properties measured at the nucleus.** These depend on the
  wavefunction near the nucleus, where relativity is strongest. A heavy atom
  changes the NMR signals of its light neighbors.
- **Precision spectroscopy.** For H$_2$ and helium, theory and experiment
  agree only when relativistic and QED corrections are included, though the
  atoms are the lightest there are.

## How they are included in practice

In rough order of cost:

1. **Effective core potentials (pseudopotentials).** Remove the inner
   electrons and replace them with a potential acting on the outer ones. The
   potential is fitted to relativistic calculations on the atom, so the
   outer electrons feel the relativistic core and are then treated with the
   ordinary Schrödinger equation. This is the default for heavy elements. It
   makes the calculation cheaper, not dearer, since there are fewer
   electrons. Plane-wave calculations on solids nearly always work this way.

2. **Scalar-relativistic all-electron Hamiltonians.** Apply a unitary
   transformation to the Dirac operator that decouples the electron states
   from the negative-energy states, and keep the spin-free part. The result
   is a modified one-electron operator, and the rest of the calculation (HF,
   DFT, coupled cluster) runs unchanged at nearly the same cost. Three
   versions are common:
   - **Douglas–Kroll–Hess (DKH)**, an expansion in the potential, usually
     taken to second order.
   - **ZORA**, which replaces the kinetic energy by
     $$
     \hat{T}_{\text{ZORA}} = \boldsymbol{\sigma}\cdot\hat{\mathbf{p}}\;\frac{c^2}{2c^2 - V}\;\boldsymbol{\sigma}\cdot\hat{\mathbf{p}}
     $$
     and reduces to $\hat{p}^2/2$ as $c \to \infty$. Unlike the Pauli
     expansion, it stays regular at the nucleus.
   - **X2C** ("exact two-component"), which does the decoupling exactly for
     the one-electron Dirac matrix in the chosen basis. It is becoming the
     standard.

   These need basis sets made for them, since the inner orbitals have a
   different shape.

3. **Spin–orbit coupling.** Either add it afterwards, as a perturbation that
   mixes a handful of states computed without it, or include it from the
   start in a *two-component* calculation with complex orbitals that mix
   spin up and spin down. The second is needed when the coupling is as
   large as the spacing between states, as for the sixth-row elements.

4. **Four-component calculations.** Solve the Dirac–Coulomb equation
   directly, with HF, DFT or coupled cluster on top. This is the reference
   method. It is several times to tens of times more expensive than a
   non-relativistic calculation, and is used for benchmarks, for the
   heaviest elements and for properties at the nucleus.

5. **QED corrections.** The next level beyond Dirac (the Lamb shift) is about
   1% of the relativistic correction. It is included only for precision
   spectroscopy and for the heaviest elements.

## Rules of thumb

- **Hydrogen to argon:** ignore, unless the target is better than about
  1 kcal/mol.
- **First transition row (Sc to Zn):** scalar effects are a few kcal/mol in
  some energies. Include them when accuracy matters. They are cheap.
- **Fifth row (Rb to Xe):** always include scalar effects, by a core
  potential or a scalar Hamiltonian. Add spin–orbit coupling for iodine and
  for open-shell cases.
- **Sixth row and beyond (Cs to Rn, lanthanides, actinides):** scalar effects
  are essential, and spin–orbit coupling often changes the answer
  qualitatively.
