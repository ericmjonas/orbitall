# Gemini (gemini-4-carbon): search 4, Hybrid NNP/MM Coupling and Alchemical Free Energy Calculations

*Gemini (gemini-4-carbon)'s literature search for area 4 of 13 of [its brainstorm](brainstorm.md), "Hybrid NNP/MM Coupling and Alchemical Free Energy Calculations" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 11 min 20 s (59599 input and 30950 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched peer-reviewed journals, arXiv, ChemRxiv, bioRxiv, simulation-engine documentation, and industry benchmark blogs (2020–2026) using varied queries targeting mechanical- and electrostatic-embedding ML/MM (NNP/MM), covalent boundary and link-atom treatments, $\text{MM} \to \text{NNP/MM}$ end-state ("bookending") free-energy corrections, and soft-core $\lambda$-scaling in direct alchemical free energy calculations. Between 2024 and late 2026, the literature expanded rapidly and covers four of our brainstormed failure modes—mechanical-embedding polarization blindness, electrostatic-embedding close-contact/coupling errors, $\text{MM} \to \text{NNP/MM}$ phase-space overlap collapse, and non-separability of many-body message-passing potentials under alchemical $\lambda$-scaling—in quantitative detail, alongside substantial counter-evidence and architectural fixes. Our search also uncovered three additional concrete failure modes not in the original brainstorm: (1) an irreducible $>1\text{ kcal/mol}$ electrostatic error in spherical-monopole ML/MM embedding without atomic static dipoles, (2) environment-indistinguishability in MLIPs conditioned solely on external electric fields, and (3) severe run-to-run non-repeatability in condensed-phase alchemical simulations caused by `ANI-2x` trapping solutes and slowing water dynamics. By contrast, direct benchmarks of covalent-inhibitor warhead cleavage across ML/MM boundaries and hidden bimodal H-bond hysteresis inside polar protein pockets remain largely absent from published studies.

## Mechanical-Embedding Polarization Blindness and Intra-/Intermolecular Imbalance

- **Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins** — João Morado, Paul N. Mortenson, J. Willem M. Nissink, et al. (2023), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.2c01510`; URL: https://doi.org/10.1021/acs.jcim.2c01510.
  - **Claim:** Combining `ANI-2x` for solute internal energies with standard fixed-charge/Lennard-Jones MM solvent under mechanical embedding creates an imbalance between intra- and intermolecular interactions that systematically over-stabilizes intramolecular $\text{OH}\cdots\text{F}$ hydrogen bonds in solution due to missing polarization, performing worse than an optimally tuned classical force field. Key quote: *"For some systems, directly combining ANI-2x with readily available FF parameters may lead to imbalances between different parts of the hybrid model, resulting in a significant decrease in performance."*
  - **What was tested:** `ANI-2x` (gas phase and mechanical-embedding NNP/MM) vs. conventional and `ParaMol`-tuned MM force fields on acyclic saturated $\gamma$-fluorohydrins in the gas phase and explicit chloroform solution, benchmarked against QM conformational energies/geometries and experimental NMR $J$-coupling constants.
  - **Relevance to us:** Gas and liquid phases; drug-like fluorinated organic fragments with competing intra- vs. intermolecular hydrogen bonding.
  - **Proposed fix:** Recommends bespoke optimization of internally consistent classical force fields (`ParaMol`) or moving beyond unpolarized mechanical embedding rather than naively pairing `ANI-2x` with off-the-shelf MM nonbonded parameters.
  - **Citation status:** checked.

- **emle-engine: A Flexible Electrostatic Machine Learning Embedding Package for Multiscale Molecular Dynamics Simulations** — Kirill Zinovjev, Lester Hedges, Rubén Montagud Andreu, et al. (2024), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c00248`; ChemRxiv: `10.26434/chemrxiv-2023-6rng3-v2`; URL: https://doi.org/10.1021/acs.jctc.4c00248.
  - **Claim:** Mechanical embedding with fixed MM partial charges fails to capture configurational variations in solute electron density and solvent-induced polarization, producing systematically larger errors on the condensed-phase free energy surface of alanine dipeptide than electrostatic machine learning embedding (`EMLE`). Key quote: *"When compared to the reference DFT/MM surface, the EMLE embedding is clearly superior to the MM one based on fixed partial charges."*
  - **What was tested:** Two *in vacuo* ML potentials coupled via fixed-charge mechanical embedding vs. three `EMLE` electrostatic-embedding models on enhanced-sampling MD free energy surfaces of alanine dipeptide in explicit water against reference DFT/MM surfaces.
  - **Relevance to us:** Liquid phase; biomolecular peptide backbone conformational free energy landscapes in explicit water.
  - **Proposed fix:** Introduces `emle-engine`, an architecture-agnostic physics-informed ML model of static Gaussian electron density and Thole-damped induced dipoles trained on *in vacuo* QM densities and polarizabilities.
  - **Citation status:** checked.

- **Assessment of Embedding Schemes in a Hybrid Machine Learning/Classical Potentials (ML/MM) Approach** — Juan S. Grassano, Ignacio Pickering, Adrian E. Roitberg, et al. (2024), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.4c00478`; URL: https://doi.org/10.1021/acs.jcim.4c00478.
  - **Claim:** Standard mechanical embedding using fixed *in vacuo* partial charges misses mutual solute polarization by the aqueous MM electric field when compared against DFT/MM electrostatic embedding across ~80,000 solvated organic configurations, though augmenting *in vacuo* Minimal Basis Iterative Stockholder (MBIS) charges with an analytical Thole-damped atomic polarizability correction recovers much of the missing induction energy.
  - **What was tested:** `ANI`-based ML/MM mechanical embedding with multiple *in vacuo* charge schemes (including MBIS) with and without Thole-damped polarization corrections across ~80,000 solvated small organic structures (isomers of amino acid species in 4,000 MM waters) against reference DFT/MM electrostatic embedding.
  - **Relevance to us:** Liquid phase; solvated organic and amino-acid-like molecules in explicit water.
  - **Proposed fix:** Proposes a polarizable mechanical-embedding correction combining conformation-dependent MBIS charges with Thole-damped atomic polarizabilities (damping factor $0.3$).
  - **Citation status:** checked.

- **Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential** — Johannes Karwounopoulos, Zhiyi Wu, Sara Tkaczyk, et al. (2024), *The Journal of Physical Chemistry B*.
  - **Identifiers:** DOI: `10.1021/acs.jpcb.4c01417`; URL: https://doi.org/10.1021/acs.jpcb.4c01417.
  - **Claim:** Replacing classical intramolecular solute energies with `ANI-2x` under mechanical embedding fails to improve overall absolute solvation free energy (ASFE) accuracy across 589 `FreeSolv` molecules because solute–solvent interactions remain at the unpolarized MM level, yielding only slight RMSE/MAE gains on a 156-molecule subset where classical torsions/geometries were poor. Furthermore, 10 of 156 solutes showed statistically significant hysteresis discrepancies between unidirectional Jarzynski and bidirectional Crooks non-equilibrium switching estimates. Key quote: *"The predictive performance of the results did not change when this approach was applied to all 589 small molecules in the FreeSolv database that ANI-2x can describe."*
  - **What was tested:** `ANI-2x`/MM mechanical embedding (`OpenFF` and `CGenFF`) via unidirectional and bidirectional non-equilibrium switching across 589 organic solutes in `FreeSolv` against experimental hydration free energies.
  - **Relevance to us:** Liquid phase; hydration thermodynamics of drug-like and fragment-like small organic molecules.
  - **Proposed fix:** Recommends bidirectional non-equilibrium switching to detect convergence/hysteresis failures and notes that improving solvation accuracy requires moving beyond ligand-only mechanical embedding.
  - **Citation status:** checked.

- **Evaluation of Machine Learning/Molecular Mechanics End-State Corrections with Mechanical Embedding to Calculate Relative Protein–Ligand Binding Free Energies** — Johannes Karwounopoulos, Mateusz Bieniek, Zhiyi Wu, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01427`; arXiv: `2410.16818`; URL: https://doi.org/10.1021/acs.jctc.4c01427.
  - **Claim:** Across 108 relative binding free energy (RBFE) calculations on four protein–ligand benchmark targets, mechanical-embedding `ANI-2x`/MM end-state corrections yield no statistically significant difference in MAE ($0.8\text{–}0.9\text{ kcal/mol}$) compared to modern classical `OpenFF 2.2.0` or MM with `ANI-2x`/`AIMNet2`-refitted dihedrals, because protein–ligand nonbonded interactions remain unchanged MM while end-state corrections inflate free-energy error bars by $1.2\times$ to $9\times$. Key quote: *"Overall, the relative binding free energy results from MM with Open Force Field 2.2.0, MM with ML-fitted torsion potentials, and the corresponding ML/MM end-state corrected simulations show no statistically significant differences in the mean absolute errors (between 0.8 and 0.9 kcal mol-1)."*
  - **What was tested:** `ANI-2x`/MM mechanical-embedding end-state corrections vs. `OpenFF 2.2.0` and MM with torsions refitted to `ANI-2x`, `AIMNet2`, and $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$ across 108 RBFE edges in 4 protein–ligand benchmark systems (including `TYK2`) against experimental $\Delta\Delta G_{\text{bind}}$.
  - **Relevance to us:** Liquid/biomolecular phase; congeneric drug-discovery lead-optimization RBFE benchmarks.
  - **Proposed fix:** Demonstrates that bespoke refitting of classical MM dihedral parameters to an NNP (`ANI-2x` or `AIMNet2`) achieves the same accuracy at a fraction of the computational cost and with much lower statistical variance than mechanical-embedding ML/MM.
  - **Citation status:** checked.

- **Evaluating Mechanical-Embedding ML/MM for Predicting Mutation Effects in Chorismate Mutase Catalysis** — Zichen Sun, Yifan Li, Wenqiang Cui, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00761`; URL: https://doi.org/10.1021/acs.jctc.6c00761.
  - **Claim:** Even when QM-region partial charges are predicted on the fly from instantaneous geometries, mechanical-embedding ML/MM omits polarization of the reactive potential energy surface by active-site residues and consequently substantially underestimates enzymatic activation free energies for polar active-site mutations, despite achieving $<1\text{ kcal/mol}$ quantitative accuracy on nonpolar mutations. Key quote: *"However, it substantially underestimates the activation free energy for polar mutations."*
  - **What was tested:** Actively learned mechanical-embedding ML/MM with instantaneous geometry-dependent RESP charges and umbrella sampling across polar and nonpolar active-site mutants of chorismate mutase, benchmarked against experimental kinetic activation barriers.
  - **Relevance to us:** Liquid/biomolecular phase; enzyme catalysis and polar active-site electrostatics.
  - **Proposed fix:** Identifies electrostatic embedding (allowing the MM electric field to polarize the ML potential energy surface directly) as necessary for polar active-site perturbations.
  - **Citation status:** checked.

- **Simulating enzyme catalysis with electrostatically embedded machine learning potentials** — Valentin Gradisteanu, Elliot W. Chan, Lester Hedges, et al. (2026), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d6sc01156j`; ChemRxiv: `10.26434/chemrxiv-2025-nw9lt/v2`; URL: https://doi.org/10.1039/d6sc01156j.
  - **Claim:** Fixed-point-charge mechanical embedding performs poorly on enzymatic and solution-phase reaction potentials of mean force—both in weakly polarized (`AbyU` Diels–Alderase) and strongly polarized (chorismate mutase) active sites—because reaction-induced charge redistribution and transition-state electrostatic stabilization are absent. Key quote: *"However, when using (fixed point-charge) MM embedding, the agreement is noticeably worse, both in water and in enzyme."*
  - **What was tested:** Gas-phase-trained `MACE` and `DeePMD` potentials under fixed-charge MM mechanical embedding vs. `EMLE` electrostatic embedding on umbrella-sampling free energy profiles of `AbyU` Diels–Alderase and chorismate mutase (`ChoM`) in explicit water and enzyme environments, compared against DFT/MM reference PMFs.
  - **Relevance to us:** Liquid/biomolecular phase; organic cycloaddition and pericyclic rearrangements in water and enzyme active sites.
  - **Proposed fix:** Couples gas-phase `MACE` or `DeePMD` models to the MM environment via `EMLE` electrostatic embedding (plus active-learning refinement with 60 structures to push gas-phase `MACE` errors below $1.0\text{ kcal/mol}$).
  - **Citation status:** checked.

