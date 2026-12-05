# Claude (claude-fable-5-2): where neural network potentials fail

*Claude (claude-fable-5-2)'s final report (step 3 of 3), written from [its brainstorm](claude-fable-5-2/brainstorm.md) and its 13 literature searches, which are in `claude-fable-5-2/`. Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../README.md) says so.*

---

## Areas considered and found

The 13 areas come from the brainstorm. The search added four failure modes that the brainstorm did not name; they are listed as extra rows and discussed inside the area where they were found. Paper counts are entries in each area's search file. A paper that matters to several areas is counted in each, so the counts sum to 198 for 162 distinct papers.

| Area | Source | Papers | How strong is the evidence |
|---|---|---|---|
| 1. Charge, protonation and spin states | brainstorm | 22 | Strong that charge-blind and local models cannot describe charge states. Mixed for the OMol25 models, which match low-cost DFT on redox potentials. Thin for pKa, proton affinities, zwitterions and organic spin gaps. |
| 2. Conformers, torsions and strain energies | brainstorm | 14 | Solid for ANI-2x and MACE-OFF23 on high-energy conformers and torsion barriers. The newest models do well on the same benchmarks. Nothing on size dependence, problem functional groups or local geometry. |
| 3. Non-covalent interactions and binding energies | brainstorm | 13 | Strong and consistent for protein–ligand interaction energies (three sources agree). Older evidence for small dimers. Nothing on σ-hole interactions or cooperativity. |
| 4. Liquids, solutions and solvation | brainstorm | 19 | Strong. Three independent studies of the pretrained organic models report specific failures, and the mechanism is understood. Counter-evidence exists for solvation free energies and for OMol25 models on electrolytes. |
| 5. Biomolecular simulation, NNP/MM and free energies | brainstorm | 19 | Strong that NNP/MM with mechanical embedding gives no significant gain over a good force field. Thin for pure-NNP protein simulation, where almost all reports are developers' successes. |
| 6. Long-range interactions and locality | brainstorm | 21 | Strong for designed systems, ions, interfaces and large molecules, but mostly from groups that propose a fix. One independent benchmark finds no benefit from explicit Coulomb terms. |
| 7. Reactions: transition states, barriers, bond breaking | brainstorm | 16 | Strong for models without reactive training data. The newest models mostly succeed in transition-state searches. Failures remain for proton transfer, dissociation curves and landscape topology. |
| 8. Organic molecular crystals and polymorphs | brainstorm | 14 | Fairly strong. Independent papers find that polymorph ranking needs system-specific fine-tuning and fails for salts. Developers' claims of DFT-free structure prediction are not yet independently confirmed. |
| 9. Geometry optimization, Hessians and vibrations | brainstorm | 12 | Moderate. One careful benchmark blog on drug-like molecules; curvature errors well shown for materials models; almost nothing on thermochemistry. |
| 10. MD stability and physical consistency | brainstorm | 15 | Strong that low error does not give stable MD and that direct-force models are risky. Disputed for broken rotational symmetry. Size-consistency failure reported once. |
| 11. Out-of-distribution chemistry, coverage and uncertainty | brainstorm | 12 | Strong that foundation models degrade under distribution shift. Solid, but from materials test systems, that uncertainty estimates do not warn reliably. Fine-tuning side effects are real and avoidable. |
| 12. Reference data quality and level of theory | brainstorm | 9 | Thin but sharp: one audit of force labels and one reproducibility study of water. Nothing on superposition error or wrong electronic states in labels. |
| 13. Benchmarks, metrics and reporting | brainstorm | 12 | Strong agreement that test-set error does not predict practical performance. Nothing measured on data leakage or reproducibility. |
| Mirror symmetry: enantiomers given different energies | search (in area 10) | 1 | Thin. One single-author preprint, abstract only; needs confirmation. |
| Spurious long-range ordering of a polar liquid at an interface | search (in area 6) | 1 | One paper with a clear mechanism, shown for a metal–water interface; untested for biomolecular interfaces. |
| Results that differ between repeats or between retrained models | search (in areas 1, 4, 5) | 3 | Moderate. Reported for free energies in water, for electrolyte properties and for binding free energy corrections. |
| Relaxing a structure on the model's own surface increases the error | search (in area 9) | 1 | One large materials benchmark; plausible for molecules and crystals but untested there. |

**Brainstormed failure modes for which I found nothing.** Each of these was looked for and no paper reports or measures it.

- Area 1: a systematic test of what charge-blind models return for common drug ions; proton affinities and gas-phase basicities; pKa failures of the newest models; singlet–triplet gaps of organic carbenes and diradicals; net-charged periodic systems; the accuracy of predicted partial charges and dipoles; zwitterion collapse in gas-phase models.
- Area 2: error as a function of molecular size for conformers and torsions; macrocycles and peptides; nitrogen pyramidalization, amide planarity and ring puckers; sulfonamides, phosphates, boronic acids and hypervalent sulfur and phosphorus; spurious minima in conformer searches of drug-like molecules with pretrained models; solution against gas-phase conformer preferences; conformational entropies.
- Area 3: halogen bonds and other σ-hole interactions; errors split by interaction type (cation–π, anion–π, stacking); cutoff artifacts in dissociation curves of current models; basis set superposition error in the ANI data; error growth on host–guest sets; hydrogen-bond cooperativity; independent tests of NNP rescoring of docking poses.
- Area 4: independent liquid-property benchmarks of the OMol25 models for water and ordinary organic liquids; viscosity and dielectric constants; spurious reactions between solvent molecules; transfer across temperature and pressure; nuclear quantum effects as hidden error cancellation.
- Area 5: independent long protein simulations with pretrained models that fail; nucleic acids, lipids, sugars and cofactors; phase-space overlap in end-state corrections as a measured failure; unphysical geometries during alchemical scaling; time-step and constraint problems; covalent NNP/MM boundaries.
- Area 6: how much long-range errors matter for salt bridges, ion pairs and charged-ligand binding in water; through-bond effects beyond the receptive field in drug-like molecules; double counting in added electrostatics.
- Area 7: spurious reactions in long MD; charged and solvated organic reactions such as SN2 with anions; a side-by-side barrier-height benchmark of the OMol25 models; organometallic catalysis with spin crossover.
- Area 8: hydrates, solvates and proton position at the salt–co-crystal boundary; thermal expansion and phonons with pretrained models; counts of spurious low-energy packings; materials models on organic crystals without fine-tuning.
- Area 9: entropies, zero-point energies and free-energy corrections from NNP Hessians; low-frequency modes; softening in molecular foundation models; single precision as a cause of failed optimizations.
- Area 10: additivity tests of UMA's composition-dependent parameters; time-step limits and hydrogen-mass repartitioning; neighbour-list discontinuities as a measured cause of failure in organic simulations; wrong ensembles from thermostatted direct-force models.
- Area 11: silent failures on unsupported elements in common software; a systematic search for drug-like outliers; calibration of uncertainty for the OMol25 models.
- Area 12: wrong-state or unconverged SCF labels in open-shell data; delocalization error passed from the functional to the model; PBE artefacts of materials models used on molecules.
- Area 13: measured train–test leakage in molecular datasets; reproducibility problems from changing checkpoints; unfair cost comparisons; under-reporting of crashed runs.

**Suspected failures with counter-evidence against them.** Broken rotational symmetry had negligible effects in bulk water simulations (Langer et al. (2024)). The OMol25 models, which have no explicit charge physics, predict reduction potentials and electron affinities as well as low-cost DFT (VanZanten and Wagen (2025)). ANI models beat classical force fields on biaryl torsions (Lahey et al. (2020)). Pretrained models pass a protein folding-stability test (Wehrhan et al. (2025)). An independent benchmark of 15 models finds no accuracy benefit from explicit Coulomb terms (Eastman et al. (2026)).

