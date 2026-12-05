# ChatGPT (gpt-6.2-astra): where neural network potentials fail

*ChatGPT (gpt-6.2-astra)'s final report (step 3 of 3), written from [its brainstorm](gpt-6.2-astra/brainstorm.md) and its 13 literature searches, which are listed at the end. Model `gpt-6.2-astra`, asked on 2026-12-05 with `prompts/report.txt`, effort `high`, no web search. It took 4 min 12 s (121729 input and 16373 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../README.md) says so.*

---

## Areas considered and found

All 13 brainstormed areas have supporting literature. **What is often missing is not an example of failure, but its incidence:** a paper can establish that a charged ligand collapses, a saddle disappears, or a crystal packing is lost without establishing how often this happens in a drug program.

Counts are for the supplied search through **5 December 2026**. A journal article and its preprint count once within an area; a paper found in several areas counts in each relevant row. Technical reports, tutorials and blogs are shown separately. The last four rows identify distinct findings that emerged during the search; they are subsets, not additional papers to add to the totals.

| Area | Origin | Papers found | Verdict |
|---|---|---:|---|
| 1. Charge and electronic states | Brainstorm | 37 + 1 tutorial | Strong matched-coordinate and fragment-separation evidence; much thinner for competing electronic states in intact protein sites. |
| 2. Noncovalent forces and interaction range | Brainstorm | 40 + 1 technical blog | Strong for ionic contacts, repulsive walls, separated fragments and water; no single architecture wins for all observables. |
| 3. Conformers, stereochemistry and ligand strain | Brainstorm | 40 + 2 technical reports/blogs | Strong direct drug evidence for false low-strain assignments and wrong conformer gaps; sparse for matched diastereomers. |
| 4. Reactivity, barriers and competing paths | Brainstorm | 38 | Strong, denominator-based evidence for wrong saddles and barriers in gas-phase organics; much less for solution selectivity. |
| 5. Chemical-space and size transfer | Brainstorm | 32 + 1 course report | Strong for identifiable missing motifs, charge environments and size effects; no universal atom-count limit. |
| 6. Liquids, solutions and free energies | Brainstorm | 43 | Strong for water, common solvents, neutral hydration and selected salts; sparse for ionizable drugs in mixed solvents. |
| 7. Biomolecular embedding and NNP/MM | Brainstorm | 35 | Controlled evidence for region-size and electrostatic-response errors; affinity gains depend on target and MM baseline. |
| 8. Molecular crystals and polymorphs | Brainstorm | 38 + 1 online benchmark | Strong pharmaceutical evidence that retaining, finding and ranking a packing are different tasks; fewer thermal than static tests. |
| 9. Optimization, stationary points and curvature | Brainstorm | 37 + 1 technical blog | Strong evidence for nonconvergence, wrong basins and incorrect Hessian indices; modern molecular models also give good frequencies on defined sets. |
| 10. Dynamics and numerical integrity | Brainstorm | 38 + 1 numerical blog | Direct evidence for nonconservative work, rare catastrophic events and stable but wrong dynamics; no common long-time failure rate. |
| 11. Electronic-structure targets and label fidelity | Brainstorm | 28 + 2 technical blogs | Strong evidence both for inherited reference errors and for failures of the model to reproduce a sound reference. |
| 12. Loss functions and energy bookkeeping | Brainstorm | 33 | Controlled evidence for offset ambiguities, weak-force underweighting and task-specific losses; several proposed ligand-level causal links remain untested. |
| 13. Benchmark validity and failure detection | Brainstorm | 38 + 1 technical blog | Strong evidence that split, metric, denominator and uncertainty calibration change the conclusion. |
| Excess electron density far from any atom | Search; within 1 | 2 contrasting studies | Direct organic-electrolyte example; a specialized water PES can nevertheless learn the nuclear response without an electron particle. |
| A noninteracting spectator corrupts an excitation spectrum | Search; within 1 | 1 | Explicit size-consistency test for excited states; not a general failure rate for ground-state molecular potentials. |
| Recrossing after a correctly sampled barrier crossing | Search; within 4 | 1 direct rate study | Demonstrated against full-dimensional reference surfaces; distinct from barrier error or branching into different products. |
| System size changes the meaning of an uncertainty alarm | Search; within 13 | 1 direct size study | Averaging can hide a bad site; taking a maximum can flag ordinary large systems. No validated protein-wide threshold follows. |

**Brainstormed failure modes for which the specific proposed demonstration was not found:**

- Wrong local spin arrangement at fixed coordinates, total charge **and** multiplicity in a realistic protein active site; a drug-anion error traced specifically to an insufficiently diffuse training basis.
- Remote stereocontrol selecting the wrong rotational path in an atropisomeric macrocycle; a broad matched medicinal-diastereomer gap test; isolation of amide twist versus nitrogen pyramidalization as the cause of a drug strain error.
- Wrong nonadditive energy of a conserved ligand–water–residue bridge across the named checkpoints; quantitative attribution of a drug-contact error to double counting after adding dispersion or induction.
- A common post-saddle branching comparison for the foundation checkpoints. Branching **has** been tested with system-specific potentials; the missing experiment is the matched foundation-model comparison.
- A prospective drug-scaffold failure rate attributable to descriptor collisions; a specified ligand ranking reversed by Cartesian force weighting alone, or a local ligand event missed because of per-atom normalization alone.
- An accidentally retained ligand 1–4 term or omitted return force on MM atoms with a measured binding error; a controlled protein–ligand transfer event across the wrong side of a fixed cut; checkpoint and boundary errors shown to cancel on one binding series and fail on another.
- A general, one-sign softening of organic crystal shear or librations. There are individual soft modes, **and counterexamples**. Nor was there a matched drug benchmark assigning hindered-rotor entropy errors or false soft modes specifically to a released checkpoint’s cutoff.
- A named molecular production failure isolated to a stale neighbor list, atom reordering, periodic wrapping, stress-unit conversion, or an accidentally swapped inference-time Δ-model baseline. Related, but different, implementation failures are documented.
- A particular OMol25 ionization error cured solely by restoring a forgotten reference constant; a real chemical pathway shown to have been lost specifically because its high-force examples were clipped; a drug electronic-PES test isolating the force-only offset between disconnected wells.
- A prospective single-point confidence threshold validated for **advance warning** of long drug or protein trajectory failures. There is partial negative evidence in aqueous salt, not a general alarm benchmark.

## Summary

**Trust an NNP for a specified decision, not for “the molecule.”** The strongest positive result for current molecular models is also a useful statement of the limit: UMA-m-1.1, UMA-s-1.1 and Orb-v3-omol achieved below 1 kcal/mol mean absolute error on every subset of a molecular benchmark of **within-system energy differences**. That is good evidence for comparing sampled geometries of the same system. It does not validate subtracting a cation from a neutral, separating a ligand from its binding partner, or finding the same lowest-energy structure as quantum chemistry.

For medicinal chemistry, the most consequential false reassurance is a **good-looking geometry**. ANI-2x produced reasonable folded and extended structures of melagatran while missing their energy gap by 28.6 kcal/mol. MACE-OFF23(L) priced a 33.6 kcal/mol distorted drug conformer at 6.9. Ordinary neutral biaryl scans, by contrast, can be very good. Use NNPs to generate and relax a diverse ensemble, but test whether the intended **whole-ligand** strain filter rejects expensive poses. For an ionizable ligand, define the unbound state in the intended solvent: even an exact vacuum PES can give the wrong strain for that question.

**Charge, phase and electronic state are first-order choices.** A neutral cell can contain a salt; a net-neutral ligand can contain an internal ion pair; a multiplicity need not identify an electronic root. A total-charge input solves only the first problem of telling states apart. Charge-aware models have stabilized like-charged fragments or placed the charge on the wrong fragment. Conversely, a missing bare-ion tail does not imply a wrong *screened* ion-pair free energy in bulk water. Test the actual state and environment rather than selecting a model from its element list or the word “polarizable.”

