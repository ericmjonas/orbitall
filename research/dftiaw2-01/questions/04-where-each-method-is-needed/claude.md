# Claude: Where each level of theory is needed

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-01 in Claude Code, from the same prompt as the other agents. The
examples and numbers are from memory and haven't been checked against papers.*

---

## The short version

The methods don't form a single ladder. HF and DFT are two different cheap
starting points, and each fails where the other is fine. Above them, the
question is always the same: which piece of physics is missing from the
simpler method?

| You need at least | When the simpler level fails because | Classic examples |
|---|---|---|
| HF | (nothing simpler) | closed-shell geometries; one-electron systems |
| DFT | HF has no correlation | bond energies, the F$_2$ bond, metals, transition-metal complexes |
| MP2 or dispersion-corrected DFT | plain DFT has no dispersion | noble-gas dimers, benzene dimer, graphite, branched alkanes |
| HF exchange (hybrids, or wavefunction methods) | DFT's self-interaction error | H$_2^+$, reaction barriers, charge transfer, some anions |
| CCSD(T) | MP2 is only second order | $\pi$ stacking, 1 kcal/mol thermochemistry, barrier heights |
| DLPNO-CCSD(T) | canonical CCSD(T) is too expensive | protein–ligand binding, large organic and organometallic molecules |
| Multi-reference | one determinant is a bad start | N$_2$ dissociation, Cr$_2$, diradicals, iron–sulfur clusters |
| Beyond TDDFT (EOM-CC, CASPT2) | TDDFT misses whole classes of states | charge-transfer states, the dark state of polyenes, conical intersections |
| Beyond DFT for solids (hybrids, GW, DMFT) | DFT gaps and strong correlation | band gap of silicon, NiO, the cuprates |

## Where HF is enough, and where it isn't

HF does well when one determinant dominates and only shapes matter:
geometries of closed-shell organic molecules come out within a few hundredths
of an ångström. It is exact for one-electron systems such as H$_2^+$.

It fails wherever correlation is a large part of the answer:

- **Bond energies.** HF gives N$_2$ about half of its 228 kcal/mol bond
  energy. Breaking a bond separates a pair of electrons, and the correlation
  energy of that pair is lost.
- **F$_2$.** HF predicts that F$_2$ is not bound at all: two F atoms are lower
  in energy than the molecule. The real bond is weak (about 38 kcal/mol) and
  correlation supplies all of it.
- **Dispersion.** Two argon atoms attract each other weakly. In HF the curve
  is purely repulsive. Dispersion comes from correlated fluctuations of the
  two electron clouds, which a mean field can't have.
- **The dipole of CO.** HF gets the direction wrong. The true dipole is small
  (about 0.1 D, with the negative end on carbon), and HF puts it the other
  way.
- **Metals.** For the uniform electron gas, HF gives a density of states that
  vanishes at the Fermi level, which is qualitatively wrong for a metal.
- **Stretched bonds.** Restricted HF for H$_2$ at large distance is half
  "H$^+$ H$^-$", so the energy is far too high. This is the simplest case of
  static correlation; see the multi-reference section.

## Where DFT fixes HF

DFT with a standard functional repairs most of the list above at the same
cost: bond energies to within a few kcal/mol, a bound F$_2$, the right CO
dipole, and sensible metals. Transition-metal chemistry is the clearest case.
For ferrocene, HF gets the iron–ring distance badly wrong, and DFT gets it
right. This is why DFT replaced HF as the default in the 1990s.

## Where plain DFT fails, 1: dispersion

Standard functionals depend on the density and its gradient at each point, so
they can't describe an attraction between two regions whose densities don't
overlap. Before dispersion corrections, these were classic failures where MP2
was the cheapest method that worked:

- **Noble-gas dimers** (He$_2$, Ar$_2$): unbound or wrong, depending on the
  functional.
