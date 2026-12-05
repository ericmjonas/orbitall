# Gemini (gemini-4-carbon): search 11, Inherited Quantum-Chemistry Errors and Multi-Fidelity Data Flaws

*Gemini (gemini-4-carbon)'s literature search for area 11 of 13 of [its brainstorm](brainstorm.md), "Inherited Quantum-Chemistry Errors and Multi-Fidelity Data Flaws" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 20 min 51 s (59840 input and 30817 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched peer-reviewed journals, arXiv and ChemRxiv preprints, machine-learning conference proceedings (NeurIPS, ICLR, ICML), model/dataset papers, and technical benchmark blogs from 2019 through December 2026 using queries targeting inherited DFT delocalization error, basis-set incompleteness and basis-set superposition error (BSSE), empirical dispersion (`DFT-D3`/`D4`) oxidation-state artifacts, numerical integration grid and `RIJCOSX` force noise, wrong-state SCF/IRC outliers, multi-fidelity dataset stitching seams, and $\Delta$-learning baseline failures. Literature coverage of this area has matured rapidly in 2025–2026: three-way comparisons (`NNP` vs. `training DFT` vs. `CCSD(T)`/experiment) now routinely separate electronic-structure error from neural-network fitting error in organic crystals, aqueous electrolytes, molecular liquids, and reactions. Furthermore, two additional data-level failure mechanisms not emphasized in our initial brainstorm emerged clearly from 2025–2026 studies: **broken fortuitous error cancellation** when tightening reference QM basis/cutoff convergence, and **inherited semiempirical baseline flaws in explicit $\Delta$-learning** (both SCC non-convergence and inaccurate baseline dipole derivatives), alongside software-specific discrepancies in `RIJCOSX` and `DFT-D3` analytical forces.

## Inherited DFT Delocalization (Self-Interaction) and Functional Errors

- **"The use of machine learning interatomic potentials for the verification of experimental molecular crystal structures"** — Michal Hušák, F. Fňukal, and J. Čejka (2026), *IUCrJ*.
  - **Identifiers:** DOI: `10.1107/S2052252526006949`; URL: `https://doi.org/10.1107/S2052252526006949`.
  - **Claim:** Optimizing experimental organic crystal structures with an `OMC25`-trained MLIP produces spurious intermolecular proton transfers because the model inherits the self-interaction (delocalization) error of its `PBE-D3` training functional. As the authors note: *"Geometry optimization by MLIP cannot give better results than the DFT method used to generate the training model. Unfortunately, the PBE-D3 functional and dispersion correction used for the OMC25 model are known to generate incorrect hydrogen proton transfer... The PBE functional suffers from self-interaction error, which over-stabilizes charged species, and this error is inherited by the MLIP."*
  - **What was tested:** An `OMC25`-trained MLIP optimizing experimental organic molecular crystal structures (excluding disordered, metallic, and >4,000 $\text{Å}^3$ unit-cell crystals) compared against crystallographic geometries and DFT behavior.
  - **Relevance to us:** Solid phase; directly concerns organic and pharmaceutical molecular crystals where acid–base hydrogen bonds sit near the neutral-cocrystal vs. proton-transferred-salt boundary.
  - **Proposed fix:** None implemented in the model itself; flags inherited `PBE-D3` proton transfer as an intrinsic ceiling requiring hybrid-DFT or higher-level crystal training data.
  - **Citation certainty:** checked.

- **"Benchmarking machine learning force fields for geometry optimization of high-energy molecular crystals"** — Musiha Mahfuza Mukta, Osman Goni Ridwan, Romain Perriot, et al. (2026), *RSC Advances*.
  - **Identifiers:** DOI: `10.1039/d6ra08562h`; URL: `https://doi.org/10.1039/d6ra08562h`.
  - **Claim:** Full structural relaxations of over 14,000 nitrogen- and oxygen-rich organic molecular crystals using `MACE`, `MACE-OFF`, and `UMA` (`omc` task) revealed covalent-connectivity and proton-transfer failures; re-relaxing 14 representative failure cases with periodic `PBE-D3` DFT restored connectivity in five cases, *"while six UMA proton-transfer cases also showed proton transfer during DFT relaxation"*. This confirms that a major fraction of `UMA`'s apparent crystal proton-transfer failures are faithfully learned artifacts of the `OMC25` `PBE-D3` reference surface rather than ML interpolation bugs.
  - **What was tested:** Pretrained `MACE`, `MACE-OFF`, and `UMA` (with and without `GAFF` pre-relaxation) on >14,000 organic energetic molecular crystals, audited against periodic `PBE-D3` DFT relaxations on failure cases.
  - **Relevance to us:** Solid phase; directly tests general-purpose organic and universal MLIPs on tightly packed, hydrogen-bonded organicheterocyclic and nitro-containing molecular crystals.
  - **Proposed fix:** Pre-relaxation with `GAFF` reduces out-of-distribution starting clashes, but cannot cure proton transfers present on the underlying `PBE-D3` PES.
  - **Citation certainty:** checked.

- **"DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials"** — Laurence I. Midgley, Chen Lin, J. Harry Moore, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2605.28905`; arXiv: `2605.28905`; URL: `https://arxiv.org/abs/2605.28905`.
  - **Claim:** Standard periodic `DFT-D` methods misrank conformational polymorphs such as `ROY` (5-methyl-2-[(2-nitrophenyl)amino]-3-thiophenecarbonitrile) because delocalization error over-stabilizes planar conjugated conformers, placing the experimentally most stable yellow polymorph (Form Y) several kJ/mol above orange and red forms. By separating intramolecular and intermolecular energies, `CSP-MACE-Å` avoids GGA monomer delocalization error and outperforms `MACE-POLAR-1` and `UMA-OMC` across pharmaceutical crystal structure prediction (CSP) suites.
  - **What was tested:** `CSP-MACE-Å`, `MACE-POLAR-1`, and `UMA-OMC` on 14 `ROY` polymorphs, 19 pharmaceutical compounds (including a salt) from AstraZeneca CSP campaigns, and 28 targets (including salts and cocrystals) from the seven CCDC CSP Blind Tests, compared against `PBE`-Neumann–Perrin, `B86bPBE-XDM`, and experiment.
  - **Relevance to us:** Solid phase; directly targets pharmaceutical polymorph, salt, and cocrystal stability ranking in drug development.
  - **Proposed fix:** Yes — decomposes crystal energy into an intramolecular `MACE-POLAR` potential trained on hybrid-DFT `OMol25` (`ωB97M-V`) plus an `XDM` dispersion term and an intermolecular $\Delta$-ML model trained on 50,000 `B86bPBE-XDM` crystal structures, followed by harmonic free-energy reranking.
  - **Citation certainty:** checked.

- **"FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms"** — Vahe Gharakhanyan, Yi Yang, Luis Barroso-Luque, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2508.02641`; arXiv: `2508.02641`; URL: `https://arxiv.org/abs/2508.02641`.
  - **Claim:** While `UMA` (`omc` task, trained on `OMC25` at the `PBE-D3` level) ranks experimental polymorphs of 28 mostly rigid molecules within 5 kJ/mol per molecule, `PBE-D3` intramolecular conformational errors and quasi-harmonic limitations degrade polymorph free-energy ranking.
  - **What was tested:** `UMA` (`omc` and `omol` tasks) inside the `FastCSP` workflow across 28 organic molecular crystal targets against experimental polymorphs and `PBE-D3` / `ωB97M-V` references.
  - **Relevance to us:** Solid phase; organic and pharmaceutical crystal structure prediction.
  - **Proposed fix:** Yes — introduces an `OMC → OMol` (`ΔUMA`) monomer conformer energy correction that replaces `PBE-D3`-level intramolecular monomer energies with `UMA` `omol` (`ωB97M-V`) hybrid-DFT monomer energies.
  - **Citation certainty:** checked.

- **"A Hybrid Machine Learning Approach for Structure Stability Prediction in Molecular Co-crystal Screenings"** — Simon Wengert, Gábor Csányi, Karsten Reuter, et al. (2022), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.2c00343`; URL: `https://doi.org/10.1021/acs.jctc.2c00343`.
  - **Claim:** Earlier foundational study demonstrating that ML potentials for pharmaceutical co-crystals cannot rely purely on semi-local GGA (`PBE`) reference labels because GGA delocalization error introduces severe geometry and proton-transfer errors in multi-component acid–base crystals, requiring exact-exchange hybrid DFT (`PBE0+MBD`) for the intramolecular degrees of freedom.
  - **What was tested:** Gaussian Approximation Potential $\Delta$-ML models built over a `DFTB+TS` physical baseline on variable-stoichiometry co-crystals of an active pharmaceutical ingredient (API) with diverse co-formers, validated in optimizations and ambient MD against composite `PBE(0)+MBD`.
  - **Relevance to us:** Solid phase; directly addresses API–coformer pharmaceutical co-crystal screening.
  - **Proposed fix:** Yes — trains a $\Delta$-ML correction over `DFTB+TS` targeting a composite `PBE(0)+MBD` reference where intramolecular terms include hybrid `PBE0+MBD` exact exchange.
  - **Citation certainty:** checked.

- **"From Accurate Quantum Chemistry to Converged Thermodynamics for Ion Pairing in Solution"** — Niamh O'Neill, Benjamin X. Shi, William C. Witt, et al. (2026), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.6c20276`; arXiv: `2603.06800`; URL: `https://doi.org/10.1021/jacs.6c20276`.
  - **Claim:** Resolving aqueous $\text{CaCO}_3$ ion-pairing free energies to experimental accuracy with MLIPs *"requires going beyond density functional theory up to the 'gold-standard' coupled cluster theory with single, double, and perturbative triple excitations [CCSD(T)]"*. Crucially, while `CCSD(T)`, `MP2`, `RPA`, and hybrid `revPBE0-D3` MLIPs retain contact ion pairs as $\text{Ca}^{2+}$ hydration increases from 5 to 7 waters, the GGA `revPBE-D3` MLIP predicts a qualitatively different dissociation-first pathway *"possibly arising from delocalization error favoring a more diffuse spread of charge"*.
  - **What was tested:** Hierarchy of MLIPs trained on `revPBE-D3`, `revPBE0-D3`, periodic `MP2`, `RPA`, and $\Delta$-learned `CCSD(T)` for explicitly solvated $\text{Ca}^{2+}$ and $\text{CO}_3^{2-}$ in water using OPES enhanced sampling against experimental association thermodynamics.
  - **Relevance to us:** Liquid phase; directly governs divalent cation ($\text{Ca}^{2+}$) hydration shells and oxyanion salt-bridge/ion-pair thermodynamics in aqueous biology and formulation buffers.
  - **Proposed fix:** Yes — cluster-based $\Delta$-learning elevating periodic DFT/MP2 MLIPs to `CCSD(T)` accuracy.
  - **Citation certainty:** checked.

- **"To Pair or not to Pair? Machine-Learned Explicitly-Correlated Electronic Structure for NaCl in Water"** — Niamh O'Neill, Benjamin X. Shi, Kara D. Fong, et al. (2024), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.4c01030`; URL: `https://doi.org/10.1021/acs.jpclett.4c01030`.
  - **Claim:** Committee NNPs (`C-NNPs`) trained across DFT rungs and correlated wavefunction methods show that standard GGA `revPBE-D3`, despite performing well for pure bulk water, systematically underestimates the first-shell $\text{Na–O}$ radial distribution peak and shifts the $\text{Na}^+\text{Cl}^-$ potential of mean force relative to `MP2`, `RPA`, and `r2SCAN`.
  - **What was tested:** Behler–Parrinello committee NNPs with Coulomb baselines trained at `revPBE-D3`, `revPBE0-D3`, `optB88-vdW`, `r2SCAN`, `MP2`, and `RPA` levels on aqueous $\text{NaCl}$ across concentrations against experimental densities and X-ray/neutron scattering.
  - **Relevance to us:** Liquid phase; physiological $\text{NaCl}$ electrolyte structure and ion pairing in explicit water.
  - **Proposed fix:** Yes — transfer learning from `r2SCAN` to correlated wavefunction (`MP2`/`RPA`) labels.
  - **Citation certainty:** checked.

- **"Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning"** — Justin S. Smith, Benjamin T. Nebgen, Roman Zubatyuk, et al. (2019), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-019-10827-4`; URL: `https://doi.org/10.1038/s41467-019-10827-4`.
  - **Claim:** Counter-evidence and foundational fix: demonstrates that while `ANI-1x` inherits the systematic thermochemical, isomerization, high-energy conformational, and torsional errors of its `ωB97X/6-31G*` DFT training data, retraining a subset of network weights on 500,000 `CCSD(T)*/CBS` energies (`ANI-1ccx`) eliminates those DFT and small-basis errors and even generalizes better to high-energy conformations than `ωB97X/6-31G*` itself.
  - **What was tested:** `ANI-1x`, `ANI-1ccx`, `ωB97X/6-31G*`, and `OPLS3` evaluated against `CCSD(T)*/CBS` and experiment on reaction thermochemistry, isomerization energies, and the Genentech drug-like molecular torsion benchmark (H, C, N, O molecules).
  - **Relevance to us:** Gas phase; organic reaction thermochemistry, isomer stability, and drug-like dihedral scans.
  - **Proposed fix:** Yes — transfer learning from a large DFT dataset (`5M` structures) to a curated active-learned `CCSD(T)*/CBS` dataset (`500k` structures).
  - **Citation certainty:** checked.

- **"AIQM2: organic reaction simulations beyond DFT"** — Yuxinxin Chen and Pavlo O. Dral (2025), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/D5SC02802G`; ChemRxiv: `10.26434/chemrxiv-2024-j8pxp`; URL: `https://doi.org/10.1039/D5SC02802G`.
  - **Claim:** Shows that standard DFT levels widely used in organic reaction modeling and dataset generation (such as `B3LYP-D3/6-31G*`) underestimate organic reaction barriers by ~3 kcal/mol, mispredict reaction minima by ~10 kcal/mol on challenging benchmarks, and suffer from substantial BSSE in compact transition states, whereas `AIQM2` trained to `CCSD(T)*/CBS` stays within ~2 kcal/mol and avoids BSSE via complete-basis-set extrapolation. Also notes a subtle residual data flaw where reference `CCSD(T)*` single-point labels evaluated on `B3LYP-D3/6-31G*` geometries remain slightly suboptimal.
  - **What was tested:** `AIQM2`, `AIQM1`, `ANI-1ccx`, `GFN2-xTB`, and `B3LYP-D3/6-31G*` on organic transition states, reaction barriers, reactive MD trajectories, `GMTKN55` (CHNO subsets), and `Wiggle150` strained drug conformers against `CCSD(T)*/CBS`.
  - **Relevance to us:** Gas and implicit-solvent phases; organic reaction barriers, pericyclic/rearrangement transition states, and strained drug conformers (adenosine, benzylpenicillin, efavirenz).
  - **Proposed fix:** Yes — $\Delta$-learning over `GFN2-xTB*` pre-trained on `ωB97X/def2-TZVPP` (`5M` structures) and transfer-learned to `CCSD(T)*/CBS` (`500k` structures).
  - **Citation certainty:** checked.

## Basis-Set Incompleteness, Missing Diffuse Functions, BSSE, and Broken Error Cancellation

- **"Subtle Energy Corrections Reshape Condensed-Phase Property Predictions from a Machine-Learning Interatomic Potential"** — Haihui Wang, Xinyan Wang, Jiashu Liang, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.06109`; arXiv: `2611.06109`; URL: `https://arxiv.org/abs/2611.06109`.
  - **Claim:** *"Accurate reproduction of electronic-structure labels by machine-learning interatomic potentials does not necessarily ensure reliable condensed-phase properties."* Even at the `OMol25` reference level (`ωB97M-V/def2-TZVPD`), residual basis-set superposition error (BSSE) averages `0.222 meV/atom` (counterpoise `CP` correction) alongside `0.205 meV/atom` missing three-body Axilrod–Teller–Muto (`ATM`) dispersion on `SPICE2` structures; across 39 organic liquids, learning the `CP` BSSE correction alone shifts mean liquid density by `-1.17%`, $\Delta H_{\text{vap}}$ by `-2.79%`, and self-diffusion (11 liquids) by `+17.66%`, while combined `CP + ATM` shifts density by `-11.93%`, $\Delta H_{\text{vap}}$ by `-18.32%`, and self-diffusion by `+230.36%`.
  - **What was tested:** `MACELES-OFF` baseline fine-tuned at `ωB97M-V/def2-TZVPD` versus `CP-only`, `ATM-only`, and `CP + ATM` corrected models across NPT MD simulations of 39 organic molecular liquids (11 with experimental self-diffusion coefficients).
  - **Relevance to us:** Liquid phase; directly affects organic solvent densities, vaporization enthalpies, and transport/diffusion in drug discovery simulations using `OMol25`-era `def2-TZVPD` labels.
  - **Proposed fix:** Yes — freezes the baseline MLIP and trains a dedicated auxiliary branch on counterpoise (`CP`) energy and force corrections while adding an analytical `D4`-parametrized three-body `ATM` term at MD inference.
  - **Citation certainty:** checked.