## Summary

What an organic or medicinal chemist should know before trusting an NNP, in order of how often it will bite.

1. **The model generation decides most of the answer.** ANI-2x has the longest list of documented failures: neutral molecules and seven elements only, liquid water that turns into an amorphous solid, free energies in water that do not repeat, under-estimated torsion barriers, poor exclusion of high-energy conformers. MACE-OFF23 is better on torsions and liquids but is also neutral-only and fails for organic salts in crystals. AIMNet2 handles charge, but its developer says its electrostatics should not be used for protein–ligand systems. The OMol25-trained models (UMA, eSEN, MACE-OMol, OrbMol) remove many of these failures: strained conformers, transition-state searches and bond dissociation enthalpies come out near their reference DFT. Materials models (MACE-MP, Orb-v3, SevenNet-0) should not be used for organic chemistry: they are far behind in the conformer, torsion, liquid-density and protein–ligand tests I found.
2. **Charge is still the weak point.** Check that the model takes a total charge. Even when it does, a semiempirical method (g-xTB) beats every NNP on protein–ligand interaction energies, the OMol25 models over-bind there, redox accuracy is worse for main-group molecules than for organometallics, and all tested models violate additivity for some separated charged fragments.
3. **A low test error is not evidence of correct chemistry.** This is the best-established result of the survey. Models with similar errors differ in MD stability, liquid densities, phonons and binding free energies. Test the property you care about.
4. **Check every optimized structure.** On 25 drug-like molecules, 4 to 7 "converged" structures per model were not minima, and some model–optimizer pairs converged for fewer than half. Models have spurious minima and miss real transition states.
5. **The condensed phase is outside the training set of most models.** Test density and liquid structure before any free energy. Local models get ion hydration structure right and ion solvation free energies wrong.
6. **NNP/MM with mechanical embedding does not improve binding or hydration free energies over a well-parameterized force field.** Electrostatic embedding helped for one target of five. Refitting force-field torsions to the NNP is cheaper and less noisy.
7. **Reactions need models trained on reactive data, and then a DFT check.** Without such data barrier errors are tens of kcal/mol. With it, transition-state searches succeed above 90% of the time, but barriers are still several kcal/mol off, and general models do poorly on proton transfer.
8. **For crystals, plan to fine-tune.** Several independent groups find that pretrained models do not resolve polymorph energy differences; salts are a known failure.
9. **Nothing warns you.** Errors on new chemistry are often ten times the in-distribution error, and uncertainty estimates can stay flat or fall as errors grow.
10. **The reference is a ceiling, and sometimes a shaky one.** Force labels in widely used datasets carry numerical errors as large as the model errors, and moving from DFT to coupled-cluster data changes barriers and ion-pair free energies.

Two cautions about the literature. Most statements of failure come from papers that sell a fix, and most statements of success come from the model's developers. Independent tests are few; the ones I found are named in "Papers to read first". And the field moves fast enough that most negative results concern models one generation old.

## Findings by area

Each key claim is followed by the papers that support it. A paper is cited in full where it matters most and by author and year elsewhere. Where the search file took a number from a search-engine extract of a paper's full text, and not from its abstract, I mark it "(snippet)"; such numbers should be confirmed before use. Two citations were not checked against a record of the paper and are marked.

### 1. Charge, protonation and spin states

**Models without a charge input cannot represent ions, and the main "organic" models are of this kind.** ANI-2x and MACE-OFF23 were trained on neutral molecules and have no charge input; most models cannot tell spin states apart either. On a benchmark where every complex contains a charged ligand or protein, "the worst NNPs are those that don't explicitly take a total molecular charge as input" (Ganti (2025), area 3).
- Kovács et al. (2025), *MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules*, Journal of the American Chemical Society, DOI 10.1021/jacs.4c07099, arXiv 2312.15211
- Zubatyuk et al. (2021), *Teaching a neural network to attach and detach electrons from molecules*, Nature Communications, DOI 10.1038/s41467-021-24904-0
- Kalita et al. (2026), *AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry*, Angewandte Chemie, DOI 10.1002/ange.202516763
- Jacobson et al. (2022), *Transferable Neural Network Potential Energy Surfaces for Closed-Shell Organic Molecules: Extension to Ions*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.1c00821
- Urquhart et al. (2024), *ANI neural network potentials for small molecule pKa prediction*, Physical Chemistry Chemical Physics, DOI 10.1039/d4cp01982b

**Local models cannot place charge correctly, and a global charge input does not make energies additive.** The 2021 demonstration used designed systems. The 2026 work shows that existing charge-equilibration and local-charge schemes still fail for charged defects and interfaces, that universal models localize an added electron next to its donor, and (snippet) that every model tested in one study is non-additive for some combinations of separated charged fragments.
- Ko et al. (2021), *A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer*, Nature Communications, DOI 10.1038/s41467-020-20427-2, arXiv 2009.06484
- Baldwin et al. (2026), *Design Space of Self-Consistent Electrostatic Machine Learning Interatomic Potentials*, arXiv, arXiv 2603.14700
- Korostelev et al. (2026), *Can Universal Machine-Learning Interatomic Potentials Capture Small Polarons? A Geometry-Based Benchmark in Transition-Metal Oxides*, arXiv, arXiv 2610.17352 (an inorganic test of a general mechanism)
- Kabylda et al. (2026), *SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table*, arXiv, arXiv 2611.06237

**For redox properties the OMol25 models are about as good as low-cost DFT, with weak spots.** They are worse for main-group than for organometallic species, worse for pure electron transfer than for proton-coupled electron transfer, and poor for multi-electron transfers that involve reactive ions rare in the training data. The dataset paper's own evaluations (snippet) call charge- and spin-state energy differences of metal complexes a "severe challenge".
- VanZanten and Wagen (2025), *Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data*, ChemRxiv, DOI 10.26434/chemrxiv-2025-3stpx
- Chen et al. (2026), *Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials*, Precision Chemistry, DOI 10.1021/prechem.5c00258, arXiv 2510.24063
- Levine et al. (2025), *The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models*, arXiv, arXiv 2505.08762
- Cho et al. (2026), *Benchmarking physics-inspired machine learning models for transition metal complexes with diverse charge and spin states*, Digital Discovery, DOI 10.1039/d5dd00571j

**Tautomer and pKa predictions need retraining or empirical correction.** ANI potentials had to be refitted to experimental tautomer free energies; a tautomer-trained ANI cut the error of ANI-2x by 42% (snippet); ANI-2x free energies in water do not repeat between runs. An AIMNet2 pKa workflow reaches about one pKa unit (snippet). A system-specific model handles the glycine zwitterion equilibrium, and one new general model reports amino-acid side-chain pKa values. Tautomer errors vary strongly by tautomer class (snippet; Wehrhan et al. (2025), area 13).
- Wieder et al. (2021), *Fitting quantum machine learning potentials to experimental free energy data: predicting tautomer ratios in solution*, Chemical Science, DOI 10.1039/d1sc01185e
- Liu et al. (2022), *Auto3D: Automatic Generation of the Low-energy 3D Structures with ANI Neural Network Potentials*, Journal of Chemical Information and Modeling, https://doi.org/10.26434/chemrxiv-2022-fw3tg-v2
- Tkaczyk et al. (2026), *Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.5c01774
- Wagen and Wagen (2024), *Efficient and Accurate pKa Prediction Enabled by Pre-Trained Machine-Learned Interatomic Potentials*, ChemRxiv, DOI 10.26434/chemrxiv-2024-8489b
- Zhang et al. (2024), *Intramolecular and water mediated tautomerism of solvated glycine*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.4c00273, arXiv 2311.05917

