# ChatGPT (gpt-6.2-astra): brainstorm of where NNPs might fail

*ChatGPT (gpt-6.2-astra)'s brainstorm of the areas where neural network potentials might fail (step 1 of 3). Model `gpt-6.2-astra`, asked on 2026-12-05 with `prompts/brainstorm.txt`, effort `xhigh`, no web search. It took 8 min 29 s (777 input and 12699 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

**Status key:** **R** = reported for at least some interatomic potentials, not necessarily for every model named; **S** = a failure I would look for, but do not know to have been demonstrated in that specific form. The search terms are leads, not attributions of failure. For recent foundation models, record the **checkpoint, task/head, charge and spin inputs, and calculator**: a family name alone often does not specify a potential energy surface (PES).

## 1. Charge and electronic states

- **R — The inputs do not identify the state.** At the *same nuclear coordinates*, a neutral molecule, its radical cation, and its anion generally have different energies and forces. A model that sees only elements and coordinates must give one answer. It can appear to distinguish states on optimized structures by recognizing their characteristic bond lengths, yet fail on vertical ionization or immediately after electron transfer. The analogous problem occurs for spin multiplicities. This is a domain restriction of a neutral-ground-state model, not a failure on its stated task.
- **R — Correct total charge is not correct charge localization.** Two distant fragments can share the same global charge and multiplicity but have different localized electronic states. Local models can miss the influence of the distant fragment; some global charge-equilibration schemes instead transfer *too much* charge, even between effectively noninteracting fragments. Enforcing that charges sum to an integer fixes neither problem.
- **R — One smooth surface is not a set of electronic surfaces.** A spin label need not identify a particular electronic root or local spin arrangement. Near a state crossing, a fit can average incompatible forces, smooth away a sharp change, or follow a different root from the intended one. Ground-state forces alone also do not specify nonadiabatic dynamics.

**Discriminating evidence:** Use matched-coordinate charge and spin ladders; test vertical energy gaps **and force differences** before allowing relaxation. Separate a charged donor–acceptor pair to the fragment limit and test energy, force, dipole versus separation, and the ordering of alternative localized states against a state-checked reference. Agreement with one population analysis is weaker evidence: atomic partial charges are not unique observables.

**Search:** `charge blindness MLIP`, `vertical ionization electron affinity force fields`, `fractional charge dissociation`, `nonlocal charge transfer`, `spin conditioning`, `4G-HDNNP`, `SpookyNet`, `AIMNet2`, `OMol25`, `UMA`, `eSEN`.

## 2. Noncovalent forces and interaction range

- **R — The interaction can disappear while it is still chemically important.** For disconnected fragments outside the interaction range, a strictly local sum of atomic energies gives an interaction energy independent of separation and hence zero intermolecular force. More message-passing layers can extend the receptive field along a connected graph; they do not pass messages across empty space. Ion–ion, ion–dipole, induction, and dispersion tails pose different tests.
- **R — Getting a dimer well depth right need not get the interaction right.** Cancellation between exchange repulsion, electrostatics, induction, and dispersion can work at the equilibrium distance but fail on compression, rotation, or separation. Lone-pair directionality, halogen bonds, cation–π contacts, slipped π stacks, and water bridges probe different errors. These are also **intramolecular** interactions in a folded ligand.
- **R — Pair accuracy does not imply many-body response.** A third molecule can polarize the first two or change hydrogen-bond cooperativity. Fixed charges or fixed pair corrections cannot in general supply that response. Conversely, adding a dispersion or Coulomb term to a model that already learned part of it can double count it.

**Discriminating evidence:** Scan separation **and orientation**, including the repulsive wall and the tail; subtract isolated-fragment energies at the same monomer geometries. Then measure a trimer's nonadditive energy after subtracting all monomer and pair contributions. This distinguishes “wrong pair curve” from “right pairs, wrong environment” much better than a single binding-energy MAE.