- **The benzene dimer** and $\pi$ stacking in general, including the stacking
  of DNA bases: B3LYP gives no binding.
- **Graphite**: PBE gives almost no attraction between the layers.
- **Alkane isomers**: branched alkanes are more stable than linear ones (for
  example, isooctane against $n$-octane), and B3LYP gets the order wrong.
- **Large molecules that fold on themselves**, where dispersion decides the
  conformation.

MP2 has the right $R^{-6}$ behavior built in, because the second-order energy
couples a fluctuation on one fragment to one on the other. Today the usual
fix is cheaper: an added dispersion correction (D3, D4) or a nonlocal
functional. So "MP2, not DFT" for dispersion is now mostly history, and the
remaining reason to use MP2 is the next one.

## Where plain DFT fails, 2: self-interaction

In HF, an electron's repulsion from its own density is cancelled exactly by
exchange. In approximate DFT it isn't, so electrons repel themselves and
spread out too much (*delocalization error*). Methods built on HF exchange,
including MP2, don't have this problem.

- **H$_2^+$ at large distance.** This is a one-electron system, so HF is
  exact. Standard functionals give an energy that is far too low, by tens of
  kcal/mol, for half an electron on each proton.
- **Reaction barriers.** Transition states have stretched, delocalized bonds,
  and GGAs make them too stable. For H + H$_2$ the true barrier is about
  10 kcal/mol, and the simplest functional (LDA) gives nearly none.
- **Charge transfer.** DFT overestimates how much charge moves between a
  donor and an acceptor and overbinds such complexes.
- **Anions and radical cations.** With GGAs the extra electron of a small
  anion is often not truly bound, and symmetric radical cations such as
  He$_2^+$ and (H$_2$O)$_2^+$ are badly overbound.

Hybrid functionals, which mix in some HF exchange, reduce all of these, and
range-separated hybrids reduce them further. MP2 and coupled cluster avoid
them.

## Where MP2 fails and CCSD(T) is needed

MP2 is the first term of a series, and it is good only when the series
converges fast.

- **$\pi$ stacking.** MP2 overshoots: for the parallel-displaced benzene
  dimer it gives nearly twice the binding energy of CCSD(T) (about 5
  against about 2.7 kcal/mol). The higher-order terms are repulsive here.
- **Thermochemistry to 1 kcal/mol.** Atomization energies and reaction
  energies from MP2 are off by several kcal/mol. CCSD(T) at the basis-set
  limit reaches about 1 kcal/mol for ordinary molecules, which is why it is
  the reference that DFT functionals are tested against.
- **Barrier heights and radicals.** MP2 built on an unrestricted HF
  determinant inherits its spin contamination and gives poor barriers. CCSD(T)
  is much less sensitive to the starting determinant.
- **Small gaps.** The MP2 energy has orbital-energy gaps in its denominators.
  It degrades for transition-metal compounds and diverges for metals.

## Where canonical CCSD(T) can't go and local methods can

This step is about cost, not physics. Canonical CCSD(T) costs $N^7$ and is
limited to about 20 to 30 atoms other than hydrogen in a good basis. Local
methods such as DLPNO-CCSD(T) give nearly the same answer for hundreds of
atoms:

- **Protein–ligand and host–guest binding energies.** A whole small protein,
  crambin (about 640 atoms), has been computed this way.
- **Organometallic catalysis**, where the real catalyst has bulky ligands
  that matter, and trimming them to make canonical CCSD(T) affordable changes
  the chemistry.
- **Conformers of drug-sized molecules** and lattice energies of molecular
  crystals from fragments.

The simpler alternative at this size is DFT, so the role of DLPNO-CCSD(T) is
to check, or replace, DFT energies where functionals disagree with each
other.

## Where one determinant fails: multi-reference problems

Every method so far starts from one determinant. When two or more
determinants have comparable weight, that start is wrong, and CCSD(T) can
fail badly rather than gradually.