**Let the model choose some of the test geometries.** An optimizer, trajectory or reaction search can discover a false well absent from every reference snapshot. A converged string need not connect the intended reaction; an observed crystal packing can disappear before DFT reranking; a liquid can remain stable with the wrong diffusion or even the wrong phase. Higher-level single points are useful **if the geometry or basin survives**. For consequential decisions, verify selected minima, saddle endpoints, charged contact geometries and crystal packings by reoptimization as well as rescoring.

A practical acceptance test is to **record the exact checkpoint, task/head, charge, multiplicity, calculator, electrostatics, precision and simulation protocol**; compare on common geometries to both the actual training method and a better reference; then run the intended workflow on representative successes **and difficult cases**. Include an inexpensive conventional baseline, all failed attempts, replicate sampling where appropriate, and the observable in its natural units per ligand, reaction or crystal molecule. There is strong evidence that this procedure changes model selection. There is no evidence for one overall winner across strain, affinity, kinetics and polymorph stability.

## Findings by area

The papers below are selected for the claims they establish, not counted again as independent replications when the same study bears on several areas. MAE denotes mean absolute error; MD is molecular dynamics; a potential of mean force (PMF) is a solvent- or ensemble-averaged free-energy profile, not a bare interaction curve.

### 3. Conformers, stereochemistry and ligand strain

**A false low-strain assignment is a real drug-screening failure, even when bond lengths and overall RMSD look good.** In Drug20, 140 conformers of 20 drug-like molecules were evaluated against coupled-cluster-quality internal energies on solution-derived geometries. ANI-2x and MACE-OFF23(L) detected low-energy structures with 89% and 95% sensitivity, but rejected high-energy structures with only 61% and 63% specificity; GFN2-xTB reached 80% specificity. The melagatran error involved an internal carboxylate–amidine contact. The 33.6 → 6.9 kcal/mol MACE error involved folding and disrupted conjugation; a different cis-amide was much better predicted. Neither example establishes a universal amide penalty. On intentionally strained adenosine, benzylpenicillin and efavirenz, even a high rank correlation concealed large errors in the *price* of distortion.

- Linghan Kong and Richard A. Bryce (2025), *Discriminating High from Low Energy Conformers of Druglike Molecules: An Assessment of Machine Learning Potentials and Quantum Chemical Methods*, ChemPhysChem, DOI `10.1002/cphc.202400992`.
- Rebecca R. Brew et al. (2025), *Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.5c00015`.

**Fragment torsions often work; they are not whole-ligand validation.** On supported biaryl drug fragments, ANI-1ccx and ANI-2x gave roughly 0.5 kcal/mol profile RMSD. Conversely, on two-angle landscapes of aspirin, paracetamol and salicylic acid, training on ordinary trajectories left the regions between wells poorly covered; sampling the coupled torsions and barriers improved the resulting free-energy surfaces. The newer molecular heads also matter: on the *same three* Wiggle150 molecules, the Rowan technical benchmark lists UMA-medium-1.1 at 0.88 kcal/mol MAE with `omol` versus 5.01 with the OMC task. This is not an independent expansion of Wiggle150.

- Shae-Lynn J. Lahey et al. (2020), *Benchmarking Force Field and the ANI Neural Network Potentials for the Torsional Potential Energy Surface of Biaryl Drug Fragments*, Journal of Chemical Information and Modeling, ChemRxiv `10.26434/chemrxiv.12780056.v1`.
- Christopher D. Williams et al. (2024), *Stable and accurate atomistic simulations of flexible molecules using conformationally generalisable machine learned potentials*, Chemical Science, DOI `10.1039/D4SC01109K`.
- Rowan Scientific (checked 2026), *All Wiggle150 Results*, [technical benchmark report](https://benchmarks.rowansci.com/benchmarks/wiggle150).

**A vacuum minimum can be the wrong reference for strain, even if calculated correctly.** In particular, a free charged ligand can collapse around an internal ion pair in vacuum. Using AIMNet2-CPCM and searching for the free conformer in the same continuum gave a strain MAE of 0.94 kcal/mol against the specified QM comparison; the median estimate across 7,887 PDB ligands was 4.0 kcal/mol. A continuum classical model removed much of the same bias. These are not measurements of the absolute free-energy cost of binding.

- Hatice Gokcan and Olexandr Isayev (2026), *Efficient and Accurate Ligand Strain Calculations in Solution with the AIMNet2 Neural Network Potential*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.6c02468`.

**Tautomers, ring puckers and stereoisomers are different tests.** Changing the training chemistry changed gas-phase tautomerization MAEs from 1.68 to 4.59 kcal/mol in fits using the *same* PhysNet architecture. ANI-2x overstabilized the inverted β-glucose chair by 7.0 kcal/mol at reference geometry, while ANI-1ccx reproduced six chair-to-chair profiles with 0.9 kcal/mol MAE. An NNP-assisted atropisomer workflow classified over 90% correctly, but used DFT single points at the extrema. None of these tests establishes broad diastereomer ranking or remote stereocontrol. Explicit-water tautomer results are under area 6.

- Luis Itza Vazquez-Salazar et al. (2021), *Impact of the Characteristics of Quantum Chemical Databases on Machine Learning Prediction of Tautomerization Energies*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.1c00363`.
- Linghan Kong and Richard A. Bryce (2022), *Modeling pyranose ring pucker in carbohydrates using machine learning and semi-empirical quantum chemical methods*, Journal of Computational Chemistry, DOI `10.1002/jcc.27000`.
- Ty Balduf et al. (2026), *Prediction of Atropisomerism for Drug-like Molecules*, Journal of Chemical Information and Modeling, PubMed `41544206`.

### 1. Charge and electronic states

**First ask whether the inputs distinguish the intended states; then test whether their differences are accurate.** Removing electronic embeddings made singlet and triplet CH₂ share one surface, correct for neither. Even when charge and spin are supplied, errors remain chemically significant. On the revised OMol25 metal-complex/electrolyte-cluster challenge, matched-coordinate ionization/electron-affinity and spin-gap MAEs were respectively **3.36 and 7.01 kcal/mol** for eSEN-md-direct, OMol-0; **3.15 and 7.73** for UMA-M-1.1, `omol`; and **7.81 and 10.12** for MACE-OMOL-L-0. OMol25 also tests the *change in forces*. These are vertical cluster differences against DFT, not aqueous redox potentials or a charge ladder for ordinary drugs.

- Oliver T. Unke et al. (2021), *SpookyNet: Learning force fields with electronic degrees of freedom and nonlocal effects*, Nature Communications, DOI `10.1038/s41467-021-27504-0`.
- Daniel S. Levine et al. (2025, revised March 2026), *The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models*, arXiv `2505.08762`.

**Correct total charge does not ensure correct fragment chemistry.** In dissociation scans, models without atomic charge resolution could bind two like-charged halides. The opposite error occurred for neutral Cl₂ with distant chlorides in a water cluster: MACE-OMOL, UMA-S-1P1 and OrbMol stretched Cl₂ from about 2 Å to over 4 Å on relaxation; MACE-POLAR-1 preserved it. Yet charge equilibration is not a universal remedy: AIMNet2 failed to approach neutral organic donor and acceptor fragments where DFT did. In aqueous Fe salts a local fit used nearby counterions as a proxy for oxidation state; moving them away made two distinct hydration-shell distances collapse to one.

- Ericka Roy Miller et al. (2026), *Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.6c00719`.
- Ilyes Batatia et al. (2026), *MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry*, arXiv `2602.19411`.
- Carson Farmer and Hector Medina (2026), *Neural Constrained Charge Equilibration for Extracting Charge Transport Parameters from Machine Learned Interatomic Potentials*, ACS Omega, DOI `10.1021/acsomega.6c04842`.
- Emir Kocer et al. (2024), *Machine learning potentials for redox chemistry in solution*, arXiv `2410.03299`.