**Search:** `MLIP asymptotic interaction dissociation curve`, `many-body polarization`, `S66x8`, `DES370K`, `IHB100x10`, `X40x10`, `3B-69`, `S12L`, `MB-pol`, `SO3LR`, `PhysNet`, `MACE-OFF`.

## 3. Conformers, stereochemistry and ligand strain

- **R — The wrong well wins.** Small, correlated errors in torsion, conjugation, intramolecular hydrogen bonding, and nonbonded contacts can reverse conformer order or favor compact over extended structures. Absolute molecular energies can be excellent while the much smaller *within-molecule* differences are wrong.
- **R — Optimized conformers hide the cost of distortion.** A model can reproduce low-energy minima yet underprice a twisted amide, pyramidalized center, eclipsed bond, or strained ring. That matters when estimating the cost of adopting a bound pose. One-dimensional torsion scans can also miss errors in *coupled* rotations and ring puckers.
- **R — Isomer and tautomer rankings can be wrong even at fixed composition and charge.** Moving one proton in a heterocycle changes several bond orders together; good single-bond lengths do not guarantee the right energy difference. **S:** isolated-fragment torsion accuracy may be particularly misleading for atropisomeric macrocycles in which a distant stereocenter selects the accessible torsional path.

**Discriminating evidence:** Compare energy rankings on **identical reference geometries**, then compare the minima reached by independent relaxation. Measure top-conformer recovery, pairwise gaps, two-dimensional torsion surfaces, and bound-to-free strain with a common definition of the free conformer. Test diastereomers or a ligand in a chiral environment; *equal* energies for two isolated mirror enantiomers in zero field are not evidence of failure.

**Search:** `ligand strain energy neural network potential`, `conformer reranking`, `tautomer relative energy MLIP`, `TorsionNet500`, `OpenFF QCArchive torsiondrive`, `MPCONF196`, `GMTKN55 PCONF21`, `QMugs`, `GEOM-Drugs`, `ANI-2x`, `AIMNet2`, `MACE-OFF`.

## 4. Reactivity, barriers and competing paths

- **R — A bond-free input does not make a model reactive.** Training largely in reactant and product wells leaves the intervening surface weakly constrained. A model can predict a barrier that is too low, invent an intermediate, remove a saddle, or put the saddle on a different path, even with accurate endpoint and reaction energies.
- **R — Dissociation and proton transfer visit unfamiliar environments.** Stretched bonds, partially formed bonds, undercoordination, shared protons, and concerted changes of coordination may look unlike either stable endpoint. Extrapolation can produce a false attraction at short distance, premature dissociation, or a PES hole that favors unphysical chemistry.
- **R — Accuracy on a supplied path is easier than finding the path.** If only energies at reference transition states are scored, a bad transverse force is invisible. A search on the model may leave that path entirely. **S:** even models that recover the main barrier may mispredict branching after a flat or bifurcating saddle; I would seek explicit product-distribution tests rather than infer this from barrier MAE.

**Discriminating evidence:** Start competing path or transition-state searches from the same guesses on both surfaces. Verify the saddle, its unstable mode, and the endpoints reached downhill; score failed searches as well as successful ones. Include forward and reverse barriers, separated fragments, and *relative* barriers between competing channels. At room temperature, a relative barrier error of about 1.4 kcal/mol corresponds to roughly a factor of ten in a transition-state-theory rate ratio, other factors equal.

**Search:** `MLIP false minima reactive PES`, `transition state search IRC NEB machine learned potential`, `proton transfer barrier`, `Transition1x`, `RGD1`, `BH76`, `ANI-1xnr`, `OMol25 reactivity`.

## 5. Chemical-space and size transfer