**Gas-phase training limits use in solution.** One 2026 paper offers an implicit-solvation correction and reports (snippet) under-solvation of zwitterions that grows with chain length.
- Ni and Lee (2026), *Solvating machine-learning interatomic potentials for solution-phase chemistry*, arXiv, arXiv 2610.17226

Thin or missing: see the list under the table. The independent benchmark of 15 models (Eastman et al. (2026), area 13) confirms the charge limits of neutral-only models but finds no benefit from explicit Coulomb terms.

### 2. Conformers, torsions and strain energies of drug-like molecules

**Older pretrained models recognise low-energy conformers but do not reliably reject high-energy ones.** For 140 conformers of 20 drug-like molecules against coupled-cluster references, ANI-2x and MACE-OFF23(L) had specificities of 61% and 63%, against 80% for GFN2-xTB. On 150 highly strained conformers, ANI-2x errs by 3 to 4 kcal/mol and AIMNet2 by about 2.4 (snippets), while OMol25-trained models reach about 1 kcal/mol or better (Levine et al. (2025), area 1) and materials-trained models err by 5 to 26 kcal/mol (snippets).
- Kong and Bryce (2025), *Discriminating High from Low Energy Conformers of Druglike Molecules: An Assessment of Machine Learning Potentials and Quantum Chemical Methods*, ChemPhysChem, DOI 10.1002/cphc.202400992
- Gair et al. (2025), *Wiggle150: Benchmarking Density Functionals And Neural Network Potentials On Highly Strained Conformers*, ChemRxiv, DOI 10.26434/chemrxiv-2025-4mbsk
- Folmsbee and Hutchison (2021), *Assessing conformer energies using electronic structure and machine learning methods*, International Journal of Quantum Chemistry, DOI 10.1002/qua.26381
- Batatia et al. (2025), *Cross Learning between Electronic Structure Theories for Unifying Molecular, Surface, and Inorganic Crystal Foundation Force Fields*, arXiv, arXiv 2510.25380

**ANI-2x under-estimates torsion barriers, cannot treat P, Br or I, and often fails to converge constrained optimizations (snippets); newer models do well on torsions.** Against this, ANI models beat classical force fields on biaryl torsions, and MACE-OFF gives accurate torsion scans of unseen molecules (Kovács et al. (2025), area 1).
- Christensen et al. (2021), *OrbNet Denali: A machine learning potential for biological and organic chemistry with semi-empirical cost and DFT accuracy*, The Journal of Chemical Physics, DOI 10.1063/5.0061990, arXiv 2107.00299
- Wang et al. (2022), *An Efficient Approach to Large-Scale Ab Initio Conformational Energy Profiles of Small Molecules*, Molecules, DOI 10.3390/molecules27238567
- Farr et al. (2026), *AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules*, arXiv, arXiv 2601.00581
- Lahey et al. (2020), *Benchmarking Force Field and the ANI Neural Network Potentials for the Torsional Potential Energy Surface of Biaryl Drug Fragments*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.0c00904 (counter-evidence)
- Mann et al. (2025), *Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation*, arXiv, arXiv 2504.20955 (counter-evidence for a newer model; also lists open gaps)

**Ligand strain from an NNP is good on average with large outliers.** A MACE model matches DFT strain to 1.4 kcal/mol but only for neutral ligands, with occasional errors of 10 to 20 kcal/mol (snippet).
- Wallace et al. (2025), *Strain Problems got you in a Twist? Try StrainRelief: A Quantum-Accurate Tool for Ligand Strain Calculations*, arXiv, arXiv 2503.13352

**NNP surfaces contain stable structures that do not exist and miss ones that do.** Shown for system-specific models of small molecules, even after adding reaction-path data.
- Cărare et al. (2025), *Global properties of the energy landscape: a testing and training arena for machine learned potentials*, arXiv, arXiv 2508.16425

ANI-2x also over-stabilizes intramolecular hydrogen bonds and global minima (snippet; Morado et al. (2023), area 3).

### 3. Non-covalent interactions and binding energies

**For protein–ligand interaction energies, general NNPs are behind a semiempirical method, and the OMol25 models over-bind.** On PLA15 the errors are 6.1% for g-xTB, about 10 to 13% for the OMol25 models, about 25% for AIMNet2 and Egret-1, 39% for ANI-2x and 47 to 67% for materials models; the complexes are larger than anything in the training data. A model paper confirms the over-binding (snippet; Farr et al. (2026), area 2), and another reports a fourfold improvement when long-range electrostatics is added. A Δ-learning correction on a semiempirical method is more robust than a standalone ML potential. One new model with explicit electrostatics and dispersion reproduces charged protein–ligand interactions (Kabylda et al. (2026), area 1).
- Ganti (2025), *Benchmarking Protein–Ligand Interaction Energy*, Rowan blog, https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy
- Batatia et al. (2026), *MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry*, arXiv, arXiv 2602.19411
- Nováček and Řezáč (2025), *PM6-ML: The Synergy of Semiempirical Quantum Chemistry and Machine Learning Transformed into a Practical Computational Method*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.4c01330

**For small dimers, atom-wise models give curves that are not smooth and decay wrongly, and ANI lacks dimer data and long-range dispersion.**
- Glick et al. (2020), *AP-Net: An atomic-pairwise neural network for smooth and transferable interaction potentials*, The Journal of Chemical Physics, DOI 10.1063/5.0011521
- Tu et al. (2023), *A neural network potential with rigorous treatment of long-range dispersion*, Digital Discovery, DOI 10.1039/d2dd00150k
- Moerman et al. (2026), *MBD-ML: Many-body dispersion from machine learning for molecules and materials*, arXiv, arXiv 2602.22086

**Strong covalent forces dominate the fit, so weak intermolecular forces are learned badly.** One global model of a host–guest complex is unstable above about 200 K.
- Cázares-Trejo et al. (2025), *Delta-learned force fields for nonbonded interactions: Addressing the strength mismatch between covalent-nonbonded interaction for global models*, arXiv, arXiv 2511.01913

**Specific weak spots.** ANI-2x over-binds hydrogen bonds and has dispersion problems (snippet); AIMNet2 correlates poorly on compressed contacts (snippet); for a chalcogen bond in solution a directly trained NNP was less reliable than a baselined one.
- Morado et al. (2023), *Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.2c01510
- Zeng et al. (2026), *Developing a machine-learning interatomic potential for non-covalent interactions in proteins*, Digital Discovery, DOI 10.1039/d6dd00056h
- Juraskova et al. (2022), *Assessing the persistence of chalcogen bonds in solution with neural network potentials*, The Journal of Chemical Physics, DOI 10.1063/5.0085153, arXiv 2201.04503

### 4. Liquids, solutions and solvation

**The pretrained organic NNPs each fail on some basic liquid property.** ANI-2x cannot hold liquid water, which becomes an amorphous solid; ANI-1ccx has nonphysical extra minima; of 13 public and in-house models only one beats TIP3P for the structure of water. For six common liquids, each of ANI-2x and MACE-OFF23 "has specific weaknesses, and seemingly small flaws lead to poor performance". With ANI-2x, slow water dynamics and artificial metastable solute states make free energies unrepeatable (Tkaczyk et al. (2026), area 1). The developers of MACE-OFF and of SO3LR Tauri report good liquid densities (Kovács et al. (2025) and Kabylda et al. (2026), area 1); the second also names liquid properties as unfinished work.
- Ranasinghe et al. (2025), *Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.5c01150, arXiv 2503.11537
- Picha et al. (2025), *Transferable Neural Network Potentials and Condensed Phase Properties*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.5c01355