**Good one-electron or geometric results do not validate two-electron or protonation energetics.** On one experimental solution set, UMA-s/`omol` gave 0.050 V MAE for one-electron transfer but 1.449 V for two-electron transfer. Parent-DFT rescoring helped in some cases: the problem was not always the solvation model or the parent functional. For gas-phase relative protonation energies, ANI-2x errors averaged 70.52 kcal/mol on amino-acid models and 52.48 on nucleic-acid models. This is use outside a neutral-model domain, not evidence that ANI fails its intended neutral task; neither number is a pKₐ error.

- Yicheng Chen et al. (2026), *Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials*, Precision Chemistry, DOI `10.1021/prechem.5c00258`.
- Jinzhe Zeng et al. (2023), *QDπ: A Quantum Deep Potential Interaction Model for Drug Discovery*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.2c01172`.

**An electronic-state label is not an electronic wavefunction.** AIMNet2-NSE improves organic radical chemistry but explicitly does not directly cover open-shell singlets. Near conical intersections, an adiabatic NN trapped some azobenzene derivatives in the excited state; a diabatic Hamiltonian improved the dynamics. Even adding a noninteracting molecule can corrupt the predicted excitation spectrum in models that combine excitations incorrectly. Separately, an excess electron in an organic electrolyte cluster had its spin-density-region centroid 6.4 Å from the nearest atom. That cautions against interpreting atom-centered charges literally, not against learning the forces for a *specified* excess-electron problem: a dedicated model reproduced electron-cavity formation in water.

- Bhupalee Kalita et al. (2026), *AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry*, Angewandte Chemie International Edition, DOI `10.1002/anie.202516763`.
- Simon Axelrod et al. (2022), *Excited state non-adiabatic dynamics of large photoswitchable molecules using a chemically transferable machine learning potential*, Nature Communications, DOI `10.1038/s41467-022-30999-w`.
- Pascal Friederich (2026), *Toward universal excited-state machine-learned potentials: a local excitation Hamiltonian for size consistency and transferability*, arXiv `2611.11019`.
- Yujing Wei et al. (2026), *An Accurate Charge-Aware Machine-Learning Interatomic Potential for the Reduction of Li-Ion Battery Electrolytes in Solution*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.5c01735`.
- Jinggang Lan et al. (2021), *Simulating the ghost: quantum dynamics of the solvated electron*, Nature Communications, DOI `10.1038/s41467-021-20914-0`.

### 2. Noncovalent forces and interaction range

**Pocket contacts require more than a neutral equilibrium-dimer benchmark.** On 14,905 isolated protein–ligand fragment dimers, MACE-OFF23(M) went from 1.83 kJ/mol MAE on neutral hydrogen bonds to over 20 kJ/mol on charged hydrogen bonds; MACE-OMol did better on electrostatically dominated contacts. Across 21 gas-phase benchmarks, adding targeted examples without changing the AIMNet2 architecture particularly improved hydrogen bonds, σ-hole contacts and the repulsive wall. All five models tested still had supramolecular outliers. In a separate UMA-based *search and relaxation* workflow, the neutral MAE was 1.37 kcal/mol versus 8.5–22.9 on three charged sets. DFT reoptimization helped where a DFT single point on the selected geometry did not. The latter numbers are not same-geometry interaction errors.

- Yingze Wang et al. (2026), *Energetics of Noncovalent Interactions of Protein–Ligand Complexes for Drug Discovery*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.6c01291`.
- Kamal Singh Nayal et al. (2026), *Critical benchmarking of machine-learned interatomic potentials for intermolecular and noncovalent interactions*, Machine Learning: Science and Technology, DOI `10.1088/2632-2153/aea39f`.
- Rui Ding et al. (2026), *Geometry Sets the Neutral MLIP-DFT Gap in Non-Covalent Binding, and Charged Systems Fail*, arXiv `2611.33830`.

**A strictly local potential loses the force between disconnected fragments.** Extra message-passing steps do not bridge empty space. PhysNet without explicit electrostatics gave the wrong halide–methyl-halide entrance and exit asymptotes. The practical consequence need not be small: local PaiNN underestimated gas-phase acid–bisulfate capture by roughly 50% despite good conventional scores. Learned all-to-all attention improved finite-distance cluster tests, so an analytic Coulomb term is not the only useful remedy; finite-distance agreement does not prove an exact asymptote. The counterexample for *screened bulk* NaCl is in area 6.

- Oliver T. Unke and Markus Meuwly (2019), *PhysNet: A Neural Network for Predicting Energies, Forces, Dipole Moments, and Partial Charges*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.9b00181`.
- Ivo Neefjes et al. (2026), *Machine learning interatomic potentials with accurate long-range interactions for molecular dynamics collision simulations of atmospherically-relevant molecules*, Atmospheric Chemistry and Physics, DOI `10.5194/acp-26-7631-2026`.
- Eric Qu et al. (2026), *A recipe for scalable attention-based ML potentials: unlocking long-range accuracy with all-to-all node attention*, ICML, arXiv `2603.06567`.

**A good interaction total can hide wrong induction or compensating many-body terms.** An atomic-pair model underestimated strong induction even in some *two-partner* protein-derived dimers. DeePMD could reproduce liquid properties of its MB-pol water reference while misallocating interactions among many-body terms and transferring less well to coexistence. But an equivariant water fit reproduced the same reference’s finite-cluster decomposition through six-body terms and its liquid density over 230–365 K. For drug contacts, the PENNe preprint reports 0.26 kcal/mol MAE on 449 protein–ligand cutouts against local coupled cluster, versus 10.08 for UMA-M-1.1. PENNe changes data, target and physics together. That is promising evidence for **interaction energies**, not a binding-affinity benchmark or a polarization-only ablation.

- Zachary L. Glick et al. (2024), *A physics-aware neural network for protein–ligand interactions with quantum chemical accuracy*, Chemical Science, DOI `10.1039/D4SC01029A`.
- Yaoguang Zhai et al. (2023), *A “short blanket” dilemma for a state-of-the-art neural network potential for water: Reproducing experimental properties or the physics of the underlying many-body interactions?*, Journal of Chemical Physics, DOI `10.1063/5.0142843`.
- Tristan Maxson and Tibor Szilvási (2024), *Transferable Water Potentials Using Equivariant Neural Networks*, Journal of Physical Chemistry Letters, DOI `10.1021/acs.jpclett.4c00605`.
- Sebastian Dick et al. (2026), *PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale*, arXiv `2612.04288`.

### 4. Reactivity, barriers and competing paths

**Count intended reactions, not converged paths.** For 960 small organic reactions with verified reference transition states (TSs), ANI-1x and MACE-OFF23 produced 664 and 697 converged strings but only **141 and 51 intended TSs**, respectively, after optimization and endpoint checks. Orb-v2 produced many strings but only about 2% intended TSs. Training on reactive configurations markedly improved recovery. In six organic energy landscapes including aspirin and paracetamol, searches missed over half the reference TSs and found stable unphysical structures; sampling paths helped but did not erase all false wells. Many of these latter transitions are conformational, not synthetic reactions.

- Qiyuan Zhao et al. (2025), *Harnessing Machine Learning to Enhance Transition State Search with Interatomic Potentials and Generative Models*, Advanced Science, DOI `10.1002/advs.202506240`.
- Vlad Cărare et al. (2026 volume; online 2025), *Global properties of the energy landscape: a testing and training arena for machine learned potentials*, npj Computational Materials, DOI `10.1038/s41524-025-01878-x`.