- **"More Converged, Less Accurate? Reassessing Standard Choices for Ab Initio Water Using Machine Learning Potentials"** — Hubert Beck and Ondrej Marsalek (2026), *The Journal of Physical Chemistry B*.
  - **Identifiers:** DOI: `10.1021/acs.jpcb.6c02917`; arXiv: `2603.20451`; URL: `https://doi.org/10.1021/acs.jpcb.6c02917`.
  - **Claim:** Exposes a major **broken error-cancellation trap** in aqueous MLIPs: *"When we compare a popular, computationally pragmatic revPBE0-D3 setup against a highly converged one, our results reveal that its widely reported experimental agreement degrades."* Standard `revPBE0-D3` water MLIPs (`TZV2P` basis, `400 Ry` cutoff, `cpFIT3` ADMM) only matched experiment because incomplete-basis/cutoff errors cancelled functional errors; furthermore, `MP2` with a commonly used triple-$\zeta$ basis performs poorly for liquid water due to basis-set incompleteness, whereas tightly converged `ωB97X-rV` improves agreement with experiment.
  - **What was tested:** Classical and path-integral MD driven by MLIPs trained on pragmatic vs. tightly converged `revPBE0-D3`, `ωB97X-rV`, and triple-$\zeta$ `MP2` electronic-structure data for liquid water and ice against experiment.
  - **Relevance to us:** Liquid and solid (ice) phases; aqueous solvent modeling fundamental to biomolecular and solution-phase chemistry.
  - **Proposed fix:** Yes — enforce tightly converged basis sets and cutoffs in reference QM labels and pair them with range-separated hybrid nonlocal functionals (`ωB97X-rV`) rather than relying on `TZV2P`/`400 Ry` error cancellation.
  - **Citation certainty:** checked.

- **"How reproducible are first-principles simulations of liquid water?"** — Niamh O'Neill, Benjamin X. Shi, William J. Baldwin, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2605.28798`; arXiv: `2605.28798`; URL: `https://arxiv.org/abs/2605.28798`.
  - **Claim:** Previous ab initio and MLIP studies of liquid water nominally using the same `revPBE-D3` functional disagreed by **>20% in self-diffusion coefficient and 10% in bulk density**. Training long-range `MACE` potentials across six QM codes reveals that *"most previous results overestimate the density and underestimate the diffusion coefficient of revPBE-D3 water due to basis set incompleteness and pseudopotential inconsistencies"* (e.g., standard `TZV2P-GTH`, `def2-TZVPD`, `520 eV` PAW, and mismatched `GTH-PBE` pseudopotentials), converging across all six codes to $0.930 \pm 0.017\text{ g cm}^{-3}$ and $(2.75 \pm 0.15)\times 10^{-5}\text{ cm}^2\text{ s}^{-1}$ once quadruple-$\zeta$/hard-PAW settings (`def2-QZVPPD`, `aug-ccGRB-Q`, `3000 eV`) are used.
  - **What was tested:** Long-range `MACE` MLIPs trained on standard vs. tightly converged `revPBE-D3` labels generated with `CP2K`, `VASP`, `PySCF`, `FHI-aims`, `Quantum ESPRESSO`, and `CASTEP` in periodic NPT/NVT water MD.
  - **Relevance to us:** Liquid phase; establishes that even `def2-TZVPD` and `TZV2P` basis-set incompleteness noticeably densifies and slows hydrogen-bonded liquids.
  - **Proposed fix:** Yes — quadruple-$\zeta$ diffuse basis sets (`def2-QZVPPD` / `aug-ccGRB-Q`), functional-consistent hard pseudopotentials, and high plane-wave cutoffs.
  - **Citation certainty:** checked.

- **"QDπ: A Quantum Deep Potential Interaction Model for Drug Discovery"** — Jinzhe Zeng, Yujun Tao, Timothy J. Giese, et al. (2023), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.2c01172`; URL: `https://doi.org/10.1021/acs.jctc.2c01172`.
  - **Claim:** Explicitly identifies in its limitations analysis that training on `ANI-1x`'s `ωB97X/6-31G*` level of theory *"is not ideal for all molecular properties, including ionization energies and in some cases proton affinities of anions that may be sensitive to inclusion of diffuse basis functions"*, with follow-up benchmarking showing elevated errors (0.89–1.25 kcal/mol) on marginally bound gas-phase primary alkoxides such as ethoxide ($\text{EtO}^-$) and deprotonated/protonated nucleobases.
  - **What was tested:** `QDπ-v1.0` (`DFTB3/3OB` + `DeepPot-SE`), `ANI-1x`, `ANI-2x`, `AIQM1`, and semiempirical methods on drug-like conformers, tautomers, protonation states, nucleic-acid base pairs, and ribozyme acid/base model reactions.
  - **Relevance to us:** Gas and QM/MM condensed phases; drug discovery tautomers, $\text{p}K_a$/protonation states, alkoxide anions, and RNA/enzyme catalysis.
  - **Proposed fix:** Recommends rebuilding reference datasets with triple-$\zeta$ diffuse basis sets (`ωB97M-D3(BJ)/def2-TZVPPD`, subsequently carried out in `QDπ` v2 / dataset).
  - **Citation certainty:** checked.

- **"The QDπ dataset, training data for drug-like molecules and biopolymer fragments and their interactions"** — Jinzhe Zeng, Timothy J. Giese, Andreas W. Götz, et al. (2025), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-025-04972-3`; URL: `https://doi.org/10.1038/s41597-025-04972-3`.
  - **Claim:** Quantifies the reference error baked into `ANI-1x` and `ANI-2x` (`ωB97X/6-31G*`), noting that `ωB97X/6-31G*` produces *"atomic forces that differed from ωB97M-D3(BJ)/def2-TZVPPD – one of the most accurate and robust density functional methods in the extensive GMTKN55 benchmark database comparisons – by more than 2 kcal/mol/Å in mean squared error"*.
  - **What was tested:** Direct technical validation comparing `ωB97X/6-31G*` against `ωB97M-D3(BJ)/def2-TZVPPD` across drug-like molecules and biopolymer fragments spanning 13 elements (1.6M structures).
  - **Relevance to us:** Gas and cluster phases; drug-like ligands, charged protomers, and protein/nucleic-acid fragments.
  - **Proposed fix:** Yes — replaces `ωB97X/6-31G*` with 1.6 million structures labeled at `ωB97M-D3(BJ)/def2-TZVPPD`.
  - **Citation certainty:** checked.

- **"Extending AIMNet2 to Macrocyclic Peptides through Data-Efficient Continual Training"** — Runtian Gao, Roman Zubatyuk, and Olexandr Isayev (2026), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.6c06253`; URL: `https://doi.org/10.1021/acs.jpca.6c06253`.
  - **Claim:** Highlights a subtle basis-set discrepancy between leading organic foundation models: `AIMNet2` is trained at `ωB97M-D3(BJ)/def2-TZVPP` (without diffuse functions), whereas `MACE-OFF23` uses `SPICE`'s `def2-TZVPPD` (with diffuse functions); for intramolecularly hydrogen-bonded conformers of drug-like molecules and macrocyclic peptides, omitting diffuse functions in `def2-TZVPP` *"can shift relative energies by 0.3 to 0.8 kcal mol⁻¹"*.
  - **What was tested:** `AIMNet2` (`B97-3c` and `ωB97M-D3`), `AIMNet2-macro`, `ANI-2x`, `MACE-OFF23` (S/M/L), and `GFN2-xTB` on `MPCONF196` (`CCSD(T)`-quality macrocycle conformers), `CREMP` macrocyclic peptides, and cyclosporine A MD.
  - **Relevance to us:** Gas and solution phases; chameleonic macrocyclic peptides and intramolecularly H-bonded beyond-Rule-of-5 therapeutics.
  - **Proposed fix:** Continual training on <25,000 macrocycle conformers cuts `AIMNet2-macro` conformational energy RMSE by 25–27% against its own DFT, though diffuse-function differences remain inherent to the `def2-TZVPP` reference choice.
  - **Citation certainty:** checked.

## Oxidation-State and Charge Blindness in Empirical Dispersion (DFT-D3/D4)

- **"Modeling Intermolecular Interactions with Exchange-Hole Dipole Moment Dispersion Corrections to Neural Network Potentials"** — Nguyen Thien Phuc Tu, Siri Williamson, Erin R. Johnson, et al. (2024), *The Journal of Physical Chemistry B*.
  - **Identifiers:** DOI: `10.1021/acs.jpcb.4c02882`; URL: `https://doi.org/10.1021/acs.jpcb.4c02882`.
  - **Claim:** Analyzes why empirical `D2–D4` dispersion models paired with NNPs (such as `D3` in `PhysNet` and `AIMNet2`) struggle when atomic charge or oxidation state varies: coordination-number-only `D3` ignores electronic charge altogether, and empirical `D2–D4` parametrizations *"have a limited capability to predict the effect of the chemical environment on the dispersion coefficients, and hence on the interaction strength. This is most important for metals, as well as for main-group elements like heavier pnictogens"*.
  - **What was tested:** `ANIPBE0-MLXDM` and `MLXDM`-augmented NNPs evaluated against `D3`-augmented NNPs and ab initio references on intermolecular dimers and crystals.
  - **Relevance to us:** Gas, liquid, and solid phases; metal ions, variable-oxidation-state sulfur/phosphorus/pnictogen motifs, and non-covalent complexes.
  - **Proposed fix:** Yes — `MLXDM`, where neural networks predict environment- and charge-sensitive atomic multipole moments and polarizabilities to compute state-dependent $C_6, C_8, C_{10}$ dispersion coefficients.
  - **Citation certainty:** checked.