- **R — Element coverage is not chemistry coverage.** Supporting S, P, B, a halogen, or a metal does not imply support for its relevant oxidation states, valences, coordination motifs, or combinations with charged ligands. An unsupported element that triggers an error is less dangerous than a supported but poorly sampled environment that returns a plausible number.
- **R — A large dataset can have narrow effective coverage.** Millions of correlated distortions around neutral minima provide little information about other scaffolds, strained motifs, radicals, salts, or protein-bound ligand geometries. An inorganic bulk dataset can supply an excellent element embedding while supplying very little evidence about the element in an organic molecule.
- **R — The representation itself can discard distinctions.** Some finite-body-order or pooled local descriptors map distinct environments to the same features. No amount of refitting of those features separates the cases. Descriptor degeneracies have been demonstrated; **S:** how often near-degeneracies, rather than missing examples, explain medicinal-chemistry failures of current equivariant models remains unclear.
- **R — Size transfer has two different failure modes.** A model need not be size-consistent if it uses inappropriate global normalization or conditioning. Even an exactly extensive local model can accumulate a small *systematic* motif error along an oligomer or peptide. The latter is not a violation of extensivity.

**Discriminating evidence:** Hold out entire scaffolds, functional-group combinations, coordination motifs, and size ranges, not random conformers. Test noninteracting copies for additivity, homologous series for accumulated bias, and matched small/large fragments for transfer of the *same local distortion*. Report separately what was unsupported, rejected, and silently predicted badly.

**Search:** `drug-like chemical space transferability MLIP`, `leave scaffold out interatomic potential`, `atomic descriptor degeneracy body order`, `size consistency`, `COMP6 DrugBank`, `SPICE`, `SPICE 2`, `QMugs`, `ANI-1ccx`, `MACE-MP molecular transfer`, `UMA OMol25`.

## 6. Liquids, solutions and free energies

- **R — A stable liquid can be the wrong liquid.** A slight bias per solvent contact changes cohesion, density, coordination, compressibility, or the balance of contact and solvent-separated ion pairs. A good first radial-distribution peak is compatible with wrong diffusion, mixture behavior, or excess chemical potential. Neat water is not a sufficient test of a drug in aqueous cosolvent.
- **R — Free energies depend on where the errors occur.** A small energy bias concentrated in one solvation shell or one conformer changes its Boltzmann weight repeatedly. Errors may cancel in one solvent and add in another. Good force MAE on ordinary snapshots need not predict hydration free energies, partitioning, or populations of rare substates.
- **R — Sampling can either hide or imitate PES error.** A trapped trajectory gives a convincing but basin-specific answer. A perturbative correction to a higher-level Hamiltonian can be dominated by a handful of frames if the two ensembles barely overlap. More frames from the *same trapped basin* do not resolve either problem.
- **R — The comparison may describe different physical systems.** Classical nuclei versus nuclear quantum effects, different salt concentrations or protonation equilibria, standard-state conventions, and electrostatic finite-size or potential-reference conventions for ions can all masquerade as ML error. A gas-phase proton affinity is not a solution pKa.

**Discriminating evidence:** Test multiple temperatures, compositions, and box sizes; combine densities and structural distributions with transfer free energies or ion-pair potentials of mean force. Use independent replicas from different basins, forward/reverse or overlap diagnostics, and reference single points on configurations sampled by **both** Hamiltonians. Match experimental state and conventions before assigning the residual to the potential.

**Search:** `MLIP liquid overstructuring`, `ion pairing potential of mean force`, `hydration free energy neural network potential`, `phase space overlap effective sample size`, `FreeSolv`, `MNSol`, `SAMPL`, `ThermoML`, `SO3LR`, `MACE-OFF liquids`.

## 7. Biomolecular embedding and NNP/MM