**An NNP can be a valuable TS proposer without being a reliable barrier calculator.** MACE-OMol25 followed by DFT refinement recovered 28/29 intended organic saddles at 3.8 DFT gradients per successful search. On a different set of 100 reactions, MAPLE path convergence was 78% with ANI-1xnr and 93% with UMA, but reported activation-energy deviations were 44.2 and 2.0 kcal/mol against the UMA parent level. For a disulfide-forming reaction, ANI-2x missed the product relative energy by only 4.9 kcal/mol yet predicted a forward barrier of 17.2 instead of 80.1 kcal/mol. Conversely, reaction-trained AIMNet2-rxn reported 1–2 kcal/mol accuracy across tested reaction coordinates for its specified **closed-shell CHNO** chemistry.

- Jonah Marks et al. (2026), *Reliable and Efficient Automated Transition-State Searches with Machine-Learned Interatomic Potentials*, arXiv `2604.00405`.
- Xujian Wang et al. (2026), *MAPLE: a machine-learning force-field-native platform for automated reaction modeling and enzyme design*, Chemical Science, DOI `10.1039/D6SC01279E` [ChemRxiv `chemrxiv-2026-k7znx`].
- Ross James Urquhart et al. (2025), *Application of neural network potentials to modelling transition states*, Chemical Communications, DOI `10.1039/D5CC02090E`.
- Dylan M. Anstine et al. (2026), *AIMNet2-rxn: A machine-learned potential for generalized reaction modeling on a millions-of-pathways scale*, Science Advances, ChemRxiv `chemrxiv-2025-hpdmg`.

**Proton transfer and dissociation need both directions, the correct fragments and the correct environment.** On eight net-neutral biochemical proton-transfer reactions, standalone MLIP errors were often tens of kJ/mol in relative energy; MACE-OFF23-L missed one water-wire case by 229 kJ/mol. These are not all barrier errors. In fluoromalondialdehyde, original SO3LR gave forward/reverse free-energy barriers of 0.7/17.9 kJ/mol versus 1.4/42.7 at the reference level: checking only the forward direction would have passed it. Even spin-aware AIMNet2-NSE, cited in area 1, rebonded benzoyl peroxide incorrectly on a singlet dissociation scan.

- Guilherme M. Arantes and Jan Řezáč (2025), *Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.5c00690`.
- Nils Gönnheimer et al. (2026), *Are Molecular Foundation Models Ready for Free Energy Simulations?*, ChemRxiv `10.26434/chemrxiv.15010593/v1`.

**Ranking distinct saddles is not predicting products after a shared saddle.** Coupled-cluster fine-tuning improved ranking of supplied competing paths; it did not establish that all competitors were discovered. Actual trajectories from an ambimodal Diels–Alder TS gave product ratios sensitive to the electronic method used to train the PES. In separate reference-surface rate tests, sampling recrossings mattered even after configurations crossing the barrier had been included. The literature therefore supports neither a universal branching failure nor a universal selectivity accuracy.

- Xinyi Wu et al. (2026), *Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy*, arXiv `2612.05372`.
- Tom A. Young et al. (2022), *Reaction dynamics of Diels–Alder reactions from machine learned potentials*, Physical Chemistry Chemical Physics, ChemRxiv `62b1b0c97da6ce535c19d40c`.
- Julien Steffen (2026), *Self-Consistent Biased Fine-Tuning for Highly Accurate Reaction-Specific Machine-Learning Interatomic Potentials*, Journal of Chemical Theory and Computation, PubMed `42579384`.

### 7. Biomolecular embedding and NNP/MM

**Replacing the ligand’s internal energy need not improve binding affinity.** In mechanical embedding the ligand still interacts with water and protein through classical cross terms. ANI-1ccX/MM gave reasonable bound poses but spurious internal ammonium–carboxylate contacts in free aqueous ligands; neutral erlotinib was a positive case. Across 108 relative affinities, end-state corrections and torsion refits did not significantly improve on OpenFF 2.2.0 (MAEs 0.8–0.9 kcal/mol). A different ANI-2x/MM protocol improved over **GAFF2** across 301 ligand pairs. These results are compatible: baseline, ligands and protocol differ. Even electrostatic embedding improved experimental RBFE clearly for TYK2 but not uniformly across five targets.

- Shae-Lynn J. Lahey and Christopher N. Rowley (2020), *Simulating protein–ligand binding with neural network potentials*, Chemical Science, DOI `10.1039/C9SC06017K`.
- Johannes Karwounopoulos et al. (2025), *Evaluation of Machine Learning/Molecular Mechanics End-State Corrections with Mechanical Embedding to Calculate Relative Protein–Ligand Binding Free Energies*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.4c01427`.
- Francesc Sabanés Zariquiey et al. (2024), *Enhancing Protein–Ligand Binding Affinity Predictions Using Neural Network Potentials*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.3c02031`.
- Stephen E. Farr and Gianni De Fabritiis (2026), *Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations*, arXiv `2608.13355`.

**Region choice and polarization can change the answer, not just its precision.** Ligand-only ANI-2x shifted catechol away from its crystal-derived lysozyme pose; adding nearby side chains restored the pose and hydrogen bonds in replicated 10 ns runs. This is a region-size control, not an experimental occupancy measurement. In chorismate mutase, geometry-dependent substrate charges still left activation errors of 4–6 kcal/mol; reaction-specific induction improved the catalytic effect. Charge-domain limits can be more basic still: AceFF 1.0, outside its supported ligand charges on dianionic PTP1B ligands, had two crashes in 49 runs and negative rank correlation.

- Lukas Müllender et al. (2026), *Enabling Biomolecular Simulations with Neural Network Potentials in GROMACS*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.6c00808`.
- Valentin Gradisteanu et al. (2026), *Simulating enzyme catalysis with electrostatically embedded machine learning potentials*, Chemical Science, DOI `10.1039/D6SC01156J`.
- Francesc Sabanés Zariquiey et al. (2025), *QuantumBind-RBFE: Accurate Relative Binding Free Energy Calculations Using Neural Network Potentials*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.5c00033`.

**Boundary bookkeeping has demonstrable consequences, but the evidence is more specific than “hybrid codes double count.”** In a range-limited Δ-correction, a nonzero output for an isolated MM atom makes the energy jump when it enters or leaves the correction region; MM–MM edges must be excluded when those interactions are not being corrected. Enforcing these conditions was tested on aqueous RNA reaction mimics. It does not establish a production ligand 1–4 bug.

- Timothy J. Giese et al. (2025), *Transferability of MACE Graph Neural Network for Range Corrected Δ-Machine Learning Potential QM/MM Applications*, Journal of Physical Chemistry B, DOI `10.1021/acs.jpcb.5c02006`.

### 6. Liquids, solutions and free energies

**Test density, structure, mobility and phase separately.** MACE-OFF23(S) made six common liquids too dense; the medium checkpoint made water too dense but hexane and acetone too dilute. SO3LR-T-M gave nearly correct water density (0.990 g/cm³) while its first O–O peak was too high (3.05 versus 2.58) and its diffusion about half the experimental value (119 versus 230 Å²/ns). MACE-MP-0 phase-separated miscible ethanol/benzene in a four-mixture test, while giving the right qualitative result on the other three. Materials-trained Orb-OMat and SevenNet-OMat could lose box integrity in organic electrolytes; UMA-OMol gave substantially better densities and X-ray structure factors, not perfect reliability. These are not failures of Orb’s molecular head.

- Anna Katharina Picha et al. (2025), *Transferable Neural Network Potentials and Condensed Phase Properties*, Journal of Chemical Information and Modeling, ChemRxiv `chemrxiv-2025-wvgg0`.
- Adil Kabylda et al. (2026), *SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table*, arXiv `2611.06237`.
- Ilyes Batatia et al. (2025), *A foundation model for atomistic materials chemistry*, Journal of Chemical Physics, DOI `10.1063/5.0297006`.
- Nitesh Kumar et al. (2026), *Prediction and Experimental Verification of Electrolyte Solvation Structure from an OMol25-Trained Interatomic Potential*, Journal of Physical Chemistry Letters, DOI `10.1021/acs.jpclett.6c01037`.

**Local structure, ion pairing and absolute hydration probe different physics.** Matched short- and long-range MACE models gave nearly identical aqueous NaCl ion-pair PMFs under the tested conditions. Dedicated Mg²⁺ models reproduced octahedral hydration, ion pairing and diffusion, yet missed the hydration free energy even for neutral MgCl₂. At a water–vapor interface, long-range forces that largely cancel in homogeneous bulk no longer cancel. Neither bare-ion scans nor bulk first-shell distances alone adjudicate these results.

- Lisa Hetzel and Christopher J. Stein (2026), *Short-Range Machine-Learning Potentials for Aqueous Electrolyte Solutions*, ChemPhysChem, DOI `10.1002/cphc.70385`.
- Sebastian Falkner et al. (2026), *Can DFT-Trained Neural Network Potentials Reproduce Structure, Solvation, and Water-Exchange Properties in Aqueous Magnesium Solutions?*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.6c01270`.
- Samuel P. Niblett et al. (2021), *Learning intermolecular forces at liquid–vapor interfaces*, Journal of Chemical Physics, DOI `10.1063/5.0067565`.