**The cause is known: intermolecular forces are a small part of the fitted signal, and liquids are outside the gas-phase training set.** Validation by MD observables is stricter than by prediction error; training data and even the optimizer decide whether a water model has a stable density. Adding electrostatics to MACE-OFF improves bulk liquids.
- Magdău et al. (2023), *Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent*, npj Computational Materials, DOI 10.1038/s41524-023-01100-w
- Niblett et al. (2024), *Transferability of datasets between Machine-Learning Interaction Potentials*, arXiv, arXiv 2409.05590
- Li et al. (2025), *Training Dataset Matters for Machine Learning Interatomic Potentials: Water Simulation as an Example*, arXiv, arXiv 2512.23939
- Shao et al. (2021), *Training Algorithm Matters for the Performance of Neural Network Potential: A Case Study of Adam and the Kalman Filter Optimizers*, The Journal of Chemical Physics, DOI 10.1063/5.0070931, arXiv 2109.03769
- Kim et al. (2025), *A universal augmentation framework for long-range electrostatics in machine learning interatomic potentials*, arXiv, arXiv 2507.14302

**Materials-trained universal models give systematic density errors for organic liquids; OMol25-trained ones are much better for electrolytes.** A DFT-trained electrolyte model needed alignment to experimental densities and distillation to reduce scatter between trained models. Salt solutions, unlike neutral solvents, need environment-dependent charges.
- Ju et al. (2025), *Application of pretrained universal machine-learning interatomic potential for physicochemical simulation of liquid electrolytes in Li-ion batteries*, Digital Discovery, DOI 10.1039/d5dd00025d, arXiv 2501.05211
- Oh et al. (2026), *A Lightweight Universal Machine-Learning Interatomic Potential via Knowledge Distillation for Scalable Atomistic Simulations*, arXiv, arXiv 2604.10887
- Kumar et al. (2026), *Prediction and Experimental Verification of Electrolyte Solvation Structure from an OMol25-Trained Interatomic Potential*, arXiv, arXiv 2603.20183 (counter-evidence for the OMol25 model)
- Gong et al. (2024), *A predictive machine learning force field framework for liquid electrolyte development*, arXiv, arXiv 2404.07181
- Chalykh et al. (2025), *Active learning and explicit electrostatics enable accurate modeling of electrolytes*, arXiv, arXiv 2510.03479

**Constant-pressure runs follow the model's pressure, its least validated output.** All eight universal models tested gave unphysically expanded structures in one materials study.
- Li et al. (2026), *Melt-Quench Failures and Practical Solutions for Universal Machine-Learning Interatomic Potentials in Amorphous Structure Generation*, arXiv, arXiv 2606.16385 (an inorganic test of a general mechanism)

**Solvation free energies can be very good with an all-NNP description.**
- Moore et al. (2024), *Computing solvation free energies of small molecules with experimental accuracy*, arXiv, arXiv 2405.18171 (counter-evidence)
- Banchode et al. (2026), *Machine-Learned Potentials for Solvation Modeling*, Journal of Physics: Condensed Matter, DOI 10.1088/1361-648X/ae2177, arXiv 2505.22402 (review)