- **R — The ligand PES may be blind to the pocket.** In mechanical embedding, an isolated-ligand NNP plus MM cross interactions can feel a classical ligand–protein attraction while its *internal electronic distribution* cannot respond to the pocket field. An ionized side chain or metal can then change a torsional preference, proton affinity, or reaction barrier in reality but not in the hybrid model.
- **R — The partition can omit or double count interactions.** Replacing “the ligand energy” requires a precise decision about intraligand nonbonded and 1–4 terms, cross-boundary bonded terms, link atoms, long-range electrostatics, and polarization. Including an environment field in the NNP energy without its corresponding force on MM sites gives inconsistent dynamics.
- **R — The answer can depend on where the boundary is cut.** A fixed small region cannot describe charge transfer or proton exchange across it. Including a conserved water or charged residue in the NNP region can change the answer substantially. **S:** checkpoint choice and boundary choice may compensate on one binding series and then fail together on another.

**Discriminating evidence:** Hold ligand coordinates fixed and switch on, reverse, or move an external field or pocket charge. Compare embedded **energies and forces on both sides** to a larger-region QM/MM or whole-cluster reference. Enlarge the region residue by residue. For binding free energies, compare the same MM setup and sampling protocol with and without the NNP substitution; otherwise an apparent ligand-PES improvement is hard to localize.

**Search:** `NNP/MM mechanical electrostatic embedding`, `ML/MM polarized ligand`, `electrostatically embedded neural network potential`, `QM region convergence`, `ANI-2x relative binding free energy`, `OpenMM-ML`, `SPICE solvated amino acids`, `SAMPL host guest`.

## 8. Molecular crystals and polymorphs

- **R — Cohesion and polymorph ordering are different targets.** Two packings can have similar lattice energies through cancellation between intramolecular strain and intermolecular attraction. A model can predict reasonable absolute cohesion yet reverse the ordering, especially for flexible molecules, hydrogen-bond networks, salts, hydrates, and solvates.
- **R — Good energies at supplied cells do not ensure good crystal relaxation.** Wrong virials or shear curvatures can drive the cell toward the wrong volume, layer slip, symmetry, or packing. A model trained mostly on isolated molecules may never have seen such strain; one trained mostly on inorganic crystals may not price the concurrent conformer change correctly.
- **R — Static and finite-temperature rankings can disagree without either calculation being numerically wrong.** Soft lattice modes, disorder, zero-point energy, and thermal expansion affect polymorph free energies. Experimental sublimation enthalpy is not directly a static electronic lattice energy. **S:** the systematic softening seen for some out-of-domain inorganic MLIPs is worth testing specifically for organic shear and librational modes, not assuming it carries over.

**Discriminating evidence:** Evaluate interaction and conformational-strain contributions separately. Compare fixed-cell energies, fully relaxed structures and stresses, energy–volume/strain curves, phonons, and polymorph gaps. Start from competing packings, not only the observed structure. The transferable lesson from inorganic tests is about **derivatives under strain**, not inorganic phase diagrams.

**Search:** `molecular crystal MLIP polymorph ranking`, `crystal structure prediction cell relaxation`, `lattice energy conformational strain`, `X23`, `X23b`, `CCDC CSP blind tests`, `systematic softening universal MLIP`, `MACE-MP`, `MACE-OFF`, `MatterSim`, `Orb`.

## 9. Optimization, stationary points and curvature

- **R — An optimizer can converge tightly to the wrong answer.** A small systematic force along a soft direction can cause a large geometry change. Conversely, noisy forces or a kink can prevent tight convergence on an otherwise reasonable structure. Nonconvergence, migration to a different *physical* basin, and convergence to a spurious minimum are three different outcomes.
- **R — Accurate energies and first derivatives do not fix the Hessian.** Small short-wavelength ripples in energy can cause large curvature errors. A cutoff smooth enough for continuous forces need not have continuous second derivatives. Soft torsions, intermolecular modes, and imaginary-mode counts are particularly sensitive; a tolerable mean error in stretching frequencies can conceal these failures.
- **R — Wrong curvature propagates into thermochemistry.** A false imaginary mode changes stationary-point classification; a nearly free rotor treated as a slightly harder or softer harmonic vibration can change an entropy estimate substantially. Harmonic-versus-anharmonic error must be separated from PES error. Likewise, IR intensities need dipole derivatives, not just an accurate PES.