**Repeatability and thermodynamic consistency are not experimental accuracy.** Across six aqueous tautomer pairs, ANI-2x gave 6.84 kcal/mol RMSE and reversed one preference in all five repeats. MACE-OFF23(S) got all six signs right but still had 2.90 kcal/mol RMSE. For hydration, replacing only the solute internal energy with ANI-2x produced no significant overall gain over the MM comparison on 589 FreeSolv molecules; some switches also lacked forward/reverse work overlap. Conversely, the specifically trained soft-core MACE-OFF24-SC achieved 0.69 kcal/mol hydration MAE and 0.45 log-unit octanol/water **log P** RMSE on 16 neutral drug-like compounds. That is not pH-dependent **log D**. PENNe’s promising ion hydration comparison (area 2) fitted the electrostatic-potential correction to the scored ions; it is not a blind absolute single-ion test.

- Sara Tkaczyk et al. (2026), *Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.5c01774`.
- Johannes Karwounopoulos et al. (2024), *Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential*, Journal of Physical Chemistry B, DOI `10.1021/acs.jpcb.4c01417`.
- J. Harry Moore et al. (2026), *Computing Solvation Free Energies of Small Molecules with Experimental Accuracy*, Journal of the American Chemical Society, DOI `10.1021/jacs.5c10940`.

### 8. Molecular crystals and polymorphs

**Keep three counts: packings retained on relaxation, recovered from a search, and retained in the energy shortlist.** MACE-OFF23(M) ranked the observed forms of three neutral cocrystals first or second, yet put observed forms of two organic salts at ranks 86, 93 and 192. The observed diazo packing was not a minimum at all. In CPOSS209, neither MACE-MP-0 nor MACE-OFF23 retained both experimental coronene packings as distinct minima. In a pharmaceutical search, all 110 targeted experimental packings were generated, but fewer than 10% made the general-purpose AIMNet2 top ten. A wide, structurally diverse shortlist is a safeguard against *misranking*, not against a packing already erased.

- Cameron J. Nickerson and Erin R. Johnson (2025), *Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs*, Physical Chemistry Chemical Physics, DOI `10.1039/D5CP00593K`.
- Louise S. Price et al. (2025), *One Size Fits All? Development of the CPOSS209 Data Set of Experimental and Hypothetical Polymorphs for Testing Computational Modeling Methods*, Crystal Growth & Design, DOI `10.1021/acs.cgd.5c00255`.
- Zachary L. Glick et al. (2025), *Toward Routine CSP of Pharmaceuticals: A Fully Automated Protocol Using Neural Network Potentials*, arXiv `2507.16218`.

**Accurate packing or absolute cohesion does not guarantee relative order.** OMC-bench cocrystal structural-recovery failure was 66.4% for conservative Orb-v3, 13.8% for eSEN-30M-OAM (**not** OMol25), and 0.8% for UMA-md, yet UMA-md reproduced only 39.8% of entire polymorph-family orderings; the best score was 43.3%. MACE-POLAR-1 (area 1) markedly improved absolute CPOSS209 cohesion over local MACE-OMOL without a comparable gain in polymorph gaps. Counter-evidence is encouraging: separating molecular strain from crystal-trained packing energetics gave CSP-MACE-Å near-DFT ranking performance on two retrospective pharmaceutical/blind-test sets. Proton relocation needs adjudication in both directions: UMA-small/OMC25 created spurious hydronium in some cases, but re-refinement showed that two deposited “cocrystals” really were salts.

- Muyu Lu et al. (2026), *OMC-bench and AtomBit-OMC: task-aligned benchmarks and robust, interpretable machine-learned interatomic potentials for organic molecular crystals*, npj Computational Materials, DOI `10.1038/s41524-026-02315-3`.
- Laurence I. Midgley et al. (2026), *DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials*, arXiv `2605.28905`.
- M. Hušák et al. (2026), *The use of machine learning interatomic potentials for the verification of experimental molecular crystal structures*, IUCrJ, DOI `10.1107/S2052252526006949`.

**Thermal stability and stiffness need independent tests.** For sulfamerazine, MACE@SPICE2 gave a plausible 25 °C transition enthalpy (4.1 versus 4.02 ± 0.21 kJ/mol) but a polymorph crossing above 227 °C; experiment constrained it to above 48 °C and well below 150 °C. Even with quantum thermodynamic integration, residual ML fit errors changed stability assignments for succinic acid and glycine; a final parent-level free-energy correction recovered them. There is no general organic “softening” rule: a fine-tuned AIMNet2 ranked celecoxib forms correctly but made form I much **too stiff**, as did its DFT comparison.

- William P. Wood et al. (2026), *BEST-CSP Benchmark Study of Polymorphs I and II of Sulfamerazine and the Perils of Polytype Polymorphs*, Crystal Growth & Design, DOI `10.1021/acs.cgd.5c01406`.
- Venkat Kapil and Edgar A. Engel (2022), *A complete description of thermodynamic stabilities of molecular crystals*, Proceedings of the National Academy of Sciences, PMC `PMC8832981`.
- Peikun Zheng et al. (2026), *Exploring celecoxib polymorph landscape using AIMNet2 machine learning interatomic potential*, Chemical Science, DOI `10.1039/D5SC09784C`.

### 5. Chemical-space and size transfer

**Element support is not motif support.** Seven of the 16 worst molecules in an early SPICE-model audit were phosphinic acids, even though the analysis included training examples. Every broken bond observed in Nutmeg simulation tests involved sulfur bonded to at least three atoms. Holding out whole macrocyclic peptide sequences gave a more informative transfer test: fewer than 25,000 additional domain conformers mixed with the original data cut AIMNet2 energy RMSE by 25–27% on the sequence-disjoint holdout, though the separate MPCONF196 improvement was not statistically significant. In materials-to-molecule transfer, MatterSim-v1-5M’s Wiggle150 error was about 10.7 kcal/mol; this tests both new chemistry **and** a different electronic reference, not an inherent inability of that architecture to represent molecules.

- Peter Eastman et al. (2023), *SPICE, A Dataset of Drug-like Molecules and Peptides for Training Machine Learning Potentials*, Scientific Data, DOI `10.1038/s41597-022-01882-6`.
- Peter Eastman et al. (2024), *Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning*, Journal of Chemical Theory and Computation, arXiv `2406.13112`.
- Runtian Gao et al. (2026), *Extending AIMNet2 to Macrocyclic Peptides through Data-Efficient Continual Training*, Journal of Physical Chemistry A, ChemRxiv `10.26434/chemrxiv.15002334/v1`.
- Anyang Peng et al. (2026), *LAMBench: a benchmark for large atomistic models*, npj Computational Materials, DOI `10.1038/s41524-025-01929-3`.

**Size can expose missing environments, accumulate a repeated bias, or violate additivity. These are not the same failure.** In a 15-model comparison, large/small ligand relative-energy error ratios were about 4.5 for MACE-OFF23(S) and 1.48 for UMA-m-1.1. Yet UMA-m-1.1, UMA-s-1.1 and Orb-v3-omol all achieved below 1 kcal/mol MAE on every subset. A fragment-trained protein model that did not fold capped Ala₁₅ on the tested timescale recovered folding after adding larger, environment-derived fragments. In cumulenes, a short-range model instead lost the alternating terminal preference beyond its receptive field. Exact descriptor collisions also exist for constructed local environments, but no study measured their prevalence in modern drug-scaffold failures. For the distinct **noninteracting-fragment identity**, see area 12.

- Peter Eastman et al. (2026), *Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.6c00130`.
- Oliver T. Unke et al. (2024), *Biomolecular dynamics with machine-learned quantum-mechanical force fields trained on diverse chemical fragments*, Science Advances, PMC `PMC11809612`.
- Ilyes Batatia et al. (2024), *Equivariant Matrix Function Neural Networks*, ICLR, arXiv `2310.10434`.
- Sergey N. Pozdnyakov et al. (2020), *Incompleteness of Atomic Structure Representations*, Physical Review Letters, DOI `10.1103/PhysRevLett.125.166001`.