The DFT water results that NNPs were trained to reproduce were themselves not converged (O'Neill et al. (2026), area 12).

### 5. Biomolecular simulation, NNP/MM and free energy calculations

**NNP/MM with mechanical embedding does not improve free energies over a well-parameterized force field.** Across 108 relative binding free energies on four targets the errors of OpenFF 2.2.0, of refitted torsions and of ML/MM corrections are statistically the same (0.8 to 0.9 kcal/mol), and the ML/MM results have higher variance. For 589 FreeSolv molecules that ANI-2x can describe, the hydration free energy "did not change". The early positive result was for one target.
- Karwounopoulos et al. (2025), *An evaluation of machine learning/molecular mechanics end-state corrections with mechanical embedding to calculate relative protein-ligand binding free energies*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.4c01427, arXiv 2410.16818
- Karwounopoulos et al. (2024), *Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential*, The Journal of Physical Chemistry B, DOI 10.1021/acs.jpcb.4c01417
- Rufa et al. (2020), *Towards chemical accuracy for alchemical free energy calculations with hybrid physics-based machine learning / molecular mechanics potentials*, bioRxiv, DOI 10.1101/2020.07.29.227959 (the positive result)
- Sabanes Zariquiey et al. (2024), *Enhancing Protein-Ligand Binding Affinity Predictions using Neural Network Potentials*, arXiv, arXiv 2401.16062 (positive against GAFF2)
- Sabanés Zariquiey et al. (2025), *QuantumBind-RBFE: Accurate Relative Binding Free Energy Calculations Using Neural Network Potentials*, arXiv, arXiv 2501.01811 (better than GAFF2 and ANI-2x, slightly worse than OPLS4)

**Electrostatic embedding helps on some targets only, and single-molecule benchmarks do not predict which.** It also needs empirical adjustment for hydration free energies. A hybrid that gives ANI-2x only the solute and leaves solvent and long-range physics to a polarizable force field works, with remaining errors traced to ANI-2x (snippet).
- Farr and De Fabritiis (2026), *Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations*, arXiv, arXiv 2608.13355
- Morado et al. (2025), *Enhancing Electrostatic Embedding for ML/MM Free Energy Calculations*, ChemRxiv, DOI 10.26434/chemrxiv-2025-ktjh4
- Jaffrelot Inizan et al. (2023), *Scalable Hybrid Deep Neural Networks/Polarizable Potentials Biomolecular Simulations including long-range effects*, Chemical Science, DOI 10.1039/D2SC04815A, arXiv 2207.14276
- Picha et al. (2025), *Architecture-Independent Absolute Solvation Free Energy Calculations with Neural Network Potentials*, The Journal of Physical Chemistry Letters, DOI 10.1021/acs.jpclett.5c02980

**Pure-NNP peptide and protein simulations: developer successes, few independent tests, and instability for system-specific models.** Models trained on ANI-1ccx data could not keep deca-alanine stable beyond 350 ps (snippet); training data generated with bond constraints causes unstable simulations and wrong free energy landscapes. On the other side, pretrained models pass a folding-stability test (Wehrhan et al. (2025), area 13), simulate a small solvated protein (Kovács et al. (2025) and Kabylda et al. (2026), area 1) and reproduce protein vibrational spectra.
- Zaverkin et al. (2023), *Transfer learning for chemically accurate interatomic neural network potentials*, Physical Chemistry Chemical Physics, DOI 10.1039/D2CP05793J, arXiv 2212.03916
- Pérez-Lemus et al. (2024), *The Importance of Learning without Constraints: Reevaluating Benchmarks for Invariant and Equivariant Features of Machine Learning Potentials in Generating Free Energy Landscapes*, arXiv, arXiv 2408.16157
- Suárez-Dou et al. (2026), *Quantum-Accurate Vibrational and Conformational Dynamics from Small Molecules to Proteins with Machine-Learned Force Fields*, Nature Communications, DOI 10.1038/s41467-026-79241-x, arXiv 2601.09845 (counter-evidence)

**Local models get the structure and kinetics of Mg²⁺ in water right and its solvation free energy wrong.**
- Falkner et al. (2026), *Can DFT-trained neural network potentials reproduce structure, solvation, and water-exchange properties in aqueous magnesium solutions?*, arXiv, arXiv 2606.20105

**Cost limits sampling.** An NNP for a 53-atom ligand costs more than a classical simulation of 134,000 atoms (snippet); NNP inference is "orders of magnitude slower" than force fields.
- Eastman et al. (2023), *OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials*, arXiv, arXiv 2310.03121
- Eckwert and Zavadlav (2026), *Transferable Implicit Solvent Machine Learning Potential for Drugs and Proteins Approaching Ab Initio Accuracy*, arXiv, arXiv 2607.10887
- De Fabritiis (2024), *Machine Learning Potentials: A Roadmap Toward Next-Generation Biomolecular Simulations*, arXiv, arXiv 2408.12625 (perspective)

### 6. Long-range interactions and locality

**Local models cannot describe long-range electrostatics, and message passing does not cure it.** Shown for charged organic dimers, the dielectric response of water, charge transfer along molecules (Ko et al. (2021), area 1), and bulk water and its surface.
- Grisafi and Ceriotti (2019), *Incorporating long-range physics in atomic-scale machine learning*, The Journal of Chemical Physics, DOI 10.1063/1.5128375
- Gao and Remsing (2022), *Self-Consistent Determination of Long-Range Electrostatics in Neural Network Potentials*, Nature Communications, DOI 10.1038/s41467-022-29243-2, arXiv 2109.13074
- Cheng (2024), *Latent Ewald summation for machine learning of long-range interactions*, arXiv, arXiv 2408.15165
- Fuchs et al. (2025), *Learning Non-Local Molecular Interactions via Equivariant Local Representations and Charge Equilibration*, npj Computational Materials, DOI 10.1038/s41524-025-01790-4, arXiv 2501.19179
- Maruf et al. (2025), *Equivariant Machine Learning Interatomic Potentials with Global Charge Redistribution*, The Journal of Physical Chemistry Letters, DOI 10.1021/acs.jpclett.5c02352, arXiv 2503.17949

**In fixed-cutoff models the force error grows with system size, and the OMol25 baselines degrade when fragments are pulled apart.** The first is measured on DFT data for molecules of up to 1200 atoms. The second comes from the dataset's own distance-scaling test (Levine et al. (2025), area 1) and from a later paper by an overlapping group (snippets).
- Wang et al. (2026), *Scalable Machine Learning Force Fields for Macromolecular Systems Through Long-Range Aware Message Passing*, arXiv, arXiv 2601.03774
- Qu et al. (2026), *A recipe for scalable attention-based MLIPs: unlocking long-range accuracy with all-to-all node attention*, arXiv, arXiv 2603.06567
- Airas and Zhang (2025), *Scaling Graph Neural Networks to Large Proteins*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.4c01420, arXiv 2410.03921

**Adding electrostatics improves the same architecture on the same data** (Kim et al. (2025), area 4; Batatia et al. (2026), area 3).
- Kim and Cheng (2025), *Long-range electrostatics for machine learning interatomic potentials is easier than we thought*, arXiv, arXiv 2512.18029 (perspective)
- Sanocki and Zavadlav (2026), *Generalization of long-range machine learning potentials in complex chemical spaces*, Digital Discovery, DOI 10.1039/d5dd00570a, arXiv 2512.10989
- Kabylda et al. (2024), *Molecular Simulations with a Pretrained Neural Network and Universal Pairwise Force Fields*, ChemRxiv, DOI 10.26434/chemrxiv-2024-bdfr0
- Wang and Cheng (2026), *Distilling latent electrostatics from foundation machine learning interatomic potentials*, arXiv, arXiv 2606.15001 (electrostatic response can be distilled from most foundation models; the reference DFT matters more than the architecture)

**Short-range models order a polar liquid wrongly near an interface.** They "drive unphysical long-distance dipolar alignment" of water (found during the search).
- Parker et al. (2026), *False Metallization in Short-Ranged Machine Learned Interatomic Potentials*, arXiv, arXiv 2603.04228

**Counter-evidence.** An independent benchmark of 15 pretrained models sees no benefit from explicit Coulomb terms (Eastman et al. (2026), area 13); neutral carbonate solvents do not need them (Chalykh et al. (2025), area 4); the eSEN model simulates whole enzymes and (snippet) captures the long-range behaviour of ions within its 24 Å receptive field.
- Gao et al. (2026), *Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential*, arXiv, arXiv 2609.09293

### 7. Reactions: transition states, barriers and bond breaking

**Models trained near equilibrium fail for reactions.** Barrier errors are about 28 to 36 kcal/mol without transition-state data and about 14 with some, against 2.5 for the reference DFT (snippet; Mann et al. (2025), area 2). Reaction datasets also lack halogens.
- Schreiner et al. (2022), *Transition1x - a Dataset for Building Generalizable Reactive Machine Learning Potentials*, Scientific Data, DOI 10.1038/s41597-022-01870-w, arXiv 2207.12858
- Zhang et al. (2025), *ANI-1xBB: An ANI-Based Reactive Potential for Small Organic Molecules*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.5c00347
- Marks and Gomes (2025), *Efficient Transition State Searches by Freezing String Method with Graph Neural Network Potentials*, arXiv, arXiv 2501.06159
- Lee et al. (2025), *A dataset of chemical reaction pathways incorporating halogen chemistry*, Scientific Data, DOI 10.1038/s41597-025-05944-3

**With reactive training data, transition-state searches mostly work.** OMol25-trained models reach success rates up to 96.6% on 58 reactions; a reaction-trained AIMNet2 gets activation energies to about 2.9 kcal/mol excluding two outliers (snippet); eSEN reproduces barrier trends in whole enzymes (Gao et al. (2026), area 6). In an enzyme benchmark, though, the best two of five models recovered 16 of 23 reaction steps.
- Marks et al. (2026), *Reliable and Efficient Automated Transition-State Searches with Machine-Learned Interatomic Potentials*, arXiv, arXiv 2604.00405 (counter-evidence)
- Casetti et al. (2025), *Anticipating the Selectivity of Intramolecular Cyclization Reaction Pathways with Neural Network Potentials*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.5c01161, arXiv 2507.10400 (counter-evidence)
- Zhang et al. (2024), *Exploring the frontiers of condensed-phase chemistry with a general reactive machine learning potential*, Nature Chemistry, DOI 10.1038/s41557-023-01427-3 (counter-evidence for high-temperature CHNO chemistry)
- Ohmura et al. (2026), *pdb2reaction: End-to-End Reaction-Path Elucidation from PDB Structures Using Machine-Learning Interatomic Potentials*, ChemRxiv, DOI 10.26434/chemrxiv.15003538/v2

**Standalone ML potentials do poorly on proton transfer.** An independent benchmark against MP2 finds that a Δ-learned semiempirical method improves everything while "standalone ML potentials perform poorly for most reactions".
- Arantes and Řezáč (2025), *Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.5c00690

**Bond dissociation is fine near the training data and fails outside it.** OMol25 models predict bond dissociation enthalpies to about 3.6 to 3.8 kcal/mol, like good DFT. But models of any size trained on stable structures fail to give the H2 curve, and the largest foundation models fail on simple diatomics and on the repulsion of two protons.
- Vandezande and Wagen (2025), *ExpBDE54: A Slim Experimental Benchmark for Exploring the Pareto Frontier of Bond-Dissociation-Enthalpy-Prediction Methods*, ChemRxiv, DOI 10.26434/chemrxiv-2025-4s082 (counter-evidence)
- Gelžinytė et al. (2023), *Transferable Machine Learning Interatomic Potential for Bond Dissociation Energy Prediction of Drug-like Molecules*, ChemRxiv, DOI 10.26434/chemrxiv-2023-l85nf-v2 (counter-evidence for a purpose-built model)
- Lee and Dieng (2025), *Are neural scaling laws leading quantum chemistry astray?*, arXiv, arXiv 2509.26397

**Saddle-point searches need curvature that energy-and-force training does not deliver.** More than half of the DFT transition states of small molecules are missed (Cărare et al. (2025), area 2).
- Yin et al. (2026), *Hessian-informed machine learning interatomic potential towards bridging theory and experiments*, arXiv, arXiv 2603.25373

### 8. Organic molecular crystals and polymorphs

**Pretrained models rank polymorphs of familiar compounds but fail for salts and unusual groups, and do not resolve small energy differences without fine-tuning.** MACE-OFF23 holds promise "for compounds similar to its training data, but not for new or little-sampled functional groups or organic salts"; its sublimation-enthalpy error is 7.5 kJ/mol against 20.5 for ANI-2x (snippet). On nine molecular crystals "only the fine-tuned models resolve the polymorphic energy landscape". In the seventh blind test the one consistent machine-learned entry used system-specific potentials (snippet).
- Nickerson and Johnson (2025), *Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs*, Physical Chemistry Chemical Physics, DOI 10.1039/d5cp00593k
- Lahouari et al. (2026), *MolCryst-MLIPs: A Machine-Learned Interatomic Potentials Database for Molecular Crystals*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.6c00735, arXiv 2604.13897
- Lahouari et al. (2026), *The Acridine Polymorph Landscape: Characterization and Selective Control by Additives*, arXiv, arXiv 2610.37597
- Hunnisett et al. (2024), *The seventh blind test of crystal structure prediction: structure ranking methods*, Acta Crystallographica Section B, https://www.chem.ox.ac.uk/node/4167206 (citation not checked against a record of the paper)
- Nayal et al. (2025), *Efficient Molecular Crystal Structure Prediction and Stability Assessment with AIMNet2 Neural Network Potentials*, Crystal Growth & Design, DOI 10.1021/acs.cgd.5c01001

**Developers report DFT-free structure prediction; a purpose-built model still beats the general ones, and one ranking error of the UMA crystal model is on record.**
- Gharakhanyan et al. (2025), *FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms*, arXiv, arXiv 2508.02641 (counter-evidence; known forms within 9 kJ/mol of the minimum)
- Gharakhanyan et al. (2025), *Open Molecular Crystals 2025 (OMC25) Dataset and Models*, arXiv, arXiv 2508.02651
- Midgley et al. (2026), *DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials*, arXiv, arXiv 2605.28905
- Zeng et al. (2026), *MolCrystalFlow: Molecular Crystal Structure Prediction via Flow Matching*, arXiv, arXiv 2602.16020

**Sublimation enthalpies and finite-temperature stability need per-crystal fine-tuning, and the DFT reference is itself sometimes unreliable.** Free-energy ranking beats energy ranking; harmonic free energies can miss observed transitions (snippet). With added electrostatics one general model reaches sub-kcal/mol lattice energies (Batatia et al. (2026), area 3).
- Della Pia et al. (2025), *Accurate and efficient machine learning interatomic potentials for finite temperature modeling of molecular crystals*, Chemical Science, DOI 10.1039/D5SC01325A, arXiv 2502.15530
- Kaur et al. (2024), *Data-efficient fine-tuning of foundational models for first-principles quality sublimation enthalpies*, arXiv, arXiv 2405.20217
- Goncharova et al. (2026), *Accuracy of Vibrational Properties of Machine-Learning Force Fields for Molecular Crystal Transformations*, arXiv, arXiv 2610.13902 (counter-evidence for system-specific models)

**Relaxations sometimes break molecules.**
- Mukta et al. (2026), *Benchmarking Universal Machine Learning Force Fields for Crystal Structure Prediction of High-Energy Molecular Systems*, arXiv, arXiv 2609.07477

### 9. Geometry optimization, Hessians and vibrational analysis

**Routine optimizations fail or stop on saddle points often enough to matter.** For 25 drug-like molecules, convergence within 250 steps ranges from all 25 to 1 depending on model and optimizer, and with the best general-purpose optimizer 4 to 7 converged structures per model keep imaginary frequencies. ANI-2x often failed to converge constrained scans (snippet; Wang et al. (2022), area 2).
- Wagen and Wagen (2025), *Which Optimizer Should You Use With NNPs?*, Rowan blog, https://www.rowansci.com/blog/which-optimizer-should-you-use-with-nnps

**Relaxing on the model's own surface increases the error** (found during the search; a materials benchmark of 80 models).
- Kempen et al. (2026), *How accurate are foundational machine learning interatomic potentials for heterogeneous catalysis?*, The Journal of Chemical Physics, DOI 10.1063/5.0317672, arXiv 2512.16702

**Curvature is not fitted and is often wrong.** Universal materials models systematically soften the surface because their data sit near minima; some models with excellent energies and forces give poor phonons; within one molecular model family the frequency error ranges from 24 to 72 cm⁻¹ depending on training data (snippet; Mann et al. (2025), area 2); normal-mode scans of the small MACE-OFF23 model deviate strongly from the reference (Ranasinghe et al. (2025), area 4).
- Deng et al. (2024), *Overcoming systematic softening in universal machine learning interatomic potentials by fine-tuning*, arXiv, arXiv 2405.07105 (an inorganic test of a general mechanism)
- Fu et al. (2025), *Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction*, arXiv, arXiv 2502.12147
- Loew et al. (2024), *Universal Machine Learning Interatomic Potentials are Ready for Phonons*, arXiv, arXiv 2412.16551
- Koker et al. (2026), *PFT: Phonon Fine-tuning for Machine Learned Interatomic Potentials*, ICML 2026, arXiv 2601.07742
- Burger et al. (2025), *HIP: Hessian Interatomic Potentials without derivatives*, arXiv, arXiv 2509.21624

**Counter-evidence: general models reproduce vibrational spectra well** (Suárez-Dou et al. (2026), area 5).
- Bhatia et al. (2026), *Benchmarking machine-learned interatomic potentials for molecular infrared spectroscopy*, arXiv, arXiv 2605.22367

### 10. MD stability and the physical consistency of the surface

**Force accuracy does not predict stable or correct MD.** Pathologies can appear only after hundreds of picoseconds, and a smaller time step does not remove them. The public organic models show unstable gas-phase MD (reduced MACE models), bad behaviour in steric clashes (all MACE models) and nonphysical minima (ANI-1ccx) (Ranasinghe et al. (2025), area 4).
- Fu et al. (2023), *Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations*, Transactions on Machine Learning Research, arXiv 2210.07237
- Stocker et al. (2022), *How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?*, Machine Learning: Science and Technology, DOI 10.1088/2632-2153/ac9955
- Raja et al. (2025), *Stability-Aware Training of Machine Learning Force Fields with Differentiable Boltzmann Estimators*, Transactions on Machine Learning Research, arXiv 2402.13984
- Chiang et al. (2025), *MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform*, arXiv, arXiv 2509.20630

**Direct-force models do not conserve energy; whether that matters is disputed.** One side shows ill-defined optimization convergence and temperature drift; the Orb developers and, for static workflows, the original critics report that such models can be accurate if corrected at run time. A transformer with no built-in physics has state-of-the-art errors and runaway energy on larger molecules.
- Bigi et al. (2025), *The dark side of the forces: assessing non-conservative force models for atomistic machine learning*, ICML 2025, arXiv 2412.11569
- Rhodes et al. (2025), *Orb-v3: atomistic simulation at scale*, arXiv, arXiv 2504.06231 (counter-evidence)
- Bigi et al. (2026), *Pushing the limits of unconstrained machine-learned interatomic potentials*, arXiv, arXiv 2601.16195 (counter-evidence)
- Eissler et al. (2025), *How simple can you go? An off-the-shelf transformer approach to molecular dynamics*, arXiv, arXiv 2503.01431

**Missing short-range repulsion lets atoms cluster; the fix is an empirical repulsive term.**
- Yan et al. (2025), *Improving robustness and training efficiency of machine-learned potentials by incorporating short-range empirical potentials*, arXiv, arXiv 2504.15925 (an inorganic test of a general mechanism)
- Eastman et al. (2024), *Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning*, arXiv, arXiv 2406.13112 (counter-evidence and fix)

**Symmetry.** Broken rotational symmetry had negligible effects in bulk water. One preprint reports that foundation models give enantiomers different energies (found during the search; I saw only the abstract, and models that are exactly reflection-invariant cannot do this beyond numerical noise).
- Langer et al. (2024), *Probing the effects of broken symmetries in machine learning*, Machine Learning: Science and Technology, DOI 10.1088/2632-2153/ad86a0, arXiv 2406.17747 (counter-evidence)
- Pataraprasitpon (2026), *ChiralSPE: Benchmarking Trustworthiness and Symmetry in Atomistic Foundation Models based on OMol25*, ChemRxiv, DOI 10.26434/chemrxiv.15004024/v1

**Representation limits.**
- Pozdnyakov et al. (2020), *Incompleteness of Atomic Structure Representations*, Physical Review Letters, no identifier seen (recalled, not seen in this search)

A bond-deformation test that finds discontinuities and artificial minima and predicts MD stability is in area 13 (Liu et al. (2026)).

### 11. Out-of-distribution chemistry, coverage and uncertainty

**Foundation models degrade on molecules unlike their training set, including new combinations of known fragments.** MACE-OFF shows force-norm, connectivity and element shifts on new molecules from its own data source (snippet); errors on compositional-generalization tasks are often ten times the in-distribution error; UMA ranks conformers of flexible transition-metal complexes reliably in only about half the cases (snippet). Scaling data and model size does not give extrapolation (Lee and Dieng (2025), area 7).
- Kreiman and Krishnapriyan (2026), *Understanding and mitigating distribution shifts for universal machine learning interatomic potentials*, Digital Discovery, DOI 10.1039/d5dd00260e, arXiv 2503.08674
- Nourollah et al. (2026), *Benchmarking Compositional Generalisation for Machine Learning Interatomic Potentials*, NeurIPS 2026, arXiv 2605.08988
- Kalikadien and Pidko (2026), *Performance of Meta's Universal Model for Atoms across the Conformational and Configurational Space of Diverse Transition-Metal Catalysts*, The Journal of Physical Chemistry A, DOI 10.1021/acs.jpca.5c07061

**Uncertainty estimates do not reliably flag these cases.** Networks assign high confidence far from the training data; ensemble uncertainty can plateau or fall as error grows; ensemble disagreement correlates weakly with per-molecule error.
- Tan et al. (2023), *Single-model uncertainty quantification in neural network potentials does not consistently outperform model ensembles*, npj Computational Materials, DOI 10.1038/s41524-023-01180-8
- Kurniawan et al. (2026), *Comparative study of ensemble-based uncertainty quantification methods for neural network interatomic potentials*, Machine Learning: Science and Technology, DOI 10.1088/2632-2153/ae9fb4, arXiv 2508.06456
- Mehdi et al. (2026), *Knowing when to trust machine-learned interatomic potentials*, arXiv, arXiv 2605.00640
- Kahle and Zipoli (2022), *Quality of uncertainty estimates from neural network potential ensembles*, Physical Review E, DOI 10.1103/physreve.105.015311 (claim recalled; the record I saw has no abstract)
- Chepkasov et al. (2026), *Active Learning for Interatomic Potentials: A Review of Uncertainty-Driven Data Efficiency*, arXiv, arXiv 2610.23776
- Busk et al. (2023), *Graph Neural Network Interatomic Potential Ensembles with Calibrated Aleatoric and Epistemic Uncertainty on Energy and Forces*, arXiv, arXiv 2305.16325 (counter-evidence: calibration works on data like the training data)

**Fine-tuning fixes a target and can damage the rest.** Only multihead replay preserved out-of-distribution robustness and short-range repulsion.
- Tompa et al. (2026), *Fine-tuning MLIP foundation models: strategies for accuracy and transferability*, arXiv, arXiv 2606.12704
- Liu et al. (2025), *Fine-Tuning Universal Machine-Learned Interatomic Potentials: A Tutorial on Methods and Applications*, arXiv, arXiv 2506.21935

### 12. Reference data quality and level of theory

**The labels are noisier than assumed.** Recomputed forces differ on average by 1.7 meV/Å for SPICE and 33.2 meV/Å for ANI-1x, and several datasets have nonzero net forces. Published simulations of water with one functional disagree by 10% in density.
- Kuryla et al. (2025), *How Accurate Are DFT Forces? Unexpectedly Large Uncertainties in Molecular Datasets*, arXiv, arXiv 2510.19774
- O'Neill et al. (2026), *How reproducible are first-principles simulations of liquid water?*, arXiv, arXiv 2605.28798

**The reference method is a ceiling.** Coupled-cluster training data improve activation energies by more than 0.1 eV over DFT data and change the free energy profile of ion pairing in water.
- Allen et al. (2025), *Reactive Chemistry at Unrestricted Coupled Cluster Level: High-throughput Calculations for Training Machine Learning Potentials*, arXiv, arXiv 2509.10872
- Bian and Carter (2026), *Transfer Learning Meets Embedded Correlated Wavefunction Theory for Chemically Accurate Molecular Simulations: Application to Calcium Carbonate Ion-Pairing*, arXiv, arXiv 2603.15846
- Smith et al. (2019), *Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning*, Nature Communications, https://doi.org/10.26434/chemrxiv.6744440.v2
- Dral et al. (2026), *Can Machine Learning Potentials Be More Accurate Than the Methods They Are Trained On?*, arXiv, arXiv 2610.18027 (perspective)

**Mixing levels of theory inside a dataset makes the model invent physics at the seam.**
- Warford et al. (2026), *Better without U: Impact of Selective Hubbard U Correction on Foundational MLIPs*, arXiv, arXiv 2601.21056 (an inorganic test of a general mechanism)
- Huang et al. (2025), *Cross-functional transferability in universal machine learning interatomic potentials*, arXiv, arXiv 2504.05565
- Miret et al. (2025), *Energy & Force Regression on DFT Trajectories is Not Enough for Universal Machine Learning Interatomic Potentials*, arXiv, arXiv 2502.03660 (position paper)

### 13. Benchmarks, metrics and reporting

**Benchmarks built on behaviour find failures that error metrics miss.** One suite covers small molecules, liquids, proteins and peptides; an independent benchmark of 15 pretrained models reports accuracy, speed, memory and stability together; a bond-deformation test finds discontinuities, artificial minima and spurious forces. A platform of physical tests for foundation models is cited in area 10 (Chiang et al. (2025)).
- Wehrhan et al. (2025), *MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials*, arXiv, arXiv 2511.20487
- Eastman et al. (2026), *Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations*, arXiv, arXiv 2601.16331
- Liu et al. (2026), *From Evaluation to Design: Using Potential Energy Surface Smoothness Metrics to Guide Machine Learning Interatomic Potential Architectures*, ICML 2026, arXiv 2602.04861
- Peng et al. (2025), *LAMBench: A Benchmark for Large Atomistic Models*, arXiv, arXiv 2504.19578
- Mannan et al. (2025), *UniFFBench: Evaluating Universal Machine Learning Force Fields Against Experimental Measurements*, arXiv, arXiv 2508.05762 (a materials benchmark against experiment)

**Old benchmarks were flawed, and shared reference data are missing for phosphorus, sulfur and halogen compounds off equilibrium.**
- Christensen and von Lilienfeld (2020), *On the role of gradients for machine learning of molecular energies and forces*, arXiv, arXiv 2007.09593
- Kriz et al. (2022), *An Imbalance in the Force: The Need for Standardised Benchmarks for Molecular Simulation*, ChemRxiv, DOI 10.26434/chemrxiv-2022-ggzd3

**Reviews and perspectives.**
- Creed et al. (2026), *Six Open Questions in Machine-Learned Interatomic Potential Foundation Models*, arXiv, arXiv 2606.07327
- Jacobs et al. (2025), *A practical guide to machine learning interatomic potentials -- Status and future*, Current Opinion in Solid State and Materials Science, DOI 10.1016/j.cossms.2025.101214, arXiv 2503.09814

**A retracted favourable benchmark.** The only retraction I met: a 2024 paper that found ANI models most accurate for torsions of five drug molecules.
- Rezaee et al. (2024), *RETRACTED ARTICLE: Comparing ANI-2x, ANI-1ccx neural networks, force field, and DFT methods for predicting conformational potential energy of organic molecules*, Scientific Reports, DOI 10.1038/s41598-024-62242-5

## Papers to read first

Independent tests come first, because they are rare.

1. Ranasinghe et al. (2025), *Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.5c01150, arXiv 2503.11537. Written for drug discovery: what the public organic models do in simple gas-phase and liquid tests.
2. Picha et al. (2025), *Transferable Neural Network Potentials and Condensed Phase Properties*, Journal of Chemical Information and Modeling, DOI 10.1021/acs.jcim.5c01355. Liquid properties of six solvents with ANI-2x and MACE-OFF23.
3. Karwounopoulos et al. (2025), *An evaluation of machine learning/molecular mechanics end-state corrections with mechanical embedding to calculate relative protein-ligand binding free energies*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.4c01427, arXiv 2410.16818. The clearest answer on NNP/MM for binding free energies: no significant gain.
4. Karwounopoulos et al. (2024), *Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential*, The Journal of Physical Chemistry B, DOI 10.1021/acs.jpcb.4c01417. The same answer for hydration free energies.
5. Ganti (2025), *Benchmarking Protein–Ligand Interaction Energy*, Rowan blog, https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy. Protein–ligand interaction energies: NNPs against semiempirical methods, with the charge problem laid out.
6. Wagen and Wagen (2025), *Which Optimizer Should You Use With NNPs?*, Rowan blog, https://www.rowansci.com/blog/which-optimizer-should-you-use-with-nnps. How often optimizations of drug-like molecules fail or end on saddle points.
7. Kong and Bryce (2025), *Discriminating High from Low Energy Conformers of Druglike Molecules: An Assessment of Machine Learning Potentials and Quantum Chemical Methods*, ChemPhysChem, DOI 10.1002/cphc.202400992. Conformer filtering with coupled-cluster references.
8. Nickerson and Johnson (2025), *Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs*, Physical Chemistry Chemical Physics, DOI 10.1039/d5cp00593k. Polymorph ranking, with the failure for salts.
9. Arantes and Řezáč (2025), *Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.5c00690. Proton transfer: standalone ML potentials against Δ-learning.
10. Tkaczyk et al. (2026), *Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23*, Journal of Chemical Theory and Computation, DOI 10.1021/acs.jctc.5c01774. Why a free energy in water with ANI-2x does not repeat.
11. Farr and De Fabritiis (2026), *Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations*, arXiv, arXiv 2608.13355. Electrostatic embedding tested on five targets fixed in advance.
12. Eastman et al. (2026), *Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations*, arXiv, arXiv 2601.16331. An independent comparison of 15 pretrained models, and the main counter-evidence on electrostatics.
13. Kreiman and Krishnapriyan (2026), *Understanding and mitigating distribution shifts for universal machine learning interatomic potentials*, Digital Discovery, DOI 10.1039/d5dd00260e, arXiv 2503.08674. What distribution shift does to foundation models.
14. Nourollah et al. (2026), *Benchmarking Compositional Generalisation for Machine Learning Interatomic Potentials*, NeurIPS 2026, arXiv 2605.08988. Generalization to new combinations of known fragments.
15. Lee and Dieng (2025), *Are neural scaling laws leading quantum chemistry astray?*, arXiv, arXiv 2509.26397. The limits of scaling, shown on the simplest molecules.
16. Fu et al. (2023), *Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations*, Transactions on Machine Learning Research, arXiv 2210.07237. The paper that showed force error does not predict simulation quality.
17. Bigi et al. (2025), *The dark side of the forces: assessing non-conservative force models for atomistic machine learning*, ICML 2025, arXiv 2412.11569. What goes wrong with direct-force models.
18. Kuryla et al. (2025), *How Accurate Are DFT Forces? Unexpectedly Large Uncertainties in Molecular Datasets*, arXiv, arXiv 2510.19774. How noisy the training labels are.
19. Ko et al. (2021), *A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer*, Nature Communications, DOI 10.1038/s41467-020-20427-2, arXiv 2009.06484. The first demonstration that local models cannot follow charge.
20. Wang et al. (2026), *Scalable Machine Learning Force Fields for Macromolecular Systems Through Long-Range Aware Message Passing*, arXiv, arXiv 2601.03774. Error growth with system size up to 1200 atoms.
21. Batatia et al. (2026), *MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry*, arXiv, arXiv 2602.19411. What adding electrostatics buys for non-covalent, protein–ligand and crystal benchmarks.
22. Cărare et al. (2025), *Global properties of the energy landscape: a testing and training arena for machine learned potentials*, arXiv, arXiv 2508.16425. Spurious minima and missed transition states.
23. Schreiner et al. (2022), *Transition1x - a Dataset for Building Generalizable Reactive Machine Learning Potentials*, Scientific Data, DOI 10.1038/s41597-022-01870-w, arXiv 2207.12858. Why equilibrium-trained models fail for reactions.
24. Magdău et al. (2023), *Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent*, npj Computational Materials, DOI 10.1038/s41524-023-01100-w. Why liquids are hard: intra- against intermolecular forces.
25. Chen et al. (2026), *Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials*, Precision Chemistry, DOI 10.1021/prechem.5c00258, arXiv 2510.24063. Where redox predictions of the OMol25 models break down.

## Gaps and open questions

What has not been tested or reported, and that we would want to know.

1. **Charged drug-like molecules in the newest models.** No benchmark of proton affinities, pKa or zwitterions for UMA, eSEN or MACE-OMol, and no measurement of what charge-blind models return when given an ion. The size-consistency failure for separated charged fragments is reported once, from a full text I did not read.
2. **Size.** No study bins conformer or interaction errors by molecular size for drug-like molecules, macrocycles or peptides. The one size-scaling result is for forces in large molecules.
3. **Functional groups medicinal chemists use.** Nothing on sulfonamides, phosphates, boronic acids, hypervalent sulfur and phosphorus, or on halogen bonds. Benchmark authors themselves say that reference data for P, S and halogen compounds off equilibrium are missing.
4. **Independent condensed-phase tests of the OMol25 models.** Densities, heats of vaporization and water structure have been tested independently only for ANI-2x and MACE-OFF23.
5. **Long simulations of proteins, nucleic acids and membranes by groups other than the developers.** The absence of failure reports here most likely reflects cost.
6. **Charged groups in water.** No test of salt bridges, ion pairing of drug-like ions or the approach of a charged ligand to a charged pocket with general NNPs, although this is where the long-range and charge problems should meet.
7. **Thermochemistry.** No benchmark of entropies and free-energy corrections from NNP Hessians, although the low-frequency modes that dominate them are the least constrained part of the surface.
8. **Solid forms beyond neutral polymorphs.** Hydrates, solvates, co-crystals and the salt–co-crystal boundary are untested with pretrained models.
9. **Warnings.** No calibration study of uncertainty for the OMol25 models, which ship without an estimate, and no study of silent failures on unsupported elements or charge states.
10. **Mirror symmetry.** The report that foundation models give enantiomers different energies needs confirmation, with the size of the effect and the models affected.
11. **The reference data.** No audit of wrong-state or unconverged SCF labels in open-shell data, and no measurement of how much of a functional's known errors (delocalization error, superposition error in small basis sets) the models reproduce.
12. **Reproducibility.** No study of how results change with checkpoint, software version or precision, although benchmark write-ups already quote different numbers for the same model.
13. **Who tested what.** A structured map of which model has been tested independently on which property would be more useful than another benchmark. For most pairs of model and property the cell is empty or filled by the developers.