**Discriminating evidence:** Cross-evaluate gradients: compute the reference gradient at the NNP minimum and vice versa. Reoptimize from several shared starts, match basins, and report gradient norms and failures alongside aligned RMSDs. Compare mass-weighted eigenvalues **and mode subspaces** at matched geometries; vary the finite-difference step before declaring a soft or imaginary mode real.

**Search:** `MLIP geometry optimization residual DFT force`, `spurious imaginary frequencies`, `Hessian vibrational benchmark machine learning force fields`, `cutoff smoothness phonons`, `OpenFF QCArchive OptimizationDataset`, `eSEN smoothness`.

## 10. Dynamics and numerical integrity

- **R — Forces may not integrate to the reported energy.** Direct force prediction can be accurate pointwise without being conservative. Even for an energy-gradient architecture, a wrapper can use inconsistent forces, stress, units, or periodic images. Nonzero work around a closed coordinate loop is more diagnostic than simply observing a hot trajectory.
- **R — Rare configurations dominate long-run reliability.** A short trajectory may never visit a bad repulsive wall, stretched bond, or extrapolative PES hole. Once visited, it can cause atomic overlap, fragmentation, irreversible collapse, or an apparently stable *unphysical* structure. A thermostat can hide energy injection; excellent energy conservation can equally well preserve dynamics on a wrong surface.
- **R — The calculator and integrator matter.** Stale neighbor lists, abrupt neighbor caps, wrapping errors, precision loss, large timesteps, or constraints can produce or mask a failure absent in standalone single points. Rotation, atom reordering, or moving a molecule through a periodic boundary should not change scalar energy when the operation leaves the physics unchanged.

**Discriminating evidence:** Compare calculator forces with finite differences of its own energy, check closed-loop work and symmetry transformations, then do replicated NVE timestep/precision sweeps before NVT production. Report survival versus simulated time, size, and temperature, with reference evaluations near the **first** abnormal event. Long-time atom-by-atom divergence between two chaotic trajectories is not by itself a failure; compare invariants, distributions, and rates.

**Search:** `ML force field MD stability time to failure`, `holes in machine learned potential energy surfaces`, `direct forces nonconservative energy drift`, `neighbor list cutoff smoothness`, `MD17`, `rMD17`, `MD22`, `eSEN`, `Orb conservative`, `ASE calculator`.

## 11. Electronic-structure targets and label fidelity

- **R — The model can faithfully learn the wrong chemistry.** The parent method can underbind dispersive contacts, delocalize a charge, give wrong spin gaps or proton-transfer barriers, or suffer basis-set superposition error. A more accurate fit to those labels need not move closer to experiment. Even a usually excellent single-reference method is not automatically a gold standard for a breaking bond.
- **R — Some labels are not points on one consistent PES.** SCF root switching, spin contamination, loose convergence, poorly described diffuse anions, and inconsistent dispersion, basis, or boundary settings can create jumps or contradictory energy/force labels. Difficult geometries may instead disappear because reference calculations failed, leaving a deceptively clean dataset.
- **R — A multitask model can be asked the wrong question.** Gas-phase electronic energy, periodic total energy under a specified convention, and solvent-effective energy are not interchangeable. Mixing levels without adequate conditioning, selecting the wrong head, or running a delta model with the wrong baseline can give internally smooth but chemically irrelevant predictions.

**Discriminating evidence:** Make a **three-way** comparison: NNP versus its actual training-level method, then that method versus a better reference on the *same geometries*. Audit electronic states, convergence and discarded jobs; recompute suspicious neighboring points with consistent settings. This distinguishes learning error, bad labels, and a genuine reference-method ceiling.

**Search:** `reference level ceiling machine learning potential`, `SCF failures spin contamination molecular dataset`, `delta learning baseline`, `ANI-1x ANI-1ccx`, `SPICE level of theory`, `QMugs`, `OMol25 theory`, `UMA task head`, `GMTKN55`.