- **Breaking multiple bonds.** Stretch N$_2$: around twice the equilibrium
  distance, the CCSD(T) energy curve turns over and falls below the exact
  energy. A CAS(6,6) treatment of the three bonds gives a correct curve.
- **Cr$_2$.** The standard hard case. It has a formal sextuple bond, six
  weakly coupled electron pairs, a short bond (1.68 Å) and a small binding
  energy (about 1.5 eV). HF, most DFT and CCSD(T) all fail. A correct curve
  needs a large active space and dynamic correlation on top of it, and it
  took decades.
- **Diradicals.** Twisted ethylene, the square transition state of
  cyclobutadiene, and the benzynes have two electrons in two nearly
  degenerate orbitals, which needs at least two determinants.
- **Be$_2$ and C$_2$.** Small molecules with near-degenerate orbitals. Be$_2$
  is very weakly bound, and getting its curve right needs methods beyond
  CCSD(T).
- **Transition-metal clusters with many unpaired electrons.** The
  iron–sulfur clusters of proteins, the FeMo cofactor of nitrogenase, and the
  Mn$_4$CaO$_5$ cluster that splits water in photosynthesis. Their many
  low-lying spin states are beyond single-reference methods and beyond
  conventional CASSCF, so they are treated with DMRG or other near-exact
  solvers.
- **Spin-state energies** of iron complexes such as iron porphyrins, where
  DFT answers change by tens of kcal/mol with the functional.

## Excited states

TDDFT works well for the bright, low-lying valence states of ordinary organic
molecules, to about 0.3 eV. It fails in specific and well-known ways:

- **Charge-transfer excitations.** With standard functionals the energy is
  too low, sometimes by more than 1 eV, and doesn't have the right $-1/R$
  dependence on the donor–acceptor distance. Range-separated hybrids or
  EOM-CCSD fix this.
- **Double excitations.** The dark $2\,^1A_g$ state of butadiene and longer
  polyenes, which matters for carotenoids and vision, has two electrons
  excited at once. Standard TDDFT can't represent it. CASPT2 or
  higher-order coupled cluster can.
- **Conical intersections with the ground state**, which control
  photochemistry such as the isomerization of retinal. TDDFT gets their
  shape wrong, and multi-reference methods are the standard tool.

## Solids

- **Band gaps.** DFT with LDA or a GGA underestimates them: about 0.6 eV for
  silicon against 1.17 eV measured, and germanium comes out as a metal.
  Hybrid functionals and GW fix this.
- **Mott insulators.** NiO and the parent compounds of the cuprate
  superconductors are insulators because of electron repulsion on the metal
  atoms. LDA makes them metals or gives a gap far too small. DFT+U, hybrids
  or DMFT are needed.
- **CO on platinum.** GGAs put the CO molecule on the wrong site of the
  Pt(111) surface. RPA gets it right.
- **Benchmarks.** Quantum Monte Carlo is the usual reference for solids,
  where coupled cluster is still hard to apply. The energy of the uniform
  electron gas from QMC is what LDA is built on.

## One more axis: relativity

Everything above solves the non-relativistic equation. For heavy elements
that is itself the simpler level that fails. Without relativity, gold would
be silver-colored, mercury would not be liquid at room temperature, and
calculations give the lead–acid battery only a fraction of its voltage.

## How to tell which level you need

Roughly, in order:

1. Is one determinant a good start? Warning signs are stretched bonds,
   several unpaired electrons, transition metals with partly filled $d$
   shells, and a small gap between occupied and empty orbitals. If not, use
   multi-reference methods.
2. If yes, DFT with a hybrid functional and a dispersion correction is the
   default.
3. If the answer depends on which functional you choose, or you need about
   1 kcal/mol, use CCSD(T), in its local form if the molecule is large.
4. For excited states, ask the same questions again, and check for charge
   transfer and double excitations before trusting TDDFT.