- **An OpenMM-Based ML/MM–MMGBSA Workflow for End-point Protein–Ligand Binding Energy Ranking** — Chenchen Wang, Shihang Wang, Silong Zhai, et al. (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.6c01539`; URL: https://doi.org/10.1021/acs.jcim.6c01539.
  - **Claim:** Evaluating ligand-only mechanical-embedding ML/MM trajectories with end-point MM/GBSA scoring across 199 complexes from 8 JACS benchmark targets yields strongly target- and MLFF-dependent ranking where longer MD runs fail to consistently improve accuracy, and suffers a severe failure on highly polar `PTP1B` because ligand-only mechanical embedding misses local ligand–water–residue coupling and charge-environment polarization. Furthermore, attempting to include active-site residues in an `AIMNet2` ML region cut covalent bonds across regions and required ad hoc restraints. Key quote: *"Nevertheless, both diagnostic tests support the same interpretation: the PTP1B failure is closely related to the limitation of ligand-only mechanical embedding, which cannot fully describe local ligand–water–residue coupling, polarization, and charge-environment effects."*
  - **What was tested:** OpenMM ligand-only mechanical-embedding ML/MM (`ANI`, `MACE-OFF`, `AIMNet2`) + `MMPBSA.py` across 199 protein–ligand complexes across 8 JACS targets (`BACE`, `PTP1B`, `TYK2`, `Thrombin`, `p38`, etc.) against experimental binding affinities and Prime MM/GBSA / RBFE baselines.
  - **Relevance to us:** Liquid/biomolecular phase; drug-like congeneric protein–ligand affinity ranking, particularly anionic ligands in polar pockets (`PTP1B`).
  - **Proposed fix:** Calls for electrostatic/polarizable ML/MM embedding, broader chemical-space MLFFs, and consistent energy models between MD sampling and end-point scoring.
  - **Citation status:** checked.

- **Enhancing Protein–Ligand Binding Affinity Predictions Using Neural Network Potentials** *(Counter-evidence / Mixed)* — Francesc Sabanés Zariquiey, Raimondas Galvelis, Emilio Gallicchio, et al. (2024), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.3c02031`; URL: https://doi.org/10.1021/acs.jcim.3c02031.
  - **Claim:** *Counter-evidence on mechanical-embedding RBFE (with scope failure):* Running mechanical-embedding `ANI-2x`/MM directly across all alchemical $\lambda$-states via the Alchemical Transfer Method (ATM) significantly improves RBFE accuracy over classical `GAFF2` by capturing internal ligand conformational strain, though `ANI-2x`'s restriction to neutral $\text{C, H, N, O, F, S, Cl}$ species excluded multiple benchmark targets. Key quote: *"We compute relative binding free energies (RBFE) with the Alchemical Transfer Method (ATM) and validate its performance against established benchmarks and find significant enhancements compared to conventional MM force fields like GAFF2."*
  - **What was tested:** Mechanical-embedding `ANI-2x`/MM (`NNP/MM` in OpenMM/ACEMD with `AMBER ff14SB` + `TIP3P`) via ATM vs. `GAFF2` on subsets of the Wang et al. and Schindler et al. protein–ligand RBFE datasets against experimental $\Delta\Delta G_{\text{bind}}$.
  - **Relevance to us:** Liquid/biomolecular phase; pharmaceutical hit-to-lead and lead-optimization RBFE benchmarks.
  - **Proposed fix:** Uses direct multi-$\lambda$ ATM rather than MM $\to$ NNP end-state reweighting; subsequent work (`QuantumBind-RBFE`) replaces `ANI-2x` to lift element and net-charge restrictions.
  - **Citation status:** checked.

- **QuantumBind-RBFE: Accurate Relative Binding Free Energy Calculations Using Neural Network Potentials** *(Counter-evidence)* — Francesc Sabanés Zariquiey, Stephen E. Farr, Stefan Doerr, et al. (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c00033`; arXiv: `2501.01811`; URL: https://doi.org/10.1021/acs.jcim.5c00033.
  - **Claim:** *Counter-evidence:* Using `AceFF-1.0` (which supports charged drug-like species, halogens, B, Si, and P with a $2\text{ fs}$ timestep) inside a direct equilibrium ATM mechanical-embedding NNP/MM workflow improves RBFE accuracy over classical `GAFF2` across diverse medicinal chemistry benchmarks where internal ligand strain is a primary error source.
  - **What was tested:** Mechanical-embedding `AceFF-1.0`/MM (`AMBER ff14SB` + `TIP3P`, $70\text{ ns}$/replica in triplicate) via ATM across public protein–ligand RBFE benchmarks against experimental $\Delta\Delta G_{\text{bind}}$ and `GAFF2`.
  - **Relevance to us:** Liquid/biomolecular phase; charged and heteroatom-rich drug-like ligands in solvated protein pockets.
  - **Proposed fix:** Expands NNP element/charge coverage (`AceFF-1.0`) and runs full equilibrium $\lambda$-schedules with $2\text{ fs}$ hydrogen-mass-repartitioned timesteps.
  - **Citation status:** checked.

## Electrostatic-Embedding Pathologies: Close-Contact Over-Polarization, Spherical-Monopole Limits, Electric-Field Blind Spots, and Environment Non-Transferability

- **Machine Learning in QM/MM Molecular Dynamics Simulations of Condensed-Phase Systems** — Lennard Böselt, Moritz Thürlemann, and Sereina Riniker (2021), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.0c01112`; arXiv: `2010.11610`; URL: https://doi.org/10.1021/acs.jctc.0c01112.
  - **Claim:** Directly training an electrostatic-embedding high-dimensional neural network potential (treating MM point charges as an auxiliary input species) struggles with long-range condensed-phase electrostatics and requires heavy gradient regularization, massive training sets, and large parameter counts even for simple solvated organic molecules, yielding $3\text{–}4\times$ larger condensed-phase errors than a semiempirical $\Delta$-learning baseline. Key quote: *"To achieve chemical accuracy, we find that even simple systems require models with a strong gradient regularization, a large number of data points, and a substantial number of parameters."*
  - **What was tested:** Pure electrostatic-embedding HDNNP vs. $\Delta$-HDNNP (`DFT` minus `DFTB` within a $1.4\text{ nm}$ cutoff) on solvated organic molecules (including retinoic acid and reactions in explicit water) against reference DFT/MM MD.
  - **Relevance to us:** Liquid phase; condensed-phase organic solutes and reactions in explicit water.
  - **Proposed fix:** Introduces a `(QM)ML/MM` $\Delta$-learning workflow on top of `DFTB`/MM electrostatic embedding (later extended to graph convolutions in Hofstetter et al. 2022).
  - **Citation status:** checked.

- **Machine Learning Quantum Mechanical/Molecular Mechanical Potentials: Evaluating Transferability in Dihydrofolate Reductase-Catalyzed Reactions** — Abdul Raafik Arattu Thodika, Xiaoliang Pan, Yihan Shao, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01487`; URL: https://doi.org/10.1021/acs.jctc.4c01487.
  - **Claim:** While a $\Delta$MLP-QM/MM model trained on wild-type *E. coli* dihydrofolate reductase (`ecDHFR`) transfers well to single-point active-site mutations, its accuracy degrades noticeably when transferred without retraining to substantially different electrostatic MM environments such as a homologous DHFR from another species or bulk aqueous solution. Key quote: *"The study also identified notable limitations in transferability, particularly when..."* transitioning to substantially altered MM environments.
  - **What was tested:** `MLP-QM/MM` and `ΔMLP-QM/MM` (with hydrogen link atoms at the QM/MM boundary) trained on wild-type `ecDHFR` hydride transfer ($\text{H}_3\text{folate}^+ + \text{NADPH}$) and evaluated zero-shot on point mutants (e.g., D27A), a homologous DHFR, and aqueous solution via umbrella sampling against DFT/MM.
  - **Relevance to us:** Liquid/biomolecular phase; anticancer/antibacterial drug-target enzyme (`DHFR`) hydride-transfer free energy profiles.
  - **Proposed fix:** Uses semiempirical $\Delta$-learning (`ΔMLP-QM/MM`) to preserve baseline electrostatics across modest point mutations, while flagging the need for environment-diverse training or retraining for large environmental shifts.
  - **Citation status:** checked.

- **Enhancing Electrostatic Embedding for ML/MM Free Energy Calculations** — João Morado, Kirill Zinovjev, Lester O. Hedges, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01464`; ChemRxiv: `10.26434/chemrxiv-2025-ktjh4-v3`; URL: https://doi.org/10.1021/acs.jctc.5c01464.
  - **Claim:** Fitting static and Thole-damped induced electrostatic components of `EMLE` purely to first-principles QM/MM calculations hits systematic accuracy limits when computing experimental absolute hydration free energies in nonpolarizable MM water (`TIP3P`) due to over-polarization/dispersion-electrostatic imbalance, requiring an empirical dielectric scaling factor ($\varepsilon^{-1} = 0.6$) to become competitive with classical force fields. Key quote: *"We establish protocols for fine-tuning the static and induced components of electrostatic interactions and evaluate the accuracy limits of fitting these components to first-principles calculations. We also introduce an empirical adjustment to enhance agreement with experimental results..."*
  - **What was tested:** `MACE-OFF23(S)`, `MACE-OFF24(M)`, and `ANI-2x` under mechanical embedding vs. `EMLE` electrostatic embedding (`TIP3P` water) on absolute hydration free energies of small drug-like organic molecules against QM/MM reference interactions and experimental AHFEs.
  - **Relevance to us:** Liquid phase; hydration free energies of organic and drug-like molecules.
  - **Proposed fix:** Fine-tunes static QEq/Gaussian valence-width and Thole induction parameters and introduces an empirical effective dielectric scaling ($\varepsilon^{-1} = 0.6$) for coupling to fixed-charge MM water.
  - **Citation status:** checked.

- **Biomolecular Multiscale Simulation (BMS25) Dataset to Train Neural Network Potentials for QM/MM Settings with Electrostatic Embedding** — Moritz Thürlemann, Felix Pultar, Igor Gordiy, et al. (2026), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-026-08138-7`; ChemRxiv: `10.26434/chemrxiv-2025-xzp6k`; URL: https://doi.org/10.1038/s41597-026-08138-7.
  - **Claim:** Because classical MM point charges lack short-range Pauli repulsion, electrostatic-embedding QM/MM training labels can suffer from over-polarization, electron-density spill-out onto nearby positively charged MM atoms, and unphysical repulsion at negatively charged MM atoms—quantified here via NBO partial-charge deviations between electrostatic-embedding QM/MM and full QM across solvated monopeptides of varying net charge and basis sets. Key quote: *"Since electron-density leakage arises from the absence of Pauli repulsion, the difference in electron density between the QM/MM system and the full QM treatment reflects the extent of overpolarization and electron density spill-out."*
  - **What was tested:** NBO partial-charge spill-out diagnostics on solvated neutral and charged monopeptides (10–27 QM atoms) surrounded by explicit QM vs. MM (`TIP4P-FB`) water across basis sets, culminating in >1.5 million $\omega\text{B97M-D4/ma-def2-TZVPP}$ QM/MM conformations of peptides, miniproteins, small molecules, and reaction transition states.
  - **Relevance to us:** Liquid/biomolecular phase; solvated peptides, miniproteins, small molecules, and condensed-phase transition states.
  - **Proposed fix:** Carefully validates basis-set (`ma-def2-TZVPP`) and MM water-charge protocols to bound electron spill-out while supervising solute multipoles and explicit MM-zone gradients in the `BMS25` training set.
  - **Citation status:** checked.

- **Multiscale Neural Network Potential with Anisotropic Message Passing for the Fast and Accurate Simulation of Protein Dynamics and Enzymatic Reactions** *(Counter-evidence / Fix)* — Moritz Thürlemann, Felix Pultar, Igor Gordiy, et al. (2026), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.6c00217`; ChemRxiv: `10.26434/chemrxiv-2026-kx9w0`; URL: https://doi.org/10.1021/jacs.6c00217.
  - **Claim:** *Counter-evidence:* Training an anisotropic message-passing potential (`AMPv3` / `AMP-BMS`) directly on `BMS25` electrostatic-embedding data with multipolar coupling enables stable $100\text{ ns}$-scale ML/MM MD (48 billion total integration steps, $23\text{ }\mu\text{s}$ cumulative) of solvated proteins and accurate free energy profiles for enzymatic reactions without close-contact instabilities.
  - **What was tested:** `AMP-BMS/MM` on small-molecule solvation free energies, condensed-phase protein dynamics (thousands of solute atoms in explicit MM water), and enzymatic reaction free energy profiles of chorismate mutase and fluoroacetate dehalogenase against DFT/MM and experiment.
  - **Relevance to us:** Liquid/biomolecular phase; small-molecule solvation, protein dynamics, and enzyme catalysis.
  - **Proposed fix:** Combines directional anisotropic message passing (`AMPv3`) with multipole-regularized electrostatic embedding trained on `BMS25`.
  - **Citation status:** checked.

- **Enhancing Machine-Learned Electrostatic Models with Linear Response Theory for Multiscale Simulations in Enzymes** — Xinhu Sha, Xuehui Guo, Ziyu Chen, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00900`; URL: https://doi.org/10.1021/acs.jctc.6c00900.
  - **Claim:** Purely black-box ML/MM electrostatic-coupling models lack physical interpretability in their response to external MM fields and consequently fail to transfer to unlearned enzyme active-site environments (such as new mutants or distinct enzyme scaffolds) without costly QM/MM retraining. Key quote: *"However, the ML/MM frameworks face the challenge of intuitive chemical interpretability in QM/MM electrostatic coupling, which limits their transferability in unlearned MM environments."*
  - **What was tested:** Gas-phase MLPs coupled via a linear-response-guided MM electrostatic field-induced recursively embedded atom neural network (`MIREANN`) vs. conventional ML/MM on nanosecond MD and catalytic free energy barriers in cyclooxygenase and hydrolases against reference QM/MM.
  - **Relevance to us:** Liquid/biomolecular phase; drug-target enzymes (e.g., cyclooxygenase, hydrolases) and enzyme engineering.
  - **Proposed fix:** Constrains QM/MM electrostatic coupling via linear response theory (`MIREANN`) so gas-phase-trained MLPs generalize zero-shot to unseen enzymatic MM electric fields.
  - **Citation status:** checked.

- **Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations** — Stephen E. Farr and Gianni De Fabritiis (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2608.13355`; arXiv: `2608.13355`; URL: https://arxiv.org/abs/2608.13355.
  - **Claim:** Coupling dynamic ML-predicted RESP charges to direct-space PME requires Thole damping to prevent short-range polarization catastrophes during alchemical $\lambda$-transformations, and while electrostatic-embedding `AceFF-2-RESP-1`/MM nearly halves $\Delta\Delta G$ RMSE on rigid `TYK2` ($0.86 \to 0.45\text{ kcal/mol}$ vs. `GAFF2`; $0.77 \to 0.45\text{ kcal/mol}$ vs. mechanical embedding), it yields no improvement over `GAFF2` or mechanical embedding across four other targets (`CDK2`, `Thrombin`, `p38`, `JNK1`). Moreover, standard single-molecule energy, force, and charge benchmarks failed to predict this target-dependent RBFE outcome. Key quote: *"Electrostatic embedding improved every accuracy and correlation metric for TYK2 ($\Delta\Delta G$ RMSE $0.86 \rightarrow 0.45$~kcal/mol against GAFF2), but performed comparably to the classical and mechanical-embedding baselines for CDK2, thrombin, p38 and JNK1."*
  - **What was tested:** `AceFF-2-RESP-1` (`TensorNet2` trained on $10^6$ conformations predicting energies, forces, and RESP charges, restricted to charges $-2\dots+2$) in ATM RBFE across 5 Wang et al. targets (`TYK2`, `CDK2`, `Thrombin`, `p38`, `JNK1`, 3 replicates/edge) against `GAFF2`, mechanical-embedding `AceFF-1.0`, and experimental $\Delta\Delta G_{\text{bind}}$.
  - **Relevance to us:** Liquid/biomolecular phase; production pharmaceutical alchemical RBFE campaigns.
  - **Proposed fix:** Applies Thole damping + analytical atomic polarizabilities to prevent close-contact alchemical polarization catastrophes, and batches $\lambda$-replicas on GPU to keep runtime overhead to $\sim 4\times$ classical MD.
  - **Citation status:** checked.

- **Does better electrostatics improve RBFE?** *(Blog)* — Acellera (2026), *Acellera News*.
  - **Identifiers:** DOI: none; arXiv: none (companion technical blog to `arXiv:2608.13355`); URL: not directly exposed (retrieved via Acellera News, 20 August 2026).
  - **Claim:** Reports and dissects target-level RBFE benchmarks showing that replacing mechanical-embedding static charges with geometry-dependent RESP electrostatic embedding (`AceFF-RESP-1`) only improves $\Delta\Delta G$ accuracy when static ligand electrostatics in a rigid, minimal-induced-fit pocket (`TYK2`: RMSE $0.86\text{ kcal/mol}$ `GAFF2` and $0.77\text{ kcal/mol}$ `AceFF-1.0` $\to 0.45\text{ kcal/mol}$) is the true bottleneck, while failing to beat classical `GAFF2` or mechanical embedding on larger, net-charged, or flexible targets (`CDK2`, `Thrombin`, `p38`, `JNK1`) despite a $\sim 4\times$ MD cost overhead. Key quote: *"The conclusion is selective: dynamic electrostatics can help when static charges are the limiting error, but they are not the dominant error source everywhere."*
  - **What was tested:** `AceFF-RESP-1` electrostatic-embedding MLIP/MM vs. mechanical-embedding `AceFF-1.0`/MM and `GAFF2` across `TYK2`, `CDK2`, `Thrombin`, `p38`, and `JNK1`.
  - **Relevance to us:** Liquid/biomolecular phase; practical cost-vs.-accuracy triage for drug-discovery RBFE campaigns.
  - **Proposed fix:** Uses Thole damping for alchemical stability and batched GPU $\lambda$-inference, advising selective deployment on rigid electrostatics-limited targets.
  - **Citation status:** checked.

- **Improved electrostatic machine learning embedding ML/MM scheme for a phosphoryl transfer reaction** *(New failure mode: irreducible spherical-monopole embedding error)* — Laetitia Kantin, Iñaki Tuñón, Kirill Zinovjev, et al. (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15010047/v1`; ChemRxiv: `chemrxiv.15010047/v1`; URL: https://doi.org/10.26434/chemrxiv.15010047/v1.
  - **Claim:** *(Added beyond Step 1 brainstorm)* Testing `EMLE` + `MACE` on a doubly anionic phosphoryl transfer (RNA cleavage) reaction in explicit water reveals that approximating atomic electron densities as isotropic spherical atoms (charges + valence widths) leaves an irreducible static electrostatic error exceeding chemical accuracy ($>1\text{ kcal/mol}$) even for an ideally trained model. Key quote: *"Energy decomposition shows that the static dipoles are essential: without them the static error stays above chemical accuracy even for an ideally trained model, due to the irreducible error of approximating electron density with spherical atoms."*
  - **What was tested:** Original independent `EMLE` + `MACE` vs. unified equivariant `EMLE–MACE` (with and without static atomic dipoles) across 73 umbrella-sampling windows ($100\text{ ps}$/window) of doubly anionic RNA-model transphosphorylation in water against `M06-2X/def2-TZVP`/MM reference profiles.
  - **Relevance to us:** Liquid/biomolecular phase; anionic phosphoryl-transfer reactivity and nucleic-acid/kinase chemistry in water.
  - **Proposed fix:** Introduces `EMLE–MACE`, a single equivariant network jointly predicting gas-phase energy, atomic charges, valence widths, polarizabilities, and explicit **static atomic dipoles**, reproducing the DFT/MM free energy profile and metastable pentacoordinate phosphorane intermediate within sampling error.
  - **Citation status:** checked.

- **A Hybrid Message-Passing and Electric-Field Representation for Electrostatic QM/MM Embedding with Machine Learning Interatomic Potentials** *(New failure mode: pure electric-field environment degeneracy)* — Raphael T. Husistein, Shobhit S. Chaturvedi, Thomas Weymuth, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2610.41523`; URL: https://arxiv.org/abs/2610.41523.
  - **Claim:** *(Added beyond Step 1 brainstorm)* Electrostatic-embedding MLIPs conditioned purely on features of the external MM electric field at QM nuclear positions fail to distinguish distinct surrounding classical charge arrangements (symmetry/degeneracy blind spots), whereas MLIPs that include nearby MM atoms in graph message passing miss long-range polarization from MM charges outside the cutoff. Key quote: *"Here, we demonstrate that existing strategies based purely on features derived from an external electric field fail to distinguish certain environments, ultimately limiting their accuracy."*
  - **What was tested:** Electric-field-only `TensorNet`, short-range MM-graph-only `TensorNet`, and hybrid `TensorNet` on symmetry-probe configurations, arginine–glutamate salt-bridge interactions, and uracil and benzene in explicit MM water against reference QM/MM.
  - **Relevance to us:** Liquid/biomolecular phase; protein salt bridges (Arg–Glu) and nucleobase/aromatic solvation in water.
  - **Proposed fix:** Extends equivariant `TensorNet` to combine explicit message passing over close-contact MM atoms with external electric-field features capturing distant MM polarization.
  - **Citation status:** checked.

## Covalent Boundary (Link-Atom) Incompatibility Across ML/MM Interfaces

- **BuRNN: Buffer Region Neural Network Approach for Polarizable-Embedding Neural Network/Molecular Mechanics Simulations** — Bettina Lier, Peter Poliak, Philipp Marquetand, et al. (2022), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.2c00654`; arXiv: `2112.11395`; URL: https://doi.org/10.1021/acs.jpclett.2c00654.
  - **Claim:** Direct ML/MM coupling suffers from pronounced boundary artifacts—especially across coordinative or covalent interfaces—when inner-region ML atoms interact abruptly with unpolarizable MM atoms across a sharp boundary.
  - **What was tested:** Modified `SchNet` buffer-region neural network (`BuRNN`) in `GROMOS` on $\text{Fe(III)}$ hexa-aqua and metalloporphyrin complexes in explicit MM water against reference QM/MM and experimental X-ray structure data.
  - **Relevance to us:** Liquid/biomolecular phase; solvated transition-metal ions and metalloprotein heme/porphyrin cofactors.
  - **Proposed fix:** Introduces a polarizable buffer shell around the inner ML region where inner–buffer interactions and MM buffer polarization corrections are learned by an NNP.
  - **Citation status:** checked.

- **Buffer Region Embedding for Hybrid Machine-Learned/Molecular-Mechanical Simulations in Complex Environments** — Michael Caspary, Radek Crha, Edgar Galicia-Andrés, et al. (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.6c00924`; URL: https://doi.org/10.1021/acs.jcim.6c00924.
  - **Claim:** Severing covalent bonds at an MLIP/MM boundary remains fragile: comparing implicit (uncapped) vs. explicit link-atom treatments at the buffer–outer covalent boundary shows that omitting explicit link-atom capping degrades ensemble uncertainty quantification needed for active-learning model generation. Key quote: *"We compare explicit and implicit link-atom treatments at the buffer-outer boundary and find that explicit capping provides more robust uncertainty estimates, which is critical for active-learning model generation."*
  - **What was tested:** Extended `BuRNN` MLIP/MM across methanol/water mixtures, a covalently linked functionalized fullerene boundary test, aqueous heme *b* with an axial cysteine ligand (coordinative bond dissociation), and resting-state cytochrome P450 1A2 (`CYP1A2`) against QM reference data and X-ray structure factors.
  - **Relevance to us:** Liquid/biomolecular phase; drug-metabolizing `CYP1A2` metalloenzyme and covalent Cys–cofactor/boundary cleavage.
  - **Proposed fix:** Combines buffer-region MLIP/MM embedding with explicit hydrogen link-atom capping at the outer buffer boundary to stabilize active-learning uncertainty estimates.
  - **Citation status:** checked.

- **Enabling Biomolecular Simulations with Neural Network Potentials in GROMACS** — Lukas Müllender, Berk Hess, and Erik Lindahl (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00808`; arXiv: `2604.21441`; URL: https://doi.org/10.1021/acs.jctc.6c00808.
  - **Claim:** Standard PyTorch-based NNP/MM interfaces (`nnpot` in GROMACS; similarly documented for `CHARMM-GUI`/OpenMM-ML in Szczepaniak et al. 2026 and `AIMNet2` residue tests in Wang et al. 2026) do not cap severed covalent bonds with link atoms, exposing dangling boundary atoms to out-of-distribution local chemical environments and unexpected forces, and cannot perform single- or dual-topology relative alchemical free energy calculations without non-trivial architectural modifications. Key quote: *"The calculation of relative free energies, where some atoms or entire chemical moieties are transformed into another, would require a more sophisticated single or dual-topology scheme, which is non-trivial to implement in the presence of an NNP."*
  - **What was tested:** Descriptor-based and message-passing PyTorch NNPs (`ANI`, `MACE`, `AIMNet`, `NequIP`, `PhysNet`) inside the GROMACS `nnpot` ML/MM engine on water boxes, peptide torsional PMFs, absolute solvation free energies, and non-covalent protein–ligand MD.
  - **Relevance to us:** Liquid/biomolecular phase; general biomolecular MD, solvation, and protein–ligand workflows in GROMACS.
  - **Proposed fix:** Restricts ML subsystems to intact covalent molecules (non-covalent ligands/peptides) and absolute alchemical decoupling, noting `EMLE` and custom dual-topology schemes as future requirements.
  - **Citation status:** checked.

- **ML/MM toolkit – Towards Accelerated Mechanistic Investigation of Enzymatic Reactions** *(Counter-evidence / Mixed)* — Takuto Ohmura, Sei Inoue, and Tohru Terada (2025), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-jft1k`; ChemRxiv: `chemrxiv-2025-jft1k`; URL: https://doi.org/10.26434/chemrxiv-2025-jft1k.
  - **Claim:** *Counter-evidence (with Hessian artifact noted):* Demonstrates that a traditional QM/MM-style hydrogen link-atom boundary scheme can be wrapped around Meta's Universal Model for Atoms (`UMA`) to include covalently linked amino-acid side chains in ~10,000-atom enzyme–substrate ML/MM calculations—reproducing enzymatic Claisen rearrangement activation barriers within a few kcal/mol of QM/MM and experiment—though spurious imaginary vibrational modes arise and must be suppressed via an iterative mass-scaled Hessian flattening loop.
  - **What was tested:** `UMA` within `ML/MM toolkit` (with link-atom boundary treatment and partial-Hessian dimer TS search) on ~10,000-atom chorismate mutase / spiroligozyme aromatic Claisen rearrangement complexes against high-level QM/MM and experimental $\Delta G^\ddagger$.
  - **Relevance to us:** Liquid/biomolecular phase; enzymatic reaction mechanisms with covalently truncated active-site residues.
  - **Proposed fix:** Implements automated hydrogen link-atom capping with force/Hessian projection and a mass-scaled mode-flattening loop to eliminate spurious imaginary modes.
  - **Citation status:** checked.

## MM-to-NNP/MM End-State Bookending Phase-Space Overlap Collapse

- **Towards chemical accuracy for alchemical free energy calculations with hybrid physics-based machine learning / molecular mechanics potentials** — Dominic A. Rufa, Hannah E. Bruce Macdonald, Josh Fass, et al. (2020), *bioRxiv*.
  - **Identifiers:** DOI: `10.1101/2020.07.29.227959`; URL: https://doi.org/10.1101/2020.07.29.227959.
  - **Claim:** Direct one-step exponential free-energy reweighting from classical MM (`OpenFF 1.0.0`) to mechanical-embedding `ANI-2x`/MM fails due to poor configuration-space overlap in stiff valence degrees of freedom and heightened statistical variance, requiring non-equilibrium (NEQ) switching trajectories at the alchemical end states (which reduced `TYK2` binding free energy RMSE from $0.97\text{ kcal/mol}$ with `OpenFF 1.0.0` to $\sim 0.47\text{ kcal/mol}$, beating `OPLS2.1` at $0.93 \pm 0.12\text{ kcal/mol}$).
  - **What was tested:** Classical MM (`OpenFF 1.0.0` + `AMBER14SB`/`TIP3P`) alchemical FEP bookended with NEQ switching to mechanical-embedding `ANI-2x`/MM on the `TYK2` kinase congeneric series against experimental $\Delta G_{\text{bind}}$.
  - **Relevance to us:** Liquid/biomolecular phase; congeneric kinase-inhibitor binding free energies in drug discovery.
  - **Proposed fix:** Replaces one-step end-state FEP with multi-picosecond non-equilibrium $\text{MM} \to \text{ANI-2x/MM}$ work switching.
  - **Citation status:** checked.

- **Free energies at QM accuracy from force fields via multimap targeted estimation** — Andrea Rizzi, Paolo Carloni, and Michele Parrinello (2023), *Proceedings of the National Academy of Sciences*.
  - **Identifiers:** DOI: `10.1073/pnas.2304308120`; URL: https://doi.org/10.1073/pnas.2304308120.
  - **Claim:** Standard end-state reweighting from fast classical MM force fields to accurate QM or ML target potentials suffers catastrophic sample-efficiency loss because stiff bond/angle mismatches and distinct conformational basins destroy phase-space overlap.
  - **What was tested:** Standard end-state FEP vs. normalizing-flow multimap Targeted Free Energy Perturbation (TFEP) bridging classical MM ensembles to higher-level target potentials on organic benchmarks (including `HiPen` "good" and challenging molecules).
  - **Relevance to us:** Gas and liquid/biomolecular phases; drug-discovery free energy bookending workflows.
  - **Proposed fix:** Introduces multimap TFEP using invertible normalizing flows to map MM configurations simultaneously into multiple target basins, reducing RMSE to $0.21\text{ kcal/mol}$ within $10{,}000$ samples on well-behaved test molecules.
  - **Citation status:** checked.

- **Reweighting from Molecular Mechanics Force Fields to the ANI-2x Neural Network Potential** — Sara Tkaczyk, Johannes Karwounopoulos, Andreas Schöller, et al. (2024), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.3c01274`; URL: https://doi.org/10.1021/acs.jctc.3c01274.
  - **Claim:** Systematically testing $\text{MM} \to \text{ANI-2x}$ end-state reweighting on 18 drug-like molecules from the `HiPen` dataset reveals limited $\Delta U$ distribution overlap in 12 molecules and **complete absence of overlap** in 6 molecules (`hp5`, `hp9`, `hp10`, `hp13`, `hp14`, `hp19`), slow degrees of freedom generating large work-distribution outliers (with end-state standard deviations reaching up to $9.7\text{ kcal/mol}$ on challenging `HiPen` compounds), and an unphysical spontaneous covalent bond cleavage in the sole sulfonate test compound (`hp22`) under `ANI-2x`. Key quote: *"One immediately sees that for most systems, there is either limited (hp2, hp3, hp4, hp7, hp8, hp12, hp15, hp16, hp17, hp18, hp20, hp21) or no overlap (hp5, hp9, hp10, hp13, hp14, hp19) in the discret $\Delta U$ distributions..."*
  - **What was tested:** Single-step unidirectional/bidirectional FEP (BAR) vs. $5\text{–}50\text{ ps}$ non-equilibrium (NEQ) switching (Crooks/Jarzynski) vs. multistate equilibrium FEP from classical MM (`CGenFF`) to `ANI-2x` in vacuum across 18 `HiPen` drug-like molecules (`hp22` excluded after bond scission).
  - **Relevance to us:** Gas phase (vacuum end-state leg of solvation/binding cycles); drug-like ChEMBL/HiPen small molecules including sulfur/sulfonate motifs.
  - **Proposed fix:** Demonstrates that bidirectional NEQ switching ($5\text{–}50\text{ ps}$) with Crooks' estimator is substantially more robust and accurate than single-step FEP when $\Delta U$ overlap vanishes.
  - **Citation status:** checked.

## Non-Separability of Many-Body MPNNs Under Soft-Core Alchemical Scaling and Direct-Alchemy Sampling Traps

- **Interpolation and differentiation of alchemical degrees of freedom in machine learning interatomic potentials** — Juno Nam, Jiayu Peng, and Rafael Gómez-Bombarelli (2025), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-025-59543-2`; arXiv: `2404.10746`; URL: https://doi.org/10.1038/s41467-025-59543-2.
  - **Claim:** Because message-passing GNNs (`MACE`) propagate many-body features across multiple graph hops, naively scaling atomic readout energies or symmetrically scaling all edges attached to alchemical atoms corrupts the local node embeddings of surrounding non-alchemical host atoms and violates end-state consistency.
  - **What was tested:** Alchemically modified `MACE` message-passing and readout graphs on solid solutions, Fe vacancy formation free energies, and $\text{CsPbI}_3/\text{CsSnI}_3$ compositional alchemical free energy paths against DFT and Frenkel–Ladd references.
  - **Relevance to us:** Solid phase (inorganic crystals), included here because the exact same multi-hop MPNN message-corruption mechanism governs organic/biomolecular single- and dual-topology alchemical transformations in `MACE`-family potentials.
  - **Proposed fix:** Weights directed message-passing edges asymmetrically—scaling `alchemical` $\to$ `non-alchemical` messages by $\lambda$ while leaving `non-alchemical` $\to$ `alchemical` messages unscaled—combined with $\lambda$-weighted energy readout.
  - **Citation status:** checked.

- **Accurate Free Energy Calculation via Multiscale Simulations Driven by Hybrid Machine Learning and Molecular Mechanics Potentials** — Xujian Wang, Xiongwu Wu, Bernard R. Brooks, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00598`; URL: https://doi.org/10.1021/acs.jctc.5c00598.
  - **Claim:** Standard pairwise alchemical Thermodynamic Integration (TI) cannot be applied directly to MLIPs (`ANI-2x`, `MACE-OFF23`) because neural-network energies and forces are many-body and indivisible into per-pair $\lambda$-derivatives. Key quote: *"In particular, we proposed an ML/MM-compatible thermodynamic integration (TI) framework that adequately addressed the challenge of applying MLIPs in TI calculations due to its indivisible nature of energy and force."*
  - **What was tested:** `ANI-2x` and `MACE-OFF23(S)` integrated into AMBER (`SANDER`) ML/MM on energy/momentum conservation, TI hydration free energies, and protein–ligand binding free energy simulations against experimental data.
  - **Relevance to us:** Liquid and biomolecular phases; small-molecule hydration and protein–ligand free energy workflows in AMBER.
  - **Proposed fix:** Formulates a state-interpolated ML/MM-compatible TI protocol in AMBER (achieving $<1.0\text{ kcal/mol}$ HFE error) alongside QM/MM-style link-atom and PME support.
  - **Citation status:** checked.

- **Architecture-Independent Absolute Solvation Free Energy Calculations with Neural Network Potentials** — Anna Katharina Picha, Sara Tkaczyk, Thierry Langer, et al. (2025), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.5c02980`; URL: https://doi.org/10.1021/acs.jpclett.5c02980.
  - **Claim:** Unmodified NNPs fail in direct alchemical decoupling because DFT-trained potentials diverge at $r \to 0$ steric overlaps and cannot evaluate unphysical valences (such as tri- or pentavalent carbons) along naive alchemical intermediates. Key quote: *"QM Hamiltonians are much more 'picky'; a tri- or pentavalent carbon is simply impossible, and NNPs have similar restrictions."*
  - **What was tested:** Neighbor-list distance-offset decoupling with unmodified `MACE-OFF23(S/M)` in full-NNP explicit-water simulations on thermodynamic cycle closure and small-molecule absolute solvation free energies.
  - **Relevance to us:** Liquid phase; full-NNP solvation free energies of organic molecules in explicit water.
  - **Proposed fix:** Introduces $\lambda$-dependent artificial distance offsets into the NNP neighbor list, smoothly pushing decoupled solute–solvent pairs past the radial cutoff in an architecture-independent manner equivalent to classical soft-core potentials.
  - **Citation status:** checked.

- **Dual-Coordinate Relative Free Energy Simulations Using Machine-Learned Interatomic Potentials** *(Counter-evidence / Fix)* — Anna Katharina Picha and Stefan Boresch (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00824`; URL: https://doi.org/10.1021/acs.jctc.6c00824.
  - **Claim:** *Counter-evidence:* Extends neighbor-list distance-offset soft-core decoupling to dual-coordinate relative solvation free energy (RSFE) transformations between arbitrary organic solutes (even scaffold-hopping pairs like toluene $\to$ tetrahydrofuran) using an unmodified `MACE-OFF23(S)` potential in explicit MLIP water, achieving cycle-closure errors $\le \pm 0.11\text{ kcal/mol}$ with a single NNP evaluation per step.
  - **What was tested:** Unmodified `MACE-OFF23(S)` dual-coordinate RSFE vs. ASFE cycle closure across chemically similar and dissimilar small organic molecule pairs in explicit water.
  - **Relevance to us:** Liquid phase; scaffold-hopping relative solvation free energies of organic solutes.
  - **Proposed fix:** Combines dual-coordinate non-interacting solutes, harmonic central-atom anchor restraints, and $\lambda$-dependent neighbor-list distance offsets to avoid unphysical hybrid topologies.
  - **Citation status:** checked.

- **Computing Solvation Free Energies of Small Molecules with Experimental Accuracy** — J. Harry Moore, Daniel J. Cole, and Gábor Csányi (2026), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.5c10940`; arXiv: `2405.18171`; URL: https://doi.org/10.1021/jacs.5c10940.
  - **Claim:** Standard MLIPs (`MACE-OFF`) cannot run liquid-phase alchemical paths due to the DFT $r \to 0$ nuclear-overlap singularity and non-pairwise functional form; moreover, even after training a soft-core potential (`MACE-OFF24-SC`) to remove the $r \to 0$ singularity, naive linear Hamiltonian $\lambda$-interpolation without explicit $\lambda$-dependence inside the potential causes severe phase-space overlap failure between neighboring $\lambda$-windows (and at high temperatures, the synthetic soft-core region may become thermally accessible at $\lambda = 1$). Key quote: *"While in principle the softcore formulation described above is sufficient to perform stable alchemical free energy calculations, in practice, the resulting linear formulation, where the functional form of the potential has no explicit dependence on $\lambda$, can lead to significant challenges with phase space overlap."*
  - **What was tested:** `MACE-OFF23-SC` / `MACE-OFF24-SC` with alchemically scaled nonlearnable two-body interactions on `FreeSolv` hydration free energies (36 compounds, achieving $0.80\text{ kcal/mol}$ RMSE), non-aqueous octanol solvation, and ChEMBL drug-like $\log P$ predictions against experiment and `GAFF2`.
  - **Relevance to us:** Gas and liquid phases; hydration, octanol solvation, and $\log P$ partition coefficients of drug-like organic molecules.
  - **Proposed fix:** Fits synthetic soft-core repulsive data inside $r \lesssim 1.7\text{ Å}$ AND modifies nonlearnable two-body interaction parameters in `MACE` to introduce explicit classical-like soft-core $\lambda$-scaling.
  - **Citation status:** checked.

- **Computing hydration free energies and crystalline solubility of drug-like molecules with MACE** *(Counter-evidence)* — J. Harry Moore, Paul Mortenson, Davide Branduardi, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2611.33408`; URL: https://arxiv.org/abs/2611.33408.
  - **Claim:** *Counter-evidence:* Demonstrates that $\lambda$-MACE (combining soft-core repulsion trained on $\omega\text{B97M-D3/def2-TZVPPD}$ data with selective $\lambda$-scaled two-body interactions) scales rigorous full-MLIP alchemical FEP from small `FreeSolv` fragments to neutral drug-like molecules across both liquid hydration and crystalline sublimation thermodynamic cycles to predict intrinsic aqueous solubility ($\Delta G_{\text{solubility}} = \Delta G_{\text{hydration}} + \Delta G_{\text{sublimation}}$).
  - **What was tested:** $\lambda$-MACE alchemical hydration and crystal-sublimation FEP on `FreeSolv` and neutral drug-like organic crystals from the CCDC against experimental hydration free energies and intrinsic solubilities.
  - **Relevance to us:** Gas, liquid, and organic solid (crystalline) phases; pharmaceutical formulation solubility of neutral drug-like molecules.
  - **Proposed fix:** Uses $\lambda$-MACE soft-core alchemical pathways across both solution and molecular crystal phases (noting de novo prediction still requires crystal structure prediction inputs when experimental polymorphs are unknown, and tests cover neutral drugs).
  - **Citation status:** checked.

- **Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23** *(New failure mode: condensed-phase NNP repeatability collapse)* — Sara Tkaczyk, Thierry Langer, Marcus Wieder, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01774`; URL: https://doi.org/10.1021/acs.jctc.5c01774.
  - **Claim:** *(Added beyond Step 1 brainstorm)* Even when alchemical dummy-atom interpolation is smooth, full-NNP condensed-phase relative free energy calculations of tautomer pairs in explicit water exhibit severe run-to-run variability under `ANI-2x`—traced to artificially slow water dynamics and over-stabilization of spurious metastable solute conformations—whereas `MACE-OFF23(small)` converges reproducibly. Key quote: *"While MACE-OFF23(small) produced converged free energy results, simulations with ANI-2x showed significant variability across repeated runs. Our analysis traced this inconsistency to slow water dynamics and the overstabilization of artificial metastable states of the solute under ANI-2x, causing difficulties in converging sampling."*
  - **What was tested:** Single-coordinate dual-topology selective dummy-masking alchemical FEP with `ANI-2x` vs. `MACE-OFF23(small)` across repeated independent runs of tautomer pairs in explicit NNP water.
  - **Relevance to us:** Liquid phase; aqueous tautomer relative free energies critical to drug protomer/tautomer assignment.
  - **Proposed fix:** Introduces architecture-independent selective dummy-atom interaction masking for dual-topology NNP alchemy and demonstrates that switching from `ANI-2x` to `MACE-OFF23(small)` resolves the condensed-phase sampling trap.
  - **Citation status:** checked.

- **Accurate Hydration Free Energy Calculations for Diverse Organic Molecules With a Machine Learning Force Field** *(Counter-evidence / Fix)* — Xiaowei Xie, John L. Weber, Mats Svensson, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c02019`; ChemRxiv: `10.26434/chemrxiv-2025-p7r0r-v2`; URL: https://doi.org/10.1021/acs.jctc.5c02019.
  - **Claim:** *Counter-evidence:* Pairing an architecture-independent intermediate-$\lambda$ alchemical protocol with replica-exchange solute tempering overcomes both MLFF non-separability and condensed-phase conformational sampling bottlenecks, achieving sub-kcal/mol average hydration free energy errors across 59 diverse organic molecules and outperforming state-of-the-art classical force fields and implicit-solvent DFT.
  - **What was tested:** Schrödinger's broadly trained `Organic_MPNICE` MLFF with solute-tempering alchemical FEP across 59 diverse organic solutes in explicit water against experimental hydration free energies, classical force fields, and DFT continuum-solvation models.
  - **Relevance to us:** Liquid phase; hydration free energies of diverse drug-like/organic functional groups.
  - **Proposed fix:** Combines an architecture-agnostic alchemical $\lambda$-interpolation scheme with solute-tempering enhanced sampling.
  - **Citation status:** checked.

## Not found

- **Covalent-inhibitor warhead truncation benchmarks in ML/MM:** While general covalent-boundary incompatibilities and link-atom remedies are reported for generic fullerene/heme model systems, enzymatic substrates/side chains, and MD engine interfaces, we found **no published benchmarks quantifying ML/MM link-atom cleavage errors specifically on medicinal-chemistry covalent warheads** (e.g., acrylamides, chloroacetamides, nitriles, or $\beta$-lactams covalently bound to catalytic Cys/Ser residues) in binding or reactivity free energy calculations.
- **Hidden bimodal intramolecular-vs.-salt-bridge H-bond hysteresis inside polar protein pockets during rapid NEQ switching:** Although Morado et al. (2023) proved that mechanical-embedding `ANI-2x`/MM over-stabilizes intramolecular H-bonds in organic solution and Karwounopoulos et al. (2024) found unidirectional vs. bidirectional NEQ switching hysteresis in 10 of 156 `FreeSolv` solutes, we found **no study explicitly demonstrating bimodal work distributions from competing intramolecular ligand H-bonds vs. protein–ligand salt bridges that evade naive variance checks during rapid protein-pocket NEQ switching**.
- **Production alchemical RBFE/ABFE benchmarks of 2025–2026 `OMol25`-era foundation models (`UMA`, `eSEN`, `SO3LR`, `Orb`):** Apart from static enzymatic TS/IRC pathways with `UMA` (`ML/MM toolkit`), published condensed-phase alchemical binding free energy benchmarks through late 2026 remain restricted to `ANI-2x`, `MACE-OFF23/24`, `AIMNet2`, `AceFF-1.0/2-RESP-1`, and `Organic_MPNICE`.

```json
[
  {
    "title": "Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins",
    "authors": [
      "João Morado",
      "Paul N. Mortenson",
      "J. Willem M. Nissink",
      "Jonathan W. Essex",
      "Chris-Kriton Skylaris"
    ],
    "year": 2023,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.2c01510",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.2c01510",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness",
      "intramolecular vs intermolecular H-bond imbalance in NNP/MM"
    ],
    "claim": "Combining gas-phase ANI-2x with standard MM solvent parameters under mechanical embedding over-stabilizes intramolecular OH...F hydrogen bonds in solution due to missing polarization and performs worse than an optimally tuned classical force field.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "emle-engine: A Flexible Electrostatic Machine Learning Embedding Package for Multiscale Molecular Dynamics Simulations",
    "authors": [
      "Kirill Zinovjev",
      "Lester Hedges",
      "Rubén Montagud Andreu",
      "Christopher Woods",
      "Iñaki Tuñón",
      "Marc W. van der Kamp"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c00248",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.4c00248",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness"
    ],
    "claim": "Mechanical embedding with fixed MM partial charges yields systematically higher errors on the aqueous alanine dipeptide free energy surface relative to DFT/MM than physics-based EMLE electrostatic embedding.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Assessment of Embedding Schemes in a Hybrid Machine Learning/Classical Potentials (ML/MM) Approach",
    "authors": [
      "Juan S. Grassano",
      "Ignacio Pickering",
      "Adrian E. Roitberg",
      "Mariano C. González Lebrero",
      "Dario A. Estrin",
      "Jonathan A. Semelak"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.4c00478",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.4c00478",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness"
    ],
    "claim": "Standard mechanical embedding with fixed in vacuo charges misses solvent induction across ~80,000 solvated organic configurations compared to DFT/MM electrostatic embedding unless augmented with MBIS charges and Thole-damped atomic polarizabilities.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential",
    "authors": [
      "Johannes Karwounopoulos",
      "Zhiyi Wu",
      "Sara Tkaczyk",
      "Shuzhe Wang",
      "Adam Baskerville",
      "Kavindri Ranasinghe",
      "Thierry Langer",
      "Geoffrey P. F. Wood",
      "Marcus Wieder",
      "Stefan Boresch"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.4c01417",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpcb.4c01417",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness",
      "non-equilibrium MM-to-NNP/MM switching hysteresis"
    ],
    "claim": "Mechanical-embedding ANI-2x/MM non-equilibrium corrections fail to improve overall solvation free energy accuracy across 589 FreeSolv solutes and exhibit statistically significant unidirectional-vs-bidirectional switching discrepancies in 10 of 156 tested solutes.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Evaluation of Machine Learning/Molecular Mechanics End-State Corrections with Mechanical Embedding to Calculate Relative Protein–Ligand Binding Free Energies",
    "authors": [
      "Johannes Karwounopoulos",
      "Mateusz Bieniek",
      "Zhiyi Wu",
      "Adam L. Baskerville",
      "Gerhard König",
      "Benjamin P. Cossins",
      "Geoffrey P. F. Wood"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01427",
    "arxiv": "2410.16818",
    "url": "https://doi.org/10.1021/acs.jctc.4c01427",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness",
      "MM-to-NNP/MM end-state bookending variance inflation"
    ],
    "claim": "Across 108 protein–ligand RBFE edges on four targets, mechanical-embedding ANI-2x/MM end-state corrections give no statistically significant MAE improvement (0.8–0.9 kcal/mol) over OpenFF 2.2.0 or ML-torsion-refitted MM while inflating error bars 1.2- to 9-fold.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Evaluating Mechanical-Embedding ML/MM for Predicting Mutation Effects in Chorismate Mutase Catalysis",
    "authors": [
      "Zichen Sun",
      "Yifan Li",
      "Wenqiang Cui",
      "Wen Jun Xie"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00761",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00761",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness"
    ],
    "claim": "Even with instantaneous geometry-dependent QM-region partial charges, mechanical-embedding ML/MM substantially underestimates enzymatic activation free energies for polar active-site mutations in chorismate mutase.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Simulating enzyme catalysis with electrostatically embedded machine learning potentials",
    "authors": [
      "Valentin Gradisteanu",
      "Elliot W. Chan",
      "Lester Hedges",
      "Meritxell Malagarriga",
      "Rolf David",
      "Miguel de la Puente",
      "Damien Laage",
      "Iñaki Tuñón",
      "Marc W. van der Kamp",
      "Kirill Zinovjev"
    ],
    "year": 2026,
    "venue": "Chemical Science",
    "doi": "10.1039/d6sc01156j",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d6sc01156j",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness"
    ],
    "claim": "Fixed-point-charge mechanical embedding degrades reaction free energy profiles for AbyU Diels–Alderase and chorismate mutase in water and enzyme relative to DFT/MM, whereas EMLE electrostatic embedding with MACE and DeePMD restores agreement.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "An OpenMM-Based ML/MM–MMGBSA Workflow for End-point Protein–Ligand Binding Energy Ranking",
    "authors": [
      "Chenchen Wang",
      "Shihang Wang",
      "Silong Zhai",
      "Li Qin",
      "Kai Xu",
      "Jianmin Wang",
      "Huanxiang Liu",
      "Xiaojun Yao"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.6c01539",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.6c01539",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness",
      "covalent boundary incompatibility"
    ],
    "claim": "Ligand-only mechanical-embedding ML/MM fails on highly polar PTP1B complexes due to missing local ligand–water–residue polarization, and expanding an AIMNet2 ML region to protein residues cuts covalent bonds and requires ad hoc restraints.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Enhancing Protein–Ligand Binding Affinity Predictions Using Neural Network Potentials",
    "authors": [
      "Francesc Sabanés Zariquiey",
      "Raimondas Galvelis",
      "Emilio Gallicchio",
      "John D. Chodera",
      "Thomas E. Markland",
      "Gianni De Fabritiis"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.3c02031",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.3c02031",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness",
      "element and charge-state exclusions in NNP/MM RBFE"
    ],
    "claim": "Direct multi-lambda Alchemical Transfer Method RBFE with mechanical-embedding ANI-2x/MM significantly outperforms classical GAFF2 on compatible targets, though ANI-2x element and charge-state limits exclude multiple benchmark series.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "QuantumBind-RBFE: Accurate Relative Binding Free Energy Calculations Using Neural Network Potentials",
    "authors": [
      "Francesc Sabanés Zariquiey",
      "Stephen E. Farr",
      "Stefan Doerr",
      "Gianni De Fabritiis"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c00033",
    "arxiv": "2501.01811",
    "url": "https://doi.org/10.1021/acs.jcim.5c00033",
    "kind": "journal",
    "failure_modes": [
      "mechanical-embedding polarization blindness"
    ],
    "claim": "Direct equilibrium Alchemical Transfer Method RBFE using mechanical-embedding AceFF-1.0/MM improves protein–ligand relative binding affinity predictions over GAFF2 across broader drug-like chemical space including charged species.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Machine Learning in QM/MM Molecular Dynamics Simulations of Condensed-Phase Systems",
    "authors": [
      "Lennard Böselt",
      "Moritz Thürlemann",
      "Sereina Riniker"
    ],
    "year": 2021,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.0c01112",
    "arxiv": "2010.11610",
    "url": "https://doi.org/10.1021/acs.jctc.0c01112",
    "kind": "journal",
    "failure_modes": [
      "electrostatic-embedding condensed-phase instability and data hunger"
    ],
    "claim": "Direct end-to-end electrostatic-embedding HDNNPs struggle with condensed-phase MM electrostatics and require strong gradient regularization, large datasets, and large models compared to DFTB delta-learning.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Machine Learning Quantum Mechanical/Molecular Mechanical Potentials: Evaluating Transferability in Dihydrofolate Reductase-Catalyzed Reactions",
    "authors": [
      "Abdul Raafik Arattu Thodika",
      "Xiaoliang Pan",
      "Yihan Shao",
      "Kwangho Nam"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01487",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.4c01487",
    "kind": "journal",
    "failure_modes": [
      "electrostatic-embedding environment non-transferability"
    ],
    "claim": "A pretrained delta-MLP-QM/MM model for dihydrofolate reductase transfers well to single-point mutants but loses accuracy when moved without retraining to a homologous enzyme or aqueous solution.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Enhancing Electrostatic Embedding for ML/MM Free Energy Calculations",
    "authors": [
      "João Morado",
      "Kirill Zinovjev",
      "Lester O. Hedges",
      "Daniel J. Cole",
      "Julien Michel"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01464",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c01464",
    "kind": "journal",
    "failure_modes": [
      "electrostatic-embedding over-polarization in nonpolarizable MM water"
    ],
    "claim": "First-principles-parameterized EMLE electrostatic embedding with MACE-OFF and ANI-2x hits accuracy limits on experimental absolute hydration free energies in TIP3P water and requires an empirical dielectric scaling adjustment (epsilon^-1 = 0.6).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Biomolecular Multiscale Simulation (BMS25) Dataset to Train Neural Network Potentials for QM/MM Settings with Electrostatic Embedding",
    "authors": [
      "Moritz Thürlemann",
      "Felix Pultar",
      "Igor Gordiy",
      "Sereina Riniker"
    ],
    "year": 2026,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-026-08138-7",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41597-026-08138-7",
    "kind": "journal",
    "failure_modes": [
      "electrostatic-embedding close-contact over-polarization and electron spill-out"
    ],
    "claim": "Quantifies QM-zone over-polarization and electron-density spill-out onto bare MM point charges lacking Pauli repulsion across solvated monopeptides, providing a 1.5-million-conformation multipole-annotated QM/MM dataset to prevent close-contact artifacts.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Multiscale Neural Network Potential with Anisotropic Message Passing for the Fast and Accurate Simulation of Protein Dynamics and Enzymatic Reactions",
    "authors": [
      "Moritz Thürlemann",
      "Felix Pultar",
      "Igor Gordiy",
      "Enrico Ruijsenaars",
      "Sereina Riniker"
    ],
    "year": 2026,
    "venue": "Journal of the American Chemical Society",
    "doi": "10.1021/jacs.6c00217",
    "arxiv": null,
    "url": "https://doi.org/10.1021/jacs.6c00217",
    "kind": "journal",
    "failure_modes": [
      "electrostatic-embedding close-contact over-polarization and electron spill-out"
    ],
    "claim": "Training an anisotropic message-passing potential (AMP-BMS) with multipolar electrostatic embedding on BMS25 enables stable 100-ns-scale protein ML/MM MD and accurate enzymatic reaction free energy profiles.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Enhancing Machine-Learned Electrostatic Models with Linear Response Theory for Multiscale Simulations in Enzymes",
    "authors": [
      "Xinhu Sha",
      "Xuehui Guo",
      "Ziyu Chen",
      "Daiqian Xie",
      "Yanzi Zhou"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00900",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00900",
    "kind": "journal",
    "failure_modes": [
      "electrostatic-embedding environment non-transferability"
    ],
    "claim": "Conventional ML/MM electrostatic coupling generalizes poorly to unlearned enzyme active-site environments unless constrained by linear response theory as implemented in MIREANN.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations",
    "authors": [
      "Stephen E. Farr",
      "Gianni De Fabritiis"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2608.13355",
    "arxiv": "2608.13355",
    "url": "https://arxiv.org/abs/2608.13355",
    "kind": "preprint",
    "failure_modes": [
      "electrostatic-embedding close-contact polarization catastrophe",
      "target-dependent stagnation of electrostatic-embedding RBFE"
    ],
    "claim": "Dynamic-RESP electrostatic-embedding MLIP/MM requires Thole damping to avoid short-range alchemical polarization catastrophes and halves TYK2 RBFE RMSE (0.86 to 0.45 kcal/mol), yet yields no gain over GAFF2 or mechanical embedding on CDK2, thrombin, p38, and JNK1.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Does better electrostatics improve RBFE?",
    "authors": [
      "Acellera"
    ],
    "year": 2026,
    "venue": "Acellera News",
    "doi": null,
    "arxiv": null,
    "url": null,
    "kind": "blog",
    "failure_modes": [
      "target-dependent stagnation of electrostatic-embedding RBFE"
    ],
    "claim": "Benchmarks AceFF-RESP-1 electrostatic-embedding MLIP/MM across five RBFE targets, showing substantial improvement on rigid TYK2 (RMSE 0.45 kcal/mol) but no advantage over GAFF2 or mechanical embedding on four more flexible or charged targets despite a 4x MD cost.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Improved electrostatic machine learning embedding ML/MM scheme for a phosphoryl transfer reaction",
    "authors": [
      "Laetitia Kantin",
      "Iñaki Tuñón",
      "Kirill Zinovjev",
      "Elise Duboué-Dijon"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15010047/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15010047/v1",
    "kind": "preprint",
    "failure_modes": [
      "irreducible spherical-monopole electrostatic-embedding error"
    ],
    "claim": "Approximating solute electron density with spherical atoms in EMLE leaves an irreducible static electrostatic error above chemical accuracy (>1 kcal/mol) on an anionic phosphoryl-transfer reaction unless equivariant static atomic dipoles are predicted.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Hybrid Message-Passing and Electric-Field Representation for Electrostatic QM/MM Embedding with Machine Learning Interatomic Potentials",
    "authors": [
      "Raphael T. Husistein",
      "Shobhit S. Chaturvedi",
      "Thomas Weymuth",
      "Beatriz Piniello",
      "Sélène Forget",
      "Kresten Lindorff-Larsen",
      "Gemma C. Solomon",
      "Markus Reiher"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.41523",
    "url": "https://arxiv.org/abs/2610.41523",
    "kind": "preprint",
    "failure_modes": [
      "electric-field-only environment degeneracy in electrostatic embedding"
    ],
    "claim": "Electrostatic-embedding MLIPs conditioned purely on external electric-field features fail to distinguish distinct MM charge environments, requiring a hybrid of short-range MM message passing and long-range electric-field features.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "BuRNN: Buffer Region Neural Network Approach for Polarizable-Embedding Neural Network/Molecular Mechanics Simulations",
    "authors": [
      "Bettina Lier",
      "Peter Poliak",
      "Philipp Marquetand",
      "Julia Westermayr",
      "Chris Oostenbrink"
    ],
    "year": 2022,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.2c00654",
    "arxiv": "2112.11395",
    "url": "https://doi.org/10.1021/acs.jpclett.2c00654",
    "kind": "journal",
    "failure_modes": [
      "ML/MM boundary polarization and coordinative/covalent boundary artifacts"
    ],
    "claim": "Abrupt inner-to-MM boundaries create polarization and boundary artifacts in NN/MM simulations that can be mitigated by introducing a neural-network-parameterized polarizable buffer shell (BuRNN).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Buffer Region Embedding for Hybrid Machine-Learned/Molecular-Mechanical Simulations in Complex Environments",
    "authors": [
      "Michael Caspary",
      "Radek Crha",
      "Edgar Galicia-Andrés",
      "Peter Poliak",
      "Chris Oostenbrink"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.6c00924",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.6c00924",
    "kind": "journal",
    "failure_modes": [
      "covalent boundary link-atom UQ degradation"
    ],
    "claim": "Implicit uncapped covalent cuts at buffer-region MLIP/MM boundaries yield less reliable active-learning uncertainty estimates than explicit hydrogen link-atom capping across fullerene, heme, and CYP1A2 systems.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Enabling Biomolecular Simulations with Neural Network Potentials in GROMACS",
    "authors": [
      "Lukas Müllender",
      "Berk Hess",
      "Erik Lindahl"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00808",
    "arxiv": "2604.21441",
    "url": "https://doi.org/10.1021/acs.jctc.6c00808",
    "kind": "journal",
    "failure_modes": [
      "covalent boundary incompatibility",
      "non-separability of NNPs in relative alchemical topologies"
    ],
    "claim": "General PyTorch NNP/MM interfaces in GROMACS lack link-atom covalent boundary capping—exposing dangling bonds to out-of-distribution environments—and are restricted to absolute rather than single- or dual-topology relative alchemical free energies.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "ML/MM toolkit – Towards Accelerated Mechanistic Investigation of Enzymatic Reactions",
    "authors": [
      "Takuto Ohmura",
      "Sei Inoue",
      "Tohru Terada"
    ],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-jft1k",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-jft1k",
    "kind": "preprint",
    "failure_modes": [
      "covalent boundary incompatibility",
      "spurious imaginary modes in link-atom ML/MM"
    ],
    "claim": "Demonstrates that hydrogen link-atom capping allows Meta's UMA foundation potential to model covalently truncated enzyme active sites (~10,000 atoms) within a few kcal/mol of QM/MM, provided spurious imaginary modes are removed by mass-scaled Hessian flattening.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Towards chemical accuracy for alchemical free energy calculations with hybrid physics-based machine learning / molecular mechanics potentials",
    "authors": [
      "Dominic A. Rufa",
      "Hannah E. Bruce Macdonald",
      "Josh Fass",
      "Marcus Wieder",
      "Patrick B. Grinaway",
      "Adrian E. Roitberg",
      "Olexandr Isayev",
      "John D. Chodera"
    ],
    "year": 2020,
    "venue": "bioRxiv",
    "doi": "10.1101/2020.07.29.227959",
    "arxiv": null,
    "url": "https://doi.org/10.1101/2020.07.29.227959",
    "kind": "preprint",
    "failure_modes": [
      "MM-to-NNP/MM end-state phase-space overlap collapse"
    ],
    "claim": "One-step exponential reweighting from OpenFF 1.0.0 MM to mechanical-embedding ANI-2x/MM fails due to poor phase-space overlap, requiring non-equilibrium switching trajectories that cut TYK2 binding free energy RMSE from 0.97 to ~0.47 kcal/mol.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Free energies at QM accuracy from force fields via multimap targeted estimation",
    "authors": [
      "Andrea Rizzi",
      "Paolo Carloni",
      "Michele Parrinello"
    ],
    "year": 2023,
    "venue": "Proceedings of the National Academy of Sciences",
    "doi": "10.1073/pnas.2304308120",
    "arxiv": null,
    "url": "https://doi.org/10.1073/pnas.2304308120",
    "kind": "journal",
    "failure_modes": [
      "MM-to-NNP/MM end-state phase-space overlap collapse"
    ],
    "claim": "Stiff valence and multi-basin conformational mismatches between classical force fields and QM/ML potentials collapse standard end-state FEP overlap, motivating normalizing-flow multimap targeted free energy perturbation.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Reweighting from Molecular Mechanics Force Fields to the ANI-2x Neural Network Potential",
    "authors": [
      "Sara Tkaczyk",
      "Johannes Karwounopoulos",
      "Andreas Schöller",
      "H. Lee Woodcock",
      "Thierry Langer",
      "Stefan Boresch",
      "Marcus Wieder"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.3c01274",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.3c01274",
    "kind": "journal",
    "failure_modes": [
      "MM-to-NNP/MM end-state phase-space overlap collapse",
      "unintended sulfonate bond breaking in ANI-2x"
    ],
    "claim": "Reweighting from CGenFF MM to ANI-2x across 18 HiPen drug-like molecules exhibits limited energy-difference overlap in 12 cases, zero overlap in 6 cases, slow-mode work outliers, and spontaneous covalent bond cleavage in a sulfonate test molecule.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Interpolation and differentiation of alchemical degrees of freedom in machine learning interatomic potentials",
    "authors": [
      "Juno Nam",
      "Jiayu Peng",
      "Rafael Gómez-Bombarelli"
    ],
    "year": 2025,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-025-59543-2",
    "arxiv": "2404.10746",
    "url": "https://doi.org/10.1038/s41467-025-59543-2",
    "kind": "journal",
    "failure_modes": [
      "non-separability of many-body MPNNs under alchemical scaling"
    ],
    "claim": "Multi-hop message passing in MACE couples alchemical and non-alchemical atoms nonlinearly, corrupting host embeddings unless directed alchemical-to-host messages are scaled asymmetrically.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accurate Free Energy Calculation via Multiscale Simulations Driven by Hybrid Machine Learning and Molecular Mechanics Potentials",
    "authors": [
      "Xujian Wang",
      "Xiongwu Wu",
      "Bernard R. Brooks",
      "Junmei Wang"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00598",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00598",
    "kind": "journal",
    "failure_modes": [
      "non-separability of many-body MLIPs in thermodynamic integration"
    ],
    "claim": "Standard pairwise thermodynamic integration breaks down for ANI-2x and MACE-OFF23 because MLIP energies and forces are indivisible many-body functions, requiring a modified state-interpolated ML/MM TI framework.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Architecture-Independent Absolute Solvation Free Energy Calculations with Neural Network Potentials",
    "authors": [
      "Anna Katharina Picha",
      "Sara Tkaczyk",
      "Thierry Langer",
      "Marcus Wieder",
      "Stefan Boresch"
    ],
    "year": 2025,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.5c02980",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpclett.5c02980",
    "kind": "journal",
    "failure_modes": [
      "non-separability and r->0 overlap singularity in NNP alchemy"
    ],
    "claim": "Unmodified NNPs diverge at r->0 steric overlaps and unphysical valences during alchemical decoupling, which can be resolved architecture-independently via lambda-dependent neighbor-list distance offsets.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Dual-Coordinate Relative Free Energy Simulations Using Machine-Learned Interatomic Potentials",
    "authors": [
      "Anna Katharina Picha",
      "Stefan Boresch"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00824",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00824",
    "kind": "journal",
    "failure_modes": [
      "non-separability of many-body MPNNs under alchemical scaling"
    ],
    "claim": "Dual-coordinate neighbor-list distance-offset decoupling enables scaffold-hopping relative solvation free energies in explicit water using an unmodified MACE-OFF23(S) potential with cycle-closure errors within +/-0.11 kcal/mol.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Computing Solvation Free Energies of Small Molecules with Experimental Accuracy",
    "authors": [
      "J. Harry Moore",
      "Daniel J. Cole",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "Journal of the American Chemical Society",
    "doi": "10.1021/jacs.5c10940",
    "arxiv": "2405.18171",
    "url": "https://doi.org/10.1021/jacs.5c10940",
    "kind": "journal",
    "failure_modes": [
      "non-separability and r->0 overlap singularity in NNP alchemy",
      "linear soft-core lambda-mixing phase-space overlap failure"
    ],
    "claim": "Standard MACE-OFF fails at r->0 alchemical overlaps, and even soft-core-trained MACE-OFF24-SC suffers poor intermediate phase-space overlap under linear Hamiltonian mixing unless nonlearnable two-body interactions are explicitly scaled with lambda.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Computing hydration free energies and crystalline solubility of drug-like molecules with MACE",
    "authors": [
      "J. Harry Moore",
      "Paul Mortenson",
      "Davide Branduardi",
      "Pavel Buslaev",
      "Javier Antorán",
      "Laurence Midgley",
      "Nicholas J. Browning",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2611.33408",
    "url": "https://arxiv.org/abs/2611.33408",
    "kind": "preprint",
    "failure_modes": [
      "non-separability of many-body MPNNs under alchemical scaling"
    ],
    "claim": "Extends soft-core lambda-MACE alchemical free energy perturbation to neutral drug-like molecules across both liquid hydration and crystalline sublimation thermodynamic cycles to predict intrinsic aqueous solubility.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23",
    "authors": [
      "Sara Tkaczyk",
      "Thierry Langer",
      "Marcus Wieder",
      "Andrea Rizzi",
      "Stefan Boresch"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01774",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c01774",
    "kind": "journal",
    "failure_modes": [
      "condensed-phase alchemical non-repeatability and metastable trapping"
    ],
    "claim": "Full-NNP dual-topology aqueous tautomer free energy calculations converge reproducibly with MACE-OFF23(small) but suffer severe run-to-run variability under ANI-2x due to sluggish water dynamics and artificial metastable solute trapping.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accurate Hydration Free Energy Calculations for Diverse Organic Molecules With a Machine Learning Force Field",
    "authors": [
      "Xiaowei Xie",
      "John L. Weber",
      "Mats Svensson",
      "Ryne C. Johnston",
      "Edward D. Harder",
      "Leif D. Jacobson"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c02019",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c02019",
    "kind": "journal",
    "failure_modes": [
      "non-separability of many-body MPNNs under alchemical scaling"
    ],
    "claim": "Combining an architecture-independent alchemical protocol and solute-tempering enhanced sampling with Organic_MPNICE achieves sub-kcal/mol hydration free energy errors across 59 diverse organic solutes.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG9I9kc6pI1Jjm6tKDgGBZnG-inGbt5n4IZnina4cqNulU3eg7ZX145uGSI1sDHamedZOWw_r950CUOU4viv9A3j_k4DflurC3V0Yv445t3pVKYEvM2_OWq6UmXrW0R89Bd-YW89YKVoqkAfUMS)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGdvQ0m8cdWYsDxn3CYLmZLIW-9zbNVD8krf3CdxNdAK4Cu6ywbPcYDZO8v_dPucftJArZegCtH69aWQIBNugeua07vH9357oWJdKITLtiGHOE7nCFGAXEDg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGPf1VdOBYEAVVM3szHWIq8eOj5iqOpElfm5xCvC120sEJQ0ETG0tqXDHijfdWeJFsLKoCl6QEs1oNDNfNrwNH-6hD6k8EfjQ8XTRJ9Utl9YH24Aw-9Z57bPhQyOCpGNneKLO0HZC4l4NX3hiyu5xFtLCmofvRDlEms30JmsxjCFilbe1guq3nArxr4z10d9Ism3SjZzc5lJSqIgO1g)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8m5EBgTVgdSPhvfJquq8x7UjGR9CrvR2Kz-zdNKEPvSfkxAYhySIIm7tas6K-BGzMUwHun6Sq8aotMkvJd3Flc44yaa1VQjUz7pwqiGvFzrG87nYykGwXQVwBrd-nZrfg-Mp8L5NH85nJTNiD5ZJf6Hx0Rphcdwuvqr6A-aUXsjKIKkaOwN6Vh6gYp8hcBrWbxkxbNmtUm-4K)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHJ_-3gouLyyKbYOppVfdTdDHZkOX1W882LDyPBCjn30tw8VaOxig02ZcPQY05zs_doe6fLZZCMrEw4MOv5s7YRhfWHdq1xilKF_5yvHRSPzj0tIbePkPGVJveEXX2icg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsHbxH6n7jTQ7MMyAarJmjZAUFbl8_ClF2ECJK2_J4vo3-ATpvTJoCcjk24FxqE-7pTgmkMeen7APwKnkZS1IzWrt_dTAdSgow8eqm0AIzmpAdgw3q-f62ioDZzn-1Yf1IGoup9NHj)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkrwZtph6EybGlX83UaCxAywYAq11kNH3AY8aG4G609AUYyfpnc08-XelqNeR1j7eo4G16zgLcHRG5MfbYJwyeCG4B5Dliz1WxWMQm_HjvxAMHB-NjsABZfyqkxAa853XzPgBiPa7sQImw_dN6UCNt91KAUasAG_xVlXJtk46OzMmZJdDPbVxuF6nqV7_oqG580LGewOFllBrRRzJse1vhpzIJ005LW-7EYqUyVgFiqc0b3XJcDKSUhPUWA_V0aw_TZo8twtVWTx-DSBP0JJDmD7TXAXCJ-m3C7QI6wrnQ0BKPHBe2mQ==)
- [dblp.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcrzeiHX2vXbjsxApQ_61VNZQ52ho734CaTRmRUX6Y1jv6l0VSYOfMEWPOH-JQntgDtVxAMYsg8x20MLsh5IByX9oPsOiwptHV7XLqUZ02i7lpiQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFp7VEl9KzmN8cTUlxiORrgBMuHc6WSHCIiUTik3RqO_WsLesefGYQ-cwCicFNmFKZNBi19GHKGnD2WR13tagIbRdkSOaEXsguiVKU92PkK9yuM8ASbhaW5QroJuVxLQQ==)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGWzlStHNSn5t-jM_hOOSWUZ0ac1-Dx_75QGwxE_9su9GNDcbFlJkydQ4URZWN6orFA89LfUVTTqlYoCtxc1gdK3E3La1_Z4xEsp1j-A2iTj0xtwLdxwjedQYyzPF5yaljmeTWh2DWa8WYA37gAMC7yEND29lcmBIYxwTbhx6Zvrkr7QG-3dkEcRKyRWNLpkPyNbpo-qLPXwBVDHC6D1kvrzn82sr81pn9omVtxBR_aGjChQ8IjbeoqfpZN134NZx1ZXbjoMAi84KnraGtz7UzYwua-T0bGbMJyJ01Jd_dgEIYzAgdrnTPKrn7USAX4faCd9Lt8Gv2K1F_rW8bocheV5orwq3vglPm-Vc9vNStK-5cFBKPQYNg_h21mhQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPMsUiXOA6F3sTEeG9DJ_7a8fixi-8ZK2eHLy1rHwar0fifEzb7d852zmCA5Qz7z2NK5dz1hBTiPfUramxOicU8Lw26_E6CJlz3tN-aFtwXViuiwDSZ-9GXIInsUjNvv7K1hqZ32KcGg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJ_QZTZlEywGtxOlehpTM9E6cS20kOy87RqhFLuSkAxluvP46_c4RqLCxUbsrCOMM01oVcvZmLmCd85f0mLuSqxr8cpkHsOdq4W_10N4CNElHd2BWMRsmu4bBRUPtUVwo5EXHMJM8emBaZiA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHE80ot-nNcwdNwZnsd1ex_M-hziV5jUlcS8ggyMOxk3V6se7HhG8RiBJlbwoFc9vqQ3fQnkTaG4vTNijcb4B88qh1ut8taU8mmr15aLwL4-SjK8__08EBz12gzOFVTl_gCURa4hbyH3k92UoICOhUbww==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFfPCHzsWjxEjtPsXisLcV4IsHJViiQpckSBs65zdY6YS2aEgdD7DA9-GDHQye8GgmM0SfkXjNPiQbpJUhMlrJDIeAilR1GOkMpiFFA-uAERdAhb-0uykJPnG6oWx2KLw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEUIlzsPatTlEWM0LlTT1Bu9qz28OragBKiVkh8KzvBIeW6hx8MtPOL7lAx4-cyiEmYTBSaiN95TcKyx04V70gggMjn_EZsh3KE4ySiSMeYzhBnKwr80Or4SMHxxVCu6Ku0WgEQ6TPu-7JhjCj372333xnfzFgXWnZaUvNqgsexjxBY30YyPDoWu70l0epCxBQOxJPNhKY=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHWhlntciyUJNL7_sPXOgldFApt_3mKeelYdyS4kKivthoBDRD4QFUoOmkHvDIpBP4ksd5GtRQke7wG6WQTHzAexARez74ToiJy3SJI_fXO726-OImG740VPGtVQT4V)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELO6BwUwcVFu8aVXj4KUI0CO_j1RJCL7fX0XpqY_pk2mqgoGN4Vdx3a20QG6LtXja3HQgn4_3ShHkVp3hV1Lm7QrDqkRX88hjWMidmAp7FEa9f8PLXww1qe73WqePeIZqkFYK1ejCsdQ3X-6dP6aMm7OWNQmq25cjaf5u9Kge5YFMdiRLm0Oh97CcTMSS7aAzV9dHZM8P1MC7ir8OZcvY-_VDCR1B9jyxaKZBEXpCOLpV_MDUsxBPr6DQrG5nt0-YwtqkA0FnM)
- [unlp.edu.ar](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHftJwPx6B2i55HsDNRAiG1G5HpbV9LevDBFAFAoAD4L0gdIzxheA_sa5SWeyXscc0YJtvv4DOYcUmOQ1LmHZVWqMJWNQL05vSzOEHBVN-LN2S4jDELCdrtmDbKVhDi0ezNTDtjHDxtdeVoEO4SodYOmZH9TIqqnNsUg1a4ei3ZSlGmufyhfsmW34Y=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRXiKwCKN2TfFlAZ9LR4I1NhpePiiSXakg68rKM55GtAKYFKAeuqkjFOo_v8HivYx-ZF4uvqaM_4LJW9eRDz5eiy3gVWKWaW-_JgXTtgdXzr1zqPcJLzbUPmhGcsbD1bm8KA1m2oauj4rfRurrGjdhsKhd8g-uNLilYO8KcP9wKs4kkZCrW4_bgiUv2_sHFx4A9ooLzb2e)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGumwji1bCzJjEkxQhlMtEB5cFKa9RqF4n7ixWLFqSkqGSXzDZgws6AFQAWNqGzsJ9Kb1fUneSh7vlh6EMmPEBA8jcJs2zso95fMwFbPjMSUJHmB_HDdbXOLuBiM21GguK3_5tKg6t0)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwtpFljJeie3EVnaYvvBEM7Z5eoO3nbhqdBOougIS3MrpC7krfPshCMONgxy4kHwdd5F_0WbAv51QmCVHEhGiEPYYM8dyUI4Mx6KzegYG1HVREKh-2xmzmaifkxczCEw==)
- [ncl.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH_VkINyV9UaWcXBFeSAYojaMChCSjLmZoQfPb7DsNj_diwFpX_D2FyMFcs3nFjem10a20l5-zvpQoI24-uVETUw75KpARo8riGCGhoh9_KQ3cCHUDDulx49tZO04eTljVU0N--J7eelDet)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCWq3Ouy1cNWQISgZ2rxBWBzx73anojUb7uRvaApslKpfcRO6gzsIjXKbnEwDrZ6qtDxW9LIZ1aIYAP_SKBDiixhSWExaudg6pWUMcTTh9ikJmHMc0_WUryfp4SpZXhvv7kmgzPr72PGVmlNcMtWGKyIYg_z9JxJnDeIRsEt9480VD7g==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFIgF32q5Sb1Xm_oD-qGCAL9JbnyXy-3a_NaJxl6UF-Ms3sO1tjeQ7nC_mJy30u7-ZRajnCLTWn4K4O41gytnQX0krGw2RtbApZyyn-ev0yFsFmi0zfhR9wokA=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFxiuOSlP6761tdWWr0lc98dwa63G54zgIBSylrxWg7bJqmZufUWW9sb8wALGu74Z9SGq06TD70hcd3UanIUjnX9eSKIX6dSdQgzzDL5dl572uUI2JeTZpHzUZZ1ojehKmYi62s7gs2NyvYnSfY2Iik6JwmeMip-I5vtj1aSrO3O1YeHe3_iGD8nPT6yKA5NkxZV0_8jTRbgC06mx47YJOCYdQgU5STGmsdQ6Njd0Wll2stmKt-F5OKbgrWGPGHchC735XcdLmS0ehlpKuoAtV07jtp8b8oVHGP6rEiAeO6O0OtvYKp_qdIV2HFOcxoY6FDrNmQncQcPt2846Lc9EOQFpTlz8SZpM4v)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG8Skg4v6otA0JbesgbmgzqJMxalZNwLOXmmEJYCEKLHteYe-lwzp1HVGYgD1CJEZknwHN7qjkb1Q11WtRNl6UC2LTfm53oD1qvoIIUPfoxiVtM_bk6qA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBDEuIEo0qeqIbtvZTiTdMQbGLQl7llPAlesqJ9CDwlx6aodAZb_5oDvpsGg7pooudRabHQU5HE15-_7wiyBEOocjN53XHN6Qzlf4Ja_VWY6zidnRD-R50TiLsGvupu7BoWS__WgEgzzhJFLL2t_OBFIxLqklRlZG1ZRqRGJw2gWbPnddjGRgcj5iVjL-FiiUMrLqIIt4VovRM2syZ)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGvis-vXlqVezxCaZuXcAVth-vflCfTE3emPn_YduMQ71K6WuLmPcXmnyzq7QXorwgj4_KpHjHjLhpldf7TYqCCl-6t1e5xkopDP7TH0ZYxyuD9dMcP4fWjbn51V4_u)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGaDYBSYR5fMNbsNoCR1qlVEWYkAbvGv168WjLIefofd6fLcCWp_g1UMMKS1LcSS8-PWumTx_TobtNViFssKtLMWj2sm8L41J_2Cvhw_3A6DbrpcWC9AA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcmZc63pGHSG1iaW8p2S_Qrd7mEyerXl7ezxsBxwLU1AjJsAuG4YNyssfnJsLiDJ30FPibWcEJQQHFJb0-pU7ojoUMUciTNA7g4Fxeo4q7mxMWFwOKVFBrZlK8QPDgSU0Io-MMysGIgESRZ76hsq-rL2ms8rSLoLigFsBnAqj7NShcBILDmjK2rfHs2lcOrk5jVKetNg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEZVw12iiPdVzHfbJvXQsuc5CLv2U4T6Y1xZKpGJTDdFrlJdEozhc3qzaju4aLSOzjBzdLb0CePxWVEoofQXXzj6ROG50NAbCRkwOxnBEyvFXNdhQceqA7UFy3O5fc=)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjh3X4B1J_00j4GVeU3kxMM-e5I6qRhQGWatHlkfGrrLQPXW4mgHpoy-L6un2KQu3ChZW7MfoKK00BTc2P4iqXn9E53L-6T5GsR9HT01swspU5yMM3WtzfOHI89_aFdAICEK0JWdt0701xecj2SrmOdip-_vkZXslJsjzv8CFtZOJ6sPmtMl8Z5pqCxJo-8GWRRpBlmy6yXmlO2yOTuKD0ZZW--Jdfjb1AqyHzNH0vYgYAnC42KjdVyQ36XG6eFOePCQCU7YPelaqV_H0eIvcV3khC52CunBv9mw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFthYJghrL-1iiROOQsLQHn60dxZnVm26jx-7UWDVou_SAhf1DB9LAL1TFaHppbbadpY6dhd1i1IldwcvVWjOQ2FDYidncHa-s_fGzOnW7LcrYLhAB9IZbB5Jkn1c--AESykUQF-g4N0VFW0felLte3pulFjiNoNy5LrRfzM-tb9ZYFsXv4QoQL53kUndrmS0pnuR1lVeU=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1cH5QTrhT14DhI8H7Mi-Wax_jdaPVe8TO_C89977sf-AeHpCWI05J72JSpZ_5SioD2pSIlddBBMYGKLqKP31MHw25X6povfbj_KYrLjWKGdJ_aQ8Pq05_r-YPFkiQhAXgY2Cbdp6RHH7KrPcircJ39Um3XY-XH3-xO-F1sVzUjg==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH_2a7ZCB3S-z4Ez_wfdvXctqy7r3zWgjI-HSeLJS-TQw6orIb_WlYInxQKh1Y90CFhdP0wZPfGxllL46PKt1kkah7GYLH2FI4jLknzOj3UlobjbptCHBWCOra-Zs_c1BGG8ybq2JtPHW1P-EE6O8OZ1rB-giYOtUMlKPU96bXI0t6y1k-nAThRkeMfvT7-sT2yDUjeRayS-sqXiw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGZQZpb5VvFOvazeODaXvdSN3mr8ZQ2hOBsOJg7EnJ0ImBylnV4Gxb2PsDo0288q040W_RTRBoW-TCHiG7-78Q-83iK7H8QZW18pN5EmyM6_4_bj-meIWEbrseFJMbA7Q==)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHkxi-HlMEK8PZ5NW2E3zqicEM0UYSqTxEVLPSAQ0YUhQLT-EUcnr2TCUbj71enGfRFbe6oJXt8-9h0PlGLEbz8gQKK96e76tArdnkMFXfoOfr-d9cQwwj2exV38jBuhcc7crnuovjXvvSwr7n7bXGDbdRqrUxI)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiwliVKvGj1gFqKrUH3GVOqwKRoaS7g7rahzgCdsJoXXbHg4UHhtMIvPieMQRSgtFemHKz9SZ_Jgsg84R69Du4Rd3qnWpekJV6QVjGMtheZF7sbceNPDLwXsG1IpJEebZBBIrPlT_vfx6udrnLgelxmx4V1gZG7HyIvpPUZZB900G-OUgi36dPqqIqqVNh5S_21eZLOSBdx13M)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxc7eOg3qeh3L8x8fHNKB4e9AJO5k5SRyoyyI4FP6vZrov0-9QhxOECieVBdgkuJraLxR_u199dKAi4w0HXH-MesUkOhIRT9im3IqvHmkDZOb9dIRZIUNUz1NRmGe0jTtTyMETgbOx86XI1LR50Z7U7zpzH2LC1Is1P9sxM8UFkTYjdXaRVuD4hZZStXSGejjOf7r_UF4uG2ki)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrwYOMOSxy9SW95gLs7zSAQZEtWxDWfzj1LQJYLJmUwjwz_VjzP-UFcE5-Nel_BOk7VEQRQXa0lU7zRVpk6fDQwMH9AOiw504ynVFwIFb64Rn7GW_jRVByIZBttQfcU31bDq9s534Szwq3OjOxhYhrf1TJggUvq59JTyFqu_lP)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_qBLDR5pR4ZbA37GFrK3ZK3mMhBdGyuJo11U4YTIi-U-74aGdv8eJMmhPgwMpSMhwlx-h4AY9vlRg55TisGAJLwM5Cb9mAyXw4bOKXvDbQ9GbdrUPv8l2T8jG5-ozAcdh-7bDcdTs1wnueL9MJvUAZOBZZOT0_TWaSus-m0aXCQbKnEFDAWBrqtzWqFFNj2MLRNHkIEkYbFHPFg==)
- [mpu.edu.mo](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhHZ3m-JQhbmb64VpGEHp0gqqqE6wFqzq3Zgh5_FevgJRmr9qW5sw787cm1slCzGik7433VRlnNV4eNVBnm1LyVuf8_ahJ5BhYH73t70cgkk-hSVaJZ7MORKQzV4iUFfCH2_plCrtXxzLAdDKIo5ifmU9XM6S3M7mLU5S6NgZAFM63sVesXZVuvBNSZsg0l_qDOfz6Uks-4uCOf--H3pH0mawbag==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEz5TRgNjUYsTt6gxIVBo_F4BUzEgCjGVJdk9bQ_EEmN253Krx-pwe1Z8jBGLRE_4DYn0UtNTmsL5FUUsMoYlxAmheYLfkE-pQ2iCOEblh3F2BxWw5zyMXSiQAxD7h3fbJjR6-5rij33pGC1gasibFgjHxwHLsl1urUe1gP_LjGGhcTAjRgRXkqY8vOdJoDuA0nTK94qv_If8C)
- [xju.edu.cn](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWzEIDRaMzTeuH6yzJ0KUdH71G1--R0Y3MV-SZEEZhFRNSzuYAXx51fZa23ibbkMKBdT2DtW3I5XE22LKsPXD4kGHdNIReaEeNbgYA0FoEnL2WQHUqq0SW9SbOXhaGFNcJhLnAghQLBsdjYhTCi3AmqCoOrUpqukZMOeEDb9oFADuRGIrF2BEHG8uEvTKCelfn2QHIIXAA5FNOjopdH8ahy1H31M7bowr4zRxTABVVctuKpBjHLTCuGA==)
- [d-nb.info](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuq4VTyVtFYtpRXKoHUVP3nS-caZzUleXuF-75tVwUzbslXdmhi4SkmCG171EsYspXu9NAhPTnlXdWHEB0Mmt-Rk7a5_g0yHFZYWbZFvpSj9BBpnmc)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzTgyyWwwwEAAUKR_lKdTCtA16ncb_xc6CtRqyqMm8JSo3bSGTyAI0DliUr5-eJQ43WBSheE6QYuCDt7Dv5zqbv_fSuZWcDO3SgFz81RtrIa03at8OsIJncSCG660ljnySOnu6nsvILsDLVg==)
- [choderalab.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH072bTO-_hdFvlUjUQyR74MWoTlb19BQMZvSHfsRaf-K87xJNaviuoVYaZFUdsiaWxV062MJPS5LDsF7dk3dJZheAr1svDzsYwRFJfuntv2Jv6mgxoHXRD0x0GOvlF0CS1gjDfIdvQwDEV4PFEIEb2bJBA028WzOW3CQ==)
- [lareferencia.info](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEslCdrdQys_bM94U5jV8Nr_GzhBESttW_oTO1bwWioOWDC5u-WizspvFciQYV08Ek_QZPfm9TcCd2Q-dxB8--5jM7znVsM2UV5FTQjbCovnLbomC0MDC0D1Ou6CSKwnOe1tqVehKDn9g8yPjSFa7m9Qd7L-vWzCvkKLM9wOqoK2K8=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8EwxlsVe0ZgREeDCdxvCoq-DgzOyr9wzF627OL7jUniPdBAAIJxXmxJm3deUEp1f1E-C0mxM4OcD_SYT8r3SPbM6LVMUj7qPYyWnd_OjbLZmVZgbZfVtPi4ag0AB27wTSpdFtPFJ6MN4L)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3cedR9d6KOeapqVW5BB3tuAucHvZ2Jsv40a31OESLrod0ALxeqxNa0RQAGE_XsYph5QhhP5xW0uHnty87GzDpQt_BbJyclI14K8ARf4PP9ZhLvXszcENGXQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH2OanogZpN2Kyj4nYbRo0dVZApSL7yLf8rd1eAXpSL2bA7nbseQ0JT1Am8PUi6dkRuwKBcfGnThUmo39joaYlGmgmR7oHebOcNBvXYyJCwatjtHqdMD879)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFysF-yzB8jHkxjQ4bun7FQZMGsh5aZ4T1aKFGbYi5tZlBEDG1hyQmK45Hrt0kX8hqFIN9c3LVT5nF-0K48PNwVQ5Nt4eyphX2d6lzcxweN4rqwCx1p3E2Jajs4_I79f839q0XO-9HJ9x32iEM23zt_cPI=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG2p8FSDEX7RaNAV4vezTOsQI0jg55vgLt1n4GfACcWF9JMtze6edQlktGVZQeiTXP2HWtD0RqxgGK9HyKOflUljAovXFJktzZNV5ZzCRU0coPtDxMs74mMfwKRvr9JZIoZjCFQu_L5zCN4lv8_ncJtH0KbBUJfw0SnSMIwKpNLGaiF2LR4bximVVIGVxf1cYCrTfcyXF_X1WuQd_nq22R_1cCLLHDHmwwjK-Rxc0uPhb9_a-zwCXqoU-KyxH_md3VLuOUFdDKBut2pA5Wm)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGbTN16b6ISWFixCQ7-Db3j6xykIoQiJuz2yNSMfgkQeh_EwcXrL9jkGLwoQDMqRgnU3bxcy3_HdvT3Tc3DtndpWDr4fl-Ty7GmAjYclzttQ86Dr0WIGA==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQu2VhmbBPUCkO5_BMV6ECUW375MEkniWnEk7AHwfC2Y1VRYnc3EAhc_oVrwVXGUQYvaFTFKXvp9ZdqQeedqhkhSimId7dXBqJJ0sbQmQQLAOv06fRN85qDt3nXk4Fewr2dw==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECEp5dBxiAXTfOr2KlbT_gsYFkj655q_AXA7MVtQJF5LHjCozm7JtvXw-GyqkjaTw2Zatwi6Q6slxMwoitQp02xvFnfD5M2ae9iVEWluqpgYu9ZCOlVwRG48oP1JLeOv2RUNSA-ZSOSDG8)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHl3y2eyJ4ilgFGRfkyrvUJnsNFwf8eBsCHk6lNfVN0kg7CZvJz2OF_BRXTz4VLibzLQfVl3D1Xzs28JvagdBeNueAj6hg30uulhkEi_f4PDofdjtnXMsEHW-SilFWfdic-jeL7LoejskHwDaxbS2OmWUYecu1K5a587Lhs9-8i2xjmc4yX60xLYr2Hfk0PiYAiangQRjPO7uCuyQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzjVMPRJKdP21AK1PO-S6C2Jb1c4DWJ9FsKB2RiGkcDGjo1Gd3kxAIO3YWDkQ5ZLYGDZ5Y3JS3ZaCm8NRR76Q4aYUFPwzFDZ5_yns8aq4nreErNJyhig==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdca_SAoljt5XFfJss0EyLYQKBTezEe2cWrmOdD_U6woYouwlS_b8hSylKNv_FC2j9rT-R8qUqeo4N1fhGoTEu6q2WQctHN7cmnEyjhg7tAlSiQ3uSH_KpVWoK2XRt_L-tZ9ailRClRcEnHKJLnTxAcdgCLsgN02_nLntyft-Nwrq0nEtTfxDaX6McRZA3kdhfejqKIuy4)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJUGJkLpEX4AMvEW4oox5fajF4ZlZvpJ-SIOGgWvh2OwidNZtkP52_Ay5fBYoEIWB2gjlad8nP25h3UPvW78TliJTptF_4mGK0o5n14VYoo0O0ypuxbEoqvJErS3k3WABZq8OqZSyg_WaB-5LXRemuPdFJfgLV_H2D_86Nv8yMPqpejQayZtQB1HeQP3VKBvf3vYGm)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHeBXocCpR4lsT5WQ3AU6rOGO1rjH2jvz2kZ2iav51DS7QunH4CZ4CsNuN8uTKjxJrs3oo_p2sLiQyK4e9_1GVIag6Mc3WkqjWTSI6Xv0-nLDASrG6c9XYa97gUdqLsHA==)
- [nccr-marvel.ch](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAd7nI6hYkeQv9ma3zNyyc3puu8mXInvE6SWxaPLUG4QMaPuGXIXArW-RlY31lyWFckITVE-bKS5X16tI4z4aPLr635jrGvdMXFITMf45L7LdL7X43QqH-tltYbCd1yjglXYdyujATD6lvjA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmqvZt_dP20PChLRUWtFz1fpfsi-dlmeVbprlStxlSU8LSYG1uOee5z0CqoS59iJiwkco6j0tR4bELuwUilokhISqqimGdjZRSfzCSRbF44NXzxqo57i95gqUsXmIg)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJXAig2sh69_Gy8K04fsvckUDmXqiostjqq2KlKwkV7Z15h_wMFCVj_0luSFLe7F-llQcPIfxJnubQpt8orZqKoraJWWuq9v1HoPE_6brSchdlDxVqLv74VzePJEzpElXNZf8oCZF_Ow==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFH1rBbC7n8d1ZfAVIy_fid1CtOFMVZdv6uFR80bJGCHHYNmJvAUgDKsAkwVA-7ZXuieoW5tfnR-1IwZ4GuAS1SrSagPAtNcRF9JDGOKq0KbEysAfnSjGIiNj-WPVdg7Q==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkz8MtzpxhZs17Ojf4uWqWuPauLgK9j0UPYIihOjQKHwNNbTLL_x83VtLg0RC4FJOnGaB7tt_3xZzX6HSxrue2meWXZtTLsCukDj35YrFW9M3Tem5srWd5qC0NksypzCQomJxqXFBF7fP56enpD1J_9bqKYqhJRStqFGh7vg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6m6umD7keLm-K5eZpyEZlpYxl7T7s5tQMKVyMJcW8nVLKwtDprbwhZ9OeMaNymKh_AsEUpv0VRuecBUQTZuI4RysLfWBkHxa1nsTq8s5c4tb4HCWVvT97Fj6_oVffHkfJ6oxs12Z7PuVoOXYfEmeLPcJgBPYSZ8DkbB2YH-yWTzh99w==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwJyrcav-_7iWU_aukgM_p0PZgpT3_3CJxEDGQetr8OOd2_zoqE9X3tg2Xh8CRm9nbbk-qNXKoA7H-kStLSFJqk6dd4mQTnkJAlNbCNe4azgZapF0gOyTpmDd5L-ctsijYS_DlFowQbwxwgRL8RBrOHqgGp2YjxEhONflRjk4igBWD5VF5yEQxOqhJ3Yb-Yffk9AGralRV)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFr1nANG49EwG-7o7dwmRSiyM6b5LuCZPgyd0McLK-1YrLm73rbMQ6KzSKnfpV25QxyVjaWOgYQgqEZ8A5-eNhKMzQ_vU9GRUEadit9CpZw6SiWF8HdlZI-S4wOhS7B7Q==)
- [ncl.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGK_6FCFP9I6OSyg28n3eh49HAxZT21RMK2YUTHsU4HCoRFWcxVBXDtFBrK-GiVU_YlKPq10PNhyWwkQaM60YSlAVFw01qW6p0rnzRA-kgv9wYknyTHwA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGctXPylzmy0Yu0wW4Lw30Iuf5ZdA3taXRoqvioz_dAVDOb5BtLxivYQ-MlgxFFydEBKHkUqTAou0o6L1WSoEmFO_SFRyGMH7N3nOyHpUYpu0dFLrJTKZBVyRegBK-QSIqt-qIECnoG4GTxPw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEMfQJR6gSQOYQdfqDCRJBtyXB_aEOLUzZa_xHKY8TZkJCEtwdVcMeywqoJZkDa18Y0Ex-kLglCNWUCPBurG8WaxO8purqf6q1u1toIVH9FkIQ3ET8IMrgaPJCOfsmPmIFTfdA3rWpIIhpeh2Y8kU4Hug==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFnICF8jJThVNnYj4KKmC8opri8Lj533Nfeis0jOiEGQGDBWT_GUGsU9VG7rLv4v4Eb1v4g8Lg7S9aO0_xLb2QOCh53gkOE3ZzV-GSxRJWhupnRO6u4srvgvC6tdF3sKHZIf2y4HKVSeI4vDTEZ9oUsAoPIgIxUXb8kp69IRHgH-Ag5e1afd5mqdiLc53ggXRjeYU6d4zwZ4XqvvHpV4w==)
- [microsoft.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH8NLKYvIWSBXesWPj_6gQXKI0aCLlFRTgWKmzI0YXQHCfMi_-ssA4g6K7XZlKmp85G2S2HyS9ju1QoVB7lrnXOK4KnGKeqATr6ZjG0oUuExADCOKEzVEkbmgq4s_EletIbb97fkAWZyqy-DKg1jfUpeW45eDvToe2lFKeomd9zVH6Q_wv1PSsRzLPlh8OHiF37bxxxSxHkKpjDIVzlQd8ZpQSy2XGbNZzXROY-j_j5sNW2hD6RsgkuWRTHu49kgQOERBnslf9YzUPuvKY0ztFzdSIN7SM4Ar3MPwhCh2kh7YZqM6UOVc2MeBUhRFZBU03iWkYGw-8SXL5-jQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4ryvBaO-aIY0FT7E4YYQQI2zmdkyIYn2t3CDXfel6IGscxbLfGhEkx2l1WZD2HuFEoPT7xw4u5KkTUWypo18ksk1-e2gy8YnH59XhQpXa5Kgdm6HtoGZW9_lkIwyMdBbYstFCBOT-fQ2l19-IHFOGTN7Cf-D_6OdXsd6l6N9ZbMpm7_dpEAaiAao_qJxG3kJhGsh2w2H6NjjuznEra7BRlzHQFgw2EztQGjYU4665Gn7CWopE7cTjr1RaII_I3uFl5VWwUOauazKv77BfiLlp-UbTwKi96RrHVwqwYnMU0WRqZdS6PQaXNFknJQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhw1hLAxs2rZOFD9G8OxdjNDcvOD8rdjiKrPGPcXptOCotYZ_v-c2bI4A5S23dkIrLBbZZ3Vwen0poFG6U4oQLH_AM-oqon7M4j9tzHQkbhkuuHS5g1G_LWCne0SyIcbjzjijdJGY6aFAV0A==)
- [ethz.ch](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEj4y7OpUzuBRORO_WLMfjBri6KJFM6g7QbJEIQoUYSmQuPD0abr55GfKXSyrAInyNHS589H3uUfcfGXCCCCJKniNEkOHI-F3wr80-O_lMkZphGjrk7o-d9dcooep2TqrMqHDvIgFHBVuj_qRfyr2umc8wVX8hNJ-VOHFgwtl5USXw6ybPRq7l-x1hc6lU4Ong2x2auEAI=)
- [ethz.ch](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzEUKvkQb499soLpwdRrOQxpEcAvk42gyQjOO7bGTsD-Hs68URqy-AzoobFXaiONXKVM-rjo6R2L8u6cAjyC6lM051FcM6t5S3lSeMNwuyRQ8nIFV82TxmrEJkbqwUkClI_RnfmDQQnxc4Ue1HzHc_58fNL4hJkq9npuWOUVf-C6GAjJv9-5eS-eJaKiSQu-ohBfQ9iw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVIr1B4BmZURlHLxSuI6iAdi6CLJ1oFU53UVRE2qpBmlxynunIXWeGUStg7wURYbtaxEDAdz7CTW14uHpIAhfZKn3bcO7103jYUpNgMK3ZInOLUuEI6phXnLEiSrDBXvjTFLRNx7jzjzOGoOOD4lkY6gPYFzGZZqCYQODOx9WFaCGrJZAxSyiWPRwpbJiftGcssbV5GSoA)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEUjaH1PXDeR3sjAVZbAuKXxbnPggfO6rPr0MKI642aWrNTc4rq1-ChjKJ80S56Wss5VUIJa2EoIbVUTjyhtGss64uUZGZGyc28_I8n2ajwXBYMT5e1lE312hi39EimHA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6yfSCnDiZAh6l6UCze69qoMEjd5FtGuIWAjR8Q3hxmOHK4SBAZAtPJ5vy4rSn6r5IbJ90Y6gYhdPA5NlreRnj4W9jN0K6bT83Rs0OV2Wsj4G_FKTUkdRwUVlIqhsOKQLs8XyxfkGiJ6rhZQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErgUdSp3d5SQwuWPFrlAn8OK0E8w12ziU3bSHtEyp7vcve1VWepaLo6wkFXwVVrYW1ibiW_3OLez1Ai7G8Wc2N0I8gLgn3KAx-LyVFhaRMwp1SGlc2Va9nicqxGZS64QGwEQEObVM4B4ReK0mr1qj4qI2tts5fkqQjceWHP9_-zxVLHKM1BX3sY2oYP-7X8LfodVRUe4SX6O7g)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEJPhkrYjRbOD_4x0Cbo_WezpFpR9kwb2cAIw6tG1gaK1bG8UFwfKOSfgiEcttfZfs4WXkMNI3DpkVe_pvKAF23EvhBts7II4y2kaHR45LTD_Fr49IvcW68jjrP4Fb)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkZuYuQWPDC_dEMjSswoqdFHCWyiO3OXXTWCywjnubcyGhrJsChZ3k1suoLT4ORVxNRxmCF6fCEY-bV2hXZNn0j7KfXsWJajKdZtGPTf-MFZiNbdLB_FyncLbBqXup7sNc44DzlSJiWC5SrxKzLwaJmFHsj3olsDpvob68wAc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4PcfWV03K8O_LxrdYSzr1VUZLLdKG9wq2y8vtx_cJUfl41zNzE1I_b_uGti103VyFxiIARVW52mEHLc-9ctjMAnHcEg6q2bXbWM6s8iElx5KnN9FDUg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCfYWBBsShUVsdRVrWjZsZEQTiOw1e8EXK5ATKJyFIUNVyE4YSpWO92du_DAP3R_r_mJUjmfHmiPjej2sYazxrNGykdLw8rM5nBcN3yrAPFG0yZ6vZd1HjbQ==)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGGlPMTuAdxH-B3-PbhMuK-eu-RneQ3ozgaxYqm3UbF8aD1Rq10OaoG7wIiyPMIJjKuVtodtU_iKE0pzie4MndwtpHnCpDCTCnvuuTzP-OVRCfilUXHoiWojCuEP8ZfS08DwQu2VQbNW-lG-m6kWUehIXODVrqxMxaBIMEivqnuC_m)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEs-dglp4dVVIvuh4PfPPq5r1ZfTmWw8ouGkwTJNMkyW4BfCzVcJitFuIU94FZx380yI4s-SrOrXlgO8Kn5fLOV_PxcWliP7f-L3qBKXgPrxpIhRj0jhEe13FiDBMkQZdMNW1i8)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFqPO3d8BSt2Hs5dkSmhF43zXw40RXLMZlE0P-RdJb6S41ztOjUczsJpNmjCxSNnW2h8kr0UE80ev4hDl1F-5V1VglPkfyhwnxEHWFgnWshsM_iiZ10ZFn6QJshonM77fHaa77IvYos4GQSy4LRlQ27OryhYrwy00VdpC9Oqt39X70G)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4SkRNo4ct_NLgxZEj5-UumAHBMnB4kWcGWJO9Rbtm_grUVh_kq5SUsH85jKFGnYnvCPPlONckDYfPYsrNN6FrjI-pSKW3tI6H88y-lzXU11yl6_BWIF44F-Q5xIMZ4O5JR2m3tBxADOY=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1Pt1ujAcGkN2EUdul2zBHoRBS4P_0xzY9O9zx7kDZ1XIQvIrh0SElieLSH_KT9_cFpnCykBf6NIQPO-G8gwBhzIPrGrwvqghhoKK3gIDDE7uip1rjtvrAbfgXdTnDkNksqNhndTMJJp0=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHu9Dfs75EsHZsD434pUHvNyodLtM5JR0ij8fhfiHv_PSFe7dV7siTFThfidH-COOTZArODP0H211XusQphFjElg7Gm_9ARsU6w0Mhp9lfIlCyDg6AJtcwy)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYGsk-HE_z313tP2aTdmxJzL0jfCGr9rsV5EDEzdAsEQ6QP4WCesPlSspAtJgNu7J7U3T7O02QfoSJAw1vkVWWrE9T_8ZwgEyuiB19I9JZoyoDGv3lJu-Dcuj1I2dV8f9uzek4JAGs216XOKoh1wA_xQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFC6wJey9NwQd4NJOs5svIThQL6IWJINAi_MlmsZr7hEydLDe6shTSP-8JW-Jz7wAGqXmJ6ow-CFmD1R3k_yakBF0ont1SDNbkWvcTp2YsfFtYNiE-rQw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF20WcF9O6iD6VKaSmfukePmsMKY5ePQvD9yU6qqNISZud3AL16dKyN8TFnKLxj_lBmmR4m5SrxeslbZiLEupCxAQZbEogli1CR14wflIv9qqP665emHuIbGBsDyw9YX_bl2fqQbrwlq0mbpwugbV7nEqIIlSXoMiFryLCu_oJr0nzm7RFwC4QTJkRcjcJtIa44I-UXGSCSV021Og==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGodgRBIlMXzuuy4vY9mBAdpLKxzpQZ1cErWXOOnd1r3pG5ZKeHrnLy5KJBxKmVFgVA7Qm-83UBW318BB278bIGs3p4wdm_Q5rca88IVS2V6bvimh7yXA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG5x1LsdEn4VEX2hPXZ71OUOR4AX6glJQhkpy9j8h34-42uwDf-i3eJD5gRw9JDoy_LUYTSOsXeObhl6C342q955DgVK5UoTB9F2UV9AnKnh3J9usGh6mnr0vILPhq0u2AbLfOQO6w7jg==)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQydQp41hwsKQajZWeAHmfWCIj0wV9uWKiyZ4tqItxXUr7_a6WGSgPoPU7v-cCbv6yiaPZdlwauHpAudoZkT8tAgECHo4tW7EKRh6Zb2DECs2hvJEtkqeLkiG2tAGe8yOxdTxsTUYlTBesZ-0G1-VEO0Q74miCNqMOZd8_ktxRzZELulAczgsRMMXELNMnZY06KWNIGBVIFL-AeTlY6u2ruLh0deCc9L55)
- [oeaw.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEK4Ri94iVwb_hHEu0RTPmZbucZ1X2nqasA5CZIlyeyOK82MRjlAesErT_OWEq7vwsZQHyI1xjaWO1y2xgrn6GwV7YKTfbTdbKeBjbSx9J8otDQJl-pBXBdsXcLliimav9FQapTcph8a7Y59laOc3qX8hi06HtWErjDhHvpYK0apnMAV529ALIliDtTnu1yzhJEDI-QEzd8OqDWyMI2UZI05Ydu0DvWSP0aDQTojr3oc1E5)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4Ia5zdXwQxhjX13qs0Ze0xxDN_mmGmlW_nZ6_6TEmwvR7dspCjVmiUpfogYk8f0e2QwP5GA9ojFU4Irx_dYmGyTh5c_SC2RWK4EHuwGrJuhW7Tb_PzcfIGrnys5dYrt1qW_CbKy63sfwKwyz_qQm4KRL21SCZwIIXNbTI6Y5zssSiRsxFREYBacOiWjp212-mGGr3tSjSzctvPwBmP7Su)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpuTbWj1FlxfPNe8qdq6vuLuB2rIQy3kf1bJGi8GNB_1DkH1H-tdtoV8WAhz-ero58PC83EdGoPEsmCIUIp_TXpQXmRs2FM8UzJpxXt1-CDRy8LBX6o0slvVI1eRZ9Vg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEdkdgL_80Ckhl6Cjm4Wc-GTZWVkxtMa2E24KL8ll7ds2vynIsApWNeL0WKsfyyR87hHlPXedZF5g61-mTHPl76H6EoseCC55ehGDMpSFk6sXIkKfcbAbbV9NUeJ68B-Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGv3qOo7q5yB8BomJ8tZp9zHsKJMIgveifMiV6wPamy-vNpQ1aSd_WHBoLs7Nc6ptGeZc_lRtgTD8APzKabNaFgUTKf4A5n6BSAjkD_m-VZ9sRjSfdgxUcJbHhWc6IU)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBEuNR3XLqAvTzmhhSHOMJyf1KVK7VlXC1Be34lPZI2pkc7rQItZcEq1dMfojqSY_n9ssIlLQF4_-OXIb9wmkyDYzcUwlOxCbzzzS4zFxy3hUBMHhslfyo2bu1fkkDvUGofeV5tauwESySTlWiEpHHHkptak5MCkF0McLLxPTItaxcBoR9RjGi5qFilyJvyiiRrycN07roycWN)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtkVeLhEFuCtTbeiZoShaPn9_t8XjHvYv72KhDVGmBrxHvGk0P8pmfMORxtOGurWTO6dR4MHsLbmyGAQMhdtbLnWEkipgi2JWl10GLROAvV4r1YC-VOA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEc0EccyGJGgty0Ao8zA2Jg00R2hP8SuSmTXR6sC95Vegta5XhY_OhYMlPxuY_4BJ1Hs6bLpVw7VRkLrs1M9XMYIyfP78OeLyCYD_AhowkaMdBYhJyHuDpShS4fzj9IoocbWoVgVu6wiZhVnE36SAv24nY84WP7va2CzrQ-dgUHUnuqQE0Nboo37gJeBWpst4w9LdyGL6ZJOMyUG9u87kG3X9ftmntfDC5uES05Tp7kzfZJrgQ=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGM3szX3cW0qfGRzLQzZ3VLOsjzanVLegZ15S264pTS866NUba4APeTNFicUYdYfYp4toh4sZAlnnHk4M7j8OTUB-E_sBnCK3urbmTD_hzgaz-pp7vMR-s0ATA2f5_OAV6T0UihdYifx19kD2eLUCxqeP7xc0VRoCLwd5UX5TUi1-2mbCO1J2xZQSPX7PRJ25pk5LGnW9ZxJfB0ortjPg==)
- [gromacs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7orDIN0S0oqMpymBoJnG2IGGFNNSy_UTpHjFzAwU4o9UDxrL0vwu3zyrPLKfRNBb-JR2rmFwuHikAmLi5gb2arqGLEqmfJzWJ_j4NXt6wVJX94UbKjLW0R4US6iez50kC5n-ADLI0q9pUynrESdLSBs3A2PL2J04Dd5Lr)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUI2nL0QXUiM8SzrpB7bKm0P-kdiXij82TuaJboZZjDTyLffO_pVyKM_ntAafoMQEHo4NRDXNS2UfTy9-6rEeBlSvh-1fN3TJL8F0hS5_9XV9w6LS37IWH_Q==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0eLW2ZjS_eN-NQ8kArvsFnZtsPm31k5IOpUs228I0211pfLjJWipQXXnt6X6p_M_0emqb7n36JY805CTFk5G8MjaZmw2Eb3mvPss3fKxEv6fPzDGOmjjasLfNNXW8d1hw0wUI012bA7sWOQ==)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEB-tEe-RQreP2joC9QKknu7Nc0ZfBMFRImCU7-XN67UXC2edLKCGd0nx0ddI_j5XzB_bKDD4_pjd1s3vi9bCfLuaN0PUP7uoKqqapvNVauqan4AgfSgJe1Af6CrP1qx5cqIBwsG99AuB6DBFxXsygDU_FGxYWj1qcIFRuA2GUU4ILqVw30B0FO)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH17HklbiUPTstGXvTNuUbg-8iUyQTNSMF0rOREFxpeDsheIeWXSYC1nHfU7-NtgzQWxt_a68PgARNgqW1-pMet6RUUqlgRl4KklHm9XiksXImAK--ddYs3c9qu0rTyhOntjle7DRFVFmWhN67md1-ve7uQrLREezGEB1kJ5dhXkt-Di42z1R6KLkcUK-cITgJYB2oML0OxNnFLP20IaVLqkqoBxu3yhlibTRiIEzDyJKDdvijVVq-I_RRbOOQ=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJQYOjqPF9pXe2L0SEHJgGhqThtiYy112Jnne8NOleC7CvFgig8_QqoqZFvu5-E85DaXQi8IM6StsWugVjsvW0KMD7l3lgUw6waqOcDmK742KCUp1c9nBbMEhPC5n8H5uJlpCvVONJqyiH)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFj3JvunaEiAwyIBEovTOPIPrmViLSPuwlgbRUHmzmSJxTzCOHYYhahywmiuQ_rF1Wvc9hRe2mz-xrsd3sdjo38RmhW3Qa96AEO-b8MUtQpI0A23x0Zd3EP07tY0MKe1WtdEIuIUP39)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyJ9Px8y6Q90mWwnRFvaqPYRdbiDK1j2h6UCSkzH7z-v5FxI1P98Z3A7_0uQWB2BxT7ZvqzjfFXpeAh-UMjDM3mJZDbqYHqFXiC5n2fWhqggXOOhPMDzpIjwP0)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_07eu2jXVSp8dxMTTPQu8le7En7twKt7BmmN6dGIGbJucFcuzx71V5_DknJ2_HuT_wHE5V00Jao4KSJ4gBWLFJwp8uxZq-4MyGx-4WJ_tmM7W3Nk49lGfPA==)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhsjCGLqu-dG-leM_XsJf81DSrXeaMDLGgctIkNQPZ4Hqzj3BX9lCSXO53AZJF4vhYvtEkIAKkRZqSTpj7lTyi4UeH_senTgnS_QfnMSqAM4nRjZau0OlXzQSRWTIOoQWzKlE0CRLEHNOL3lzSOAcAtpcoalPKFgfMtJHIlT67urUcf2a12pwEDKWFbb8HCMswP34sh8W4meIna6bYShK6MUfkBZBIQLvp_3VyMqlc12gm8p4SzQY3TCnxQ8VKh7cHM9_dTyvY)
- [squarespace.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGe-oHEGmgjde5gg07S7Xq22QkYztvsepKSSWyLT3JNV_-sMz4msDz-ycKe13d8oevVmQO4ouyrWNHsaAHRnatF6ntK0AMOmc4M-1WkJSj_Ce8Uu1FWF8KVcbKAP2WWQOZ-2W9Pcyr_aCENtY-HpPLmkngjIWr3JnSJPvU4vDbdW9f4O7fnraUkLviuobfJ5puRY7lgOilm2g8YO0DWvldDs2GSHgK0AhqdCLYichklGtHq4dokzctuGYngcbV_R3LKccqImlE_SsVPFuaLddMgCf4c4VTD7LisL5L9haBcuwmDdHdaOPaMRCqmG8I=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvFwlOHj9pY4Di6pjdHCFqNu3iW59f1pbHEeXHaG3X0Wuk7pYXSfwyCrC7MjMRl6bhyrXfrYK5O_v2f-HDlIOG6KTb-TtPa2sPwGQyzz5TWjuGRovVyk4mze-LAL49yg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHY4_M0qQNQf18odM7j72GRYZXEMinsgwq8mvYFSo1zX7XUZzk9cJBHiy6WA8YmgpEm1gmup4nh_ub-sWgP8OSec7I5NQ8SzoIQZj16jl9tDlu9KKEUg_-7DuWkzxncK-4M4BZtUAGoZdT6OWxpvZlDvDxqVLRJhMZXwhmUxEvc1IAympEdbx9YDzHofcjKgMIVfm4=)
- [biorxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE9tVAHcByZJ4QEITDtfXd3v4a5nU7cvq0HAhbV5i_I3MIGbthspj6zE_Om2nqRdid28GFz_vQzkSPQACQqkbIphEJw_V6DALDyKPlnZlMc-Dy83dwMWp5d5CLHlQZG5xX9m4AQaJN6l7VK4oLn1yQHmU_CoZLn6yCy1Q==)
- [biorxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAI0LtMFc_dAd4AQ-TKu0ZAQd7cT5zMTH7fZ3W7cqZI90FxPKfdIAWugKORPTV8KlhSniz-_t6SxVIx0VimaoL2WOe9TkzgUkC-DdPhtwyz0kXVPwpTPUSSEvpuvE2Rrz4wKJJN8CUGeZafH-2q6-Iug==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH8Fv9aXm2NKGR5iMIg0_tkgrAO_2MskAJ41uo-QjGR4Y_AQ-JexvpujrMT4KZ6HlzPok0ZtZxdxY6d3tTWDkoEsEyqfmn_2c-VWOy87hlYdTaWYWYjx7O8bCIYyQVcA-GD503OP3_uv6Ze)
- [pnas.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcP-QebmexaE0EgKUQprcKbNp12nchjUcdx2MiF_8RN_bW8ZsIv9k-ZoTUvUxpF2h90WTFWTpISIG_dARg6rR4kmKmnZ4yYDt2iuda1qVd-TAOz2KWUAKE4rSDoF00A6dTrSjfef0=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6LBm40ecR97P_nR-6bpNGK9q-4LiowpePyOYrJ6-IrPzFXBY3rshHqe3ovgrlbSp0P0E4fZDk76QvwgYKBISwxiGG0TM_fOb5v69DVX0SwvKyMHDQJESE9kXuZigL5A==)
- [pnas.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGLRsn_Eq_AX2MnyRKnSjIGG8-eBjK5PZdCt98D6Rt6Ff18l-mr-FFi6kfkAjgT4esAOlrE0C1IAMsbgz5CcjSrvMA2FRDdchG_G2EbMOdKbP92Bff1GEKAaHrtQahLRv_H-MeXso=)
- [msu.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNCxS97lmLkFrmRCWRxW-1ufNThb6to19eV_pl59R3XMnXgo-ltmWGJKhFi3cT_NdtAyllfIHfLeod46g6x0LZjGD0dC0BUAioD1Ojxsr6XyRxRj--ukMEjMFtAYdMOr5cLQ64oAwDzUSxrf-UfR0mzg3Ptrm6N-0MY0MB)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHd8C-4C4_5L4vFgnDrALIkBth-ilHk2RFqLeucXDhNyVFcucoNssutvPb7IbG_lF9-pbTYpDhZKvfRIFwcxcZ30JWbJaxmWCrKoB1lvhkbhK8Eex9vcPZ6Xdwh-iyDM3113hkueXUl9-L_CcA-jkeEtP_EbwAdeXxqfrj54fVrsCeOAOK8dVcIzTFT97z6YeYxgKrGjlzAXi7wJ907-99Z2SdULmmVrBEoK5N3GybosOQml8UtnYDFBhpOFSlbHpkCUse6xHSLr83ENuvL91TFu0c-)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE63b6p6OhB6Njh2h0hBKJku2wSlxrv0aAB_SXYli7AKQACNCy8U4RBIJCNIxlEBu8b1pL-m7MRkTQzZCyJH8TKeMsv3Qdh7PV2pwXS-WzHafo0FAiEVj8EdHaOHTiMMvKP8aPU6fUIrr8bhQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHK3Rq9eSiHwJ_cdDgwDXvytcxAuPM3Jp4rYuyvvW3AsHcuEGJV0_EHwuzZfu_SRSb26yqQHCVoXXYM99wLBHVLdoMgAxTa7NOWGIxIV_2t0Mt6SFqye2KuckiAQyOsBQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsi-AXJK4oA5lycTsvh37ncIO-KkZi5if27m-de9eFbuC7zb8rszWv1xg4EniiaCuhioTedS_LjhDUEsn4w4q5djtkjzKup7aZyeA6qkuCRAoZnV7G8eghHgtzMvwF0lN--wmvi7m1Xl4vxQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGPBivyftMq1cbNNX2NcmNcLmCULdLbPnUqJ_7XuTvJ_lAKQBhrasZ2bS5Yv6xnFTG4jYi0C4WsBeHxF5q15CAwwQ0B9GJLTtX78JRZx9iIC4bsjggQC2WvwdR29K7_VOrR8uFJFm3fAoVWbQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGd9fs_LKxkKTXoEqK73ki1NSXBbiFiL8oRlqDrG8B97Yx22KB2Q90hLnO9dbUnlNIfzzent1Fbq3iAgUhzQ_-n46jz3R84KyDIP8KayHQo69xsd-aorB2JbX1JSPv8vA==)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExP7Zg3or3gVPApLWgcCasVFJcYDF1dNfAihq0xyCn55jNNYgsYQyMpi-sN08WXzYyOFf4kAd0JwuR6UjqOrM-tHLfEQMQVeH9Q6_Ns6xzDlP3tegls2L8BIfyDD6gR1YG9pA0PvH24lENa-dKiDtNTvEkPld7)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGY5fQSsRruhQwYWQGK_Z769A1_HMFzNhqEK6TlygSY9NPyRST5fRxuMBtl2TySsjU_Q3HTWiacYKsHfyMa1oNWlbxdccHjU4wAWegEfjTSJObPykAyZHMmJqWZV9KF)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFBUCuuHQPmnbxGLhEys4Mor7d507mHi8LN7WSj71MHQQ5H37QkR1oOJ57ivulpA3cFk3NYYdjR55Om07Nh2AGTkhaItomyihc1kAmpcdiujjBqDWXLsQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFdFFinVmhR-SnCGu0PT0F7m9QeECscZxEkTLtSv-WXeOkAlDxxg6ElJZfTE-g62MGw9AScQg1SCbS8oU1WPKkpyJoxoQkEr01kNq_mewvGqB_Wv7MJYrXe)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFfupkPYWEjyFwjFjr7ZUSR-BGMCW6fjHlw9WJgsM1cBpUaxe88z-1YYHB5L6LYDV5L12ms0Mb4ndX1eUGhASbAnxgLZ57KN1q-LlfiFvcwG_65sLXgYKf7ibJxxd5OrUlTrq2g66-vAME03Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG39dVgSqmIc3yHM1Lg6bqdU1sErnLvJNybCeselskTkPufe4dry8rRAo_dxMIx-78EX7UaIJ2w7a5vtTEeH6VnwwWewwGP2Wcba1gcRnnT4YbGx8CQ_SvxkX8J2tMqtPd3CN24yBd-NQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7NKZUYFYV_TqX6pC3QwHXu-LYGR7mJoEkpVnoCksjzRE5zRVAFogY6F4cM8PzuINt6hP294es_z_Db-iRBaFysmDM3m2_o4XrOBCFkKwyGZ8jybpjfMBMZHM3EUN9sA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFnj57nm0jVymX5DLyK_vNwRsyD68xcn8y53-_4AIW_5BKoOGopYfE1KUw1I1bD9WsfBilG9FX8HzbdHrI6NHF-oV9CP2oxksxkHJARdZpt1SR7aLzXijuUh8nGiE0KhaXzKYhhJZ1iYNWBj1tGeRmgFJNSkMBk2-kz1qTfcsVthLeH9tcePFcHnCsdnEvPHzrtNEoNHa1At-utnQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwsrpFcYYImsisMjNa2LFuVjFlEm4X3QcgtNk-9d3R0ZGFU4th1nhJdYcJzlY6A2fHpBK5sowzdiVUK94tbrKlcH4iuU5wGp3kIWtCRRlkf7uhHcSKr5xTjbQdJr1y9PRGUgmUKdCNHVVs_w==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGv8bIFNGeZTUKKT1-BpB1lsv8gy3Jdv7adexTxkliwJA_AqzJdZrVnsWF0hwSlh4UAGgrSu0dOkCOs5JVpYlVj_f0KAxE-8xDAodscaf1KUprQqoCfb9n8yUlN4_QoWeCkEZsuiCvD)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhk1LYPgPpcjBxhEzDzYYWSzEBYuTA12zIAHwdGqRq4JVpicga1VozVRacCOiSKmrkgpNYEbpUvUkct3XiojvxshKHUWCqRogmJiWvsAgR54SH-QqIU0I0vC0=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGZ2M2eMVqZVsHzq4zN3zGEbVq4W8KTBP9q_z9cCDPKFscXEugCPxbnr5830dGhC8JGmpVtGvqZ7CM6xzvzzx_Hyz0fj1AIDfvwF6qB9t_H3vxSyLLOzr_k-0V4YsaL7EBbn2mMeSSzwjtn)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6Am5o0kaa07RyhkAL5WbDWrO63B_Ho2jkPcCzagsloat1SmMFGWGn309YcD1WIxsqtdHD-MGQLQl9qxf8o4xcvVxK2Kp_JNxv9YEK1ocROVDH4nSFltg22XQ-zVeWdQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExuo-UHWQzEPAa0AZ7P8rp9CFN6J-9MvyDT3NhkuSPtrFMHnyirPtjNeG_7N_VeY1ZT21-E31c6tFLGyQSZoR_fqrs5XcVscSXo8fdptgbDrR5bOxBu3dqRg==)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGizH-P1HKuiEtx3TZD6gJWr890pnR_1Hi02EXPd13QGXd88hXx9PysOxk0J_wFVIQzBbSFBTLZFsc5IvnL4D4CThmrjPS3_Cr6_ofndXJWbvPpZctfOJxx8otL_dYtQzhVEuD1nXBH-ZX27sL4T3QM4qopM7VOITxhNxgDTyLYWo977OFfBZa2xd8jo1VmrrCtVFP77g9eDd0U-ucq9VJr1wOLZNTEfl3h)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFPwcWcpP7JcQokwQ-9jqmzTfdwYpwyTvDVEL172DHsluf3dK2b3A0EEYD-N_aBMzftv3RbgP_wz_LZasvqVMsKURdu8i66WBgpoQHntyvYha3BI_7eR3E8g9PjCW2vGR2FKzlD8VYSE_vhem622KYvYy0jHALMHY-0MlHLnX5WzleaI_7Ea8zn7U2q_szaFg831C4D90nyAehP55c1)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFC0TZk0wza41kBkNL4ImjglUrhl-H3y56NbaixeaLVNRThcTdFhWUUJd73fH4-k2tVBVUR0eqmpIGUqFP_frvE1Y8jYNzHl9GewIkU4TxuvI7rmGsYiQmT68MPkcz8B00MCLBbsO2myQfVbMGlripG663aV42d_3XBGGkuKgegmC933ffRQCOt5gVc7zd0bJC9lVaFiGVWTJIHHgLs)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEk2GYbdhGP7_LuOSmMjLuNOCKAu0Oyaez739LVH7tqopftrjWAZ36vrj28Ui_kUk8ZsI4c5lmrcKqUhTRNvxYhbC3y3vuD4uSblqrRg4BAerH_KHNZo8z6MFwVH4fO7w==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGWEuJzC7eOLaZhRZUI-j_mXB6OqOw-cLqHbEErDRFEAJeX0q1ylBLTZOWpJH0EfJlPDk9OAv9jjbzeUkd7p7vrctSesCyfGKh7HrBk-oCPwTzCGB11vtCanJjru-dmyKIxs4BzW6O1J5txN5KRTxzTFdAT07zImfMdD-Z7N9WwP-5FCqlyiSZSXlYq1l6VtYjAsVasdwNA)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTE4BImBTgMRHU5_F_ROxfUGdaswxn5lRK4nKFMpLEHafjFhuZB9MsyBiZ2WEPQ6UPnH53Of6TqnrIv0DESu6nNA5Tg14bj7SFqnaisYs8cNvV6Sm0L_i3erK7pJFHsQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy_NKMnFSh3-GBbLYpzRFzI0RHQDZC-NOVNfvqGtkYGBFVcnCUyfj6l2_F7UNPw0l-3wlT0NtY4smHo_J0R9kwyl4JCUmPSpn2yZ_gF-gjwEYuhy4GTDfCRQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4rMN-SY_z8VR_hRKq_bGYfpelLiMVK0i7kK8gMgkDiYqi3hQ_KtSJOIzu8QPq0PKieDFx7eatj9U7RWYButuoieWCrPOJIq7YN4Wt85FArw4CNcqb_7tr7nupAYJ7xsHcKJSy2_eQ5QeVg0asOOtCVNQ-_pkBeONFgT25FiMx1uoc5DJgwrADoL916Ihd6LkKiFKXXSSW)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGBVLLXRuL7MKpd5RXKeVpw7XSqBmMOvCIHEb6q5uaehQu7Cge6T4OcTa1zVaaIDTPybaNUS4DIXsaW-6itGK1na7bd4zC-mzoSoyGbaRn__fHO_JpRJKVseg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE56_L0DGuzti7LXVWEB8FakHRgMv6uENaAYLBJhdUU_Okbsp-5R7yk9zEo5T6id3cnhhxc5s3YywxYYG8IjIlxTdncMR3B13VdCkTceIRPycX0YiG8f-mTRtba6Ho7UFPP-z1g57kAQqOE2IZPb5nYxxKf4kafknyh7qjLYN0r9qtSDSM_E0kQI0e11YhSt0xi1b5JvFG_zw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8ji4R_MMb4h2LE3wWzZJP2fK43eY379wM-CLwn3x-GfJCIc0bo9IsFJuxjmS4JWxBZr713YNKmyxiS2gJcmetgxBhaplnMfjgb4qY9WeZEsIGwiIudusGyo2W5sQiZfANc9VGZa8nP6f_pvcZe8mWnXVKxRcU_DEzNsvQ8tcQNDaV)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGWcdIqLL1xHDm_JI6b42FCgOGdxui-ZDaKepPZ3M2sHY-DvJpQQMkpbuhNR3M7jCH5Yhxb0R8TKKiRy2nuXKBDghnGbszcpsefRV8vrlZkuOggf1tjbxgZEWCwHlWgnlG4KohmzIVkNFdaCdcDXxIo_7mxJRNTG3euAcDsiC8iR_cE56gcSfkJPQXSKy0BuZE6VlwNoSHGUnHoSNCuIlja30ezspOgPi6zd6-RykAip0IR2WNGy7MBgllz7cE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNtAzPv-L8g1GfO3ceZAnvIJHWXWy1OhfRDEHE5r2hZDwvgtascnpagvjlYfeMCkueThKLSlrmSxBhhogUD3BdT4VsiJcfzrA3AY0I-84NDUUpM2d_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtHoqgOaXs9FunWZ-Nr1D2fAKxjd0LX9VQDwO2GLXUzc2D55JGykgnNdBvclKIiu3x-0OUzD2AtzYj1fKQsmqbqoX1xF5nPaILMAWiFtW4EW-xU9jQRjuAkhYRvttalA==)
- [bsky.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuCSnpplEh5P8gUiJ-DAEs0ddFMOytEchXI1stj-EfJkcn68X7eHteOoyqRP03xq4bOuNmSumaToUWMq04gAsEM5mcy-MS2ybGANnxQXG3Gt1x8CLCfADZoIHuVSTV9_CnrnTgdSU9zNGdT7qAL24ucunT_leyP6bv2jmJffQ=)
- [themoonlight.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOKTTeMPCuR0BnJtvPgbgkNRhnndFzLLW_-phjjUPkyFa8MzwNbFzs1i4JgT5G8BAI81ElCAyHOvF9i-WXteUOX3CGZeOJNyOx8tPdRxGACAuAx5xMF5kDgpfYZYvj5V395zx312Qneye3sSLN3aeZkx_nQRB6lCI8lHwWXNy1UuDrjTSeQ733gqIc70kAomnhQl7cWiH-QKsMAp9MRAYPH9OFB9rLi0L9iqSLDTjfyo83cGDIeriEEA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYo3_Xr8yf_5DUhG-iNmrJi4ZN013wSMHLyg-GnE0OF3fS-xaDWdhHCSqJk0i1BuO9MSG6gmGJdpKvlgjK61R6vmPTz1SP9HXxtXaL8T5RtE_FmC0Jlcuy2IwsvFoPmyV1fiGJKA1PQIZnlyWAeWGA33OfWxa7F-zaTTgzw2Hcds8XxAZp8M4M)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuRw87np-If2Bdxj06AtkVm7JHFckE1beq4RmUr4oa006WHYwHmtvhcMCI37G3j_CJPzInm32jWEE0r6G1BnlfodLkOu0yHUhVRyUZRWr2SBMThyNTgvpaNwh6Jo0D29_TwnbOPTv9AdQCU7ysAlPieVprisx8grbB-kVwIqqnngCN9-7hvMlfgxkRL_DFYx5LMfpu0tp9l6T-X1xT)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuBWmqGV6ycz5tBfj46sSaUk7NkpbcRW5zy_GhyryXvZYL3CVVnf-dVxTwOXh_EBH2Ge4lr18QvqgZdKRpXCOdGVWo_6_7gK1LGL8pp1jyf9xD_4tETioZUSSmcEEPoTnOW8Ge3Pmv2Gf74ALsabNHnjsC-J-YGJqAVf_ULzqbQ_Q2eda6qb3peNKUcyiQTfTjsCsGNXtl9YxFXA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFdQrB4sW_oOR18KZEs1rk2PZ73i_1chblXHCDb0ky-E-6_CqiHUlwZjgKxE2wCDCnLdVNMzsXlQepj0lFgiEnNxNbIEPdpZyAq2QPRzAstnp-hXF2t9t2MeEFcQgYKSw==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwyTdTXpcKreVpxEJNtk_6jOLrTJfrZLnR_WNG45B987NqXAOGEbV55qCMv5UEtcwljkHWDErrQdttHE11IW5T6i5tPj4wwy-ubA2lLv895v29wJAkb_hTM-fA)
- [https://www.researchgate.net/publication/385139806_An_evaluation_of_machine_learningmolecular_mechanics_end-state_corrections_with_mechanical_embedding_to_calculate_relative_protein-ligand_binding_free_energies/fulltext/6718718024a01038d00018f6/An-evaluation-of-machine-learning-molecular-mechanics-end-state-corrections-with-mechanical-embedding-to-calculate-relative-protein-ligand-binding-free-energies.pdf?origin=scientificContributions](https://www.researchgate.net/publication/385139806_An_evaluation_of_machine_learningmolecular_mechanics_end-state_corrections_with_mechanical_embedding_to_calculate_relative_protein-ligand_binding_free_energies/fulltext/6718718024a01038d00018f6/An-evaluation-of-machine-learning-molecular-mechanics-end-state-corrections-with-mechanical-embedding-to-calculate-relative-protein-ligand-binding-free-energies.pdf?origin=scientificContributions)
- [https://repositori.upf.edu/bitstreams/f341f51d-95ca-40b7-879a-09710cbfae69/download](https://repositori.upf.edu/bitstreams/f341f51d-95ca-40b7-879a-09710cbfae69/download)
- [https://ouci.dntb.gov.ua/en/?title=%22machine+learning%22&exclude=1367-5931%2C2364-3587&sort=issued-desc&publisher=American+Chemical+Society+%28ACS%29&p=6](https://ouci.dntb.gov.ua/en/?title=%22machine+learning%22&exclude=1367-5931%2C2364-3587&sort=issued-desc&publisher=American+Chemical+Society+%28ACS%29&p=6)
- [https://par.nsf.gov/biblio/10627182/media/xml](https://par.nsf.gov/biblio/10627182/media/xml)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC12903862/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12903862/)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC12805565/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12805565/)