### 9. Optimization, stationary points and curvature

**Failure to converge, convergence to another physical conformer, and convergence to a fictitious minimum require different diagnoses.** TorchANI ANI-2x with geomeTRIC did not converge for 21/52 melatonin conformers. In a separate drug-like radical benchmark, independent MACE and DFT relaxations differed by 0.17 Å on average, but reoptimizing each other’s minima reduced this to 0.04–0.07 Å; changing the route even produced 0.15 Å in a DFT-versus-DFT comparison. On 3,156 PDB-derived ligands, ANI-2x median bond deviations of 0.003 Å coexisted with 32° deviations in rotatable dihedrals. MARS explicitly separates *retaining* a supplied minimum from *finding* it: SO3LR-1 lost phosphamide minima that SO3LR-2 retained.

- Zhuoran Qiao et al. (2022), *Informing geometric deep learning with electronic interactions to accelerate quantum chemistry*, PNAS, arXiv `2105.14655`.
- Elena Gelžinytė et al. (2024), *Transferable Machine Learning Interatomic Potential for Bond Dissociation Energy Prediction of Drug-like Molecules*, Journal of Chemical Theory and Computation, ChemRxiv `chemrxiv-2023-185nf`.
- Zeyin Yan et al. (2024), *Accelerating reliable multiscale quantum refinement of protein–drug systems enabled by machine learning*, Nature Communications, DOI `10.1038/s41467-024-48453-4`.
- Sergio Suárez-Dou et al. (2026), *MARS: Machine-Learned Force Field Framework for Automated Conformational Sampling, Vibrational Spectroscopy, and Microsolvation*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.6c01588`.

**A force threshold does not validate the Hessian, and one imaginary frequency does not identify the intended reaction.** Hessian fine-tuning reduced frequency MAE from 42.44 to 9.49 cm⁻¹ over 400–4,000 cm⁻¹ in a small-molecule study, without comparable improvement for the soft bends and torsions. In the MAPLE comparison (area 4), ANI-1xnr often found the main unstable direction but got the imaginary-mode count right in only 6.2% of the Hessian tests, versus 86.5% for UMA. Counter-evidence: on QVib molecular conformers, mean per-conformer frequency MAEs were about 4.1 cm⁻¹ for UMA and 4.2 for MACE-OMol25, versus 24.9 for ANI-2x and 64.5 for GAFF2. Check low modes individually; do not infer anharmonic entropy or IR intensity from this mean.

- Nicholas J. Williams et al. (2025), *Hessian QM9: A quantum chemistry database of molecular Hessians in implicit solvents*, Scientific Data, DOI `10.1038/s41597-024-04361-2`.
- Sergio Suárez-Dou et al. (2026), *Quantum-accurate vibrational and conformational dynamics from small molecules to proteins with machine-learned force fields*, Nature Communications, DOI `10.1038/s41467-026-79241-x`.

### 10. Dynamics and numerical integrity

**Distinguish nonconservative forces from a conservative but chemically wrong PES.** Moving a water molecule around a closed deformation loop in liquid water gave +15 meV work for Orb-v2 versus numerical zero for conservative controls. A strong thermostat can conceal heating while changing diffusion or equipartition. The original UMA-L failed the molecular NVE conservation test that UMA-S and UMA-M passed. Even differentiating an energy does not remove a discontinuity from abrupt neighbor selection; eSEN ablations tested hard neighbor caps and cutoff smoothness. At the engine level, the same ported ANI model in water gave different conservation depending on the matrix-multiplication precision *within* nominal float32.

- Filippo Bigi et al. (2025), *The dark side of the forces: assessing non-conservative force models for atomistic machine learning*, ICML, arXiv `2412.11569`.
- Brandon M. Wood et al. (2025), *UMA: A Family of Universal Models for Atoms*, NeurIPS, arXiv `2506.23971`.
- Xiang Fu et al. (2025), *Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction*, ICML, arXiv `2502.12147`.
- Thomas Plé et al. (2024), *FeNNol: An efficient and flexible library for building force-field-enhanced neural network potentials*, Journal of Chemical Physics, DOI `10.1063/5.0217688`.

**Survival is conditional on molecule, time and test; survival alone is not correctness.** MACE-OFF23(S) failed after 44 ps on one isolated drug-like molecule at 400 K. Yet all 15 models in Eastman et al. (area 5) passed a different 100 ps, 400 K solvated-ligand screen based on temperature and final bond integrity. In liquid water, ANI-1ccx acquired nonphysical *intramolecular* minima and solidified. A reference-controlled hot organic trajectory could look normal for roughly 700 ps before a disastrous dissociation. Conversely, 102 of 1,000 neutral closed-shell systems broke an initial bond in **all three reference PBE trajectories** in OMOL-1k-MD. Check the first abnormal event against the intended reference; neither “no crash” nor “a bond broke” settles the chemistry.

- Kavindri Ranasinghe et al. (2025), *Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.5c01150`.
- Sina Stocker et al. (2022), *How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?*, Machine Learning: Science and Technology, DOI `10.1088/2632-2153/ac9955`.
- Maximilian A. Bechtel and Julien Steffen (2026), *Vibrational power spectra as a tool to benchmark universal machine-learning interatomic potentials for molecular systems: the OMOL-1k-MD data set*, npj Computational Materials, DOI `10.1038/s41524-026-02286-5`.
- Xiang Fu et al. (2023), *Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations*, Transactions on Machine Learning Research, arXiv `2210.07237`.

### 11. Electronic-structure targets and label fidelity

**Make a three-way comparison: model → actual parent method → independent reference, at the same coordinates.** On a hydrocarbon reaction set, deviations were 19.1 kcal/mol for ANI-1x and already 16.4 for its parent DFT; coupled-cluster transfer learning reduced the former to 2.5 for ANI-1ccx. For paracetamol and squaric acid crystals, sublimation discrepancies of roughly 15–20 kJ/mol coexisted with errors below 2 kJ/mol against training-level lattice and quasi-harmonic energies. Conversely, the dianion and redox rescoring tests of Chen et al. (area 1) show that the *fit*, not just the parent, can be wrong. Poor crystal performance cannot always be blamed on the head name either: for UMA-S-1.1, `omc` and `omol` had equal X23b lattice-energy MAE, `omol` did better on volume, and `omc` did better on relative polymorph energies.

- Justin S. Smith et al. (2019), *Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning*, Nature Communications, DOI `10.1038/s41467-019-10827-4`.
- Flaviano Della Pia et al. (2025), *Accurate and efficient machine learning interatomic potentials for finite temperature modelling of molecular crystals*, Chemical Science, DOI `10.1039/d5sc01325a`.
- Vahe Gharakhanyan et al. (2026), *Open Molecular Crystals 2025 (OMC25) dataset and models*, Scientific Data, DOI `10.1038/s41597-026-06628-2`.