## 12. Loss functions and energy bookkeeping

- **R — The loss rewards a different error from the user's error.** Per-atom energy loss can give little weight to a localized chemical event in a large molecule. Pooled Cartesian force loss can be dominated by many ordinary components while a small systematic torsional force decides the conformer ranking. Energy/force/stress weighting and downweighting high-force outliers change which parts of the surface are sacrificed.
- **R — Derivative supervision leaves energy offsets poorly constrained.** Forces do not determine offsets between different compositions or electronic states. Even within one composition, sparse force data in isolated wells do not anchor their relative depths if the intervening surface is unsampled. Energy-only training has the converse problem: many interpolants fit sampled values with different slopes.
- **R — Energy conventions can imitate chemical success or failure.** Elementwise reference shifts cancel in a stoichiometrically balanced comparison using one convention, but not in arbitrary comparisons of absolute totals from different models. Charge- or task-dependent offsets can corrupt ionization or fragment energies despite good geometries. Learned “atomic energies” are not uniquely measurable contributions.

**Discriminating evidence:** With architecture and data fixed, vary the loss, offsets, and energy/force supervision. Evaluate matched conformer, reaction, ionization, and strain differences in physical units per event, plus force projections along the relevant coordinate. Check balanced energy cycles and separated-fragment limits rather than comparing raw total-energy columns across checkpoints.

**Search:** `energy force loss weighting interatomic potential`, `force-only integration constants`, `per atom versus total energy error`, `atomic reference energies E0`, `atomization energy offsets MLIP`, `force matching torsional forces`, `MACE E0s`.

## 13. Benchmark validity and failure detection

- **R — Interpolation can be reported as generalization.** Random splits can put neighboring trajectory frames, conformers of the same molecule, or near-identical crystal packings on both sides. A public benchmark may also overlap foundation-model pretraining. “Unseen geometry,” “unseen scaffold,” and “unseen chemistry” are very different claims.
- **R — The metric or denominator can conceal the failure.** Total-energy correlation across differently sized molecules is easy to inflate. Mean per-atom error hides tails; an average over successful optimizations omits crashes, changed connectivity, unsupported molecules, and timeouts. Reference-generated geometries never test which implausible structures the model itself will seek out.
- **R — Confidence is not a guaranteed alarm.** Ensemble members trained on the same data and reference can agree on the same false minimum. Distance in a learned embedding and force disagreement may be useful in distribution but uncalibrated for ions, reactions, or new elements. **S:** a confidence threshold tuned on single points may be especially poor at predicting *trajectory* failure, where there are many opportunities for one false negative.

**Discriminating evidence:** Use deduplicated scaffold-, trajectory-, composition-, or time-held-out sets, plus blinded prospective runs. Publish all attempts and reasons for exclusion; report per-molecule distributions, tail errors, rank reversals, and catastrophic-failure rates. For uncertainty, plot error versus retained coverage **on the target chemistry**, including how many dangerous cases pass the proposed cutoff. Pair single-point tests with at least one task in which the model chooses its own geometries.

**Search:** `MLIP benchmark data leakage conformer split`, `foundation potential pretraining overlap`, `single point versus downstream molecular dynamics`, `MLIP uncertainty calibration risk coverage`, `ensemble overconfidence active learning`, `COMP6`, `MD22`, `OMol25 out of distribution`, `UMA`, `eSEN`.