- **"Accurate Simulations of Water and Aqueous Solutions through Fine-Tuned Dispersion-Corrected Density Functional Theory and Machine-Learning Interatomic Potentials"** — Alfonso Ferretti, Giacomo Melani, Luca Benedetti, et al. (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c02079`; URL: `https://doi.org/10.1021/acs.jcim.5c02079`.
  - **Claim:** Standard `DFT-D3` and even unoptimized charge-dependent `DFT-D4` exhibit systematic interaction-energy errors relative to coupled-cluster (`CCSD(T)`) for hydrated divalent metal cations ($\text{Mg}^{2+}$–water) and neutral water clusters (`WATER27` MAE/mol of `0.21` and `0.20 kcal/mol` vs. `0.11 kcal/mol` after re-optimization), degrading the second hydration shell $\text{Mg–O}$ peak and solution density in `MACE` MLIP simulations of aqueous $\text{Mg}^{2+}$.
  - **What was tested:** `MACE` MLIPs trained on `revPBE` with standard `D3`/`D4` vs. coupled-cluster-tuned `D4` (`MLIP-revPBE-DOPT`) and classical force fields on `WATER27`, $\text{Mg}^{2+}$–water clusters, and bulk aqueous $\text{Mg}^{2+}$ solutions.
  - **Relevance to us:** Liquid phase; $\text{Mg}^{2+}$ hydration and second-shell water organization essential to kinases, polymerases, and RNA catalysis.
  - **Proposed fix:** Yes — fine-tunes the `D4` $s_8$ dispersion coefficient against coupled-cluster metal-ion–water interaction energies prior to generating the `MACE` training database, recovering an experimental-grade density of $0.99 \pm 0.01\text{ g cm}^{-3}$ and accurate second-shell $\text{Mg–O}$ structure.
  - **Citation certainty:** checked.

- **"MBD-ML: Many-Body Dispersion from Machine Learning for Molecules and Materials"** — Evgeny Moerman, Adil Kabylda, Almaz Khabibrakhmanov, et al. (2026), *PRX Intelligence*.
  - **Identifiers:** DOI: `null`; arXiv: `2602.22086`; URL: `https://arxiv.org/abs/2602.22086`.
  - **Claim:** Benchmarked against nonlocal many-body dispersion (`MBD-NL`) across diverse neutral, ionic, and condensed-phase chemical environments, empirical `D3` and `D4` dispersion models produce `3,066` and `4,025` severe atomic force outliers respectively (versus only `8` atoms for `MBD-ML`) along with broad errors in both dispersion force magnitudes and force directions.
  - **What was tested:** `MBD-ML` (a message-passing network predicting Hirshfeld volume ratios for atomic polarizabilities $\alpha_0$ and $C_6$ coefficients directly from coordinates) compared against `DFT-D3`, `DFT-D4`, and ab initio `MBD-NL` across molecules, ions/cations, supramolecules, and materials.
  - **Relevance to us:** Gas, liquid, and solid phases; dispersion forces in drug–protein binding, ionic species, and organic crystals where `D3`/`D4` tails are commonly bolted onto short-range NNPs.
  - **Proposed fix:** Yes — replaces analytical `D3`/`D4` with `MBD-ML` (and learned polarizability/$C_6$ heads subsequently adopted in `SO3LR Tauri`).
  - **Citation certainty:** checked.

- **"Concentration-Dependent Speciation in ZnCl2 Electrolyte Solutions: Transferability of Machine-Learning Interatomic Potentials and Speciation Sensitivity of EXAFS"** — Junhan Chen, Luke D. Gibson, Nadia N. Intan, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2610.30513`; arXiv: `2610.30513`; URL: `https://arxiv.org/abs/2610.30513`.
  - **Claim:** Mixed / counter-evidence on the common heuristic of turning off `D3` on divalent metal cations: comparing `DeepMD` models trained on `revPBE-D3` with `D3` either included or excluded for $\text{Zn}^{2+}$-containing pairs across dilute to $30\text{ m}$ aqueous $\text{ZnCl}_2$, *"DFT treatment strongly affects coordination free energies and aggregation; excluding Zn-related D3 corrections does not systematically improve EXAFS agreement"*, whereas switching the underlying functional to meta-GGA `SCAN` (`DPMD-SCAN`) yields far superior transferability across concentrations.
  - **What was tested:** Custom `DeepMD` potentials (`revPBE-D3`, `revPBE-wo-D3-on-Zn`, `DPMD-SCAN`), foundation model `MACE-MATPES-r2SCAN`, and classical MD benchmarked against Zn K-edge EXAFS spectra from dilute solution to $30\text{ m}$ $\text{ZnCl}_2$ and mixed $\text{ZnCl}_2/\text{LiCl}$.
  - **Relevance to us:** Liquid phase; directly relevant to $\text{Zn}^{2+}$ coordination and halide/ligand exchange in aqueous media and zinc metalloproteins.
  - **Proposed fix:** Train on meta-GGA `SCAN` / `r2SCAN` rather than attempting ad-hoc pair deletion of `D3` on `revPBE`.
  - **Citation certainty:** checked.

## DFT Numerical Grid Noise, Integral Approximations, and Wrong-State SCF/IRC Outliers

- **"How accurate are DFT forces? Unexpectedly large uncertainties in molecular datasets"** — Domantas Kuryla, Fabian Berger, Gábor Csányi, et al. (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0296997`; arXiv: `2510.19774`; URL: `https://doi.org/10.1063/5.0296997`.
  - **Claim:** Landmark audit demonstrating that major molecular MLIP training sets violate translational invariance (exhibiting significant nonzero net DFT forces) and contain unexpectedly large force-component errors when recomputed with tightly converged DFT (`ORCA 6.0.1`, `DEFGRID3`, `RIJCOSX` disabled) at the *same* nominal level of theory: *"we find significant discrepancies in force components averaging from 1.7 meV/Å in the SPICE dataset to 33.2 meV/Å in the ANI-1x dataset"* (with RMSDs of `4.80 meV/Å` in `AIMNet2`, `1.73 meV/Å` in `SPICE`, and `4.01 meV/Å` in `Transition1x` only after removing severe outliers). The authors trace nonzero net forces in `Transition1x`, `ANI-1x` (large basis), and `AIMNet2` to the `RIJCOSX` integral approximation in older `ORCA 4`/`5` versions (fixed in `ORCA 6.0.1`) plus coarse DFT grids, and further uncover a software discrepancy between `ORCA` and `Psi4`/standalone `DFT-D3` analytical forces.
  - **What was tested:** Reference DFT forces in `SPICE`, `Transition1x`, `ANI-1x`, `ANI-1xbb`, `AIMNet2`, `QCML`, and `OMol25` recomputed against tight `DEFGRID3` non-`RIJCOSX` reference DFT.
  - **Relevance to us:** Gas and cluster phases; directly affects virtually every major organic and drug-discovery MLIP dataset (`ANI-1x`, `Transition1x`, `AIMNet2`, `SPICE`, `OMol25`).
  - **Proposed fix:** Yes — audit net forces ($\sum_i \mathbf{F}_i \approx 0$) as a zero-cost diagnostic, use dense grids (`DEFGRID3`) and `ORCA 6.0.1+` (or disable `RIJCOSX`), and filter outlier frames before MLIP training.
  - **Citation certainty:** checked.

- **"Noise-resilient training of machine learning interatomic potentials"** — Terry C. W. Lam, Niamh O'Neill, Christoph Schran, et al. (2026), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0327092`; arXiv: `2602.08849`; URL: `https://doi.org/10.1063/5.0327092`.
  - **Claim:** *"The accuracy of machine learning interatomic potentials suffers from reference data that contain numerical noise. Often originating from unconverged or inconsistent electronic-structure calculations, this noise is challenging to identify."* Unconverged DFT frames in liquid water training sets distort MLIP-predicted self-diffusion coefficients, while hidden noisy/unphysical labels inside the `SPICE` dataset inflate energy errors of organic foundation models by up to a factor of three.
  - **What was tested:** Standard vs. noise-resilient MLIP training on unconverged DFT liquid-water datasets (evaluating RDFs and diffusion constants) and foundation-model training for organic chemistry on `SPICE`.
  - **Relevance to us:** Liquid and gas/cluster phases; directly demonstrates that silent SCF/numerical outliers already present inside `SPICE` degrade organic foundation potentials and aqueous transport observables.
  - **Proposed fix:** Yes — an unsupervised on-the-fly outlier detection method that tracks the loss distribution via an exponential moving average during a single training run and automatically down-weights high-loss noisy QM labels.
  - **Citation certainty:** checked.

- **"Enhancing the Efficiency and Flexibility of AutoMeKin: Integrating ORCA and Machine-Learning Potentials"** — Omar Rodríguez-López, Emilio Martínez-Núñez, Berta Fernández, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01565`; URL: `https://doi.org/10.1021/acs.jctc.6c01565`.
  - **Claim:** Mixed evidence showing how single-reference QM breakdown contaminates high-energy reactive reference evaluations while smooth foundation models can bridge over isolated SCF failures: along automated reaction-discovery IRCs above $70\text{ kcal mol}^{-1}$, single-point `ωB97M-V/def2-TZVPD` calculations (the exact `OMol25` DFT method) *"show abrupt energetic deviations from the smooth UMA profile, together with SCF convergence problems"* and open-shell spin contamination ($\langle S^2 \rangle = 0.786$).
  - **What was tested:** `UMA`, `MACE-OMOL-0`, and $\Delta$-ML potentials integrated into `AutoMeKin` for automated transition-state and IRC discovery on in-distribution (monoethanolamine) and genuine OOD organic reactions (cyclobutadiene derivatives and `Tz2-HA`) against `ωB97M-V/def2-TZVPD` in `ORCA`.
  - **Relevance to us:** Gas phase; automated organic reaction network and covalent mechanism exploration.
  - **Proposed fix:** Two-stage connectivity/RMSD reaction-matching filters and careful monitoring of $\langle S^2 \rangle$ spin contamination and isolated-atom reference energies when refining MLIP paths with single-reference DFT.
  - **Citation certainty:** checked.

- **"Early Detection and Recovery of SCF Convergence Failures in Automated Quantum Chemistry Workflows via Time-Series Learning"** — Lechen Dong and Fang Liu (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00928`; ChemRxiv: `10.26434/chemrxiv.15001181`; URL: `https://doi.org/10.1021/acs.jctc.6c00928`.
  - **Claim:** Documents that spin-unrestricted SCF non-convergence is a pervasive failure mode in automated high-throughput quantum-chemistry dataset generation—especially for open-shell radicals and doublet anionic organic molecules—leading to dropped or unconverged data points unless actively detected and rescued.
  - **What was tested:** Time-series classifier trained on the first 10 spin-unrestricted SCF iterations of 10,000 molecules and evaluated on 55,000 doublet anionic `QM9` molecules plus 1,200 calculations across six diverse SCF benchmarks.
  - **Relevance to us:** Gas and solution phases; directly affects dataset completeness and label integrity for anionic, radical, and redox-active drug-like molecules.
  - **Proposed fix:** Yes — pairs early-iteration time-series SCF failure prediction with Bayesian-optimized $\alpha/\beta$ level-shift restarts, rescuing 53.9–57.5% of inherently difficult-to-converge molecules.
  - **Citation certainty:** checked.

- **"Are we measuring the right thing? Evaluation practice for machine-learned transition states and reaction barriers"** — Dinesh Kumar Sain (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15009215/v1`; URL: `https://doi.org/10.26434/chemrxiv.15009215/v1`.
  - **Claim:** Synthesizes dataset-curation audits across five organic DFT saddle-point datasets and one catalysis benchmark (`MOBH35`), highlighting that five of six datasets omit intrinsic reaction coordinate (IRC) verification at the final DFT level: in `RGD1` (where IRCs were run at `GFN2-xTB` before `B3LYP-D3/TZVP` TS refinement), DFT-level IRC auditing showed that **73% of the 100 worst-predicted test transition states actually connected a different reaction** (contributing a 1–2 kcal/mol irreducible error floor), while `BH9` required a formal correction to replace reference energies that had converged onto spurious SCF minima (and `MOBH35` `DLPNO-CCSD(T)/CBS` references shifted by `2.41 kcal/mol` RMSD upon revision).
  - **What was tested:** Meta-analysis of label verification, SCF/IRC curation errors, and reference functional errors across five organic transition-state datasets (`Transition1x`, `RGD1`, `BH9`, etc.) and `MOBH35`.
  - **Relevance to us:** Gas phase; organic reaction barrier and transition-state datasets used to train and benchmark reactive MLIP heads (such as `RGD1` in `MACE-MH-1` and `Transition1x` in `Egret-1t`).
  - **Proposed fix:** Proposes an eight-item evaluation checklist requiring final-level IRC verification and explicit separation of reference/curation error from ML model error.
  - **Citation certainty:** checked.

- **"Common Errors in Density-Functional Theory"** — Corin Wagen (2024), *Rowan Scientific Blog* (Blog).
  - **Identifiers:** DOI: `null`; arXiv: `null`; URL: `https://www.rowansci.com/blog/dft-errors`.
  - **Claim:** Technical benchmark blog post demonstrating that modern meta-GGA and `VV10`/B97-family functionals (`ωB97M-V`, `ωB97X-V`, `M06-2X`, and especially `r2SCAN`/`r2SCAN-3c`) perform poorly on legacy pruned DFT integration grids (such as `(50,194)` `SG-1` or `(75,302)`), producing oscillatory potential energy surface ripples and spurious local minima along soft non-covalent coordinates.
  - **What was tested:** Single-coordinate PES scans (illustrated with $\text{Ar–Ar}$ dimer and organic DFT settings) comparing GGA (`B3LYP`, `PBE`) vs. meta-GGA/hybrid (`M06-2X`, `ωB97M-V`, `r2SCAN`) across integration grid densities.
  - **Relevance to us:** Gas and condensed phases; explains why high-throughput `ωB97M-V` and `r2SCAN` training datasets require dense integration grids (such as the `(99,590)` grid later adopted in `OMol25`) to avoid imprinting grid oscillations onto soft torsions and non-bonded contacts.
  - **Proposed fix:** Enforce dense integration grids whenever generating meta-GGA, `VV10`, or `r2SCAN` reference data.
  - **Citation certainty:** checked.

## Multi-Dataset / Multi-Fidelity Stitching Seams and $\Delta$-Learning Baseline Inheritance

- **"Better without U: impact of selective Hubbard U correction on foundational MLIPs"** — Thomas Warford, Fabian L. Thiemann, and Gábor Csányi (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ae6be5`; arXiv: `2601.21056`; URL: `https://doi.org/10.1088/2632-2153/ae6be5`.
  - **Claim:** Foundational MLIPs (`MACE-OMAT`, `MACE-MPA`) trained on databases that selectively apply Hubbard $+U$ corrections only when transition metals coexist with O or F (`MPtrj`, `Alexandria`, `OMat24`) are forced to interpolate across two incompatible electronic-structure Hamiltonians (`PBE` vs. `PBE+U`), creating **unphysical repulsion and severe underbinding between $U$-corrected transition metals (Fe, Mn, Co, Ni, V, Cr, Mo, W) and oxygen- or fluorine-containing species**.
  - **What was tested:** `MACE-OMAT`, `MACE-MPA`, and models trained on `+U`-free datasets (`MatPES`, `MP-ALOE`) on oxygen and fluorine adsorption and metal–oxide interface adhesion energies against consistent DFT.
  - **Relevance to us:** Solid/surface and general chemical mechanism: although demonstrated on metal/oxide slabs, this general multi-Hamiltonian stitching bug directly corrupts universal/cross-domain MLIPs whenever $3d$ bioinorganic or catalytic metals ($\text{Fe, Mn, Co, Ni}$) coordinate oxygenated ligands, water, or fluorinated drugs if an unconditioned `MPtrj`/`OMat24` backbone or head is used.
  - **Proposed fix:** Yes — either exclude Hubbard $+U$ entirely from foundational datasets (as in `MatPES`) or apply a per-$U$-corrected-atom energy shift that aligns `PBE+U` and `PBE` energies on identical geometries rather than targeting solid-state phase diagrams.
  - **Citation certainty:** checked.

- **"Cross Learning between Electronic Structure Theories for Unifying Molecular, Surface, and Inorganic Crystal Foundation Force Fields"** — Ilyes Batatia, Chen Lin, Joseph Hart, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2510.25380`; arXiv: `2510.25380`; URL: `https://arxiv.org/abs/2510.25380`.
  - **Claim:** Demonstrates that unifying molecular, reactive, surface, and crystal databases (`OMol25` at `ωB97M-V`, `SPICE` at `ωB97M-D3(BJ)`, `RGD1` at `B3LYP`, `OC20` at `RPBE`, `OMat24` at `PBE`, and `MatPES` at `r2SCAN`) cannot be done by pooling labels into a single unconditioned output because of *"potentially inconsistent levels of electronic structure theory"* and incompatible isolated-atom reference energies ($E_0$), which otherwise force compromise forces and catastrophic forgetting.
  - **What was tested:** `MACE-MH-1` multi-head foundation model evaluated across `Wiggle150`, `GMTKN55`, `PLF547` protein–ligand fragments, `S30L` host–guest complexes, `X23` organic crystals, `DMC` ice polymorphs, and surface/materials benchmarks.
  - **Relevance to us:** Gas, liquid, and solid phases; directly covers organic conformers (`Wiggle150`), main-group thermochemistry (`GMTKN55`), protein–ligand contacts (`PLF547`), supramolecular complexes (`S30L`), and organic crystals (`X23`).
  - **Proposed fix:** Yes — combines a shared equivariant representation with level-of-theory-specific output heads (`MACE-MH-1`), re-estimated atomic reference energies, and replay fine-tuning.
  - **Citation certainty:** checked.

- **"UMA: A Family of Universal Models for Atoms"** — Brandon M. Wood, Misko Dzamba, Xiang Fu, et al. (2025), *Advances in Neural Information Processing Systems (NeurIPS 2025)*.
  - **Identifiers:** DOI: `10.52202/085713-4310`; arXiv: `2506.23971`; URL: `https://arxiv.org/abs/2506.23971`.
  - **Claim:** Counter-evidence / architectural fix for multi-fidelity stitching: demonstrates across 500 million unique 3D structures compiled from incompatible DFT engines, basis sets, and functionals (`OMol25` `ωB97M-V/def2-TZVPD`, `OMC25` `PBE-D3`, `OMat24` `PBE/PBE+U`, `OC20` `RPBE`, `ODAC23` `PBE-D3`) that conditioning dense Mixture of Linear Experts (`MoLE`) weights on dataset/task metadata prevents cross-functional PES seams and matches or outperforms domain-specialized single-fidelity models.
  - **What was tested:** `UMA` (small and medium, up to 1.4B total / ~50M active parameters) across molecular (`OMol25`), organic crystal (`OMC25`), MOF (`ODAC23`), catalysis (`OC20`), and materials (`OMat24`) benchmarks.
  - **Relevance to us:** Gas, liquid, and solid phases; molecules, biomolecules, electrolytes, MOFs, and organic molecular crystals.
  - **Proposed fix:** Yes — explicit task/fidelity conditioning routed through dense Mixture of Linear Experts (`MoLE`) layers depending only on time-invariant system/dataset metadata (preserving smooth conservative PESs within each task).
  - **Citation certainty:** checked.

- **"Optimizing cross-domain transfer for universal machine learning interatomic potentials"** — Jaesun Kim, Jinmu You, Yutack Park, et al. (2026), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-026-70195-8`; arXiv: `2510.11241`; URL: `https://doi.org/10.1038/s41467-026-70195-8`.
  - **Claim:** Shows that *"most universal MLIPs overfit to narrow datasets or computational protocols, limiting their reliability across chemical and functional domains"* when trained across heterogeneous databases (`OMol25`, `SPICE`, `QCML`, `ODAC23`, `MPtrj`, `MatPES-r2SCAN`, `MAD`) that differ in functionals, basis sets, pseudopotentials, and outlier profiles.
  - **What was tested:** `SevenNet-Omni` ablation and benchmark studies across molecular (`OMol25`, `SPICE`, `QCML`), MOF (`ODAC23`), surface (`OC20`/`OC22`), and crystal (`MPtrj`, `MatPES`, `MAD`) domains.
  - **Relevance to us:** Cross-phase (gas, liquid, solid); directly addresses PES misalignment when transferring universal models between organic molecules (`SPICE`/`OMol25`), metal–organic frameworks (`ODAC23`), and condensed phases.
  - **Proposed fix:** Yes — introduces a small (`0.1%`) Domain-Bridging Set (`DBS`) relabeled consistently to align PES offsets across datasets, paired with selective parameter regularization and strict force/energy outlier filtering.
  - **Citation certainty:** checked.

- **"High-quality, high-information datasets for universal atomistic machine learning"** — Cesare Malosso, Filippo Bigi, Paolo Pegolo, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2603.02089`; arXiv: `2603.02089`; URL: `https://arxiv.org/abs/2603.02089`.
  - **Claim:** Points out that widely used atomistic databases *"are assembled having materials screening as primary goal rather than robust force-field learning, are limited in their scope to a specific class of chemical compounds, and/or employ inconsistent DFT functionals and settings"* (such as mixed pseudopotentials, smearing, and basis sets), which degrades stability in universal MLIPs.
  - **What was tested:** `PET-MAD-1.5` (and `1.6`) trained on `MAD-1.5` (216,803 structures across 102 elements including organic monomers, dimers, trimers, molecular crystals, nanoclusters, surfaces, and solids) computed with a single standardized all-electron `r2SCAN` workflow in `FHI-aims`.
  - **Relevance to us:** Gas, liquid, and solid phases; spans organic molecules, non-covalent dimers/trimers, molecular crystals, and catalytic surfaces without plane-wave vs. Gaussian basis/pseudopotential seams.
  - **Proposed fix:** Yes — single standardized all-electron `r2SCAN` workflow with tight basis sets plus two-stage outlier removal (`>100 eV/Å` force cutoff followed by last-layer prediction rigidity `LLPR` uncertainty filtering).
  - **Citation certainty:** checked.

- **"AIQM3: Targeting Coupled-Cluster Accuracy with Semi-Empirical Speed across Seven Main-Group Elements"** — Yuxinxin Chen, Yi-Fan Hou, Roman Zubatyuk, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01794`; ChemRxiv: `10.26434/chemrxiv-2025-g2dbg`; URL: `https://doi.org/10.1021/acs.jctc.5c01794`.
  - **Claim:** Mixed evidence illustrating both the power and a concrete inheritance flaw of explicit $\Delta$-learning (`GFN2-xTB*` + NN + `D3(BJ)`): while relabeling `ANI-2x` at `CCSD(T)*/CBS` (`ANI-2ccx`) enables coupled-cluster-quality reaction barriers and drug-like dihedral scans across H, C, N, O, F, S, and Cl, *"Despite the accuracy of AIQM3 in energies, its performance on IR spectra is only slightly better than its baseline GFN2-xTB. We owe this to the bad dipole derivatives provided by GFN2-xTB"*.
  - **What was tested:** `AIQM3` evaluated on reaction barriers, `GMTKN55`, drug-like molecule torsion scans, and experimental infrared (IR) spectra across seven main-group elements (H, C, N, O, F, S, Cl).
  - **Relevance to us:** Gas and solution phases; sulfur- and halogen-containing drug-like conformers, reactions, and vibrational/IR characterization.
  - **Proposed fix:** Fixes `ANI-2x`'s DFT errors on energies/forces via transfer + $\Delta$-learning to `ANI-1ccx` + `ANI-2ccx` (`CCSD(T)*/CBS`), while noting that a learned dipole surface is needed to replace `GFN2-xTB` dipole derivatives.
  - **Citation certainty:** checked.

- **"Implicit Delta Learning of High Fidelity Neural Network Potentials"** — Stephan Thaler, Cristian Gabellini, Nikhil Shenoy, et al. (2024), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2412.06064`; arXiv: `2412.06064`; URL: `https://arxiv.org/abs/2412.06064`.
  - **Claim:** Highlights a practical failure mode of explicit $\Delta$-learning with semiempirical baselines (`GFN2-xTB`, `PM6`): in addition to bottlenecking MD inference speed, semiempirical single-point calculations fail to converge on subsets of distorted organic conformers (*"A few molecular structures were systematically removed after multiple rounds of re-calculation without convergence"*), which crashes explicit $\Delta$-ML evaluation whenever an MD trajectory visits such geometries.
  - **What was tested:** Implicit Delta Learning (`IDLe`) co-trained on `PM6`, `GFN2-xTB`, `ωB97X-D`, and `CCSD(T)` labels across organic conformer datasets including boron- and silicon-containing `PubChem` drug-like subsets.
  - **Relevance to us:** Gas and condensed-phase MD; drug-like organic molecules (including B and Si medchem motifs) elevated to `CCSD(T)` accuracy.
  - **Proposed fix:** Yes — `IDLe`, an end-to-end multi-task NNP that uses `PM6`/`GFN2-xTB` labels only as auxiliary training targets (never at inference), matching `100%`-data `CCSD(T)` accuracy using just `2.5%` `CCSD(T)` labels (`40x` data efficiency) with zero runtime SQM convergence risk.
  - **Citation certainty:** checked.

## Not found

- **Isolated small-basis-set (`6-31G*`) $d/f$-polarization geometry distortions in hypervalent $\text{S(IV)/S(VI)}$ and $\text{P(V)}$ drug motifs inside NNPs:** Although `Zeng et al. (2025)` proved that `ωB97X/6-31G*` forces in `ANI-1x`/`ANI-2x` deviate from `ωB97M-D3(BJ)/def2-TZVPPD` by $>2\text{ (kcal mol}^{-1}\text{ Å}^{-1})^2$ MSE, and `Eastman et al. (2024)` reported stochastic bond-breaking instabilities on hypervalent sulfur ligands in `Nutmeg` even *with* `def2-TZVPPD` training data, we found **no paper isolating inherited `6-31G*` $d/f$-polarization incompleteness** (such as sulfonamide nitrogen over-planarization or distorted $\text{O=S=O}$ / $\text{O=P–O}$ valence angles) from neural-network approximation error in `ANI-2x` or other small-basis NNPs.
- **Residual `VV10` numerical grid-rotation anisotropy imprinting as an accuracy floor in `OMol25`-trained models:** While coarse grids with `ωB97M-V` and `r2SCAN` are well documented to create oscillatory PES ripples in DFT (`Wagen, 2024`) and older datasets (`ANI-1x`, `Transition1x`, `AIMNet2`) suffer multi-meV/Å numerical DFT force noise (`Kuryla et al., 2025`), `OMol25` employed a dense `(99,590)` grid in `ORCA 6`, and we found **no published evidence that residual `VV10` grid anisotropy limits torsional or harmonic precision in `UMA`, `eSEN`, or `MACE-POLAR-1`**.

```json
[
  {
    "title": "The use of machine learning interatomic potentials for the verification of experimental molecular crystal structures",
    "authors": [
      "Michal Hušák",
      "F. Fňukal",
      "J. Čejka"
    ],
    "year": 2026,
    "venue": "IUCrJ",
    "doi": "10.1107/S2052252526006949",
    "arxiv": null,
    "url": "https://doi.org/10.1107/S2052252526006949",
    "kind": "journal",
    "failure_modes": [
      "inherited PBE self-interaction error",
      "spurious intermolecular proton transfer in organic crystals"
    ],
    "claim": "Optimizing experimental organic molecular crystals with an OMC25-trained MLIP produces incorrect intermolecular proton transfers because the model inherits PBE-D3 self-interaction error that over-stabilizes charged species.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking machine learning force fields for geometry optimization of high-energy molecular crystals",
    "authors": [
      "Musiha Mahfuza Mukta",
      "Osman Goni Ridwan",
      "Romain Perriot",
      "Qiang Zhu"
    ],
    "year": 2026,
    "venue": "RSC Advances",
    "doi": "10.1039/d6ra08562h",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d6ra08562h",
    "kind": "journal",
    "failure_modes": [
      "inherited PBE-D3 proton transfer in molecular crystals"
    ],
    "claim": "Periodic PBE-D3 re-relaxations of 14 MLIP connectivity-failure crystals showed that six UMA proton-transfer failures also underwent proton transfer in PBE-D3 DFT itself, demonstrating direct inheritance of reference-functional error.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials",
    "authors": [
      "Laurence I. Midgley",
      "Chen Lin",
      "J. Harry Moore",
      "Flaviano Della Pia",
      "Javier Antorán",
      "Sten O. Nilsson Lill",
      "Emma S. E. Eriksson",
      "Felix A. Faber",
      "Lars Tornberg",
      "Anders Broo",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2605.28905",
    "arxiv": "2605.28905",
    "url": "https://arxiv.org/abs/2605.28905",
    "kind": "preprint",
    "failure_modes": [
      "inherited DFT delocalization error in conformational polymorphs"
    ],
    "claim": "Standard periodic DFT-D misranks ROY polymorphs due to intramolecular delocalization error, whereas decomposing intramolecular hybrid-DFT (OMol25) and intermolecular crystal (B86bPBE-XDM) terms in CSP-MACE-Å outperforms MACE-POLAR-1 and UMA-OMC on pharmaceutical CSP.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms",
    "authors": [
      "Vahe Gharakhanyan",
      "Yi Yang",
      "Luis Barroso-Luque",
      "Muhammed Shuaibi",
      "Daniel S. Levine",
      "Kyle Michel",
      "Viachaslau Bernat",
      "Misko Dzamba",
      "Xiang Fu",
      "Meng Gao",
      "Xingyu Liu",
      "Keian Noori",
      "Lafe J. Purvis",
      "Tingling Rao",
      "Brandon M. Wood",
      "Ammar Rizvi",
      "Matt Uyttendaele",
      "Andrew J. Ouderkirk",
      "Chiara Daraio",
      "C. Lawrence Zitnick",
      "Arman Boromand",
      "Noa Marom",
      "Zachary W. Ulissi",
      "Anuroop Sriram"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2508.02641",
    "arxiv": "2508.02641",
    "url": "https://arxiv.org/abs/2508.02641",
    "kind": "preprint",
    "failure_modes": [
      "inherited PBE-D3 intramolecular conformational bias in crystal ranking"
    ],
    "claim": "Limitations of PBE-D3 intramolecular energetics in UMA's OMC task degrade polymorph free-energy ranking unless corrected with an OMC-to-OMol (ωB97M-V) monomer conformer energy shift.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Hybrid Machine Learning Approach for Structure Stability Prediction in Molecular Co-crystal Screenings",
    "authors": [
      "Simon Wengert",
      "Gábor Csányi",
      "Karsten Reuter",
      "Johannes T. Margraf"
    ],
    "year": 2022,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.2c00343",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.2c00343",
    "kind": "journal",
    "failure_modes": [
      "semi-local GGA delocalization error in acid-base pharmaceutical co-crystals"
    ],
    "claim": "Semi-local GGA delocalization error causes severe geometry distortions in multi-component acid-base pharmaceutical co-crystals, requiring Δ-ML potentials trained to composite hybrid PBE(0)+MBD labels over a DFTB+TS baseline.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "From Accurate Quantum Chemistry to Converged Thermodynamics for Ion Pairing in Solution",
    "authors": [
      "Niamh O'Neill",
      "Benjamin X. Shi",
      "William C. Witt",
      "Blake I. Armstrong",
      "Asmita Niyogi",
      "William J. Baldwin",
      "Paolo Raiteri",
      "Christoph Schran",
      "Angelos Michaelides",
      "Julian D. Gale"
    ],
    "year": 2026,
    "venue": "Journal of the American Chemical Society",
    "doi": "10.1021/jacs.6c20276",
    "arxiv": "2603.06800",
    "url": "https://doi.org/10.1021/jacs.6c20276",
    "kind": "journal",
    "failure_modes": [
      "inherited DFT error in aqueous ion pairing",
      "GGA delocalization error altering ion-hydration mechanisms"
    ],
    "claim": "DFT-trained MLIPs fail to quantitatively match experimental aqueous CaCO3 ion-pairing free energies without Δ-learning up to CCSD(T), and revPBE-D3 predicts a qualitatively wrong ion-separation pathway due to delocalization error.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "To Pair or not to Pair? Machine-Learned Explicitly-Correlated Electronic Structure for NaCl in Water",
    "authors": [
      "Niamh O'Neill",
      "Benjamin X. Shi",
      "Kara D. Fong",
      "Angelos Michaelides",
      "Christoph Schran"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.4c01030",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpclett.4c01030",
    "kind": "journal",
    "failure_modes": [
      "inherited GGA functional error in aqueous ion hydration and PMFs"
    ],
    "claim": "Committee NNPs trained on standard GGA revPBE-D3 systematically underestimate the first-shell Na-O radial distribution peak and shift the NaCl ion-pairing PMF compared to correlated wavefunction (MP2 and RPA) NNPs.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning",
    "authors": [
      "Justin S. Smith",
      "Benjamin T. Nebgen",
      "Roman Zubatyuk",
      "Nicholas Lubbers",
      "Christian Devereux",
      "Kipton Barros",
      "Sergei Tretiak",
      "Olexandr Isayev",
      "Adrian E. Roitberg"
    ],
    "year": 2019,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-019-10827-4",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41467-019-10827-4",
    "kind": "journal",
    "failure_modes": [
      "inherited DFT and 6-31G* errors in reaction thermochemistry and drug torsions"
    ],
    "claim": "Transfer learning from ωB97X/6-31G* DFT (ANI-1x) to 500,000 CCSD(T)*/CBS calculations (ANI-1ccx) overcomes inherited DFT and small-basis errors on reaction thermochemistry, isomerization, and drug-like torsions.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "AIQM2: organic reaction simulations beyond DFT",
    "authors": [
      "Yuxinxin Chen",
      "Pavlo O. Dral"
    ],
    "year": 2025,
    "venue": "Chemical Science",
    "doi": "10.1039/D5SC02802G",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D5SC02802G",
    "kind": "journal",
    "failure_modes": [
      "inherited DFT reaction barrier underestimation",
      "6-31G* basis-set superposition error in transition states"
    ],
    "claim": "Common DFT levels such as B3LYP-D3/6-31G* underestimate organic barriers by ~3 kcal/mol, mispredict minima by ~10 kcal/mol, and suffer from transition-state BSSE, whereas Δ-learning to CCSD(T)*/CBS in AIQM2 eliminates BSSE and reaches coupled-cluster accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Subtle Energy Corrections Reshape Condensed-Phase Property Predictions from a Machine-Learning Interatomic Potential",
    "authors": [
      "Haihui Wang",
      "Xinyan Wang",
      "Jiashu Liang",
      "Yuanheng Wang",
      "Chang Han",
      "Wen Yan",
      "Tianze Zheng",
      "Kuang Yu"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2611.06109",
    "arxiv": "2611.06109",
    "url": "https://arxiv.org/abs/2611.06109",
    "kind": "preprint",
    "failure_modes": [
      "residual basis-set superposition error in def2-TZVPD labels",
      "missing three-body dispersion in DFT training labels"
    ],
    "claim": "Even at the OMol25 ωB97M-V/def2-TZVPD level, sub-meV/atom residual BSSE (0.222 meV/atom) and missing three-body dispersion (0.205 meV/atom) shift organic liquid densities by up to -11.93%, vaporization enthalpies by -18.32%, and self-diffusion by +230.36% (with BSSE alone shifting diffusion by +17.66%).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "More Converged, Less Accurate? Reassessing Standard Choices for Ab Initio Water Using Machine Learning Potentials",
    "authors": [
      "Hubert Beck",
      "Ondrej Marsalek"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.6c02917",
    "arxiv": "2603.20451",
    "url": "https://doi.org/10.1021/acs.jpcb.6c02917",
    "kind": "journal",
    "failure_modes": [
      "broken fortuitous error cancellation upon basis-set convergence",
      "triple-zeta MP2 basis-set incompleteness"
    ],
    "claim": "Tightening basis-set and cutoff convergence on the popular revPBE0-D3 water setup degrades its apparent experimental agreement in MLIP simulations, exposing prior reliance on error cancellation, while triple-zeta MP2 MLIPs perform poorly due to incomplete convergence.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "How reproducible are first-principles simulations of liquid water?",
    "authors": [
      "Niamh O'Neill",
      "Benjamin X. Shi",
      "William J. Baldwin",
      "Albert P. Bartók",
      "Chris J. Pickard",
      "Angelos Michaelides",
      "Gábor Csányi",
      "Timothy C. Berkelbach"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2605.28798",
    "arxiv": "2605.28798",
    "url": "https://arxiv.org/abs/2605.28798",
    "kind": "preprint",
    "failure_modes": [
      "basis-set incompleteness in liquid training data",
      "pseudopotential inconsistencies across QM codes"
    ],
    "claim": "Published revPBE-D3 liquid water studies vary by over 20% in diffusion coefficient and 10% in density because standard basis sets (such as TZV2P-GTH, def2-TZVPD, and 520 eV PAW) and inconsistent pseudopotentials systematically overestimate density and underestimate diffusion.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "QDπ: A Quantum Deep Potential Interaction Model for Drug Discovery",
    "authors": [
      "Jinzhe Zeng",
      "Yujun Tao",
      "Timothy J. Giese",
      "Darrin M. York"
    ],
    "year": 2023,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.2c01172",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.2c01172",
    "kind": "journal",
    "failure_modes": [
      "missing diffuse basis functions in 6-31G* for anions and proton affinities"
    ],
    "claim": "Training drug-discovery MLPs on ωB97X/6-31G* (as in ANI-1x and QDπ-v1.0) compromises ionization energies and proton affinities of anions such as primary alkoxides that require diffuse basis functions.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The QDπ dataset, training data for drug-like molecules and biopolymer fragments and their interactions",
    "authors": [
      "Jinzhe Zeng",
      "Timothy J. Giese",
      "Andreas W. Götz",
      "Darrin M. York"
    ],
    "year": 2025,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-025-04972-3",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41597-025-04972-3",
    "kind": "journal",
    "failure_modes": [
      "ωB97X/6-31G* atomic force errors vs triple-zeta diffuse DFT"
    ],
    "claim": "Technical validation shows that the ωB97X/6-31G* method used in ANI-1x and ANI-2x produces atomic forces differing from ωB97M-D3(BJ)/def2-TZVPPD by more than 2 (kcal/mol/Å)^2 in mean squared error.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Extending AIMNet2 to Macrocyclic Peptides through Data-Efficient Continual Training",
    "authors": [
      "Runtian Gao",
      "Roman Zubatyuk",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry A",
    "doi": "10.1021/acs.jpca.6c06253",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpca.6c06253",
    "kind": "journal",
    "failure_modes": [
      "missing diffuse basis functions in def2-TZVPP shifting H-bonded conformer energies"
    ],
    "claim": "Omitting diffuse basis functions in AIMNet2's ωB97M-D3(BJ)/def2-TZVPP reference data relative to MACE-OFF23's def2-TZVPPD shifts relative energies of hydrogen-bonded conformers by 0.3 to 0.8 kcal/mol.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Modeling Intermolecular Interactions with Exchange-Hole Dipole Moment Dispersion Corrections to Neural Network Potentials",
    "authors": [
      "Nguyen Thien Phuc Tu",
      "Siri Williamson",
      "Erin R. Johnson",
      "Christopher N. Rowley"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.4c02882",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpcb.4c02882",
    "kind": "journal",
    "failure_modes": [
      "oxidation-state and charge insensitivity of empirical D3/D4 dispersion in NNPs"
    ],
    "claim": "Empirical D2-D4 dispersion corrections used with NNPs poorly capture changes in dispersion coefficients across varying atomic charges and oxidation states, especially for metals and heavier pnictogens, motivating learned MLXDM multipole/polarizability models.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accurate Simulations of Water and Aqueous Solutions through Fine-Tuned Dispersion-Corrected Density Functional Theory and Machine-Learning Interatomic Potentials",
    "authors": [
      "Alfonso Ferretti",
      "Giacomo Melani",
      "Luca Benedetti",
      "Robert A. Sorodoc",
      "Alessandro Fortunelli",
      "Giuseppe Brancato"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c02079",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c02079",
    "kind": "journal",
    "failure_modes": [
      "D3 and unoptimized D4 metal-cation dispersion errors in aqueous MLIPs"
    ],
    "claim": "Standard DFT-D3 and unoptimized DFT-D4 mispredict Mg2+-water and water-cluster interaction energies relative to coupled cluster, degrading second-shell Mg-O hydration structure and solution density in MACE MLIPs unless D4 parameters are re-tuned to coupled-cluster data.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "MBD-ML: Many-Body Dispersion from Machine Learning for Molecules and Materials",
    "authors": [
      "Evgeny Moerman",
      "Adil Kabylda",
      "Almaz Khabibrakhmanov",
      "Alexandre Tkatchenko"
    ],
    "year": 2026,
    "venue": "PRX Intelligence",
    "doi": null,
    "arxiv": "2602.22086",
    "url": "https://arxiv.org/abs/2602.22086",
    "kind": "journal",
    "failure_modes": [
      "D3 and D4 atomic force outliers and angular deviations"
    ],
    "claim": "Compared against ab initio MBD-NL across diverse neutral and ionic chemical environments, DFT-D3 and DFT-D4 produce 3,066 and 4,025 severe atomic force outliers respectively (versus 8 for MBD-ML) and large angular force errors.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Concentration-Dependent Speciation in ZnCl2 Electrolyte Solutions: Transferability of Machine-Learning Interatomic Potentials and Speciation Sensitivity of EXAFS",
    "authors": [
      "Junhan Chen",
      "Luke D. Gibson",
      "Nadia N. Intan",
      "Darren M. Driscoll",
      "Mahalingam Balasubramanian",
      "John L. Fulton",
      "Gregory K. Schenter",
      "Christopher J. Mundy",
      "Mohammadhasan Dinpajooh"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2610.30513",
    "arxiv": "2610.30513",
    "url": "https://arxiv.org/abs/2610.30513",
    "kind": "preprint",
    "failure_modes": [
      "inherited DFT functional and D3 sensitivity in Zn2+ speciation"
    ],
    "claim": "Across dilute to 30 m aqueous ZnCl2, DFT choice strongly shifts Zn2+ coordination free energies, and simply omitting D3 dispersion on Zn2+ in revPBE DeepMD models fails to systematically improve EXAFS agreement compared to meta-GGA DPMD-SCAN.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "How accurate are DFT forces? Unexpectedly large uncertainties in molecular datasets",
    "authors": [
      "Domantas Kuryla",
      "Fabian Berger",
      "Gábor Csányi",
      "Angelos Michaelides"
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0296997",
    "arxiv": "2510.19774",
    "url": "https://doi.org/10.1063/5.0296997",
    "kind": "journal",
    "failure_modes": [
      "nonzero net DFT forces in MLIP datasets",
      "DFT integration grid and RIJCOSX force noise",
      "inconsistent D3 force implementations"
    ],
    "claim": "Major molecular MLIP datasets (SPICE, Transition1x, ANI-1x, ANI-1xbb, AIMNet2, QCML, OMol25) exhibit nonzero net DFT forces and per-component force errors averaging from 1.7 meV/Å in SPICE to 33.2 meV/Å in ANI-1x due to coarse grids, older ORCA RIJCOSX approximations, and outliers.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Noise-resilient training of machine learning interatomic potentials",
    "authors": [
      "Terry C. W. Lam",
      "Niamh O'Neill",
      "Christoph Schran",
      "Lars L. Schaaf"
    ],
    "year": 2026,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0327092",
    "arxiv": "2602.08849",
    "url": "https://doi.org/10.1063/5.0327092",
    "kind": "journal",
    "failure_modes": [
      "unconverged electronic-structure outliers corrupting MD observables and SPICE models"
    ],
    "claim": "Numerical noise from unconverged or inconsistent QM calculations corrupts MLIP liquid-water diffusion constants and inflates organic foundation-model errors on SPICE, whereas on-the-fly loss down-weighting recovers water observables and cuts SPICE energy errors up to threefold.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Enhancing the Efficiency and Flexibility of AutoMeKin: Integrating ORCA and Machine-Learning Potentials",
    "authors": [
      "Omar Rodríguez-López",
      "Emilio Martínez-Núñez",
      "Berta Fernández",
      "Saulo A. Vázquez"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01565",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01565",
    "kind": "journal",
    "failure_modes": [
      "single-reference DFT SCF jumps and spin contamination on high-energy IRCs"
    ],
    "claim": "Along high-energy (>70 kcal/mol) organic reaction IRCs, single-reference ωB97M-V/def2-TZVPD exhibits abrupt energy jumps, SCF convergence problems, and spin contamination (⟨S^2⟩ = 0.786), whereas UMA produces a smooth profile across the problematic points.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Early Detection and Recovery of SCF Convergence Failures in Automated Quantum Chemistry Workflows via Time-Series Learning",
    "authors": [
      "Lechen Dong",
      "Fang Liu"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00928",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00928",
    "kind": "journal",
    "failure_modes": [
      "open-shell and anionic SCF convergence failures in high-throughput QM data generation"
    ],
    "claim": "Spin-unrestricted SCF non-convergence frequently disrupts automated high-throughput QM data generation for open-shell and doublet anionic organic molecules, though time-series failure detection with Bayesian level-shifting rescues 53.9-57.5% of failing cases.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Are we measuring the right thing? Evaluation practice for machine-learned transition states and reaction barriers",
    "authors": [
      "Dinesh Kumar Sain"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15009215/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15009215/v1",
    "kind": "preprint",
    "failure_modes": [
      "unverified IRC connectivity mismatches in transition-state datasets",
      "spurious SCF minima in reaction barrier benchmarks"
    ],
    "claim": "Omitting final-level DFT IRC verification in organic reaction datasets (such as RGD1, where 73% of the 100 worst-predicted test transition states connected unintended reactions) and converging onto spurious SCF minima (as corrected in BH9) create multi-kcal/mol label-error floors.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Common Errors in Density-Functional Theory",
    "authors": [
      "Corin Wagen"
    ],
    "year": 2024,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/dft-errors",
    "kind": "blog",
    "failure_modes": [
      "DFT integration grid ripples and spurious minima with meta-GGA and VV10 functionals"
    ],
    "claim": "Meta-GGA and VV10/B97 functionals (including ωB97M-V, M06-2X, and r2SCAN) exhibit oscillatory PES ripples and spurious minima along weak-interaction coordinates when evaluated on small pruned integration grids.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Better without U: impact of selective Hubbard U correction on foundational MLIPs",
    "authors": [
      "Thomas Warford",
      "Fabian L. Thiemann",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ae6be5",
    "arxiv": "2601.21056",
    "url": "https://doi.org/10.1088/2632-2153/ae6be5",
    "kind": "journal",
    "failure_modes": [
      "mixed PBE and PBE+U multi-Hamiltonian stitching seams",
      "spurious repulsion between transition metals and O/F species"
    ],
    "claim": "Foundational MLIPs (MACE-OMAT, MACE-MPA) trained on selectively U-corrected databases (MPtrj, Alexandria, OMat24) interpolate across incompatible PBE and PBE+U Hamiltonians, causing severe artificial underbinding between transition metals and O- or F-containing species.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Cross Learning between Electronic Structure Theories for Unifying Molecular, Surface, and Inorganic Crystal Foundation Force Fields",
    "authors": [
      "Ilyes Batatia",
      "Chen Lin",
      "Joseph Hart",
      "Philipp Benner",
      "Lars L. Schaaf",
      "Gábor Csányi"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2510.25380",
    "arxiv": "2510.25380",
    "url": "https://arxiv.org/abs/2510.25380",
    "kind": "preprint",
    "failure_modes": [
      "multi-dataset electronic-structure inconsistency and atomic reference mismatch"
    ],
    "claim": "Combining incompatible molecular, reactive, surface, and crystal DFT datasets (OMol25, SPICE, RGD1, OC20, OMat24, MatPES) requires level-of-theory-specific multi-head outputs (MACE-MH-1), atomic reference re-estimation, and replay fine-tuning to prevent cross-functional compromise errors.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "UMA: A Family of Universal Models for Atoms",
    "authors": [
      "Brandon M. Wood",
      "Misko Dzamba",
      "Xiang Fu",
      "Meng Gao",
      "Muhammed Shuaibi",
      "Luis Barroso-Luque",
      " Kareem Abdelmaqsoud",
      "Vahe Gharakhanyan",
      "John R. Kitchin",
      "Daniel S. Levine",
      "Kyle Michel",
      "Anuroop Sriram",
      "Taco Cohen",
      "Abhishek Das",
      "Ammar Rizvi",
      "Sushmita Sahoo",
      "Zachary W. Ulissi",
      "C. Lawrence Zitnick"
    ],
    "year": 2025,
    "venue": "Advances in Neural Information Processing Systems (NeurIPS 2025)",
    "doi": "10.52202/085713-4310",
    "arxiv": "2506.23971",
    "url": "https://arxiv.org/abs/2506.23971",
    "kind": "conference",
    "failure_modes": [
      "multi-fidelity dataset stitching across molecular, crystal, and catalysis DFT levels"
    ],
    "claim": "Conditioning dense Mixture of Linear Experts (MoLE) layers on dataset/task metadata allows UMA to co-train across 500 million structures from incompatible DFT levels (OMol25, OMC25, OMat24, OC20, ODAC23) without stitching seams while matching or beating single-domain models.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Optimizing cross-domain transfer for universal machine learning interatomic potentials",
    "authors": [
      "Jaesun Kim",
      "Jinmu You",
      "Yutack Park",
      "Sungwoo Kang",
      "Seungwu Han"
    ],
    "year": 2026,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-026-70195-8",
    "arxiv": "2510.11241",
    "url": "https://doi.org/10.1038/s41467-026-70195-8",
    "kind": "journal",
    "failure_modes": [
      "protocol overfitting and PES offset seams across heterogeneous DFT datasets"
    ],
    "claim": "Universal MLIPs overfit to dataset-specific DFT protocols across molecular, MOF, and crystal domains unless aligned with a consistently relabeled Domain-Bridging Set, selective parameter regularization, and outlier filtering as in SevenNet-Omni.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "High-quality, high-information datasets for universal atomistic machine learning",
    "authors": [
      "Cesare Malosso",
      "Filippo Bigi",
      "Paolo Pegolo",
      "Joseph C. A. Prentice",
      "Michele Ceriotti"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2603.02089",
    "arxiv": "2603.02089",
    "url": "https://arxiv.org/abs/2603.02089",
    "kind": "preprint",
    "failure_modes": [
      "inconsistent DFT functionals, pseudopotentials, and outliers in stitched universal datasets"
    ],
    "claim": "Inconsistent DFT functionals, pseudopotentials, and numerical settings across stitched databases degrade universal MLIP stability, whereas a compact 216,803-structure standardized all-electron r2SCAN dataset with uncertainty-based outlier removal (MAD-1.5) enables robust 102-element models.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "AIQM3: Targeting Coupled-Cluster Accuracy with Semi-Empirical Speed across Seven Main-Group Elements",
    "authors": [
      "Yuxinxin Chen",
      "Yi-Fan Hou",
      "Roman Zubatyuk",
      "Olexandr Isayev",
      "Pavlo O. Dral"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01794",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c01794",
    "kind": "journal",
    "failure_modes": [
      "inherited semiempirical dipole-derivative errors in Δ-learned IR intensities"
    ],
    "claim": "While Δ-learning over GFN2-xTB* to CCSD(T)*/CBS in AIQM3 reaches coupled-cluster accuracy for energies, barriers, and drug-like torsions across seven elements, its IR spectral intensities remain scarcely better than GFN2-xTB due to inherited poor baseline dipole derivatives.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Implicit Delta Learning of High Fidelity Neural Network Potentials",
    "authors": [
      "Stephan Thaler",
      "Cristian Gabellini",
      "Nikhil Shenoy",
      "Simon Olsson",
      "Klemens Kößler",
      "Dominique Beaini"
    ],
    "year": 2024,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2412.06064",
    "arxiv": "2412.06064",
    "url": "https://arxiv.org/abs/2412.06064",
    "kind": "preprint",
    "failure_modes": [
      "semiempirical baseline SCC non-convergence in explicit Δ-learning"
    ],
    "claim": "Explicit Δ-learning models inherit runtime self-consistent-charge convergence failures of semiempirical baselines (PM6, GFN2-xTB) on subsets of organic conformers, which Implicit Delta Learning (IDLe) eliminates while achieving 40-fold CCSD(T) data efficiency.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBHo-pAxjZB3hWSsgl2W40Kw3UqopCvyIMFbaz8M2MEICuooy6s_OkGTSVUSJc4DITAw1vOjVPYEtI_LsmIg6RclH2w4kKUs_WT9iiSS9jYDOvc2wanLDyjQSJtKoOj9uq1k3BShP7SOb4Mw7XYF3X8s0kvlnJW-Oy542FhbWeCbAxiQM6NsHOsBJKm4VWAw-iGHklGCOKmY91uz7eKk5xWA==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGesSYt_lzACHs839f1jWMsZg1zbxHuoP2gPQqYhh74p_AZI9mfPbViJ_Ykw5L0j5i11tCpi-P-9PlYn03CtngghHncl1xD7a7ZUSzLOo-hejSjv7hpmKRnDjiKYoaUCRR5J7AIbAPI8r_toV9Hfz4NUL3TPXAksrvD6hVZrrRfemo=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHZHLHRQLtHZjBOrJj-vTIVnMtaDa0xrU1DyIZyEPVYXT-3yeIYf2nOgRUUTsJK6AX-b6jpzOoDWRHt0vSFL0rhbRouDuwEzJODRg-i-qHOh68JpJA80X7g-W-t32H)
- [iucr.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjvXWpyaOtDTnV2l3sO_CXobrLfsdn-09kY4SQPyaQs5g-et7UZkD3ZRV67NJy11DCqeGcMwvDoWMIENEc-CtAz8mWvWy2QrZT_DBIgB75JiQxz8R27kEgYghClQ6u0czgpmn1xMaDZDTc)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQESwpYqCV2Pg8p08TZjYlL5eEybsrbWVNtnAZkJkQO-AMhcm0wKHjvRq7gkCJUcUm1qNbrvX6oVzcHz24JGLOv5wIXzwji-SmnAlczbWX2TKUia3LrtfA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGqrqv3AYpk7G1usTGDDCfMtlD3xBN2NFWOa-42ZR9Q_yARO4UK0qJ4ZE4TjFKQ5mQDhsX9Ef9fBttGrLni7RnX2Hci4_1Dh1kpYUQe-L6g_DJt5iBnA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyPe9-8XGys9L_rf42MG_xwKQcCgI_gmD7iRzyp105315fStaly4i3z2W-x4E-3pngRRj9GOSuREw27yMA3s81XWdUq8LmDbdcJsATm6flNKRj_SkrIV9LC8mosQYMQImeKDehVX7h4_JRlcU3Q7iWNu1qHP00_z1jlqDcyJwiHhuwOVSyrJHjpU-fpiXAu3fKVtFR3EQt9bIBwvptng==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEd9rxBm7hvy-l2fZb80Qv6iZUQ9TP689S1saLj9Ezs_G4u8cAMw5kA37NoEuDJ_fCJZfvZeG_6kJON1C__PBFdArmbQM5NB6UOvRyonrOQBoGVBzGEmvxp8Q==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVwQdUEk2fejYT-FEOmtg68LTZ0cWnl53I33V9o-o1YEkgS9xRHvbNVLajbUUiSNlG2dJMK0v0lCs_VhmrvhBYSXqRPr5PLXMrqhA5VJOisXQ4xMVEcQXH0HrZ-77dbEYVjSqX8m4RY6MHpJy8lDqiFba2OocKveS0jOQEhqYcaWamrHBhS_a-fiXxyM6Qlrwkd0U=)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhin0oWO2sazVvwRin75l_2ad94KgT5W_mYmTTkhsfmol8RLyU7tmAmj43vQ1mK9Srmk9KSVlmnm5evsQTevbejPqWa0L7_opJrCM4r36x5_1MnrNPviG6aUFQyDt2rkFxCHHtsM9EZg7gysja5prplBMT00ElBT0G4NbodAEtGIU5xhicQhLvv-Pe-EjLs8LQyZDhuDtpboRU8nZBkQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZoPoWNj9QUsyvVvcKC6MC83Iejej5GEs3jx4QCJRgB5pStAumrHOIHuRGhkG8onu3vKjevpvgRWgGw_wBd8VAj-A2exUOzp-DSjLVVxCNOiwiaUCOl5gTIV48g-2h)
- [iucr.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1l_0F18LnMDnpspOuO4ZOBIbZFfTwOmZJkUIOyijv-MY5qNkMY5Jhse1lptg3St1sam6dre0XElFa83WvdzAM4kVhKCrOt39rElyaDahK9bvCDY50sV5U5qooH-CE_fHMMsk=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHoofLBmVLtho-5NcO3eAic_4UQSDr-mVIOUE8TN6orZilUfIA1hlYEHCQ8Vb0Kd6ndq4r5P_RB0CflYomMA4txnONU6ADIkwmFyt52scqMqHlHgyNVQHfQdrwI9hDcrm7k_fFkhqM=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE9M_jMunpGFMU0UiSs1wkQWR1yEiXQ0TIbPv_Oz1Ab-_loFo8QYgOvlAJRa4Dkc11gzDT-qvZswYaZ8WBiTU1im9-GSL5HR6dOvBsfESty2Zv9PBfCmUhBcuYWIUZhjD1fzJwSkXkigeseO92mBnMz9jNNp2GUE3WvyHW10RmV4DltiH1W3_NRdCZR6R7dP0jRx1JXZfF2a9kIRQJ-lOnhSQ4=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHlfPv5SDANBveFoa-mqNhImriRVyfNRgtoKmnnLtdqIEUZ0Bndr9Lspw-YUNwAfv468GLgkfHoSyXAzv_-zpdKW39QfNfjochET30jeKLwXSti79l85BxgG0XwjwuSowH7bmo2hb8nAUTYAD4yegCnyRk9_-NaKjyDLXBfFADwThsuikbzfNfXj0uV3cAx3IVkP8pW2PlwgB78SxESbuTNTl_5)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEMhynwBNy0cPeVW5MpwiXywdSQdNU_ucKRxYq3Gl4HcN65_pztKpXhXhiv7Qqpdz4ZDcbarjC-MQQMUEaXMKDNdGdeHgR7SDelaVpELju7suNgwr-PPGJUdBvVj6TwAYkOZWqU9m6clscsCQx0OhxiReazmO5ATyomIgK7ijnlXsj6chVLB8qZ3iDBOwrYdFVXUTQ3XzJNyu41sxx_MD2a-zeDQcbkVZWF4qW7M-DaQPheuALAS2o-XRMTORk=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHXJcc7TTOlDQM7AfP-jpyFRToS53akBQ11GxCFpTkPFb3y4x0vkMzpPKrNRL5JW6xQxXJmSltjmR_BBVd9GDWQVeiMx5AgjHvjL0tVAtbiIZxSJ2eDDQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHL9ElX8RQebZgvvAOx5zEQpaRsAAYMcBA8f4PjPWYwWO1o06Di1aIZ-ydmPZCTEF6AWoXof33LMv2Xdo5Gwhkbui-JQ7TdVkFUggSWVn6hkxyQVI4jPNnlDA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMrPbMkQnxP_TXPGNdWenjv5NyH0yq36HqxBglg1HSgJZFNrzPVkRR__Cye9n3VS3zKYn88gI0ywqXa8jqs5APRcWkgPd5ksfmYtrV4S1Z-6pEK9sfQkd9cFD8vdkRNGNhdXwkLg8QTtC9QhzKe2DNkL0wCL0ueJA8ryabw3fjLp0Fxck_Ty18h0KoeZ-_dkVSUkc7iCF8gtY_036cYUFCk8Zcon2_zCLZK2q5Jo_MQdj883T5I5fjS6ErrdfYfeDiKTQ=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF564t4ZOAMQ5RC_S7SNDKAgAwhCsTUImqnVho2J4LCLCg90ajPdFQ6qz26myq3SkhK2unaBHhGB4Nh6jG7-oE6xMdoKnB2rI8cAWlVaYXMRtZIUadvARW2)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEA-bgeQ4ZT7Mmvtp6oIW7Frkb01Y7fBH-gXrw8NgZibwfJs1XarGcvfzwE1eP9eBJDj2Zt47_Cdzbq2_W0dk3bGa5CxB1ZZnxBpuxcAUEiqzP4HQ-nt6uvhv_F3yqnWBdRHgItkEVjgmuns3CmC7M-8Qwo0yq5FGu4hSW0K3et3p2hBatbZ9hSvg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWlRbd1daY90R7VxfMv54gu4wTy7TMjMffqJ5J6wPRot2TtxqUmdJ2SeVy9NXhjoYaBtBlTHT_7gBuKS7W26fORteAyzp_TAesxOT3ee59m8XL34QlsA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEEwOC7UabHXXoIvAKaBMjd_Bs3Pizp9YhQykDKN_XK9NlS0rvDbtmH2k-EsW0nHZvz7N1I5WTTJrc_nGGPeLlnsBmDQsKLzjFjIOTaAMDsOcw2ef7N0IoNnw==)
- [noamarom.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVRdmJcJ-R-IXDIvNUq5_FBqE_JbzqMu17g_v0KeA_UJi_cQW7qL69FhixVbvFVd_OlPoAH_N9eolVIOu2Elftyy08cQqwawkCkBb22doM1BsUoWLoywloAw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRqnl2ovcVU7BddDbjiHsqd4iyumvtOeXjm70Yt-l4wZfVtAPBNMgthoy5wAFPj5FHUAZkqipXBW3F0NPHW0eDG0LohK2LVX04xBx4Wv1wjThtpxcjlKKM)
- [meta.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLMMUvo72F_jQKMnKE4wXks0_MOKaEZfoeAAmGPMF1DNyFtqL2AWRnAOghAviLHfszTRTPQS52rk3kUbsuSUyiaf6pSGtC9ioz6YTvw_uLZrrCsViYAprB5sbB-9__3EnqvYRf1VNCAlfYj6ztesZPw6RRNMCl54n32zo7LJlS-COs4GAVHYrVB-jYzIoy_jkQV1hpazA4AwFuO1w6FUOfECBTmomtJycFNiwrqele6WvViHijhqd0oJcG)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCOJ471LuNUoA1iOF3f3CLQM5wwF8PHYX1hHA3gVRQ_r5LjHGFvzM2-HzBRtTnmZpg5YIWS4uro-Ln4Nk3broZAadGKLSt5GO9U7doKYotjS9PmxSu1I6-b7H-XQNsi7ssqplzUHmGTVL7ovtVMpsfg1HkPGYhwanla7Je4NVGlXyzQsGxevN8Dk6RP5uD3tpIIIIqC1DdnGV_bw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHnHfyQ_lxiu9OtCBZ6OnPQ-rdpepIMNYq8FqhbFjGGiF85bk75CjsBw3QT4QBAi40dGcWe7WCmPu6O1Fj-8WWrfCkG9BkaidReFacNwTCmK9deLNvwHbtbzbp9_x7gsQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCYEHEt9zqX7JM0Zb8q_WAoqr1d_EK0aSWsp0-madIj-eds8kb9qz5ll8gmKTpb6x66N4vvfkFMxDwjLBNFFo1Olg5RN_KAgzNkqd-NresbNOX6vW82g5udFuG_Ov5NrvC1ACEp6h6)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH4okkbf_j-Beb1QDQY5UqJs0d6cdFnPsu0cgIB1VkQJm4cqVtHu1EBnKphcugPLGxF8J2bbBzUeUmLBmp6YzepRItYE2QBttqa6XYn5slDY79tNFWxP9fA-U7SYQwa)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGThDp-X0Ea14RFTyRzMu6TxXqC6d7Wr_LPdqG2Jj0p2TCbvlTGHcbSouKlJmSFeZUQVho5OIrCs1rP2Qeom1OFlAEGdP7iLIoena7J0fusMoS1rz1Y76vqIlz-072jSvaIZykgiBnFK7h_-y5zf1N_Ia87bBVkpUK3HC0VaQfwhv4GTX8mrVFQLiBHsbOELA4wCX1qZVs9boyePn0kTcMOhvFGl3vz)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIggNvLBMr_LnURlrWMIsoG3O41o1N08WarQ0QA61XRAQzUov_PgbsUmaITtTgfoivXuPfvcYc1inWFlwU-ns0qOzy9fcQL6NbB2o0iYmVv8tnfFXB28lvZJTtERDjXHF8N3TdIPQVwiaZvG84sgFciEPMBLcZX-BCqWnlea4w4w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGesb37qMTe_z0q6SXebFaL3kDn-CdAKTpYdUKlolJ4nOW3ExDCP9SJ2hokjwvsgX6r7DdFDxgPHCLppT_VACabRaF5EG4jh9qZNfIYXziZXjWkLJcT)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH2Qo7rPNfewRc3Tnt_CCw8iSodD0bRia9gZRi57gBoHFx60jiASCaEJe7ps1iT24d8xY4hlKqdNmnUA7iu2D1JDoSoZo6i2qcpviDkPE-2KVDOb9tYd1UVdb2yOVbRcu42tnrtKLQp3sIItX7_yJjoTGvmz34t0w_gkBqhSnhsJYCveKNFbtaQsm-Tsk3cXwYh_xSMqCIUCyef9S5CIqgAuYGy3fqI2g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGB1CbG4yuReJkgEsvf1qAQobCGBdh_DsAoNy0ZWFF97HhoUwncZAznAVEObXI8BADdMYgjF3dMPSYwHjU9y84GQexav2nuhhOkbrm_dv7aRmrBrYxZAma)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiXDbTVDee43dD_CzRGwsNngTHEHejkAsYA0o2DAGOGl1L_d-Y5KYCU5qOSMpYYOkfv8mhLTNECRX8F4tUN6Iwnbt6e6XjGRoPlAP87tfVe791AxzhyYqlxw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8f_yhp9JmJm_lPMD-otGZnhz7BZE-WlhyaM-Z8Zrpv_j6uBvpsuCsJgIy5O7jUDh8B8mx_0LIsH__o0hyX_FZzwvyopmh7bhPzTZ2C0ljmUNxkVMCBEPP)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlLtgbBm93WktjE4kFxi2YMwMzz7PU57xXuA2A0mMjOVpAmIl7qro4Ro6UqXjSxry9g-XM6MabG1OEWVE6djAGDY6ND72Y62eha42wTnXh3oSJC7xj1fnr4txs)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFIgxwLXvLaZeZmFLKge8I72AbSzCfQ33qiCBDB1cwuRSUDdF472cLCnWq_uAQbmwFdQT4H9ia5Y5fM-K1giQoxlJjWRO5EWoVKPXPtldVwj3hguhy8xCM13QXeV_cI4ancuRDQnZWeM91e)
- [archer2.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAqrx8B39nrM12tGn6ZV5Zr4Xo8AFb5de20ac6wuMeuQIL8ej_vef4YL6maBMOfS2A7oHR4Nvf6Skm0iVauUViZuJKtetiM5R2MCNSGeMl8Jh2ed3Wv6WevN0gYfRGM_MFlP2teQ9y4hC8LdvbgBsJtpq8BF5yGKjfcgSea2YZr-zX75VwGw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhH3ojLMXbRXngu3dajPPVixms8iOPW3Qfl5zkbuFFEvMlXcj8Kmn0sgG5I12zEfQiDxX391uyMkASpb7qTm-YXQP47sqOb9LEkwVQDzMynlaE55YKyZSMZH85pfrmkwiC3d50TDgU93UhaKL3zxvqDX0FNZ5DyHULlasBiNFhNUC5-THxppY9ZOaT0Xp5e-aeWjikwjstps5JlTJJ)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVh6l-6AqIVgPV6drtbIfaMd56kMkQM3t45Og6cLnPu6df7_pAN7-kbq60W-KaZ7llpehtHAK17Q8N3JDVJaF6JLo3MUfJyH2h7wJG40zOKGRZSkq-9n_DVJAz98dKO2xiqqhGbhqYB5J1he58_8vuF-M0xJlfT82csPaA8LPzL6tv-oQ9XUAu6K9k8r8uy8vkBd8izl33Cgr6QYJDhQRE3xTODS9zCxqDnaR8Z2SMJdL7YGmGM4oLP3jzJ-HYQ5J8qO-sUyqCqZxJ5w9u)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH0AniMTA7NantqF4hpeBOhB0S6DKle9em41a0spso-tvXOObQ8DyfHHYlgTO0g5vHg1BH5NBfYa4tlCeBPOjG4gRqrNqV8bqjFsjvmISkL0DnpLtXIZklAndDjke3vXd2a1Bnq9OLMBViN0gxYZZRPQJdE01Mr-0pDWzxw07niBFlIa6Yp-9OqklCwdBujfutAcYJ1dnhZWjHfdXdP)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEHulaXnTa9PYDRX29cPsKuNYUdo3Se7TvvjKB7CVBoIcSeE-THABo5k6i1aNoPrsClf-vCDbSCbjuJ_hM6HM7jpk36WRcFeWX-vQpzqbzT3iFg37FZov89w9lEtp1eio8Ng-26zUi11EHy1dYiARlWqB2_gfgW_n70J1_UU91EU5w=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHV_f5rxCUC0rLsbqMgTgethbVEbt-LwefABAHr-ycFUFGb7FnLcbBS3xu4XmHxUqUg7xgt7TKIkQELj230JaHItluqLdI_aK5DiMQCEyC5XrttI5xYrErtHw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHU0ZDPP-nfIzfn78a4kF-KtyouVoWv52sh6DPOoPJCGGpuehyRSXrGQ2q_RUKWVkbvcpMWvOz-MfMdhkGLZKWNS3KrIUwghbx36cOuhFpAqVhSa3Dg4mMGVQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYk71ETXgoBIjjAu2pK7b8z_gUsYno4OGKpshXI60r0pA9EpU0X-cVmXknnbh12HV4Kky6MUtlMhOhYW-jDCEjx9m9eqvqQFhUciz1ySj1kX5PdDfRroxTD32DQNDvKQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZedCjbM9DEF4RALh7JcWxDrQaDyIqKGXWYKplrM9GThIZ7ln4JQHpkQmhOzrg93w1Oj4yuYlqns4F-JkLNgrBOIN3IJL4mrE6c4Qaz5DjX-pPLgzsm90iGdFJgNnvOHXEhRpQ51ar)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEoW0gXQQj-ByWI3-6dRoEEhJBEMPlu2nTeS0Ef9hEcU6Lt4n1xuGWVWiHABwyElXNUTq8X2_QIL2H_MQEsZLU_H6Zt9cjbeZMJHyOpL57MwnbUHtkn9KQ6agNPKYlkpxSTa8wvHqishMlRefXJdPG_ghhmlyE3mc5xx6nj7oU5g66aoKANuvku2AMj6SPWg52IvxaxSeoW6_kb6AY1UmpButQyOLNtXnR2W3PqKGJZYwSPM1UZU25SrpYNCUtSGNnqdzWK0bRXu1oKhWr44GwOZ1CaYQxg0kw=)
- [aitomistic.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAiT0cFbtDFWe-xzcLs4y9juNi0cRsDBm2zaBJkeAZIW-y_k4ZEjh1VPj4BLi3pu3wIZtlD3_WEbhVQKEy30Jb4HuHvSkiyqLyi2LEEY4bbuvIiSyFFHI6yVn9yDpaJbfHHJZFFUEW)
- [dbpia.co.kr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFA0KE7ENe_irke1PzN-lTRM_6myF2QPCYAtduvkiXj-FoECP4szpbSCiCil36gonWPx6VJUkx4qMGugl10n4GVkobNk7FRswynbLbk41zAb77of0pEbAN0hQFSYpzmYm7xEWU7WeEq70cKCV_s4wSU_vbc9ItG)
- [dr-dral.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGj-j0Wmlqe8l5Oyp07mOKyd7sfHxqmHEljsAmxfv_veAQdRm6mVfK8v-Q0c29umlxNu-AsQwIwNhYHzFiNL7BGj6tH6-35bKkdqP_nytVXftoVdpi5di3jfnYVjFkTwN0vnM32o2RP1_Zi9T3shAY8b0nACfBZ6US_kf9G95JWPbE3jdQUXgux)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxyua4bOyX7U_d9sDEvuwJEFQJStlbWzE_QrX3HqATIdXNUuGkmqz0dLdJJREXRB-eqGx8ohpOO3hkEqUfAfiAk7FIkfe0uTxKyQU13sY-1FdWB-EiAT-sv4hCoLJ_C304r6NbyDXnPQ_wR_5DL7pOMMnwtEd8ERZ5Bh0OnLof_V9knmAGvL3Iq3PWQw2q3w173eNtAdc=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNIijj8szFZvDIoCISt2jENY-xG1dYfYXoZ9BKTFX7JwAqBNtzGJY9vdRKOkx2-WjsQWOQI6H304aTYgxT82In5WXxra6LSlNsdaVqQy4wJHOdjIl9ey0iLqaFVTODUdbNEhPw12JpkypfEanCtDoJOhCd_kSf0FkWvzJUhRCsVaN_7gmgBooI2wYn8cUhuDNMDrJgIA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy0kw7_8FGgEf_nODsN1T6e6ZNosKj2jqthfnKkyWWnFUR3oKw1xp3dRmhpjv-rDT8qT52sui65IoGGnRTv3okQMSK0YCdRzsrwIVRVyvZd2av9KNRyUVAY4aeKXhqmp3i-6lTJ7M7PnSD-F8I5w==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5Qi0acnbM-uwMaeJDvIeoofOUfzJLaeDzBDz2Wiv6J3Pl1cu5TDAkFGmWr2fOOtq0s392utPpTrTCLCQ6FAsX6UadZvUiMFRLSJrKlnQL15HgwhRM5o3Dwxo89uiYtZiK1wTl7yXWPh2x-WRfK9o=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExGoXmV4wMUHB6oaSjPbd7Rocu0_Trs5azoXla93-oC2IH4wgMPbYku-4nY_uEq067NHbPnyHtpyeAnx4l_CJAZeXr19nMzwsqDdmTtkrBCEVehqso637TyvK64wQ9EtkeyKM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFHGjE66EqgIQE_cEJkTzdLefBqjMqTjdWfq4CwOaEEnGpPIDY1IyAn1_3Drw7dGIeJOGfD6pckH6LYeYC8lv--gYnrLomV9LSMu8HSRW9ehuQSTtNShebGYmvnyMA67alDsI=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG2wqqongeeljsHy4ZAglMyVVsTptZId9uu5BjVqt1kqkKWFSXHM5-emTL_1I4ZpI1qYBq9HYk0Pyj4d6crJXsdA12cOUF-FJfISVR9YtLhb33_DH0c3vZxch1bhDDVeXUw1THnJ3Vc_YYaySD1IJkSecUIztIU2cIgdNhLc6phfdKgDfjyNZ3p_5kHIPDqO0gTnwFR3ckjzn0JIadcQV1BwSvvjdYp_4Y2dtX6w6oFZCEN8O_RHLIOuD1vTJsLaM7fW5ZsyyvlV0Jn-_x9xU9FftsVmPyqfWe5e8W9dJ0=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPvt8u5q_p0ADxp3ADfncxCdtoGmNwfdvBxbCnDecDl6I8aOmJJ_-DPYD05AWzjtE4HK59My0XJpR8G9MHgFq4nZDI99VqaOuqID4cxaLkIHhqyRl9OVadVhrc2hAosZIv16tOMkFm)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmr-bap7iEhtS6NIUEIhgYozocb0DAQ6VoGAl3ZlflLWAYsyOzkJPhE7s56aAmsivuNjri-ok1YIeQMZGCma0r5RVMWifICXEgO8ro0NxrlWajWsmtxniAsbVv9RCA-zXi_K-9rtXzQQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFh7_Ep27Oodv9lIIT7xGV03ihfmC2e7A9TioVbFsxCCP42huWl700xGznrB17J7weEdpFEdJHPY6NsUhTDl814k9TNH1apUsSY0gAkA0oDXp6QOwr6Sw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFyZgMAOYuvLyjtm8GgJTmjtNat-A87RvrarN1ey5Q7448w03GQ0odLmW1HbQ0LLlB17S6D1rgHgcbl9kdIpKWcTPgA4cLrgUHnBvYPnOMcTfk393eB9e55fQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpES3rIhujOnRStNeaxepHlJVjneSd3ylKFInuMtLu4RWiBT2Y3FeqX1bl8n5m97nK7e_OPGsr_ur5pJ6-oHwo8CON8xPp_R30WEad9iMZ2PIXXYq6JF1wkN_lZ9zziOsvjBK8yPHf_wJO9nMjSRMFDsYgj56q43948PN1VfWnW7XTHwUAajxJuUMh7_o18AZzIueuL_daQkKedBA=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwczy8JyhdRKqxzJcb1Fbk0CrdSmmpZ5wkNZJFdDx9VudPLx8VsfaUiOR7oH63nMF4u9IftEvOpsjyS5odc6GlYaAcWWGX3oG-AjtE9Vkc8bHX7Amt_22w34Sa6y3uROf36CjsePg=)
- [rutgers.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuuvsHjyfdNVWlB63Pyzaxag641mA1xcz63mo5wtNsWhTSS_O4ze4MAnBrVqfklbhAnpQYgfExvxHASB5zk-BXL3UDDYx2wra_esgMYhKylA4YNxkXXmepyDFuy21OlrtjO_cxY9E5a5XCCVT9ug==)
- [rutgers.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrPFpimAagRm73JDBpyMZwmu4nZV5TSrzm0RMGtMx_08lgbGZFOffa0QNoHjsqQu1Pu-grz5-5C3OgJN41JU2cs3UzMjX2uWWRIintraljuJI5YkxszqVqij1qaNBXXe2cHlTCYGwSHhzN7HJtORfZxKNxEtjDquxj)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECpIb1I6MP7WeQmewJSRyHkKhriROPRZmhC4nnKPKf0h-3-1lAUCICtsLSSEzlh6RnthQqJhC-eBflyKS4B29RcK3Zmprrqgtlr-6kgVh3m4avJa4PM53Hh8JxD11TTADl3uzw-js=)
- [nsf.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHx2PBkA-y1k7lin-82EspFvcJZZGO7SqGS1e8SiJHuysh9wLLmroYWZZ5KQt04jWxKM-EgP6m_PEUsgBjkTN-1PVuVwhDLVNqH3NfU1r4ktS3HDFyHt8i923TSQczRHw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGSYNEk8TojE-APa5DGefT3ch5N3jjsBsQUaXYnKXlQOX4KBlEW_J2wXOwDhsh3bsAXmtC-yV-I0pgkJ922wRFMNyNcIfo0BUQmHjQQvHAvYrDpmbssTDvg5D-_-H8orQhnul_cdiD494dYIcSl1uwDC2uoAc28Bh90XD7DzIdqVfcDXoQSM6uUnWelDUq-YrmhBFvJt1WEcTxhT1r14IhcyPT3FmHGGb3-S3GLmGAHEoaG84Gz4GQmrD8XKKZIYCowPfszJ8TtVfniggWH7Q==)
- [rutgers.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHimVwtqnCFw9iyLK4ijbH2SrvBIJjeRJ3WcxTG11h6zzVl6oO7M48KNJb6_keBDL0uRnT-HZKdHfeO_M5aJBZ3vVZgV_RsF49KVwsWXg3zwH2Mq1KJMYgX5TOMOiyRhVN4rayLxoFOKaM=)
- [nsf.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUcYh3QtuxGzQ0LpzEBWcnTh6O20HXbhkj6E8h9dhZkfwfiMuhp13p_TVGpQPTVapQvN1T1Z7le2nEriosJ5E5dot02LK1Km3Qrv-xXLIdx45eCbgMZmK3IR0OZXZE1dw=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOUqqe660v61niqcP2D__pkdz8LALQ2bz38aMgtDIOSj2WxbESdYcsHvHip5kd9E7wwrAfb9oQttCtvAxreHN9iA2aPp5a93riyaykZmSP4x6qU0FA82pX0CU=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAbxLr3gvCwtRdRWKg9Bfgv4s1j-DwLzIF7J__3QGhFXX8f6Zu3Ig7_d0sPj2kBtet7P6gUuSpgxCP3V3VYk5M6Bth_eqWP3UazRsaHI_QGweIo79YIYevWnKptBE=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0ELQBlbkBLI0BqB39QELBqKjKg8iwk2kp4PW3GlFCgCZaxTdEusF7KSPkJh4SXEVB2MCHZx9OzhgO9tgZLGsr0zORkcsZgFHm5xmBQIIRs6tk_Q9BM7X1HplouVY3zjCXa_Hrk0bCFs3pVsPlD0svQ2vTiZzQCS1ccapHGwaT7G4VNO8fz_kh3Bjw1-HFi4yrFwODpm59bBgBYSjILzA=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE39xTteblwpxGRyWiM9DxMCMJxQvyicJPAA1F6z5Vg8cossQmIP3w7DJ2qnrAEEc6tloYAwU5LpD5tRu63TStq45x4mJ1UR2caG4bKTERtNRso-bVsX_2soXU11qt3xB4XeQgmbhwaASm3k0pFXRpL0095dQ_hlf6BvlMqrChEDIWcwzyux33y36Oie1il-_VI2RDg4E7jDmUcV4ftzg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSLS3vl-_wnFbdPXIc5Fjt1cIMquEXTRAXlgBmkcJoXFoB9sZRB_YfEN3kX9vEFvpGBx_n6iS5XRc7ifK5HuwcaiaoZIG4aVL2aOpVwdS9b3L4Ld89FsgKNCSBuS37QicfU7HZHDg5fSZoOVZ8P65J_jyk4PYjf-Bzeoch4OMnpw2mzsC49PzVd2qCoF1CmXb4gI-voLXR9sVemd91Jw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcOgB-QamFAmMhMGB349TmkigTzoW1SrYaKw4LidpRwqpFhYp1Axf-gejrinysjDd9jApe2EZ1IXQ9Zg_HAVRo0pdD-G4eR9OaLbyJOemxzj6oTqHGXs3UYETZ1Jf7mQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEc5I_vjumPH8wDLw9SpXXHxaii4nLhC218u7e8yLwK8DxwSEt8mdlp0nFPJODWSpDWPd5bzJxUEvDip8Y_6gn_fs7re-jfBMEVtSvvgCzZ7tnPAHqpB-mZcJU9ScZRkVf5J9Uzo-roNwaD)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZBlOeji0AYmLj-LRwH6_YEkoD0t9abXUxKGasDn2ScXpnmeMhVz55BDkuSb8iM0vwC6vfo1AUaPOUd4ST9Yd4iiNtYGlb-jI73z4cTJKPLpxShmk9BFi3AzPB8l-cmGj1Dnnkkd0jQttXsXaTmRTp7NB98ItVktm8AJyRgZIMPAAD8_vlCdDNszbYTocbgTKqde0rgrUrNnEMzoUOH97AAg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGECWhET4Jp8HjgBSeTXuhN9pCVF0yidVeiyDQznjPrdi5XRf1cWTIY5mLvniS50b-cQXp87oVMXANAg4j_Npuk11w8xj-E_gPKktHqLvRGSzbdFg2TfMb5fw4BUPbV)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH8C31bu-05QLyzcUtG5DEn_lbPHi0ci9P4UCGRK4dHaoloJ0_3cjVdc9C0r0_P1rbczIuN0Puk8oiiHLsCnoVEVTGM6pzzjc7e6Wo6HHgUF7GQGoSKpAg48O0lyrJkuYBwIgTu2k7KtRq1-FlOgu83YjJq8_gJ8165ATJf4f_0FndkEYgZ8fvB5uTZmO_w4guKCgLSob6o)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHeGV2HUr1_ElOayTbu-9yAOmLkE3ePmphgjVEPku7cs_0od_SGPiq0nQWVawuiu-c0DMCiP2aA7pbERmtxQuVeIUk1GWyOWfgv_D3CwIhiSjBI0iEETHzuh7jjPbrqdXRTGr0WyMphAftsIIjSPt09Jl1JQh7MRGXUyzdqThno--Isp8ZGXWlBTbYGsZEdwakdsHLOf8E=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwmtu5imQlK7B5PGD_eOzCyMjDztbthHZK1pVxr9dfpfJEMhn9TQ6VLKFVwj2f9Ful_RULZrmi2_2C-KrgH5gT11hNEoxSpAWDuBePPhkuru3oq9E2hYxuNWiw9Evl5I4dAHHKMZRFjBLPNxCG0qG8Cldfnl9ueWtoGJVQF-TvqHsnUPr8V0YjZdSNJF6iz2VjXr7fwrvL)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZHAq3AMfiJNyB7cKvOl_36JtUIVJZCVycLNDmHQvF1VErxQ-0scVcmlU2NjmW5GxncA6YSVT3mQVxFrT9iInEM9q43IAhOcuUW_XyF-OlvwoLlJs0-O7H05srgRZxVFo=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEuYrsd8em0xD5uCo62dfOdayydBH4Hc0NA97t4VL0jWrnKKHKUI7hawteYJLunxfX3aZRlod2VzqM4YudNngjdfTwAyWMJyWX99G_03i85Oz189cC75Q9IPleq1aP8UtPJBMNTy8_vWvL9eHHpUNK8iUNzbND2GQFClBanVe2p8joscGIw-zMg18Chfw04lqOYvK-2mS1EKwXz96cS_6zUWDGR7gGROWuNh8mDE5Zqxiji0garhU=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVQ60HHqF1BSyDddZMUvrcScj8SNCeX_1HcJNOoHGJMSCVzNzW3vwBLOIo0O6pp9shBnHwzPAtjukxG6ISLakGjd114xHDoZxYfrELxr4VKJyWHTN3zA==)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXoOOxto2UYcOjHiRnS_3RIj6jujvzgoGeorvZKFyZ3V_1BhVQMajTBzF37M8QO1L86oL8W0Zz0xVZZM0vsv2JSoE0yKO_nlw8rqREy-1AgC8F6JV6NxyLdeXc4bFaAQ==)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH9HdJnG3o9ktdG-y5GhYd7_WZQX-gGE4UPtG8-uJf10l2r-fDxOh5mOAZGycSyXJyC1nYaChFv-Fg8qpH0WHAN5qepWjhbg9A7uJJ500kI97R4ehTjj6nrxCwQxGHGsQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUZGmCaDNApYv46F_VSp8wEM_TYYd4Tqzv-BZLmGYpYBP1uLPSLeWso8Uj6w6QRcXHfp7F3XfAL9ZYjDrtZs7Tv6L0-t6puhtpMosFJuFfUCU6-stRg8LWeA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQuoI7Wdt5c7zFWlt4q2K34L-2DJKqeCIFscr4cCZvidcNj75eQNTTvyku6rA4LC4YUF0pakdBTaOHqxB4Slvb_t5mU4gtmRt8N1RGpm8Q6pwPamixpw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFM3U3XRfaC2q-FhcX5AurLE0f0lcxg-kStLQlpAPYRONYvR3AxLLkJSICeMy8gdmMfvDIRRWK8UVr6Q00Lihm75MfqGcDO2aAe0L5ZgsSAXqaBDJggR2opQRM-PdxSnthQxTdbcZKpJr8rH9bCxuhFTC1xxEbF1fUCy6BLE5-hyYadmLSafx0Reh_VQeBZLFeaqY68TezNnxFAAuGyhwNDvAYvsmjq5QOqowGfEsrNnjorIfjbfi3pwo0Dx7I654T0duYPGYCgAuT39Et9hr2UhKB26HjtfVqjBa0QsQM_CwZ5hYFkNz6YpKy9_VDqNIxrkMACPTAw4SdDZBoL-mMu-9A9w5vFOTYFcQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVQdtRWsvOY54QRk4TKOfhiRDnP8AsFPOVhvYw4B-AIUsJyM4_SzRwjDRxFMt6OXLO8yKlQH8qb-Yz4Bo9aXugKoZc7m8ESN3TBNpgQMuPDi1-_hkUyH4YXKv8V2G2I9ULhuOYda7u59X3M--4z5Pu1FXVPPNDHlfqYlCq72mhHPK2abZYNjjVEq6VD2ynKFXcpTkUx3JRCmoRGAQc0038FixjfBKq68RYGXPVW_c4wdKXMmVEDp-xzbUSXiNFEe3gHbMUVoKVraw9kiDaplJyx9WB_V45RyW5UJoYZe4fspDuf15tZ11laGVtBxDn9O1y7-aVvndoepp1rWueqmLXFZDNTkeGjvROkw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWG3LdU9cLl6ccMxrRpcp3RWPwExJ2ot0eyjuMOVUbUyEz3bmEnS0ALbjxrLGdPTu6k6vvtYg6YdEr12cDT3e0bKZ2DjHyloZ1kQC7EDFFbF1bJSki1Hj6hYFUG6Fjvlx-xTcYaPyOxhBtF-js4weJ1QKKMSW7j4O--wMtS3UvcZE3pcl3wYgVzp9pmEFMwuNhkA4q5z1BGDfxf5_JCajNRD5Rv88uSyMlXV6e1ytNKw6-XI9J-ZmzD3Pm)
- [mpg.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKJfluDNRP1UWMvrgXckSbp5yg8t_i2rvmvHJU5Vats_yA92Uqn5exFoIFUE8URbUfgQ9ZSNImIUxvCWAvocPQRxkzIa-ViDmcFeY7-yhqWVSbHg3QFMLHYUV5fTwQng2U)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFijFgjrRW7sFEAtMpqxSvfP1JTbZzdSy9dYkBNzTMQEs_9u8jSBoHCzNJ5k1kT91l_nPF6EmmjFSJZ0dyf9rz-O5F6ie6nGclVhaofKf0QhAHd1UKb)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAets70PwMK3qHLcwliw0wAvzoIfwH_tYEvP59O0IY0JItw7n5820ulbhsFVkQaAMtWrNipSi9UIDBm-6qC1y6HW-GaNM0-H8XS3RXqcSe4dUJZu-FbzHLDdV8rHgW)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEIs7fq0Wz9u60YUsCR-SH2p3D7HwxPPsCRR6LT_NKuWfpdL7UMzqU_jPUB-1CEGdhUEINuYkIMtTII2-KQNC_KD2RFyNm6nSChd0Vq_BoisbjeVZq0y5QXslfOeDXFpUT-VlQvhBMy-eoxAY2yrrRjJWSciWJYUjDe_wPyAPU8uZSPpgQdCge7ZAG-wPv5-KszpDLYd90Wf54Y7q4nmwoKtW1H81BbDaTcdW0=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8oOGkI8P7RwK7iDf6KtZPhSmPQW18nye7XtrFJZBPOyDucQLiJ_0ulOjs1atOuuxUHshrmFVOEg088ck6ne8Os20-9ErbyCyltTfZP0XjMcysmZzms_x7_uRr3dAiP_hSWXFQw9zdt4_MDx0Qi01Cs99wrA223mUYXbZG02M--5WVivPv6WEmIuHMRdEOxnah96J-FSSRZU3rw_MtuH0mDnf1yijn25kEiloNnBi1y8Fm88AvZRun1l4XZemPlbbb-miUTHtAajT98BEXU-sk0WDga2h79N8SwKUml7U=)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4eHYewOGBRumj_bFkzzhtCrqdnRAHQ93S4icLEdcEiQ1NTNqTUr3Lu8w_8_roKeewtVQmAvphChkIbB1IWSE6b96lNfZtAUQ2U-VA0M5U1cHXG8Chj-J6RtobBYlHRrT2Z6C_sKjLUHw7feVMjMspkDhMNBTve2k4cWHvHlITIZYTuWxCdY6Cy5ok-kOZLdEApEgs8HP0OvmbHEc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMw1CeiIxRMxYfF8HheHw_YTP0iaGBwG1JXp9aIA6CCtwe0dIgkRrr0wYg-Z7hW8CKmRXnrH7bdtxMdlywxBUs2rITyIisTbPfn5LR3kiYNY84AL7WSz5K)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYu9G5vke_fSAeBfouv-mG71YUh_6fzG8oxq_E8qASxNb9N08fLzYKpR_PzipdOYUo0q_Aozz_5dHsV76Qw965tokQ6xt-H0dNVXtWCjkdSSuV6llEFJLPDdxsvu0kCYNN5AWtNv34ZDDzg6nx_YIlXBJ8km0GYL_jRAv5EKQbX907dZQc_MKBoIzKurfdnxGqd2Br-l9Q44ZVwtc=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUfq_kch90v_MGrTqNIdrX1kdiFVPEqtjsZ3s_5Ly_4ut0DDD66LMkYYk8leMSdZaHLsaCYYXft1PnSUjh5Ikrpvdg6A9PIyNA0K1V0Nei9YS7a1gG2kP4OZ9-BXr_YpRE3sqSE_E9VPEBZX-O8Mwd_rCek7olkMyTfh3uCRMdCjNUuiAjYyw74ilw7iV2avwjalE9yXLEVg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFqPmKtp5XpaN5XmM8aQKjEJvz6LuiSq5_VP-UgNA7c96EFfyoPNU-hA4TLyc19ivotI6l5ptWeMkRuQFLAXVQcTsuMeolF2bkXcyg5wUNSJGHu3yETV_Ecbood_zay)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfsA7Q9cKr6rcYGAVPbTcwh6Elv8vBUQIzZ2YLzSiqu5c8F5jEH_OVWdqjD5--1eFSaBrIPG9lXhojBQ7q-l_CLM9wK9xrHE9z6g3d55nDu1wJJDOmUqYh1645Y_edrI0beKRLO1PBsw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAxWIIMtRNalnt9SVEs4oMo2UUfhvDwJmL6Lp5kjt6oH8r1ryqP_2lFA3cSx7WbZwpCiVLs-TEqNg_3U7ZShpPOpB_BMKt2tzfwyFt9J3MM8YQsLRp-o7vvhayrfgy9T0U_T1VWB09l3WAuzbLp-dn8q2XNLx1kqVIl81iUTY_WxQ=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE6NQYf8gw0XTwa-jU2QXclj-lrPqa4Ut-NcfpTn7X1cGgYIU-_bpQRafaynJR3l25v0UxWKw1ATpTxGsokBcAyCzf_KxiAHfx-Xr3ad9P8DCc2tUVCs430apKa5VdTj3QN6_3WbgR2RWH8)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFABZz5Gzp7JV8n1aTX96dpNn8zb1ifLdkWjhNoMoW1PnO5jH1s_MylrusXkJumGRoS-k_go-3OmnJ4bTmF9vpg4wRUiVz1jc1TRF2vkzioS43EbQV5T4IVL4oWrBWm7JqrLQpYyFNkr_0HEZY-QO9GZZ3DkFMSuvnHyDx_jEhuSemUaM95CgwDRaEk8TOjAQlF65GTxLT1x0qZE_RGCMZ9iOX2Nq981h9yXfEv3hs=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEj2oRJpAaF4-bV0JJqiBIHes83fVMFlb21z34xYIRzq3o29K4ulL9g5SYoOs3rKpy7eAXbrSsZtrNwIfw90PVlGuxPgMt3IcWRqHjuULUVGDunBiZp5QNURp5MTSKm)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMZ1-OqbKcZYaJW-BwY7tHffJElKl9j-PyzQ1HXgCwguznJJYRDgPN_Z9x9XY1oFglPfL038eJUT0aheyeXsJs__OLw33Dgf_2N74JT_0p9X2d3JTLd2ppBs6OMEcMh5zCI3g1omyF9Wc=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjsh5iRxg_d0MoaHc15W0Tp_JVrdOWSR3mbz9e7THZp0sKfKk6DRWj6N-oGI9r_1OS82IJQpQLKFKVa6fCoQplKdaY3bu6lvmOWPZBUfbIarLtZ6DKt98cJax8VgzdGT10OqpiSdNMj8w0gtkL6x8YUaIcI3JmYrXJtyZTsZ4F6B0HVHCMDRT5P24guIXIk7b1ZYAdVFTNh8bsert7Ex3TICyu6-gT8El5Y0Rf91JW8OpO7OJGWZBxsz607wLO2YGgvLLEBH0qrFIEI8cXcr1caa0JwJ2Wt9BaWSKpwTJ0jcUsUjvIhsqqLvOIgS5D)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEgmfQlFWx9g6YWvAon-tlHftxFCethKd_v_Koc-svjLSJ-15BcalagefbzE4vng3ysgq0414p860InfTgr0WCN3UKDGTyGFgFsN2MWOMInSCuEazlSWJ1pP47k0ObzI19OjMUBQxgej3ABu6LYSavrdGDyLOlQAFx4MK_DHULbqg2BoA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG08Q_V2g8SGWvvPs6TaluGMp1NWqAO8tH9_2e6xu0ojR3NDnpgR3-t6EgfMmfgMVAQl2lErIOnLUsPSlj1vZY1Yay5jIzg5Nv2gfLNDqVJE6rTMyJmAmdTPvEjml3cGxXL6tRf3Jz3Qw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFhUGzPk0jNf4qXzQNP_9cleOSBmV2hYa-RV1VcEMf3vJTLquXigp7v0PbIK6dIgL2rU0nm17z6Y_fxKOxf_Y2BS5sIaxg-zf_5oA53yIy3dHVWkeEMXoMondHc6Uj8mtmwTzHbPlCSPrn218=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKnORSBWVRU5Jh2ByQPFa1BGeE2sQN_tEjBX-bEgtv1I63dWR4PHjP_foujd9m7VwybFToYxT-vdB19ztKJi8vqydMmZGa59uG6Dn_p0HRb_nFe1a43XTdqao9mxLWLtlUkubheYk2UPEe7Cs=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLchAxAZotPhYiGrNcW6yTKqgTFiRk7KHZO45D6EkQF2eWBIkfB5nwMO9_PSZCxQRh_hyoJSUnfHyIS5GfUeqbdj8-xfd2GNs-U35Ig9x-C9TZksVj-G5euGzSPNQCJ1fmV3MgFmr5GY00SOQ8QUzApmN_fh4KSOpvI4Q8Gxsbv30nLn8PGtOwkHNjS1ML8ae2d2XxK_l1ph-d)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFLn-WSmHq5cGz0nGSyWCzFgzg8yddpRxVn30p3MVICjzicG9e6WheaChVxwlyXAZkBLRnD_xfqO1gwLTU7P9hHed1TLdQhUNRcv-3PkmZY3VaNtt5HV7Cg5_HIzMtpaqOOW7dyseJJ499j_9Y=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXus4Kk8YpbO6j-Z7gKHmi30VxwNeBNf9gHzh1puCbpO0iaEfFdLPZsQmd5xuiiHi7g_d2lu-4B9Nd4Ixgc37J4ItKwF0dDKdx6KN7DT6aU6iDkQbwYTFmCoZXecKno1kbQpJzdR0=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEez3Peoo_sxZmWgl1x3w5Rkyf_CPjXlp-o8iEukEPddshCvYcJiDRkHod-SEQVmqOfb6KgRzXHps66UuSrfeXV3Tuv7Ze6S5SE6eH3AP7rKI80UN5zfdKR0FIxjhPrT4q_NlpVVP2BwpbJVe0gcJsvKVbimANSXye9EeIgsFwT-w-5fEn_YrwS5vVSF9n2g3oETKx0l7K9f0GJCeGtKrA8XyEopl_9m8OqRPx_W7afyKDG3uc9SabO-5EAogKWEwKcil6sZo4=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHg6tM3TFmV9C4-ExYQ-M1-7Amuz8AtCaopous9XnW17HZRXq_88ccO39Z_cnN4dYkaQ-HMUhdmV9u9HzPNZRPPviNvrnUuujZck5ZuMRdppdxICCUlQ3A0SFEF2Z8=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFavyH8-LoxS-E8q5NCADZCNBDf2re1d_enzkDdpnf09RpikPLed5eEKVY7o7M8ttzisAyW-QMCIJS7jNCELQ2MyHRacr1DJ4R64tsDIJ_PfLr4GYQBMOWhZn4DzMuMrPnBjKi0H0SYaEOF552WLBYVvw==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0gZf-504OBHQANcTbtt854KWnA1f9QM3NprG_7evkbl-R9OnQfd3NfPg10xywtAacffZY2r3nLGmlZ2PJkCTKNcuxnIMBMhPHWK0smGygp8mMJRhXImKk2xY=)
- [mpg.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJ5ngx_yrNiK4Dn8Hz2VIM8usqaOWk7EL_-qHK1vrT9-PBKA2pFkFgJ5_Xws9f3NSn1XRwyRYLpO030gbWibGLdmi8i5xFm9t8vlC2lkUFdIbokqqxqv_J-nB8exRBMe2TVKAq74frs9kiYNM1ZqvAhl4Y)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGx8CoS9t2gm9pMNP4HfuDfkxuYtjuuJebAKELufobcUpk2d8TmE1HStWQqeBeCnGW8-iU2r0rpqwhivIIywaR8xpXMsrNIE9zw5-qM97TZQGzfhLAj)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHqC1oZDIKY28tPM-GCgWMu9zWmi8Dbeh663PHCYzubaOuItdCFrG4oFrCFQ283nmfs5wl7q7XouxvCOCq1IPtOucJPQ2hsQj6J9QyIKn7s6DjpQ3LSpBePxxnYXX_Hday4zW6TPmcQPmBXO1qQ-WszEfVxwOnCzyLyzKkgx7FBiyy4P-K_46asqCpbxwTisnb3P6C56sxsauTUbd851ECBugQBQsqHWLKd-C4ZrnsGYSTDdTumFEwh)
- [pymatgen.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVy-qerliaxTPJobDb21b2BoL43ZL7nsHhJRDdDCdjnhIFnokyGOXu1vdQrl_lKd_K4gFaS4jFwNRobiuUYCUaCFAGZqft_W8RgCYPr7ZgRc7WOaiqJHfFRMtTlASsOrmrNAEEi9dEi_Z2HwXZhw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpL56V5PtiQbZOoawHPYpPVjH1IbSIHqkrfQh7kE8wJHREPCQsS_Bx2XGm9HfRLbvPx6863d8biK5L8zEAuw674TmAc9Om_Bo4GrrvtWbzGrX1uKDLF6FI)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEkYdWeL6SJdDFpXv3wLw7wqbQPPscMErvT1i5egZiNa7zRrbmBHyDrM2WNYxfsBy192X11eUgjptTHR8frIJJJN1MeKBP-8i_oemRThFBHfHimGREzh9OY)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3FV8PVauWk_LrGCBrE_qiNbDLNfpmymMjt6fLu_NLVQcBcQMHmoZC1fjhwFAV8yigY8u2jGub6bK8jy74cv2SEmhtX8ofw_QTqItdzOgZnVtciIXi)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHccvwEboMasA24-7BrzrGDSjBB25WPDSx9D08wX-D7-CiYsJkPo4XIXfB3OqPfpFXlkXFcWdp69TgLEa51zEABUueRoTRlKObKK8LBJyKp2vEupJ8jXh_jozbmCSEtA7fzW5t80nd-KgUEE7VRUP4OTwg1Z5SAlKsEdNJnb5lLzuEtX5aB9ptqoXvvi3fYJwGi9QxG6uOILU2XgRMespUVeUnldMe8OM8t70ms2yCj_xgKu3AVQn50PX2P3aDePBOOYaCIOivHv1ZkeMXnleaHN7z9kzcUuVESthLGdjc_oN23dOhxqOf9_aY=)
- [nips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFn0kyjgyDAITm32XpQblSM6ZksW-s3RCnFO4Xzr5FRSBJqRCkgkyVP0UTKCMKUTl_RAwqoF1UvPP8NgfOVKAuFdnEOopBnlhByQGnORoF8OQwdhTkZqShlbYe0Y_kPbN8eT5qCzyPb02EempYBjlzLjsuIgeVah6FPzynwx0zUoIVeXgOr5syZYmfwUtyjUokursW7xTF1tYeUkLY1SDTLyA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3kDax0ut56wIhOTnxeTcl8HJ84MFREmoY62DZWgW0JJzIhQr3jeKbppE3B93akM4Z5ZoWHA1is53D8hG63sq9fv9w0ZWgN4KwpSmngNnnxE-bXQGs)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH8JCbd-hQcwt17g_3QZ9bFH_KYdthyiioteFPRSbV_k1MfdATy-BLPfUTZ6Y5RHSyVeIOHaVbnu3lzUQCuhBfjbLgZU_DARYNLVieLXWtF-RhNWix05_eKVT-fQYD05_N4ajfPkESLzzNMvbonGRjr)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFxCY1WvA1VaC7jLHsfkEcrssGgDUQIK6ohPy-9RLKDFDHN7fCGHa-RgAUWyJk0EJnN5tV1ih0HFW3GsGQdqqkcGBKMFDzzlfAhLJoqkxUjOP7bqOBEd3h9LSYCOpDw)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6TFkNKBuPWyZYrH8_zFvh8eX0DGyVmWOdV_u3dMSnNQ2rXt1sY6fPtyD0ecoAS5CyP5X992gvVt9E6uO8Ung8sCAdKKTmzeAQO6ft3vn9KHc0JDfKkYWsO1V2tTTJgS-e)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCINrirBq1iy2IfyGX79MXlKQIgIoCNqs7oVUNOrkIl3rZkAoewvESwYLoX9dTqpxWQu5kuy_hLFgjgCxTadx5yvPvj5dO2cQX9ALgAf69OPz6BF9g)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHkNlYSGhk3IiAjzdH8TsrmcNXZ2md-jLgqTSEbZ_Ia6Ya4RYfVBmJsTvmu4vueOmM3jf-EpKprc9OSJyD3RaWi1UkAzmd3OOlc_5hJm-z8hCBhHnUl5-kAdyasu6ZTgsGNCdhw4bVS2qJ_9QGIEJHBLWl_icCCichngbypOXas4G7aOJB3fu8wPh7MTmLmzll6mekNTNZAlbLOoIWcI1bPi6acuQk=)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF2nxp0A5dRcY1mXsyz1IQegSNu6VvfZ9_GJ27v4KLnBnZVYPWm_xq3xUPOqfeGshgo1rQ4j3HngFv7DCfMeHW3YZ5yGbL9ZxcJC9-_Ub5NfgkPLiibZbPK6CUGP7R6tUrI43fVHg6TUWnFm3IaDDQP2Yk=)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGliyneJX0cS33Fstc-UjsWromQW4Xf0EUSQwZzXmaVaxr7Khr67MQTmoayOTI8JNzaQmuRqF7lq9sQXf_eWGAVuxIwXqLOlbeziWTgsctf7qcsMJ4QGl0GxoegbqHS)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGzLYj_7HVETQZY8BAmY5eGdSYxxC6Yoik_1fwgGKpN3cRthPQoWa5sHSFW-a7HxsJUxY7Yikb5nohSIbu-JuPteqVkWXFudeA0XltOXVotiNvdc2uyaQ==)
- [elsevierpure.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYaS_ywUR5WB3DZma00qiwlduPq37ZibZauUP_8A5z3Psl-SxylYnfVUpcthVZ8XZbOYcjaqCeG_g7QfdLJiC7Z6HoxmYBkfLaKX8sgXeVDoahU4r7H1s2xaxQtvfwwojCUxyaj-6X-pOcIC37gKAcoJ8QsZ6fVRLWr8jX4s6WMF5fXr3-dUTbaNDlM6S-ugBgZRefUEwJS8U8JR18zAaojXAaPQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFT7oQmgqYXQjgc67jodnnupE8UN7PXvGQcbgDFLLZhpesW-rsAKuPNt6m5-gISuHjryIW3k_v9EUyZk3ZQIamc-SQP-RynyYoakOVAC-SqYp_YY8nsJJh9RiydNBnbQPe6n0FlcaeIOQ==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCn4GO3f6W42zvFo6EgFvOFjzvByhirj3qWOyqHZFabt5fumZe_LaTobkCLC33u2LYyEHtCCEZa6iZLB-hVmHNXBK8_p8YR8VBld_q6hNy6zcHE3QjSb_0qcuBAKG_OrUVYpk=)
- [scholar-inbox.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGeTwEyBCDP5eQ_NaxZ4Vsjsn4xWwdZfm23Tvh0rf5prtF643Ag1-lgU2n4jzfTHswMn8gNeFUckmfK-t3wJRUtsa66VVBeCGA0vitkDO0PEIBsvZeLA57nXFHYwUbrPvgwHwWHpUFirfQm9T_OVKGWHGso8qdEISKBtM8nD5nNPRHBE04lk7wRQQO-QSg=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0QOjcqKKnBsFZxAAgIlssoUHjB99_bBGPr_Rp5l5bpMAKSHIBYYi0AhdeUHWVFYkBuCYnxaozQcZ3p5-R7LazLJvQf04kIaEXbXZNXbm4iTRtnZmzSeI=)
- [google.pl](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEh0UsuuXR7yi2M87--E1wb8HtQdxDjtPFqu5wQTH4_e3b0sFHLBsNj0YEIZx9IoNX4ZkQ6oA43nSsdnyaUCCd0zXH0cfBun_22VRo0qLe6nrk5GJvirnSptnNKt7Vq-A1Y97cTtOBKpAHsEbOul-r6)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHj9eJQWerEaCtVXMYZTl4H12TYMrYmB-cOL2EabKgeWZkcJwyEggiW4FtRVOjZyiREZ-09R5Rcvq-G96pQFyThmo75i_UL0a_j4Zav5jFUENJcKwBYFg4cVw==)
- [colabfit.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhW3e8sxdxhOTWqbKKX5NYDDGYVRVDJ70VFIObrodAAQ975fD4YpgHdYLeR2_ssaNbQwlWOFsrAGE26GBPKPd_QYGlp28mJBYX8eiyiVvGxgnQSdtqcbIs0RPUgfvHZeZOqneAV_VmJEk=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpPmA0W-YKtcQ-n3Y-1Y5-rwosegCecllc6GoMm2L_JjwjVKbg4QUs2kmyPg98jL2b7-_Y1cU_YGFvhiTyZYrggh6nMu6038Op2O-Ez2LngPaihowqFIgKTvG1R0k-uVkAuKC3BL035hmYgrhEFvQ=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcZV1JHio1pNpnbjYzKPE4atmqKCoXJ0Ym4C2jiz7jmrnPCJD_WLRiP8kf0ZzSZRVDhDO7UCQV_rPpsGqUHbEPGzHWstkIrYMd-evwWKqJSJXulube6A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQETsLmmuZm2qRff03XyC2MgndeME5SM_VgTagjQFEqEZm-NeLu71mdYS87P4m_NO_HLpQ1q29yiDKnBZJgLxDXuDQk3vZbac199LomBaet0-HQF7EoMiheltpwJMH8xVN5v85CqdF5KKWX3lprDuxo=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFE5pWnf6pmyuYjUtZ3JRNNhu44mB34rw8XtJuubUp-avOIWqzA1Sesd8HWqWzx54_DO7fw6sNCrcLbPpV4_QFxDGaiEGvHQL8kNRqmAHh2CXEAQHu8RocRtSMMh2gcr8pe36x3VhtS2h4GoVJgbAK9JwsR_1OOB8T0BE5wsKqu4MCUSCiUO3LVC-O8Rn_MQIHAPUUydX8rYG8lTRSoQcwrK_sqep7QbqcXTbA=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEiPPc6ivofyGhnO6cFbs19xYO8eZsXLuMrERZo9Lgm51cIuDDH5U3W7VXzvJqAytdUA0pHg-SvIRNp5-gphMr5AIYF7qBsvKh0xTkv7sAxzAzpxA1m5caNYGzP-5oRpkx6Qa3v6l9nh0uiNg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1WZo7zwRDK9zcm7o6195yTGg2rLZMTUEKZgInjtaOKwUtfZ3eLK20e3-BVwKajLhZg6oVSlPPnntf349qOSUeJAvBCMF-tP75BkwBAY7eqb8-yuNX3KxIWoqK0DVEksGK48oPLX6i6Q==)
- [scigantic.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH65LmQ4p9iouTFw0JwhydcCa2xK-a3_bF4i7190zY8ZMTeQ0j7XywLGUDKMKCqtn2lPyv6vISnYy6_IWjxZgXoBWr0U3V431PMBkc-390ZPqKWP6srXClYTJrRTO7dLtHG3HbjlQOa2Hs-fleHojjSMthq29tYJg==)
- [https://chemrxiv.org/engage/api-gateway/chemrxiv/assets/orp/resource/item/6632dbbb91aefa6ce1ea4eb7/original/MLXDM_JPC_perspective.pdf](https://chemrxiv.org/engage/api-gateway/chemrxiv/assets/orp/resource/item/6632dbbb91aefa6ce1ea4eb7/original/MLXDM_JPC_perspective.pdf)
- [https://digestai.news/article/high-quality-high-information-datasets-for-universal-atomistic-](https://digestai.news/article/high-quality-high-information-datasets-for-universal-atomistic-)
- [http://arxivdaily.com/thread/70155](http://arxivdaily.com/thread/70155)