**The labels themselves can be noisy, missing, or on a different electronic branch.** Recomputing molecular references at tighter numerical settings produced mean force-component discrepancies from 1.7 meV/Å in SPICE to 33.2 in ANI-1x. These are *label* discrepancies, not checkpoint force MAEs. OMol25 development identified grid-dependent energy/force inconsistency and excited SCF solutions on separated centers. QCML documents reference jobs that never entered the final dataset. Even correlated barrier references need orbital-stability checks for difficult bond rearrangements; the method name alone does not identify the right state.

- Domantas Kuryla et al. (2025), *How accurate are DFT forces? Unexpectedly large uncertainties in molecular datasets*, Journal of Chemical Physics, DOI `10.1063/5.0296997`.
- Stefan Ganscha et al. (2025), *The QCML dataset, Quantum chemistry reference data from 33.5M DFT and 14.7B semi-empirical calculations*, Scientific Data, DOI `10.1038/s41597-025-04720-7`.
- Xiao Liu et al. (2025), *Revisiting a large and diverse data set for barrier heights and reaction energies: best practices in density functional theory calculations for chemical kinetics*, Physical Chemistry Chemical Physics, DOI `10.1039/d5cp01181g`. See also Levine et al., area 1.

### 12. Loss functions and energy bookkeeping

**Check the subtraction you actually plan to use.** An elemental shift \(\sum_Z n_Zc_Z\) cancels from consistently evaluated, element-balanced differences; it cannot explain a wrong conformer gap. Forces alone, however, do not determine energy constants between different compositions or states. Training on an organic solvent mixture at one ratio left the allocation between solvents underdetermined: reversing the ratio produced almost rigid offsets up to 70 eV **per simulated system**. A different test is the separated-fragment identity \(E(A+B;\infty)=E(A)+E(B)\) for specified fragment states. In the Tauri preprint (area 6), mean absolute residuals on 175 opposite-charge pairs were 1.335, 5.955, 25.613 and 36.086 kcal/mol for SO3LR-T-M, MACE-POLAR-1-M, AIMNet2-2025 and UMA-S-1.2.1; all four were below 0.05 on neutral pairs. Tauri used fragment constraints in its separated reference. These are **internal residuals**, not errors against quantum binding energies.