```json
[
  {
    "slug": "charge-and-states",
    "name": "Charge and electronic states",
    "failure_modes": [
      "Identical coordinates require different energies and forces for different charge or spin states.",
      "Correct global charge masks wrong localization or fractional transfer at dissociation.",
      "A smooth single-state fit averages roots or misses electronic-state crossings."
    ],
    "search_terms": ["charge blindness MLIP", "vertical ionization force differences", "fractional charge dissociation", "spin conditioning", "4G-HDNNP", "SpookyNet", "AIMNet2", "OMol25", "UMA", "eSEN"]
  },
  {
    "slug": "noncovalent-forces-and-range",
    "name": "Noncovalent forces and interaction range",
    "failure_modes": [
      "Finite-range representations lose long-range forces between disconnected fragments.",
      "Equilibrium dimer accuracy hides wrong angular dependence, repulsion or tails.",
      "Pair fits miss many-body polarization, while added physical terms can double count interactions."
    ],
    "search_terms": ["asymptotic interaction curve MLIP", "many-body polarization", "S66x8", "DES370K", "IHB100x10", "X40x10", "3B-69", "S12L", "SO3LR", "PhysNet"]
  },
  {
    "slug": "conformers-and-strain",
    "name": "Conformers, stereochemistry and ligand strain",
    "failure_modes": [
      "Small correlated errors misrank compact and extended conformers.",
      "Low-energy minima hide wrong torsional, ring-puckering and bound-pose strain costs.",
      "Coupled stereochemical preferences and tautomer gaps are wrong at fixed composition."
    ],
    "search_terms": ["ligand strain energy MLIP", "conformer reranking", "tautomer relative energy", "TorsionNet500", "OpenFF QCArchive torsiondrive", "MPCONF196", "QMugs", "GEOM-Drugs", "ANI-2x", "MACE-OFF"]
  },
  {
    "slug": "reactivity-and-barriers",
    "name": "Reactivity, barriers and competing paths",
    "failure_modes": [
      "Accurate endpoints conceal wrong barriers, intermediates and saddle locations.",
      "Unfamiliar coordination along reactive paths produces holes or spurious chemistry.",
      "A model scored only on a supplied path may find a different path or product itself."
    ],
    "search_terms": ["reactive PES false minima", "transition state search IRC NEB MLIP", "proton transfer barrier", "Transition1x", "RGD1", "BH76", "ANI-1xnr", "OMol25 reactivity"]
  },
  {
    "slug": "chemical-space-and-size",
    "name": "Chemical-space and size transfer",
    "failure_modes": [
      "Supported elements appear in unsupported valence, charge or coordination environments.",
      "Correlated training structures leave chemical motifs and combinations untested.",
      "Insufficient descriptors make distinct environments indistinguishable.",
      "Size inconsistency or accumulated motif bias spoils transfer to larger systems."
    ],
    "search_terms": ["leave scaffold out MLIP", "atomic descriptor degeneracy body order", "size consistency interatomic potential", "COMP6 DrugBank", "SPICE 2", "QMugs", "ANI-1ccx", "MACE-MP molecular transfer", "UMA OMol25"]
  },
  {
    "slug": "liquids-and-free-energies",
    "name": "Liquids, solutions and free energies",
    "failure_modes": [
      "Contact biases give wrong liquid cohesion, mixture properties or ion pairing.",
      "State-dependent PES errors distort Boltzmann populations and transfer free energies.",
      "Trapping and poor ensemble overlap hide or imitate potential error.",
      "Nuclear treatment, standard states or ionic conventions mismatch the comparison."
    ],
    "search_terms": ["MLIP liquid overstructuring", "ion pairing potential of mean force", "hydration free energy NNP", "phase space overlap effective sample size", "FreeSolv", "MNSol", "SAMPL", "ThermoML", "SO3LR"]
  },
  {
    "slug": "biomolecular-embedding",
    "name": "Biomolecular embedding and NNP/MM",
    "failure_modes": [
      "An isolated-region NNP misses polarization by the biomolecular environment.",
      "Hybrid bookkeeping omits or double counts interactions or environmental forces.",
      "Boundary placement prevents charge or proton exchange and changes the result."
    ],
    "search_terms": ["NNP/MM mechanical electrostatic embedding", "ML/MM polarized ligand", "QM region convergence", "ANI-2x relative binding free energy", "OpenMM-ML", "SPICE solvated amino acids", "SAMPL host guest"]
  },
  {
    "slug": "molecular-crystals",
    "name": "Molecular crystals and polymorphs",
    "failure_modes": [
      "Errors in strain and cohesion cancel differently between competing packings.",
      "Incorrect stress or soft-mode curvature drives the wrong relaxed cell.",
      "Static rankings are mistaken for finite-temperature polymorph stability."
    ],
    "search_terms": ["molecular crystal MLIP polymorph ranking", "crystal structure prediction cell relaxation", "X23", "X23b", "CCDC CSP blind tests", "systematic softening universal MLIP", "MACE-MP", "MACE-OFF", "MatterSim", "Orb"]
  },
  {
    "slug": "optimization-and-curvature",
    "name": "Optimization, stationary points and curvature",
    "failure_modes": [
      "Biased or noisy gradients move minima, create false basins or prevent convergence.",
      "Small PES ripples and insufficiently smooth cutoffs corrupt Hessians and mode counts.",
      "Soft-mode errors propagate into vibrational and thermochemical predictions."
    ],
    "search_terms": ["geometry optimization residual DFT force MLIP", "spurious imaginary frequencies", "Hessian vibrational benchmark machine learning force fields", "cutoff smoothness phonons", "OpenFF QCArchive OptimizationDataset", "eSEN smoothness"]
  },
  {
    "slug": "dynamics-and-numerics",
    "name": "Dynamics and numerical integrity",
    "failure_modes": [
      "Nonconservative or inconsistent forces produce nonzero loop work and energy drift.",
      "Rare trajectory excursions find repulsive-wall failures and PES holes.",
      "Neighbor lists, periodic images, precision, units or timesteps introduce calculator failures."
    ],
    "search_terms": ["ML force field time to failure", "PES holes molecular dynamics", "direct forces nonconservative energy drift", "neighbor list cutoff smoothness", "MD17", "rMD17", "MD22", "eSEN", "Orb conservative", "ASE calculator"]
  },
  {
    "slug": "reference-and-labels",
    "name": "Electronic-structure targets and label fidelity",
    "failure_modes": [
      "The model reproduces systematic electronic-structure errors.",
      "SCF failures, root switches or inconsistent settings corrupt or selectively remove labels.",
      "A wrong task head, boundary convention or delta baseline selects a different PES."
    ],
    "search_terms": ["reference level ceiling machine learning potential", "SCF failures spin contamination molecular dataset", "delta learning baseline", "ANI-1x ANI-1ccx", "SPICE level of theory", "QMugs", "OMol25 theory", "UMA task head", "GMTKN55"]
  },
  {
    "slug": "losses-and-energy-offsets",
    "name": "Loss functions and energy bookkeeping",
    "failure_modes": [
      "Pooled energy and force losses underweight chemically decisive differences.",
      "Force supervision leaves offsets or unsampled inter-basin energy gaps unconstrained.",
      "Incompatible energy references corrupt fragment or charge-changing comparisons."
    ],
    "search_terms": ["energy force loss weighting interatomic potential", "force-only integration constants", "per atom versus total energy error", "atomic reference energies E0", "atomization energy offsets MLIP", "force matching torsional forces", "MACE E0s"]
  },
  {
    "slug": "benchmarks-and-failure-detection",
    "name": "Benchmark validity and failure detection",
    "failure_modes": [
      "Correlated splits and pretraining overlap disguise interpolation as transfer.",
      "Mean errors, supplied geometries and omitted failed runs hide downstream failures.",
      "Shared model bias and out-of-domain miscalibration defeat confidence alarms."
    ],
    "search_terms": ["MLIP benchmark data leakage conformer split", "foundation potential pretraining overlap", "single point versus downstream molecular dynamics", "MLIP uncertainty calibration risk coverage", "ensemble overconfidence active learning", "COMP6", "MD22", "OMol25 out of distribution", "UMA", "eSEN"]
  }
]
```