- Samuel P. Niblett et al. (2025), *Transferability of Data Sets between Machine-Learned Interatomic Potential Algorithms*, Journal of Chemical Theory and Computation, DOI `10.1021/acs.jctc.5c00272`.
- Anders S. Christensen and O. Anatole von Lilienfeld (2020), *On the role of gradients for machine learning of molecular energies and forces*, Machine Learning: Science and Technology, DOI `10.1088/2632-2153/abba6f`.
- Shuhao Zhang et al. (2025), *Including Physics-Informed Atomization Constraints in Neural Networks for Reactive Chemistry*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.5c00341`.

**Train and evaluate on the difference or motion that matters.** Pairwise conformer training raised top-one recovery from 61% to 81% in an organic ranking test. In MACE-OFF23(M/L), intermolecular force errors were smaller in absolute units but about 5–10% of the intermolecular signal versus 1–2% for intramolecular forces. In an organic solvent mixture, scoring molecular translation and rotation exposed intermolecular errors that pooled atomic forces concealed. These results support reporting per-event energies and projected forces; they do not prove that a particular ligand failure was caused by per-atom loss normalization. Nor does a reliable molecular total uniquely locate “strain energy” on individual atoms.

- Christian Hölzer et al. (2024), *ConfRank: Improving GFN-FF Conformer Ranking with Pairwise Training*, Journal of Chemical Information and Modeling, DOI `10.1021/acs.jcim.4c01524`.
- Dávid Péter Kovács et al. (2025), *MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules*, Journal of the American Chemical Society, DOI `10.1021/jacs.4c07099`.
- Ioan-Bogdan Magdău et al. (2023), *Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent*, npj Computational Materials, DOI `10.1038/s41524-023-01100-w`.
- Frederik Ø. Kjeldal and Janus J. Eriksen (2024), *Transferability of atom-based neural networks*, Machine Learning: Science and Technology, DOI `10.1088/2632-2153/ad9709`.

### 13. Benchmark validity and failure detection

**Say what was held out, who chose the geometries, and what was excluded.** At fixed formula, SchNet’s energy MAE increased from 0.36 kcal/mol for unseen conformations of known isomers to 2.40 for unseen isomers. The ∇²DFT drug benchmark separates held-out conformations, structures and scaffolds and evaluates DFT at the model’s terminal geometry. Its divergence statistic ranged from 0.05% to 76.10% across three trained implementations; this included a final DFT energy above the start or an unsuccessful DFT evaluation, not just optimizer timeout. Nayal et al. (area 2) found shared chemistry in familiar dimer benchmarks; overlap of monomers is not proof of exact-coordinate memorization. In a 2,859-pose ligand test, common-success RMSDs used 2,848 poses, and a changed bonded partner could still pass the 10 Å failure threshold. Publish both the common-support score and the full denominator.

- Kristof T. Schütt et al. (2017), *SchNet: A continuous-filter convolutional neural network for modeling quantum interactions*, NeurIPS, arXiv `1706.08566`.
- Kuzma Khrabrov et al. (2024), *∇²DFT: A Universal Quantum Chemistry Dataset of Drug-Like Molecules and a Benchmark for Neural Network Potentials*, NeurIPS, Datasets and Benchmarks, arXiv `2406.14347`.
- Stephen E. Farr et al. (2026), *AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules*, arXiv `2601.00581`.

**Uncertainty can prioritize QM checks, not certify a trajectory.** In liquid water a DeePMD committee underestimated force error by about an order of magnitude; a benzene committee was better calibrated. On a reactive molecular PES, inspecting the 1,000 highest-uncertainty points caught about 90% of the 25 worst errors but only 50% of the 1,000 worst. Recalibration can improve *expected* error estimates on held-out configurations. In aqueous NaCl, however, a distance-to-training score rose for both well- and poorly-behaved trajectories (Hetzel and Stein, area 6). System size adds another ambiguity: the mean local score dilutes a bad site, while the maximum increases the opportunities for a false alarm. Report missed dangerous cases at a stated inspection budget, not just correlation with average error.

- Leonid Kahle and Federico Zipoli (2022), *Quality of uncertainty estimates from neural network potential ensembles*, Physical Review E, DOI `10.1103/PhysRevE.105.015311`.
- Luis Itza Vazquez-Salazar et al. (2025), *Outlier-detection for reactive machine learned potential energy surfaces*, npj Computational Materials, DOI `10.1038/s41524-024-01473-6`.
- Jonas Busk et al. (2023), *Graph neural network interatomic potential ensembles with calibrated aleatoric and epistemic uncertainty on energy and forces*, Physical Chemistry Chemical Physics, arXiv `2305.16325`.
- Chayaphol Lortaraprasert et al. (2026), *Does System Size Matter in Uncertainty Quantification for Machine Learning Interatomic Potentials?*, arXiv `2610.40126`.

## Papers to read first

Full citations are in the findings. The order starts with decisions most likely to arise in a drug project; it is not a model ranking.

1. **Kong and Bryce (2025), Drug20** — Start here for the cost of accepting a strained whole-ligand pose despite excellent-looking geometry (area 3).
2. **Eastman et al. (2026), pretrained molecular comparison** — The best counterweight to a failure catalogue: 15 checkpoints, actual ligand sizes and charge strata, and a precise statement of what sub-kcal/mol accuracy means (area 5).
3. **Levine et al. (2025, revised 2026), OMol25** — Read the separate ligand, electronic-state and distance-scaling tests rather than only the aggregate energy/force table (area 1).
4. **Yingze Wang et al. (2026), protein–ligand fragment dimers** — Most direct contact-level evidence for the jump in error from neutral to charged pocket interactions (area 2).
5. **Nayal et al. (2026), noncovalent benchmarking** — Separates contact classes, the repulsive wall, training enrichment and benchmark overlap (area 2).
6. **Gokcan and Isayev (2026), solution ligand strain** — Shows why the physical choice of free-ligand reference can matter more than the vacuum optimizer (area 3).
7. **Ericka Roy Miller et al. (2026), local charge on dissociation** — Like-charge binding is a clear diagnostic that a total-charge label is insufficient (area 1).
8. **Ranasinghe et al. (2025), basic stability tests** — An inexpensive pre-deployment test battery, with different failures in a hot ligand and in ambient water (area 10).
9. **Cărare et al. (2026), Landscape17** — Lets the model find its own minima and saddles, including the ones a reference-only test would never visit (area 4).
10. **Qiyuan Zhao et al. (2025), verified TS searches** — Reports the large difference between a converged string and the intended reaction (area 4).
11. **Marks et al. (2026), DFT-finished TS searches** — Shows when ML-generated guesses *are* worth using, with success and DFT cost separately reported (area 4; preprint).
12. **Arantes and Řezáč (2025), biochemical proton transfer** — Essential for acid–base work: a net-neutral calculation is not necessarily benign neutral chemistry (area 4).
13. **Karwounopoulos et al. (2025), mechanical-embedding binding corrections** — Tests whether better ligand energetics actually improve measured affinities over a strong MM baseline (area 7).
14. **Gradisteanu et al. (2026), enzyme electrostatic embedding** — Separates geometry-dependent charges from the substrate’s response to a pocket field (area 7).
15. **Picha et al. (2025), condensed-phase properties** — A manageable set of familiar laboratory solvents on which checkpoint and observable change the verdict (area 6).
16. **Tkaczyk et al. (2026), aqueous tautomer repeats** — Shows a reproducibly wrong preference, a sampling problem, and correct signs with appreciable quantitative error (area 6).
17. **Hetzel and Stein (2026), aqueous electrolytes** — A controlled counterexample to assuming every missing vacuum tail spoils the bulk PMF (area 6).
18. **Nickerson and Johnson (2025), crystal polymorph ranking** — The clearest pharmaceutical warning about salts, unusual functionality and disappearance of a packing before reranking (area 8).
19. **Muyu Lu et al. (2026), OMC-bench** — Measures cocrystal recovery and whole-family ordering with different denominators and very different success rates (area 8).
20. **William P. Wood et al. (2026), sulfamerazine** — A real antibiotic for which a plausible transition enthalpy did not buy a plausible transition temperature (area 8).
21. **Bigi et al. (2025), nonconservative forces** — The closed-loop water test explains why a thermostat is not an energy-consistency check (area 10).
22. **Kuryla et al. (2025), DFT force audit** — Establishes that even nominally identical electronic methods can supply materially different molecular force labels (area 11).
23. **Suárez-Dou et al. (2026), vibrational and conformational dynamics** — Strong positive molecular evidence that modern checkpoints can reproduce useful curvature; also clarifies what a spectrum tests (area 9).
24. **Kabylda et al. (2026), SO3LR Tauri** — Read the charged-fragment additivity and water-dynamics results alongside the biomolecular successes; distinct from legacy SO3LR (areas 6 and 12; developer preprint).

## Gaps and open questions

| Priority experiment | What to measure that the existing literature does not settle |
|---|---|
| **A common charged-drug panel** | At identical coordinates, measure neutral/cation/anion and spin-state **energy and force differences**, then relax. Include zwitterions, polyanions, counterion distance scans and alternative fragment-localized states. Report unsupported states rather than silently dropping them. The dedicated OMol25 challenge is not this medicinal panel. |
| **A whole-ligand stereochemistry and strain challenge** | Hold out scaffolds, compare matched diastereomers and macrocycles, and vary amide twist, pyramidalization and distant contacts independently. Report false acceptance of high-strain poses as well as top-conformer recovery. A broad experimental absolute bound-to-free strain reference for charged drugs remains absent. |
| **Pocket contacts with a controlled environment** | Measure angle–distance surfaces and the nonadditive ligand–water–residue energy at fixed geometry. Then cross ligand-only versus ligand-plus-pocket regions with mechanical versus electrostatic embedding under the same sampling protocol. Score both the free ligand and the complex so cancellation is visible. |
| **Drug solutions beyond neutral hydration** | Benchmark pH-dependent log D, preferential solvation and transfer free energies across water–cosolvent compositions. Match protonation, concentration, box size, electrostatic reference and nuclear treatment. Check conformer populations and switching overlap, not only the final scalar free energy. |
| **Reaction competition rather than one supplied barrier** | For the same organic reactants, record omitted competitors, wrong endpoints and forward/reverse barriers. For bifurcations, propagate matched positions **and momenta** to products with enough trajectories to measure uncertainty. Extend this beyond gas-phase small molecules to solvated reactions and drug crystals. |
| **Solids at the conditions of use** | Compare hydrate/anhydrate and solvate stability at specified water or solvent activity, not just a fixed-composition optimized cell. Check shear, librations and temperature-dependent free energies for flexible drugs and salts. Comparable checkpoint-specific evidence for SO3LR polymorph ranking and for protein or peptide crystals is thin. |
| **A reference and optimization audit** | Evaluate both the DFT gradient at each NNP minimum and the NNP gradient at the matched DFT minimum, projected on soft modes. Recover a representative sample of failed electronic-structure jobs with an alternative solver. For metal sites, check the electronic root independently before assigning the discrepancy to ML. |
| **A prospective reliability study** | Freeze checkpoints, calculators and alarm thresholds before testing. Use scaffold-, state- and packing-held-out systems; run independent long trajectories; record the first abnormal event, reference adjudication, warning time and false alarms. Publish every unsupported input, crash, changed connectivity and surviving-but-wrong ensemble. |

The decision these studies would support is more useful than a universal leaderboard: **for this chemical state, in this environment, on this observable, when is the NNP reliable enough to use directly—and when should it generate candidates for a higher-level calculation?**

---

The pages this report was written from:

- [Brainstorm](gpt-6.2-astra/brainstorm.md)
- [Search 1: Charge and electronic states](gpt-6.2-astra/search-01-charge-and-states.md)
- [Search 2: Noncovalent forces and interaction range](gpt-6.2-astra/search-02-noncovalent-forces-and-range.md)
- [Search 3: Conformers, stereochemistry and ligand strain](gpt-6.2-astra/search-03-conformers-and-strain.md)
- [Search 4: Reactivity, barriers and competing paths](gpt-6.2-astra/search-04-reactivity-and-barriers.md)
- [Search 5: Chemical-space and size transfer](gpt-6.2-astra/search-05-chemical-space-and-size.md)
- [Search 6: Liquids, solutions and free energies](gpt-6.2-astra/search-06-liquids-and-free-energies.md)
- [Search 7: Biomolecular embedding and NNP/MM](gpt-6.2-astra/search-07-biomolecular-embedding.md)
- [Search 8: Molecular crystals and polymorphs](gpt-6.2-astra/search-08-molecular-crystals.md)
- [Search 9: Optimization, stationary points and curvature](gpt-6.2-astra/search-09-optimization-and-curvature.md)
- [Search 10: Dynamics and numerical integrity](gpt-6.2-astra/search-10-dynamics-and-numerics.md)
- [Search 11: Electronic-structure targets and label fidelity](gpt-6.2-astra/search-11-reference-and-labels.md)
- [Search 12: Loss functions and energy bookkeeping](gpt-6.2-astra/search-12-losses-and-energy-offsets.md)
- [Search 13: Benchmark validity and failure detection](gpt-6.2-astra/search-13-benchmarks-and-failure-detection.md)
