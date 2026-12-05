# Gemini (gemini-4-carbon): search 13, Benchmarking Illusions, Data Leakage, and Extreme-Value Artifacts

*Gemini (gemini-4-carbon)'s literature search for area 13 of 13 of [its brainstorm](brainstorm.md), "Benchmarking Illusions, Data Leakage, and Extreme-Value Artifacts" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 13 min 52 s (15291 input and 31795 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched peer-reviewed chemistry and machine-learning journals, arXiv and ChemRxiv preprints, NeurIPS/ICML/ICLR proceedings, foundation-model release papers, and quantitative technical benchmark blogs (such as Rowan Scientific's *NNP Arena* and blog series) from 2020 through December 2026 using queries targeting validation-metric disconnects, dataset overlap and train–test leakage, quantum-mechanical (QM) reference confounding, non-conservative/single-point leaderboard gaming, and extreme-value ("winner's curse") selection artifacts. The literature covers the disconnect between static in-distribution (IID) force/energy mean absolute error (MAE) and simulation stability very thoroughly, and 2025–2026 studies have begun systematically quantifying training-to-benchmark data leakage (especially for `OMol25`-era foundation models) and DFT-versus-$\text{CCSD(T)}$ error-floor confounding. Our search also surfaced three failure modes not isolated in the initial brainstorm: (1) total-force RMSE masking large relative errors in weak intermolecular forces, (2) equilibrium-only and electronic-energy-only benchmark selection biases, and (3) leaderboard gaming via non-conservative direct-force heads and unrelaxed single-point clash artifacts. By contrast, while extreme-value false-positive enrichment is well measured on inorganic stability hulls and qualitatively seen in small-molecule global-minimum over-stabilization, formal order-statistics ("winner's curse") audits of top-$k$ pharmaceutical conformer or docking-pose screens remain largely absent from the literature, and recent organic crystal structure prediction (CSP) papers provide notable counter-evidence for well-represented chemotypes.

## Disconnect Between Static IID Validation MAE and Downstream Chemical Observables

- **Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations** — Xiang Fu, Zhenghao Wu, Wujie Wang, et al. (2023), *Transactions on Machine Learning Research*.
  - **Identifiers:** DOI: none (arXiv DataCite only); arXiv: `2210.07237`; URL: https://arxiv.org/abs/2210.07237.
  - **Claim:** Standard MLIP benchmarks rely on held-out force and energy prediction errors from static trajectories, which correlate poorly with a model's ability to run stable molecular dynamics (MD) or recover equilibrium structural and dynamical observables. As the abstract states: *"We benchmark a collection of state-of-the-art (SOTA) ML FF models and illustrate, in particular, how the commonly benchmarked force accuracy is not well aligned with relevant simulation metrics."*
  - **What was tested:** State-of-the-art GNN and kernel force fields (`SchNet`, `DimeNet`, `PaiNN`, `SphereNet`, `ForceNet`, `GemNet-T`, `GemNet-dT`, `NequIP`, `sGDML`) evaluated on organic molecules (`MD17`), liquid water, alanine dipeptide, and a solid electrolyte (`LiPS`) against reference DFT/classical-MD radial distribution functions, Ramachandran free-energy surfaces, diffusivity, and MD survival time.
  - **Relevance to us:** Gas and liquid phases; directly tests small organic molecules, liquid water, and a solvated peptide (alanine dipeptide).
  - **Proposed fix:** Introduces the `MDsim` benchmark suite and recommends evaluating MD stability (time-to-failure) and ensemble thermodynamic/kinetic observables alongside static force MAE.
  - **Citation status:** checked.

- **Linear Atomic Cluster Expansion Force Fields for Organic Molecules: Beyond RMSE** — Dávid Péter Kovács, Cas van der Oord, Jiri Kucera, et al. (2021), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.1c00647`; ChemRxiv: `chemrxiv-2021-7qlf5`; URL: https://doi.org/10.1021/acs.jctc.1c00647.
  - **Claim:** Standard `MD17` and `ISO17` benchmarks draw training and test configurations from single-temperature equilibrium trajectories, so low test-set RMSE fails to reveal extrapolation breakdown on high-temperature dynamics, torsional barriers, vibrational normal modes, or stretched bonds. Models achieving sub-kcal/mol IID RMSE on 300 K conformers can diverge or distort dihedral profiles when tested at 600–1200 K.
  - **What was tested:** Linear `ACE`, `ANI-1x`, `ANI-2x`, `sGDML`, `FCHL19`, and classical MM force fields on `MD17`, `ISO17`, and the newly introduced flexible drug-like `3BPA` (3-(benzyloxy)pyridin-2-amine) benchmark across 300 K, 600 K, and 1200 K trajectories and 2D dihedral scans against DFT reference data.
  - **Relevance to us:** Gas phase; directly evaluates a flexible drug-like scaffold (`3BPA`) and organic molecules.
  - **Proposed fix:** Introduces temperature-extrapolation splits (`3BPA` trained at 300 K, tested at 600 K/1200 K and along 2D torsional scans) and smooth body-ordered polynomial bases (`ACE`).
  - **Citation status:** checked.

- **How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?** — Sina Stocker, Johannes Gasteiger, Florian Becker, et al. (2022), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ac9955`; ChemRxiv: posted 1 April 2022; URL: https://doi.org/10.1088/2632-2153/ac9955.
  - **Claim:** Low held-out test errors on comprehensive organic molecule datasets do not guarantee stable MD trajectories, and short validation runs miss delayed crashes. Quoted from the abstract: *"We find that low test set errors are not sufficient for obtaining stable dynamics and that severe pathologies sometimes only become apparent after hundreds of ps of dynamics."*
  - **What was tested:** `GemNet` architectures trained on subsets of varying size from the `QM7-x` database of organic molecules, tested in long-timescale and elevated-temperature gas-phase MD simulations against DFT reference behavior.
  - **Relevance to us:** Gas phase; directly tests equilibrium and non-equilibrium organic molecules from `QM7-x`.
  - **Proposed fix:** Scaling training-set configurational diversity (sufficiently large non-equilibrium training sets) and validating with multi-hundred-picosecond high-temperature MD rollouts.
  - **Citation status:** checked.

- **How to validate machine-learned interatomic potentials** — Joe D. Morrow, John L. A. Gardner, and Volker L. Deringer (2023), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0139611`; arXiv: `2211.12484`; URL: https://doi.org/10.1063/5.0139611.
  - **Claim:** Aggregate numerical metrics (RMSE, MAE, and $R^2$ parity plots across wide energy ranges) obscure system-size scaling artifacts, train–test correlation, and catastrophic "false minima" or "false maxima" on the potential energy surface. Quoted from the abstract: *"With the growing availability of these methods there arises a need for careful validation, particularly for physically agnostic models - that is, for potentials which extract the nature of atomic interactions from reference data."*
  - **What was tested:** `GAP` and neural-network potentials demonstrated on carbon, silicon, and condensed-phase phases using numerical error decompositions, system-size scaling tests, random structure searching (`AIRSS`), and high-pressure compression MD against DFT.
  - **Relevance to us:** Solid and liquid phases; although illustrated on elemental/inorganic condensed matter, the mathematical demonstrations—how $R^2$ is inflated by wide energy spans, how per-atom RMSE shrinks artificially with $1/\sqrt{N}$ for uncorrelated local errors, and how global optimization traps trajectories in spurious "false minima"—apply identically to organic conformer ensembles, explicit-solvent boxes, and molecular crystal searches.
  - **Proposed fix:** A multi-stage validation protocol combining domain-partitioned error distributions, intensive/size-scaling checks, random structure searches (`AIRSS`) to expose false minima, and high-compression MD stress tests.
  - **Citation status:** checked.

- **Data efficiency and extrapolation trends in neural network interatomic potentials** — Joshua A. Vita and Daniel Schwalbe-Koda (2023), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/acf115`; arXiv: `2302.05823`; URL: https://doi.org/10.1088/2632-2153/acf115.
  - **Claim:** Modern equivariant architectures converge to nearly indistinguishable held-out test errors, yet diverge sharply in out-of-distribution (OOD) extrapolation and MD stability depending on optimization hyperparameters and loss-landscape geometry. Quoted from the abstract: *"Using the 3BPA dataset, we uncover trends in NNIP errors and robustness to noise, showing these metrics are insufficient to predict MD stability in the high-accuracy regime."*
  - **What was tested:** `NequIP`, `MACE`, `Allegro`, and `SchNet` models with varied force/energy loss weights and training sizes on the flexible drug-like `3BPA` dataset across 300–1200 K against DFT forces/energies and MD survival metrics.
  - **Relevance to us:** Gas phase; directly evaluates drug-like organic conformational extrapolation (`3BPA`).
  - **Proposed fix:** Proposes loss-landscape entropy (flatness of the parameter-space loss basin) as a diagnostic that predicts OOD generalization and data efficiency better than held-out test RMSE.
  - **Citation status:** checked.

- **EGraFFBench: evaluation of equivariant graph neural network force fields for atomistic simulations** — Vaibhav Bihani, Sajid Mannan, Utkarsh Pratiush, et al. (2024), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/d4dd00027g`; arXiv: `2310.02428`; URL: https://doi.org/10.1039/d4dd00027g.
  - **Claim:** Across equivariant message-passing and transformer force fields, static energy/force test accuracy neither identifies a universally superior architecture nor guarantees stable dynamics or faithful structural correlations under temperature, phase, or composition shifts. Quoted from the abstract: *"Interestingly, evaluation of the EGraFF models based on dynamic simulations reveals that having a lower error on energy or force does not guarantee stable or reliable simulation or faithful replication of the atomic [configurations]."*
  - **What was tested:** Six equivariant architectures (`NequIP`, `Allegro`, `BOTNet`, `MACE`, `Equiformer`, `TorchMD-Net`) across 10 datasets including organic molecules (`3BPA`, acetylacetone, `MD17`, `QM9`) and disordered/crystalline solids (`LiPS20`, `SiO2`) against ab initio MD trajectories.
  - **Relevance to us:** Gas, liquid, and solid phases; directly includes flexible drug-like and reactive H-transfer organic benchmarks (`3BPA`, acetylacetone).
  - **Proposed fix:** Introduces four simulation-quality metrics (including energy/force violation rates and Wasserstein distance on structural distributions) and OOD temperature/structure splits.
  - **Citation status:** checked.

- **Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery** — Kavindri Ranasinghe, Adam L. Baskerville, Geoffrey P. F. Wood, et al. (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c01150`; arXiv: `2503.11537`; URL: https://doi.org/10.1021/acs.jcim.5c01150.
  - **Claim:** Models trained on identical quantum-chemical data that converge to comparable single-point validation RMSE ($\sim 1.9\text{ kcal/mol}$) exhibit starkly different physical failures in large-displacement normal-mode scans, gas-phase MD, water-dimer dissociation, bulk liquid water, and protein–ligand interaction scoring. Specifically, published small `MACE-OFF23` and reduced-parameter `MACE` models showed large deviations along large normal-mode displacements or gas-phase MD instabilities despite low equilibrium test errors.
  - **What was tested:** Eight custom `ANI-2x`-dataset potentials (`ANI` and `MACE` architectures) alongside pretrained `ANI-2x`, `ANI-1ccx`, `MACE-OFF23`, and `AIMNet2` across 14 organic benchmark molecules, drug-like scaffolds, water dimers, condensed-phase liquid water, and protein–ligand complexes against QM references.
  - **Relevance to us:** Gas and liquid phases; written specifically by industrial drug-discovery practitioners (Recursion/Exscientia) for small-molecule, water, and protein–ligand workflows.
  - **Proposed fix:** Proposes a tiered pre-deployment screening battery (large-amplitude normal-mode scans, dimer scans, gas/liquid MD, and pocket interaction checks) before trusting any NNP in free-energy or MD campaigns.
  - **Citation status:** checked.

- **MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials** — Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: none; arXiv: `2511.20487`; URL: https://arxiv.org/abs/2511.20487.
  - **Claim:** Fragmented static error reporting prevents fair comparison of pretrained molecular foundation models across real biomolecular and condensed-phase tasks, where rankings shift substantially between small-molecule energetics, liquid structure, and flexible peptide dynamics.
  - **What was tested:** Pretrained foundation models including `UMA-Small`, `MACE-OFF`, `MACE-MP`, and internal `JAX` (`MACE`, `NequIP`, `eSEN`, `ViSNet`) models across curated tasks spanning small organic molecules (`Wiggle150`, `Transition1x`), molecular liquids, flexible peptides, and proteins.
  - **Relevance to us:** Gas and liquid phases; directly targets organic compounds, molecular liquids, flexible peptides, and proteins.
  - **Proposed fix:** Releases `MLIPAudit`, an open-source standardized downstream validation pipeline and leaderboard decoupled from training-set validation splits.
  - **Citation status:** checked.

- **LAMBench: A Benchmark for Large Atomistic Models** — Anyang Peng, Chun Cai, Mingyu Guo, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: none; arXiv: `2504.19578`; URL: https://arxiv.org/abs/2504.19578.
  - **Claim:** Domain-specific static benchmarks overestimate how close current "universal" Large Atomistic Models are to a true universal potential energy surface, masking sharp cross-domain generalization drops and non-conservative simulation failures. Quoted from the abstract: *"We benchmark ten state-of-the-art LAMs released prior to August 1, 2025, using LAMBench. Our findings reveal a significant gap between the current LAMs and the ideal universal potential energy surface."*
  - **What was tested:** Ten pretrained foundation models (`MACE`, `Orb`, `SevenNet`, `DPA`, `MatterSim`, etc.; `UMA` noted as excluded due to license terms) evaluated on cross-domain OOD tasks including `MD22` peptides (`Ac-Ala3-NHMe`), docosahexaenoic acid, stachyose, DNA base pairs, reactions, and solids against first-principles references.
  - **Relevance to us:** Gas, liquid, and solid phases; explicitly includes biomolecular complexes (`MD22` peptides, lipids, carbohydrates, DNA base pairs) alongside cross-domain transfer tests.
  - **Proposed fix:** Multi-domain simultaneous training, inference-time multi-fidelity conditioning, and mandatory conservative/differentiable calculator tasks in `LAMBench`.
  - **Citation status:** checked.

- **Integrating machine learning interatomic potentials with batched optimization for crystal structure prediction** — Chengxi Zhao, Zhaojia Ma, Dingrui Fan, et al. (2026), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/d6dd00016a`; ChemRxiv: `chemrxiv-2025-fqs7n`; URL: https://doi.org/10.1039/d6dd00016a.
  - **Claim:** Foundation MLIPs that display very similar equilibrium lattice-energy accuracy produce strikingly different success rates when relaxing and ranking thousands of trial organic molecular crystals from wide density ranges. Quoted from the abstract: *"Importantly, our results suggest that MLIPs with comparable equilibrium-energy accuracy can yield strikingly different CSP outcomes, indicating that predictive success may depend not only on local energy fidelity but also on how the MLIP energy surface is organised."*
  - **What was tested:** Five foundation MLIPs (`MACE-OFF-small`, `Orb`, `SevenNet`, `Eqnorm`, `MatRIS`) inside the `BOMLIP-CSP` framework across 34 experimental organic molecular crystal structures from six CCDC CSP Blind Tests (including polymorphic hydrates such as 3,4,5-trihydroxybenzoic acid monohydrate, System XXI).
  - **Relevance to us:** Solid phase; directly evaluates pharmaceutical-like organic molecular crystals and hydrates.
  - **Proposed fix:** Evaluates global basin organization and experimental polymorph recall across unbiased density sweeps via `BOMLIP-CSP` rather than relying on local equilibrium energy MAE.
  - **Citation status:** checked.

## Total-Force Metrics Masking Weak Intermolecular Errors and Equilibrium-Only Benchmark Bias

*(Note: These two closely related benchmark illusions expand beyond our Step 1 brainstorm.)*

- **Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent** — Ioan-Bogdan Magdău, Daniel J. Arismendi-Arrieta, Holly E. Smith, et al. (2023), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-023-01100-w`; URL: https://doi.org/10.1038/s41524-023-01100-w.
  - **Claim:** In molecular liquids, total atomic force vectors are dominated by stiff covalent intramolecular vibrations, so reporting a low total-force RMSE hides large fractional errors in the weak intermolecular forces that govern NPT liquid density and diffusivity. Models trained on static classical-MD snapshots with good total-force RMSE suffer bubble/cavitation instabilities or large density errors in NPT MD.
  - **What was tested:** `GAP`/`SOAP` machine-learned potentials on pure and binary organic carbonate solvents (ethylene carbonate / ethyl methyl carbonate) against periodic DFT dimers, rigid-molecule volume scans, and NPT liquid densities.
  - **Relevance to us:** Liquid phase; directly models polar organic solvents and introduces the intramolecular/intermolecular force-error decomposition now standard for organic MLIPs.
  - **Proposed fix:** Explicitly decomposing force errors into intramolecular, molecular-center-of-mass (translational intermolecular), and torque (rotational intermolecular) RMSE components, combined with iterative active learning.
  - **Citation status:** checked.

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099`; arXiv: `2312.15211`; URL: https://doi.org/10.1021/jacs.4c07099.
  - **Claim:** Standard literature benchmarks report total force errors, which reflect ~1–2% relative error on stiff intramolecular forces while masking 5–10% (or worse) relative errors on weak intermolecular forces in organic dimers, water clusters, and solvated biomolecules; additionally, DFT torsional error ($0.2\text{ kcal/mol}$ vs. $\text{CCSD(T)}$) sets a hard theoretical ceiling on any benchmark comparing DFT-trained MLIPs against coupled-cluster references.
  - **What was tested:** `MACE-OFF23` (Small, Medium, Large) compared against `ANI-2x` and reference $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$ DFT and coupled-cluster benchmarks across `SPICE`, `QMugs`, `DES370K`, biaryl/drug torsion scans, organic liquids, molecular crystals, and solvated peptides/proteins.
  - **Relevance to us:** Gas, liquid, and solid phases; directly covers drug-like molecules, organic solvents, molecular crystals, and solvated proteins.
  - **Proposed fix:** Advocates reporting separated intermolecular translational/rotational force RMSEs and benchmarking MLIPs both against their own training DFT and against coupled-cluster/experimental observables.
  - **Citation status:** checked.

- **Limitations of Cluster-Trained MLIPs for Liquid Density and Diffusivity** — Viktor Svahn, Ioan-Bogdan Magdău, Samuel P. Niblett, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c02043`; URL: https://doi.org/10.1021/acs.jctc.5c02043.
  - **Claim:** Cluster-trained `MACE` potentials achieve lower per-atom validation energy RMSE ($0.4\text{–}0.6\text{ meV/atom}$) than periodic-trained `MACE` potentials ($0.7\text{–}1.0\text{ meV/atom}$) and comparable overall validation force RMSE ($\sim 17\text{–}22\text{ meV/Å}$), yet exhibit larger relative errors in the small-force intermolecular regime and fail to match periodic-trained liquid densities and self-diffusivities due to truncated cluster coordination environments.
  - **What was tested:** Multiple `MACE` models trained on gas-phase solvent clusters versus periodic liquid boxes across several functionals (`PBE-D3`, `PBE-D2`, `B97-D3`, `ωB97X-D3`) for organic solvents (ethylene carbonate and ethyl methyl carbonate).
  - **Relevance to us:** Liquid phase; directly explains why molecular foundation models trained on vacuum clusters (`SPICE`, `OMol25`) look deceptively accurate on cluster validation RMSEs while drifting in bulk organic solvent NPT simulations.
  - **Proposed fix:** Stratifying force errors by DFT force magnitude, inspecting cluster compactness/coordination distributions, and incorporating periodic condensed-phase reference data.
  - **Citation status:** checked.

- **Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers** — Rebecca R. Brew, Ian A. Nelson, Meruyert Binayeva, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00015`; URL: https://doi.org/10.1021/acs.jctc.5c00015.
  - **Claim:** Conventional conformer benchmarks (`Folmsbee`, `GMTKN55` conformer sets) sample only relaxed near-equilibrium minima, creating an illusion of sub-$0.5\text{ kcal/mol}$ conformer accuracy that collapses on distorted, strained geometries encountered in MD and reaction exploration. On `Wiggle150`, models with superior equilibrium conformer MAE (such as `MACE-Osaka24-large-D3BJ`, $0.38\text{ kcal/mol}$ on `Folmsbee`) jump to $4.88\text{ kcal/mol}$ MAE, inverting rankings relative to `AIMNet2` ($0.54\text{ kcal/mol}$ on `Folmsbee` vs. $2.35\text{–}2.39\text{ kcal/mol}$ on `Wiggle150`) and `ANI-2x` ($4.41\text{ kcal/mol}$). Quoted from the abstract: *"Accurate benchmarks are key to assessing the accuracy and robustness of computational methods, yet most available benchmark sets focus on equilibrium geometries, limiting their utility for applications involving nonequilibrium structures such as ab initio molecular dynamics and automated reaction-path exploration."*
  - **What was tested:** Pretrained NNPs (`AIMNet2`, `ANI-2x`, `MACE` variants, later `Egret-1`, `UMA`, `eSEN`, `OrbMol`), semiempirical methods (`GFN2-xTB`), MM force fields, and dozens of DFT functionals on 150 metadynamics-sampled strained conformers of three pharmaceuticals/biomolecules (adenosine, benzylpenicillin, and efavirenz) against $\text{DLPNO-CCSD(T)/CBS}$ references.
  - **Relevance to us:** Gas phase; directly tests three drug and nucleoside molecules (adenosine, benzylpenicillin, efavirenz) under high bond, angle, and dihedral strain.
  - **Proposed fix:** Benchmarking NNPs on metadynamics-generated high-strain conformer ensembles (`Wiggle150`) alongside equilibrium conformer sets.
  - **Citation status:** checked.

- **Beyond MD17: the reactive xxMD dataset** — Zihan Pengmei, Junyu Liu, and Yinan Shu (2024), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-024-03019-3`; arXiv: `2308.11155`; URL: https://doi.org/10.1038/s41597-024-03019-3.
  - **Claim:** `MD17` and `rMD17` severely under-sample internal-coordinate deformations by restricting trajectories to thermally narrow ground-state equilibrium wells, AND standard random time-series splits leak temporally correlated trajectory frames between training and test sets—yielding artificially tiny MAEs that soar when the same equivariant architectures are tested on reactive trajectories.
  - **What was tested:** Equivariant neural force fields (`NequIP`, `MACE`, `Allegro`, `PaiNN`, `SchNet`, etc.) re-evaluated on non-adiabatic reactive trajectories of four photoactive/reactive organic molecules (azobenzene, dithiophene, malonaldehyde, and stilbene) labeled with both multireference `CASSCF` and unrestricted `M06` DFT (`xxMD`), compared against `MD17`/`rMD17`.
  - **Relevance to us:** Gas phase; directly covers organic isomerization, proton transfer, and photoswitchable scaffolds (azobenzene, stilbene, malonaldehyde, dithiophene).
  - **Proposed fix:** Introduces temporally aware splitting and the `xxMD` benchmark spanning reactants, transition states, products, and conical intersections.
  - **Citation status:** checked.

- **Are we measuring the right thing? Evaluation practice for machine-learned transition states and reaction barriers** — Dinesh Kumar Sain (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15009215/v1`; ChemRxiv: `chemrxiv.15009215`; URL: https://doi.org/10.26434/chemrxiv.15009215/v1.
  - **Claim:** Reported organic reactivity benchmarks claiming $<0.1\text{ Å}$ TS RMSDs, $\sim 1\text{ kcal/mol}$ barrier MAEs, and $>90\%$ search success suffer from four pervasive evaluation illusions: (1) scoring 0 K electronic barriers ($\Delta E^\ddagger$) rather than finite-temperature free-energy barriers ($\Delta G^\ddagger$), which differ by more than the target $1\text{ kcal/mol}$ threshold; (2) skipping intrinsic reaction coordinate (IRC) verification on 5 of 6 standard TS datasets; (3) hub-molecule and substituent near-duplicate leakage across nominal molecule-level splits; and (4) unweighted barrier MAEs that ignore exponential kinetic sensitivity and network error propagation on hub intermediates. Quoted from the abstract: *"We argue that a reported accuracy is a distance to a reference, summarised by one statistic, on one split, and that each of these choices can materially change apparent performance."*
  - **What was tested:** Meta-analysis and audit across five small-molecule organic DFT transition-state datasets, one catalysis benchmark, `GMTKN55` justification practices, and the ML reactivity/NNP models benchmarked on them.
  - **Relevance to us:** Gas phase (with implications for solution kinetics); directly audits organic small-molecule transition-state and barrier benchmarks.
  - **Proposed fix:** Proposes an eight-item reporting checklist with pass conditions, mandatory IRC connectivity verification, reaction-network/hub-aware splitting, and a kinetically sensitivity-weighted barrier metric.
  - **Citation status:** checked.

## Leaderboard Gaming via Non-Conservative Shortcuts and Unrelaxed Single-Point Protocols

*(Note: This failure mode expands beyond our Step 1 brainstorm by showing how inference shortcuts and unrelaxed benchmark geometries distort leaderboards.)*

- **Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction** — Xiang Fu, Brandon M. Wood, Luis Barroso-Luque, et al. (2025), *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*.
  - **Identifiers:** DOI: none; arXiv: `2502.12147`; URL: https://arxiv.org/abs/2502.12147.
  - **Claim:** *(Mixed: exposes a benchmark illusion and provides counter-evidence once controlled.)* Direct-force (non-conservative) architectures dominate static validation loss and 0 K leaderboard metrics (`OC20`, `OC22`, `Matbench Discovery`), breaking the correlation between test-set MAE and physical property accuracy; however, *among models that pass an NVE MD energy-conservation test*, test-set MAE correlates strongly with downstream vibrational entropy, thermal conductivity, and stability. Quoted from the abstract: *"However, lower errors on held out test sets do not always translate to improved results on downstream physical property prediction tasks. In this paper, we propose testing MLIPs on their practical ability to conserve energy during molecular dynamic simulations. If passed, improved correlations are found between test errors and their performance on physical property prediction tasks."*
  - **What was tested:** Conservative vs. direct-force `eSEN` ablations and competing foundation models across `SPICE-MACE-OFF` (organic molecules), `MD22` (biomolecules/supramolecules), `TM23`, `Matbench Discovery`, and `MDR` phonons.
  - **Relevance to us:** Gas and solid phases; directly evaluates `SPICE-MACE-OFF` organic molecules and `MD22` peptides/biomolecules, and introduces the `eSEN` backbone used in `OMol25` and `UMA`.
  - **Proposed fix:** Gate benchmark leaderboards with an OOD NVE energy-conservation check, enforce conservative gradient forces ($\mathbf{F} = -\nabla E$) with smooth spherical-harmonic representations, and optionally pretrain with direct forces before conservative fine-tuning.
  - **Citation status:** checked.

- **The dark side of the forces: assessing non-conservative force models for atomistic machine learning** — Filippo Bigi, Marcel F. Langer, and Michele Ceriotti (2025), *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*.
  - **Identifiers:** DOI: none; arXiv: `2412.11569`; URL: https://arxiv.org/abs/2412.11569.
  - **Claim:** Direct-force models (`Orb` and non-conservative `PET-NC`) achieve deceptively strong force/energy test MAEs at lower cost, creating a benchmark illusion of favorable speed–accuracy trade-offs while failing line-search geometry optimizations on `QM9` organic molecules and liquid water and violating kinetic equipartition in thermostatted liquid water MD (e.g., `Orb` under SVR thermostatting holds H atoms at $336\text{ K}$ and O atoms at $230\text{ K}$ for a $300\text{ K}$ target). Quoted from the abstract: *"Several recent works have questioned this physically constrained approach, suggesting that directly predicting the forces yields a better trade-off between accuracy and computational efficiency, and that energy conservation can be learned during training. ... We identify and demonstrate several fundamental issues, from ill-defined convergence of geometry optimization to instability in various types of molecular dynamics."*
  - **What was tested:** `Orb` and conservative vs. non-conservative `PET` (`Point Edge Transformer`) potentials on `QM9` organic molecules, bulk liquid water, and solids.
  - **Relevance to us:** Gas and liquid phases; directly demonstrates geometry-optimization failures on `QM9` organic molecules and species-specific temperature corruption in explicit liquid water.
  - **Proposed fix:** Direct-force pretraining followed by conservative backpropagation fine-tuning, and multiple-time-stepping (MTS) hybrid inference combining fast direct forces at inner steps with conservative force corrections at outer steps.
  - **Citation status:** checked.

- **Which Optimizer Should You Use With NNPs?** *(Technical Blog)* — Ari Wagen and Corin Wagen (2025), *Rowan Scientific Blog*.
  - **Identifiers:** DOI: none; arXiv: none; URL: https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps.
  - **Claim:** High single-point energy benchmark rankings do not predict whether an NNP can converge routine molecular geometry optimizations without spurious imaginary frequencies. Specifically, `OrbMol` (`Orb-v3 Conservative OMol`) achieved an Overall single-point benchmark score of $1.45$ on Rowan's *NNP Arena*—nearly matching `UMA` ($1.32\text{–}1.37$) and `eSEN` ($1.35$) across `GMTKN55`, `Folmsbee`, `TorsionNet206`, and `Wiggle150`—yet failed to complete Cartesian `Sella` optimizations (`fmax = 0.01 eV/Å`, max 250 steps) across a 25-molecule drug-like test set due to subtle PES roughness.
  - **What was tested:** `OrbMol`, `UMA`, `eSEN`, `AIMNet2`, and `MACE-OFF` paired with four optimizers (`ASE L-BFGS`, `geomeTRIC` in Cartesian and TRIC coordinates, and `Sella` in Cartesian and internal coordinates) on 25 perturbed drug-like organic molecules, tracking convergence rate, step count, and residual imaginary frequencies.
  - **Relevance to us:** Gas phase; directly tests 25 drug-like organic molecules on routine medicinal-chemistry geometry optimization and frequency verification.
  - **Proposed fix:** Benchmarking optimization completion and imaginary-mode counts explicitly (Rowan *NNP Arena* Molecular Optimization leaderboard), and using `ASE L-BFGS` or internal-coordinate `Sella` rather than default Cartesian quasi-Newton settings.
  - **Citation status:** checked.

- **Testing Binding-Affinity Prediction in Rowan** *(Technical Blog)* — Zachary Fried (2026), *Rowan Scientific Blog*.
  - **Identifiers:** DOI: none; arXiv: none; URL: https://www.rowansci.com/blog/testing-binding-affinity-prediction-in-rowan.
  - **Claim:** Benchmarking NNP protein–ligand interaction energies ($E_{\text{int}} = E_{\text{complex}} - E_{\text{pocket}} - E_{\text{ligand}}$) reveals three distinct benchmarking traps: (1) scoring supplied unoptimized crystallographic/modeled poses produces inverted or near-zero affinity correlations on clash-containing targets—local ligand relaxation flips correlation from $-0.27$ to $+0.43$ on `CDK2`, $-0.12$ to $+0.41$ on `BACE`, and $+0.16$ to $+0.56$ on `MCL1` (where 8/16 `CDK2` and 7/42 `MCL1` poses contain $>1\text{ Å}$ heavy-atom steric clashes); (2) two `OMol25` models with virtually identical small-molecule benchmark scores diverge sharply on `BACE` (`eSEN` $r = 0.41$ vs. `UMA` $r = -0.01$); and (3) congeneric-series success (mean $r = 0.49$ across 8 JACS targets) fails to transfer to diverse hit-vs.-decoy virtual screening (`DUDE-Z`) because omitted solvation and entropy terms no longer cancel across dissimilar scaffolds.
  - **What was tested:** `OMol25`-trained `eSEN` and `UMA`, semiempirical `PM6-D3H4X/COSMO2`, and ML scoring functions (`GNINA`, `AEV-PLIG`, `Nesso-1`) compared against SandboxAQ's `TAQO` NNP study and experimental $\Delta G_{\text{bind}}$ across 8 JACS RBFE protein targets (`BACE`, `CDK2`, `JNK1`, `MCL1`, `p38`, `PTP1B`, `thrombin`, `TYK2`; 199 ligands) plus `DUDE-Z` hit-classification sets.
  - **Relevance to us:** Condensed/biomolecular phase; directly evaluates medicinal-chemistry lead-optimization (`JACS` RBFE) and virtual-screening (`DUDE-Z`) protein–ligand benchmarks.
  - **Proposed fix:** Mandatory local pocket-constrained ligand relaxation prior to NNP single-point scoring, and restricting bare $\Delta E_{\text{int}}$ ranking to close congeneric series rather than diverse hit-finding libraries.
  - **Citation status:** checked.

## Training-to-Benchmark Data Leakage, Correlated Splits, and Memorization vs. Generalization

- **Critical benchmarking of machine-learned interatomic potentials for intermolecular and noncovalent interactions** — Kamal Singh Nayal, Ilkwon Cho, and Olexandr Isayev (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/aea39f`; ChemRxiv: `chemrxiv.15000203`; URL: https://doi.org/10.1088/2632-2153/aea39f.
  - **Claim:** Systematic overlap detection across 21 gold-standard non-covalent interaction benchmarks proves that partial training-to-benchmark data leakage substantially inflates apparent accuracy for all evaluated foundation MLIPs—most severely for models trained on `OMol25`—while differing training DFT functionals create distinct irreducible error floors relative to $\text{CCSD(T)/CBS}$ targets. Quoted from the abstract: *"First, partial overlap between training and benchmark data, quantified here through systematic overlap detection, inflates apparent accuracy for all models, most strongly for those trained on the OMol25 data. Second, differences in the density functional theory reference level used for MLIP training establish distinct and irreducible error floors relative to the CCSD(T)/CBS targets, meaning that superior benchmark performance may in part reflect closer proximity of the training functional to the reference method rather than stronger modeling capability."*
  - **What was tested:** Five pretrained MLIPs—`AIMNet2(2023)`, `AIMNet2(2025)`, `MACE-OFF23(M)`, `MACE-OMol`, and `UMA-S-OMol`—evaluated across 21 non-covalent datasets (including hydrogen-bonded, dispersion/$\pi$-stacked, $\sigma$-hole, ionic/charge-transfer, repulsive non-equilibrium, and large supramolecular `S12L` and `L7` sets) against $\text{CCSD(T)/CBS}$ reference energies.
  - **Relevance to us:** Gas and supramolecular/condensed-relevant dimers and host–guest complexes (`S12L`, `L7`); directly covers drug-relevant H-bonding, $\pi$-stacking, $\sigma$-hole halogen/chalcogen interactions, and ions.
  - **Proposed fix:** Systematic structural/chemical overlap auditing to separate leaked vs. strictly unseen test subsets (identifying $\sigma$-hole complexes as having the lowest training overlap and highest discriminative power for true generalization) alongside explicit accounting for each model's training-DFT error floor.
  - **Citation status:** checked.

- **Benchmarking Compositional Generalisation for Machine Learning Interatomic Potentials** — Amir Masoud Nourollah, Irtaza Khalid, Stefano Leoni, et al. (2026), *Advances in Neural Information Processing Systems 39 (NeurIPS 2026)*.
  - **Identifiers:** DOI: none; arXiv: `2605.08988`; URL: https://arxiv.org/abs/2605.08988.
  - **Claim:** High force and energy precision on standard molecular splits reflects pattern interpolation over familiar scaffolds rather than compositional mastery of chemical physics: when tested on unseen combinations, fusions, duplications, or chain extensions of training fragments, OOD errors jump by roughly an order of magnitude even for foundation models pretrained on millions of molecules. Quoted from the abstract: *"Our empirical analysis shows that the considered tasks are highly challenging for state-of-the-art models, with errors on out-of-distribution examples often an order of magnitude higher than on in-distribution examples, even when using foundation models that have been pre-trained on millions of molecules."*
  - **What was tested:** State-of-the-art GNN/Transformer MLIPs trained from scratch and fine-tuned/zero-shot molecular foundation models across five compositional generalization tasks (fragment chain extension, fragment fusion, fragment duplication, fragment combination, and auxiliary fragment fission) relabeled with `ORCA` DFT trajectories.
  - **Relevance to us:** Gas phase; directly models medicinal-chemistry lead-optimization operations (fragment linking/fusion, homologous chain extension, substituent combination) on organic molecules.
  - **Proposed fix:** Releases a five-task compositional generalization benchmark and toolkit so architectures and fine-tuning protocols are evaluated on systematic fragment recombination rather than random molecule splits.
  - **Citation status:** checked.

- **MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform** — Yuan Chiang, Tobias Kreiman, Christine Zhang, et al. (2025), *Advances in Neural Information Processing Systems 38 (NeurIPS 2025)*.
  - **Identifiers:** DOI: none; arXiv: `2509.20630`; URL: https://arxiv.org/abs/2509.20630.
  - **Claim:** Because modern foundation MLIPs train on overlapping multi-million-structure DFT corpora computed with incompatible functionals, static test-set benchmarks suffer simultaneously from unquantified train–test data leakage and functional-specific reference bias. Quoted from the abstract: *"Machine learning interatomic potentials (MLIPs) have revolutionized molecular and materials modeling, but existing benchmarks suffer from data leakage, limited transferability, and an over-reliance on error-based metrics tied to specific density functional theory (DFT) references."*
  - **What was tested:** Leading universal/foundation MLIPs (`MACE-MP`/`MACE-MPA`, `Orb`, `MatterSim`, `SevenNet`, `CHGNet`, `EquiformerV2`, `Matlantis PFP`, etc.) across reference-agnostic physical soundness tests (homonuclear diatomics, short-range repulsion, symmetry/energy conservation, equations of state, MD stability under extreme conditions, and reactive hydrogen combustion).
  - **Relevance to us:** Gas, liquid, and solid phases; includes molecular diatomics, gas-phase reactive combustion dynamics, and general conservation/repulsion diagnostics directly applicable to organic simulation.
  - **Proposed fix:** Reference-agnostic, physics-based tasks (`MLIP Arena`) that test exact symmetries, conservation laws, asymptotic repulsive walls, and experimental observables independent of any single DFT training set.
  - **Citation status:** checked.

- **Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs** — Cameron J. Nickerson and Erin R. Johnson (2025), *Physical Chemistry Chemical Physics*.
  - **Identifiers:** DOI: `10.1039/d5cp00593k`; URL: https://doi.org/10.1039/d5cp00593k.
  - **Claim:** Evaluating a foundation organic potential only on crystal benchmarks whose monomers closely resemble `SPICE` training chemistry (such as `X23` small rigid molecules) creates a seductive illusion of general CSP readiness: across 28 blind-test targets and 12 helicenes, `MACE-OFF23(M)` ranks familiar neutral scaffolds well but fails dramatically on underrepresented functional groups (such as the diazo group in Blind Test Compound XVI, where local minima destabilize) and organic salts (Compound XXIV), while systematic unit-cell volume errors degrade composite `DFT//MACE` single-point re-ranking. Quoted from the abstract: *"The performance of MACE-OFF23(M) is found to be highly dependent on the particular compound, providing good accuracy for compounds similar to those in its training set, but failing dramatically for compounds containing unusual functional groups (such as diazo) and organic salts."*
  - **What was tested:** `MACE-OFF23(M)` geometry relaxations and lattice-energy rankings across candidate crystal pools for 28 compounds from the first seven CCDC CSP Blind Tests plus 12 helicenes, benchmarked against periodic `B86bPBE-XDM` DFT.
  - **Relevance to us:** Solid phase; directly tests pharmaceutical-style polymorphs, cocrystals, organic salts, and polyaromatic helicenes.
  - **Proposed fix:** Stratified benchmarking across functional-group rarity and ionic character, duplicate removal via `VC-PWDF` powder-diffraction similarity, and physically motivated long-range electrostatics.
  - **Citation status:** checked.

- **Enhancing the Quality and Reliability of Machine Learning Interatomic Potentials through Better Reporting Practices** — Tristan Maxson, Ademola Soyemi, Benjamin W. J. Chen, et al. (2024), *The Journal of Physical Chemistry C*.
  - **Identifiers:** DOI: `10.1021/acs.jpcc.4c00028`; arXiv: `2401.02284`; URL: https://doi.org/10.1021/acs.jpcc.4c00028.
  - **Claim:** Published MLIP studies routinely omit train–validation–test splitting provenance (allowing correlated MD frames to leak across splits), inconsistent per-atom vs. per-system error normalizations, outlier tails, and unconverged DFT filtration rules, making reported benchmark MAEs non-reproducible and incomparable across papers.
  - **What was tested:** Systematic methodological audit of reporting, data curation, splitting, validation, and deployment practices across the MLIP literature in chemistry, biology, and materials science.
  - **Relevance to us:** Gas, liquid, and solid phases; explicitly directed at chemistry, biology, and materials practitioners training or fine-tuning MLIPs.
  - **Proposed fix:** Provides a pre-publication reporting checklist requiring unsplit trajectory grouping, maximum/tail error histograms alongside MAE/RMSE, explicit DFT convergence criteria, and simulation-based validation.
  - **Citation status:** checked.

## Confounding NNP Approximation Error with QM Reference Error and Numerical Label Noise

*(See also **Nayal, Cho, & Isayev (2026)** above, which proves on 21 $\text{CCSD(T)/CBS}$ non-covalent datasets that differences in training DFT functionals impose irreducible error floors that confound cross-model leaderboard rankings, and **Kovács et al. (2025)** above, which isolates the $0.2\text{ kcal/mol}$ DFT vs. coupled-cluster torsional floor.)*

- **On the role of gradients for machine learning of molecular energies and forces** — Anders S. Christensen and O. Anatole von Lilienfeld (2020), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/abba6f`; arXiv: `2007.09593`; URL: https://doi.org/10.1088/2632-2153/abba6f.
  - **Claim:** When reference quantum-chemical labels contain numerical SCF convergence or integration-grid noise—as in the original `MD17` benchmark—models can appear to stall or, worse, force-only vs. energy+force comparisons become confounded by inconsistent energies and forces (`F != -grad E` in the reference labels themselves). Quoted from the abstract: *"The accuracy of any machine learning potential can only be as good as the data used in the fitting process."*
  - **What was tested:** `FCHL19` kernel potentials, `sGDML`, and energy- vs. force-trained regressors on small organic molecules (`MD17` vs. recomputed tight-convergence `rMD17` for aspirin, paracetamol, azobenzene, benzene, ethanol, malonaldehyde, naphthalene, salicylic acid, toluene, uracil).
  - **Relevance to us:** Gas phase; directly audits drug-like and organic benchmark molecules (aspirin, paracetamol, salicylic acid, uracil).
  - **Proposed fix:** Recomputed and released the noise-free `rMD17` dataset with tight DFT grids/SCF thresholds so NNP approximation error is not confounded with reference numerical noise.
  - **Citation status:** checked.

- **Assessing conformer energies using electronic structure and machine learning methods** — Dakota Folmsbee and Geoffrey Hutchison (2021), *International Journal of Quantum Chemistry*.
  - **Identifiers:** DOI: `10.1002/qua.26381`; ChemRxiv: `chemrxiv.11920914`; URL: https://doi.org/10.1002/qua.26381.
  - **Claim:** Evaluating conformer relative energies across 700+ organic molecules against `DLPNO-CCSD(T)` reveals two major benchmarking pitfalls: first, single-point energies evaluated on geometries from a mismatched method (e.g., MMFF vs. QM) correlate poorly due to stiff bond/angle mismatches; second, DFT-trained NNPs (`ANI-1x`, `ANI-2x`) inherit the systematic conformer errors of their training DFT functional/basis (`ωB97X/6-31G*`), whereas coupled-cluster transfer-learned `ANI-1ccx` narrows the gap toward `DLPNO-CCSD(T)` on `C, H, N, O` subsets.
  - **What was tested:** `ANI-1x`, `ANI-2x`, `ANI-1ccx`, classical force fields (`MMFF94`, `UFF`, `GAFF`, `OPLS`), semiempirical QM (`GFN2-xTB`, `PM7`), DFT functionals, and wave-function methods across 708 organic conformer ensembles (10 conformers each; 632 completed `DLPNO-CCSD(T)` subsets).
  - **Relevance to us:** Gas phase; widely used drug-like organic conformer ranking benchmark (`Folmsbee` set in Rowan *NNP Arena*).
  - **Proposed fix:** Benchmarking against `DLPNO-CCSD(T)` alongside the training DFT, reporting rank-correlation metrics ($R^2$ and Spearman $\rho$) per molecule rather than pooled total energies, and using coupled-cluster transfer learning.
  - **Citation status:** checked.

- **GEOM-drugs revisited: toward more chemically accurate benchmarks for 3D molecule generation** — Filipp Nikitin, Ian Dunn, David Ryan Koes, et al. (2025), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/d5dd00206k`; arXiv: `2505.00169`; URL: https://doi.org/10.1039/d5dd00206k.
  - **Claim:** Evaluating 3D drug-like conformers generated or relaxed by ML models using classical force fields (`MMFF94`) when the reference training data (`GEOM-Drugs`) were generated with `GFN2-xTB` introduces severe potential-energy-surface mismatch artifacts, alongside broken valency lookup tables and fragmented molecules in standard preprocessing scripts that corrupt leaderboard rankings. Quoted from the preprint abstract: *"However, current evaluation protocols suffer from critical flaws, including incorrect valency definitions, bugs in bond order calculations, and reliance on force fields inconsistent with the reference data."*
  - **What was tested:** Leading 3D molecular generative/conformer models evaluated on `GEOM-Drugs` by comparing `MMFF` energy drops versus `GFN2-xTB` relaxation energy gains, bond lengths, bond angles, and torsion distributions.
  - **Relevance to us:** Gas phase; directly addresses drug-like 3D conformer and strain-energy benchmarking (`GEOM-Drugs`), explaining why scoring ML/NNP geometries with a mismatched Hamiltonian (`MMFF` vs. `xTB`/DFT/NNP) manufactures artificial strain errors.
  - **Proposed fix:** Match the evaluation Hamiltonian (`GFN2-xTB` or the target QM/NNP level) to the reference PES, measure relaxation energy gain and internal-coordinate shifts ($\Delta r, \Delta\theta, \Delta\phi$), and purge fractured/invalid structures.
  - **Citation status:** checked.

## Extreme-Value Selection Bias ("Optimizer's Winner's Curse"), False Minima, and Counter-Evidence in Screening

- **A framework to evaluate machine learning crystal stability predictions** — Janosh Riebesell, Rhys E. A. Goodall, Philipp Benner, et al. (2025), *Nature Machine Intelligence*.
  - **Identifiers:** DOI: `10.1038/s42256-025-01055-1`; arXiv: `2308.14920`; URL: https://doi.org/10.1038/s42256-025-01055-1.
  - **Claim:** In high-throughput stability screening across ~257,000 candidate structures (`WBM`), low global regression MAE does not prevent high false-positive rates in the lowest-energy discovery tail near the convex hull ($0\text{ eV/atom}$), where negative-error outliers get preferentially selected as "most stable"; furthermore, models pretrained on overlapping external datasets (`Alexandria`) require segregated "non-compliant" leaderboards to prevent data leakage. Quoted from the abstract: *"We also identify a misalignment between regression metrics and task-relevant classification metrics. Accurate regressors can yield high false-positive [rates]..."*
  - **What was tested:** Universal MLIPs (`EquiformerV2`, `Orb`, `SevenNet`, `MACE`, `CHGNet`, `M3GNet`) and one-shot GNNs/random forests across `Materials Project` (`MPtrj`) training and protostructure-deduplicated `WBM` test crystals against DFT convex hulls.
  - **Relevance to us:** Solid phase (inorganic crystals, included for its general screening mechanism); the mathematical extreme-value selection mechanism—sorting $10^4\text{–}10^5$ minimized candidates by lowest predicted energy and taking the top-$k$ tail—applies directly to pharmaceutical polymorph screening, large-scale conformer searches, and docking pose rescoring, as does its strict `compliant` vs. `non-compliant` data-leakage governance.
  - **Proposed fix:** Evaluating precision/F1 and Discovery Acceleration Factor (`DAF`) on the top-$10\text{k}$ lowest-energy predictions against a reference DFT hull (not the model's own self-consistent hull), protostructure deduplication, and separating `compliant` vs. expanded-training models.
  - **Citation status:** checked.

- **Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins** — João Morado, Paul N. Mortenson, J. Willem M. Nissink, et al. (2023), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.2c01510`; URL: https://doi.org/10.1021/acs.jcim.2c01510.
  - **Claim:** On drug-like $\gamma$-fluorohydrins, `ANI-2x` systematically over-stabilizes global-minimum hydrogen-bonded conformers, which biases all relative conformer energies ($\Delta E_i = E_i - E_{\min}$) upward via reference-minimum anchoring; moreover, switching the QM benchmark reference from DFT to `MP2/6-311++G(2d,p)` inverts which force field (`GAFF` vs. tuned `GAFF.MOD` vs. `ANI-2x`) appears most accurate. Quoted from the abstract: *"The results and discussion presented in this study demonstrate that ANI-2x tends to predict stronger-than-expected hydrogen bonding and overstabilize global minima and shows problems related to inadequate description of dispersion interactions."*
  - **What was tested:** `ANI-2x` (gas phase and hybrid NNP/MM in chloroform), standard `GAFF`, and bespoke `ParaMol`-tuned `GAFF.MOD` on 10 $\gamma$-fluorohydrins against QM conformer energies (`ωB97X` and `MP2/6-311++G(2d,p)`) and experimental solution NMR $J$-coupling constants in chloroform.
  - **Relevance to us:** Gas and liquid (chloroform solution) phases; conducted with Astex Pharmaceuticals on fluorinated medicinal-chemistry motifs ($\gamma$-fluorohydrins).
  - **Proposed fix:** Validating conformational populations against experimental solution NMR observables ($^3J$ couplings) and multiple QM reference levels rather than relying solely on gas-phase $\Delta E$ relative to a single global minimum.
  - **Citation status:** checked.

- **Differentiable sampling of molecular geometries with uncertainty-based adversarial attacks** — Daniel Schwalbe-Koda, Aik Rui Tan, and Rafael Gómez-Bombarelli (2021), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-021-25342-8`; arXiv: `2101.11588`; URL: https://doi.org/10.1038/s41467-021-25342-8.
  - **Claim:** Even when an NNP closely matches reference DFT on held-out test sets, gradient-driven optimization can rapidly steer molecular geometries into high-likelihood, high-uncertainty pockets where the potential extrapolates erratically or forms spurious low-energy traps—demonstrating why exhaustive minimization/screening exposes tail errors invisible to static random sampling. Quoted from the abstract: *"However, NN predictions are only reliable within well-learned training domains, and show volatile behavior when extrapolating."*
  - **What was tested:** `SchNet`/GNN force fields and `ANI` potentials tested via differentiable adversarial optimization on ammonia inversion, alanine dipeptide collective variables, and organic guest molecules inside zeolites against DFT and `OPLS` references.
  - **Relevance to us:** Gas, biomolecular, and supramolecular host–guest phases (ammonia, alanine dipeptide, organic molecules in zeolites).
  - **Proposed fix:** Turns the failure mechanism into an active-learning cure: using differentiable uncertainty maximization ("adversarial attacks") to locate and relabel false minima/uncertain geometries without waiting for long MD crashes.
  - **Citation status:** checked.

- **FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms** *(Counter-evidence / Mixed)* — Vahe Gharakhanyan, Yi Yang, Luis Barroso-Luque, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: none; arXiv: `2508.02641`; URL: https://arxiv.org/abs/2508.02641.
  - **Claim:** *(Counter-evidence to catastrophic extreme-value "winner's curse" in organic CSP, with an OOD caveat.)* Minimizing and ranking thousands of randomly generated crystal packings (`Genarris 3.0`) purely with `UMA`—without any system-specific fine-tuning or final DFT re-ranking—does *not* flood rank #1 with unphysical false minima for typical organic scaffolds: across 28 semi-rigid and 10 flexible compounds (74 experimental polymorphs, including `ROY`), `FastCSP` recovers all known polymorphs within $5\text{–}9\text{ kJ/mol}$ of the global minimum, failing mainly on OOD motifs like diazo Target XVI ($<0.1\%$ of `OMC25` training molecules). Quoted from the abstract: *"Benchmarked on 28 semi-rigid and 10 flexible molecules spanning 74 experimental polymorphs, FastCSP reliably recovers all known structures, ranking them within 9 kJ/mol of the global minimum."*
  - **What was tested:** Pretrained `UMA` (`OMC` and `OMol` task heads) relaxing and free-energy ranking `Genarris 3.0` random crystal pools across 38 organic/pharmaceutical-like molecules (74 polymorphs) against experimental structures and dispersion-inclusive DFT.
  - **Relevance to us:** Solid phase; directly tests rigid and flexible pharmaceutical-like conformational polymorphs (including `ROY` and CCDC Blind Test targets).
  - **Proposed fix:** Applies an intramolecular `OMC -> OMol` gas-phase conformer energy correction (`UMA` multi-task head) to eliminate conformational polymorph ranking bias without periodic DFT re-ranking.
  - **Citation status:** checked.

- **Efficient Molecular Crystal Structure Prediction and Stability Assessment with AIMNet2 Neural Network Potentials** *(Counter-evidence)* — Kamal Singh Nayal, Dana O'Connor, Roman Zubatyuk, et al. (2025), *Crystal Growth & Design*.
  - **Identifiers:** DOI: `10.1021/acs.cgd.5c01001`; ChemRxiv: posted 25 June 2025; URL: https://doi.org/10.1021/acs.cgd.5c01001.
  - **Claim:** *(Counter-evidence to extreme-value collapse when target-specific active/cluster training is used.)* Even when millions of energy evaluations and relaxations are performed across complex organic CSP landscapes in the Seventh CCDC Blind Test, target-specific `AIMNet2` models trained solely on gas-phase $n$-mer molecular clusters avoid spurious low-energy crystal holes and accurately rank experimental polymorphs relative to periodic dispersion-corrected DFT. Quoted from the abstract: *"We demonstrate that potentials trained on gas phase dispersion-corrected DFT reference data of n-mers successfully extend to crystalline environments, accurately characterizing the CSP landscape and correctly ranking structures by relative stability."*
  - **What was tested:** Target-specific `AIMNet2` potentials trained on gas-phase DFT $n$-mers evaluated on pharmaceutical, agrochemical, and optoelectronic targets from the 7th CCDC CSP Blind Test against periodic DFT and experimental crystal structures.
  - **Relevance to us:** Solid phase; directly targets pharmaceutical and agrochemical organic molecular crystal polymorph ranking.
  - **Proposed fix:** Bespoke target-specific training on diverse gas-phase $n$-mer clusters covering close-contact and conformational space of the target molecule.
  - **Citation status:** checked.

- **DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials** *(Counter-evidence)* — Laurence I. Midgley, Chenying Lin, J. Harry Moore, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: none; arXiv: `2605.28905`; URL: https://arxiv.org/abs/2605.28905.
  - **Claim:** *(Counter-evidence showing architectural mitigation of large-pool CSP ranking errors.)* Across large industrial AstraZeneca candidate pools (19 compounds including a pharmaceutical salt) and 28 CCDC Blind Test compounds (including cocrystals and salts), `CSP-MACE-Å` matches `PBE-NP` and `B86bPBE-XDM` DFT polymorph rankings and outperforms general foundation models (`MACE-POLAR-1` and `UMA-OMC`), demonstrating that separating intra- and intermolecular Hamiltonians suppresses false-positive packing outliers across large candidate pools. Quoted from the abstract: *"On a second evaluation set composed of 28 compounds, including cocrystals and salts, collated from the seven CSP blind tests, CSP-MACE-Å achieves performance close to B86bPBE-XDM DFT. In both evaluation sets, reranking with harmonic free energies substantially improves performance relative to ranking by energy alone."*
  - **What was tested:** `CSP-MACE-Å` (`MACE-POLAR` trained on `OMol25` + `XDM` dispersion + $\Delta$-learned `B86bPBE-XDM` intermolecular crystal model), `MACE-POLAR-1`, and `UMA-OMC` on 19 AstraZeneca pharmaceutical CSP pools (including mexiletine HCl, sulfathiazole, `AZD1305`, `AZD5462`), `ROY`, and 28 CCDC Blind Test compounds.
  - **Relevance to us:** Solid phase; co-authored with AstraZeneca Pharmaceutical Sciences R&D directly on active pharmaceutical ingredients, salts, and cocrystals.
  - **Proposed fix:** Decomposing intra- vs. intermolecular energies (`OMol25`-trained `MACE-POLAR` monomer + analytical `XDM` dispersion + `B86bPBE-XDM` crystal $\Delta$-learning), deduplicating via powder-diffraction similarity (`critic2`), and reranking top candidates with harmonic free energies.
  - **Citation status:** checked.

## Not found

- **Formal extreme-value ("Optimizer's Winner's Curse") audits in large-scale drug conformer generation and protein–ligand pose rescoring:** While extreme-value false-positive enrichment is rigorously quantified for inorganic crystal hulls (**Riebesell et al., 2025**) and global-minimum over-stabilization is documented on small fluorohydrin conformer ensembles (**Morado et al., 2023**), we found **no paper** that minimizes $10^4\text{–}10^5$ drug-like conformers or docked protein–ligand poses with foundation NNPs (`UMA`, `eSEN`, `AIMNet2`, `MACE-OFF`) and recomputes the top-$k$ lowest-energy predictions with reference DFT/$\text{CCSD(T)}$ to quantify $-3\sigma$ to $-4\sigma$ order-statistic error inflation relative to random conformers. Conversely, in organic crystal structure prediction, **Gharakhanyan et al. (2025)**, **Nayal et al. (2025)**, and **Midgley et al. (2026)** provide counter-evidence showing that well-trained models largely avoid catastrophic false-minimum domination on in-distribution organic crystals.
- **Comprehensive chemical-overlap / data-leakage audits for *intramolecular* and *solvation* medicinal-chemistry benchmarks:** Although **Nayal, Cho, & Isayev (2026)** quantified `OMol25` and `AIMNet2` training-set leakage across 21 *intermolecular* non-covalent interaction benchmarks, we found **no published study** performing exact-InChIKey and Tanimoto scaffold-overlap audits between $10^8$-scale foundation datasets (`OMol25`, `SPICE2`, `QCML`) and standard *intramolecular/thermodynamic* medchem benchmarks (`TorsionNet500`, `Tautobase`, `SAMPL` $\text{p}K_a$/`FreeSolv` solutes) comparing leaked versus strictly scaffold-deduplicated subsets.

```json
[
  {
    "title": "Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations",
    "authors": [
      "Xiang Fu",
      "Zhenghao Wu",
      "Wujie Wang",
      "Tian Xie",
      "Sinan Keten",
      "Rafael Gómez-Bombarelli",
      "Tommi Jaakkola"
    ],
    "year": 2023,
    "venue": "Transactions on Machine Learning Research",
    "doi": null,
    "arxiv": "2210.07237",
    "url": "https://arxiv.org/abs/2210.07237",
    "kind": "journal",
    "failure_modes": [
      "disconnect between IID force MAE and MD stability",
      "disconnect between static test error and thermodynamic observables"
    ],
    "claim": "Benchmarking machine-learned force fields solely by static force and energy prediction errors fails to predict molecular dynamics stability or accurate structural and dynamical observables in water, organic molecules, and peptides.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Linear Atomic Cluster Expansion Force Fields for Organic Molecules: Beyond RMSE",
    "authors": [
      "Dávid Péter Kovács",
      "Cas van der Oord",
      "Jiri Kucera",
      "Alice E. A. Allen",
      "Daniel J. Cole",
      "Christoph Ortner",
      "Gábor Csányi"
    ],
    "year": 2021,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.1c00647",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.1c00647",
    "kind": "journal",
    "failure_modes": [
      "single-trajectory IID RMSE illusion",
      "failure of equilibrium RMSE to predict high-temperature and torsional extrapolation"
    ],
    "claim": "Low RMSE on single-temperature trajectory splits like MD17 and ISO17 masks poor extrapolation on high-temperature dynamics, 2D torsional barriers, normal modes, and bond stretching in flexible drug-like molecules such as 3BPA.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?",
    "authors": [
      "Sina Stocker",
      "Johannes Gasteiger",
      "Florian Becker",
      "Stephan Günnemann",
      "Johannes T. Margraf"
    ],
    "year": 2022,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ac9955",
    "arxiv": null,
    "url": "https://doi.org/10.1088/2632-2153/ac9955",
    "kind": "journal",
    "failure_modes": [
      "disconnect between test-set MAE and long-timescale MD stability",
      "short-trajectory validation illusion"
    ],
    "claim": "Low held-out test errors on the QM7-x organic molecule database are insufficient to guarantee stable molecular dynamics, with severe trajectory pathologies often emerging only after hundreds of picoseconds.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "How to validate machine-learned interatomic potentials",
    "authors": [
      "Joe D. Morrow",
      "John L. A. Gardner",
      "Volker L. Deringer"
    ],
    "year": 2023,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0139611",
    "arxiv": "2211.12484",
    "url": "https://doi.org/10.1063/5.0139611",
    "kind": "journal",
    "failure_modes": [
      "summary RMSE and R2 scaling illusions",
      "unphysical false minima invisible to static validation splits"
    ],
    "claim": "Aggregate numerical error metrics and parity plots obscure system-size scaling biases, correlated splits, and spurious false minima on the potential energy surface that trap structure searches and MD simulations.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Data efficiency and extrapolation trends in neural network interatomic potentials",
    "authors": [
      "Joshua A. Vita",
      "Daniel Schwalbe-Koda"
    ],
    "year": 2023,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/acf115",
    "arxiv": "2302.05823",
    "url": "https://doi.org/10.1088/2632-2153/acf115",
    "kind": "journal",
    "failure_modes": [
      "disconnect between high-accuracy test error and OOD extrapolation",
      "insensitivity of test RMSE to loss-landscape sharpness and MD crashes"
    ],
    "claim": "In the high-accuracy regime on the drug-like 3BPA dataset, neural network potentials with nearly identical held-out test errors exhibit widely varying out-of-distribution extrapolation and MD stability governed by loss-landscape entropy.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "EGraFFBench: evaluation of equivariant graph neural network force fields for atomistic simulations",
    "authors": [
      "Vaibhav Bihani",
      "Sajid Mannan",
      "Utkarsh Pratiush",
      "Tao Du",
      "Zhimin Chen",
      "Santiago Miret",
      "Matthieu Micoulaut",
      "Morten M. Smedskjaer",
      "Sayan Ranu",
      "N. M. Anoop Krishnan"
    ],
    "year": 2024,
    "venue": "Digital Discovery",
    "doi": "10.1039/d4dd00027g",
    "arxiv": "2310.02428",
    "url": "https://doi.org/10.1039/d4dd00027g",
    "kind": "journal",
    "failure_modes": [
      "disconnect between energy/force MAE and dynamic simulation fidelity",
      "rank instability across OOD temperature and structure tasks"
    ],
    "claim": "Systematic benchmarking of six equivariant GNN architectures across ten molecular and materials datasets shows that lower static energy or force error does not guarantee reliable MD simulations or accurate structural distributions.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery",
    "authors": [
      "Kavindri Ranasinghe",
      "Adam L. Baskerville",
      "Geoffrey P. F. Wood",
      "Gerhard König"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c01150",
    "arxiv": "2503.11537",
    "url": "https://doi.org/10.1021/acs.jcim.5c01150",
    "kind": "journal",
    "failure_modes": [
      "disconnect between single-point validation RMSE and simulation stability",
      "hidden large-displacement normal-mode and condensed-phase pathologies"
    ],
    "claim": "Neural network potentials converging to similar ~1.9 kcal/mol validation RMSEs as well as published models like MACE-OFF23(S) can still suffer severe deviations along large normal-mode displacements or fail gas- and condensed-phase drug-discovery stability tests.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials",
    "authors": [
      "Leon Wehrhan",
      "Lucien Walewski",
      "Marie Bluntzer",
      "Heloise Chomet",
      "Jules Tilly",
      "Christoph Brunken",
      "Silvia Acosta-Gutiérrez"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2511.20487",
    "url": "https://arxiv.org/abs/2511.20487",
    "kind": "preprint",
    "failure_modes": [
      "incomparability of non-standardized static MLIP evaluations",
      "task-dependent ranking shifts across molecules, liquids, and proteins"
    ],
    "claim": "Existing unstandardized static benchmarks obscure large task-to-task performance differences among pretrained models such as UMA-Small, MACE-OFF, and MACE-MP across small organic molecules, liquids, peptides, and proteins.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "LAMBench: A Benchmark for Large Atomistic Models",
    "authors": [
      "Anyang Peng",
      "Chun Cai",
      "Mingyu Guo",
      "Duo Zhang",
      "Chengqian Zhang",
      "Wanrun Jiang",
      "Yinan Wang",
      "Antoine Loew",
      "Chengkun Wu",
      "Weinan E",
      "Linfeng Zhang",
      "Han Wang"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.19578",
    "url": "https://arxiv.org/abs/2504.19578",
    "kind": "preprint",
    "failure_modes": [
      "domain-specific static benchmark illusion of universality",
      "apparent static accuracy of non-conservative foundation models"
    ],
    "claim": "Evaluating ten pretrained Large Atomistic Models across multi-domain tasks including biomolecules, reactions, and solids reveals a large gap between apparent single-domain benchmark accuracy and true universal PES generalizability.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Integrating machine learning interatomic potentials with batched optimization for crystal structure prediction",
    "authors": [
      "Chengxi Zhao",
      "Zhaojia Ma",
      "Dingrui Fan",
      "Siyu Hu",
      "Leping Wang",
      "Feng Hua",
      "Weile Jia",
      "En Shao",
      "Guangming Tan",
      "Jun Jiang",
      "Linjiang Chen"
    ],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/d6dd00016a",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d6dd00016a",
    "kind": "journal",
    "failure_modes": [
      "disconnect between equilibrium lattice-energy accuracy and global CSP polymorph recovery"
    ],
    "claim": "Foundation MLIPs with comparable equilibrium energy accuracy yield strikingly different experimental polymorph recovery rates across 34 organic blind-test crystal structures because global PES basin organization governs relaxation from wide density ranges.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent",
    "authors": [
      "Ioan-Bogdan Magdău",
      "Daniel J. Arismendi-Arrieta",
      "Holly E. Smith",
      "Clare P. Grey",
      "Kersti Hermansson",
      "Gábor Csányi"
    ],
    "year": 2023,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-023-01100-w",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-023-01100-w",
    "kind": "journal",
    "failure_modes": [
      "total-force RMSE masking large relative intermolecular force errors",
      "static-snapshot training illusion in NPT organic liquids"
    ],
    "claim": "Total atomic force RMSE in organic molecular liquids is dominated by stiff covalent intramolecular forces, hiding large errors in weak intermolecular forces that cause bubble instabilities and wrong NPT liquid densities.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules",
    "authors": [
      "Dávid Péter Kovács",
      "J. Harry Moore",
      "Nicholas J. Browning",
      "Ilyes Batatia",
      "Joshua T. Horton",
      "Yixuan Pu",
      "Venkat Kapil",
      "William C. Witt",
      "Ioan-Bogdan Magdău",
      "Daniel J. Cole",
      "Gábor Csányi"
    ],
    "year": 2025,
    "venue": "Journal of the American Chemical Society",
    "doi": "10.1021/jacs.4c07099",
    "arxiv": "2312.15211",
    "url": "https://doi.org/10.1021/jacs.4c07099",
    "kind": "journal",
    "failure_modes": [
      "total-force error masking 5-10% relative intermolecular force error",
      "training-DFT error ceiling against coupled-cluster torsion benchmarks"
    ],
    "claim": "Routine total-force benchmarks report 1-2% relative error dominated by intramolecular vibrations while hiding 5-10% relative errors on intermolecular forces, and training-DFT error (0.2 kcal/mol on torsions) bounds apparent accuracy against coupled-cluster references.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Limitations of Cluster-Trained MLIPs for Liquid Density and Diffusivity",
    "authors": [
      "Viktor Svahn",
      "Ioan-Bogdan Magdău",
      "Samuel P. Niblett",
      "Gábor Csányi",
      "Kersti Hermansson",
      "Jolla Kullgren"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c02043",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c02043",
    "kind": "journal",
    "failure_modes": [
      "cluster validation RMSE illusion for condensed-phase liquids",
      "elevated errors in the small-force intermolecular regime"
    ],
    "claim": "MACE models trained on gas-phase organic solvent clusters achieve lower per-atom validation energy RMSEs than periodic-trained models yet fail to reproduce bulk liquid densities and diffusivities due to small-force intermolecular errors and unrepresentative cluster coordination.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers",
    "authors": [
      "Rebecca R. Brew",
      "Ian A. Nelson",
      "Meruyert Binayeva",
      "Amlan S. Nayak",
      "Wyatt J. Simmons",
      "Joseph J. Gair",
      "Corin C. Wagen"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00015",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00015",
    "kind": "journal",
    "failure_modes": [
      "equilibrium-only conformer benchmark bias",
      "ranking inversion on strained non-equilibrium drug conformers"
    ],
    "claim": "Standard conformer benchmarks sample only relaxed minima and conceal multi-kcal/mol errors and ranking inversions among NNPs when evaluated on highly strained metadynamics conformers of adenosine, benzylpenicillin, and efavirenz.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Beyond MD17: the reactive xxMD dataset",
    "authors": [
      "Zihan Pengmei",
      "Junyu Liu",
      "Yinan Shu"
    ],
    "year": 2024,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-024-03019-3",
    "arxiv": "2308.11155",
    "url": "https://doi.org/10.1038/s41597-024-03019-3",
    "kind": "journal",
    "failure_modes": [
      "equilibrium ground-state sampling bias in MD17/rMD17",
      "temporal trajectory-split information leakage"
    ],
    "claim": "MD17 and rMD17 restrict sampling to near-equilibrium ground-state basins and suffer from time-series split leakage, whereas re-evaluating equivariant force fields on reactive xxMD trajectories reveals substantially higher errors.",
    "evidence": "failure",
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
      "0 K electronic-barrier vs free-energy-barrier benchmark mismatch",
      "missing IRC verification and hub-species reaction-split leakage",
      "insensitivity of unweighted barrier MAE to kinetic rates"
    ],
    "claim": "Reported ~1 kcal/mol barrier MAEs and >90% TS success rates on organic reactivity benchmarks fail to certify kinetic utility due to missing IRC checks, hub-molecule split leakage, reference DFT error, and scoring 0 K electronic barriers instead of finite-temperature free energies.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction",
    "authors": [
      "Xiang Fu",
      "Brandon M. Wood",
      "Luis Barroso-Luque",
      "Daniel S. Levine",
      "Meng Gao",
      "Misko Dzamba",
      "C. Lawrence Zitnick"
    ],
    "year": 2025,
    "venue": "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)",
    "doi": null,
    "arxiv": "2502.12147",
    "url": "https://arxiv.org/abs/2502.12147",
    "kind": "conference",
    "failure_modes": [
      "leaderboard gaming by non-conservative direct-force models",
      "restored correlation between test MAE and physical properties among energy-conserving models"
    ],
    "claim": "Direct-force models achieve top static test-set MAEs while failing downstream physical tasks, whereas filtering for models that conserve energy in MD restores strong correlation between held-out test MAE and downstream physical property accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The dark side of the forces: assessing non-conservative force models for atomistic machine learning",
    "authors": [
      "Filippo Bigi",
      "Marcel F. Langer",
      "Michele Ceriotti"
    ],
    "year": 2025,
    "venue": "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)",
    "doi": null,
    "arxiv": "2412.11569",
    "url": "https://arxiv.org/abs/2412.11569",
    "kind": "conference",
    "failure_modes": [
      "speed-accuracy benchmark illusion of non-conservative force models",
      "geometry optimization failure and thermostat equipartition violation despite low force MAE"
    ],
    "claim": "Non-conservative direct-force models such as Orb and PET-NC exhibit favorable static accuracy-versus-cost metrics while failing geometry optimizations on QM9 and liquid water and violating species kinetic equipartition in thermostatted MD.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Which Optimizer Should You Use With NNPs?",
    "authors": [
      "Ari Wagen",
      "Corin Wagen"
    ],
    "year": 2025,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps",
    "kind": "blog",
    "failure_modes": [
      "disconnect between single-point energy benchmarks and geometry optimization convergence"
    ],
    "claim": "OrbMol nearly matches UMA and eSEN on single-point molecular energy benchmarks (GMTKN55, Folmsbee, TorsionNet206, Wiggle150) yet failed to converge Cartesian Sella geometry optimizations across 25 drug-like molecules.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Testing Binding-Affinity Prediction in Rowan",
    "authors": [
      "Zachary Fried"
    ],
    "year": 2026,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/testing-binding-affinity-prediction-in-rowan",
    "kind": "blog",
    "failure_modes": [
      "unoptimized steric-clash artifacts in single-point protein-ligand benchmarks",
      "failure of congeneric-series NNP correlation to transfer to diverse hit-vs-decoy screening",
      "divergence between UMA and eSEN on BACE despite identical small-molecule benchmark scores"
    ],
    "claim": "Single-point NNP protein-ligand scoring on unrelaxed JACS benchmark poses yields inverted correlations (e.g., CDK2 r = -0.27 vs +0.43 after ligand relaxation) due to steric clashes, diverges sharply between UMA (-0.01) and eSEN (+0.41) on BACE, and fails on diverse DUDE-Z hit-versus-decoy classification.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Critical benchmarking of machine-learned interatomic potentials for intermolecular and noncovalent interactions",
    "authors": [
      "Kamal Singh Nayal",
      "Ilkwon Cho",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/aea39f",
    "arxiv": null,
    "url": "https://doi.org/10.1088/2632-2153/aea39f",
    "kind": "journal",
    "failure_modes": [
      "training-to-benchmark data leakage in OMol25 and foundation MLIPs",
      "confounding MLIP capability with training-DFT error floors against CCSD(T)/CBS"
    ],
    "claim": "Across 21 CCSD(T)/CBS non-covalent interaction benchmarks, training-to-benchmark overlap inflates apparent accuracy for all evaluated MLIPs (most strongly for OMol25-trained models), while distinct training DFT functionals impose irreducible error floors that confound model comparisons.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Compositional Generalisation for Machine Learning Interatomic Potentials",
    "authors": [
      "Amir Masoud Nourollah",
      "Irtaza Khalid",
      "Stefano Leoni",
      "Steven Schockaert"
    ],
    "year": 2026,
    "venue": "Advances in Neural Information Processing Systems 39 (NeurIPS 2026)",
    "doi": null,
    "arxiv": "2605.08988",
    "url": "https://arxiv.org/abs/2605.08988",
    "kind": "conference",
    "failure_modes": [
      "pattern interpolation masquerading as compositional generalization",
      "order-of-magnitude OOD error jump on unseen fragment combinations"
    ],
    "claim": "Even foundation MLIPs pretrained on millions of molecules suffer roughly order-of-magnitude higher errors on unseen compositional combinations, fusions, and chain extensions of known molecular fragments than on in-distribution splits.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform",
    "authors": [
      "Yuan Chiang",
      "Tobias Kreiman",
      "Christine Zhang",
      "Matthew C. Kuner",
      "Elizabeth Weaver",
      "Ishan Amin",
      "Hyunsoo Park",
      "Yunsung Lim",
      "Jihan Kim",
      "Daryl Chrzan",
      "Aron Walsh",
      "Samuel M. Blau",
      "Mark Asta",
      "Aditi S. Krishnapriyan"
    ],
    "year": 2025,
    "venue": "Advances in Neural Information Processing Systems 38 (NeurIPS 2025)",
    "doi": null,
    "arxiv": "2509.20630",
    "url": "https://arxiv.org/abs/2509.20630",
    "kind": "conference",
    "failure_modes": [
      "training-to-benchmark data leakage across foundation datasets",
      "over-reliance on static error metrics tied to incompatible DFT references"
    ],
    "claim": "Conventional MLIP benchmarks suffer from pervasive data leakage and static DFT-reference bias, hiding failures in short-range repulsion, symmetry conservation, extreme-condition stability, and reactive dynamics exposed by reference-agnostic tests.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs",
    "authors": [
      "Cameron J. Nickerson",
      "Erin R. Johnson"
    ],
    "year": 2025,
    "venue": "Physical Chemistry Chemical Physics",
    "doi": "10.1039/d5cp00593k",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d5cp00593k",
    "kind": "journal",
    "failure_modes": [
      "in-distribution monomer familiarity illusion in crystal benchmarks",
      "catastrophic CSP ranking breakdown on underrepresented functional groups and organic salts"
    ],
    "claim": "MACE-OFF23(M) ranks crystal polymorphs accurately when compounds resemble its SPICE training data but fails dramatically on underrepresented functional groups such as diazo compounds and organic salts across 28 CSP blind-test targets.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Enhancing the Quality and Reliability of Machine Learning Interatomic Potentials through Better Reporting Practices",
    "authors": [
      "Tristan Maxson",
      "Ademola Soyemi",
      "Benjamin W. J. Chen",
      "Tibor Szilvási"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry C",
    "doi": "10.1021/acs.jpcc.4c00028",
    "arxiv": "2401.02284",
    "url": "https://doi.org/10.1021/acs.jpcc.4c00028",
    "kind": "journal",
    "failure_modes": [
      "unreported train-test split correlation and normalization inconsistencies",
      "omission of outlier error tails in published MLIP benchmarks"
    ],
    "claim": "Lack of standardized reporting on dataset splitting, error normalization, outlier distributions, and DFT filtration obscures data leakage and prevents independent comparison or reproduction of published MLIP benchmarks.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "On the role of gradients for machine learning of molecular energies and forces",
    "authors": [
      "Anders S. Christensen",
      "O. Anatole von Lilienfeld"
    ],
    "year": 2020,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/abba6f",
    "arxiv": "2007.09593",
    "url": "https://doi.org/10.1088/2632-2153/abba6f",
    "kind": "journal",
    "failure_modes": [
      "confounding MLIP error with reference DFT numerical grid and SCF noise"
    ],
    "claim": "Numerical SCF and integration-grid noise in the original MD17 dataset created inconsistent energy-force labels that confounded benchmark comparisons of energy- versus gradient-trained molecular potentials, necessitating the noise-free rMD17 benchmark.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Assessing conformer energies using electronic structure and machine learning methods",
    "authors": [
      "Dakota Folmsbee",
      "Geoffrey Hutchison"
    ],
    "year": 2021,
    "venue": "International Journal of Quantum Chemistry",
    "doi": "10.1002/qua.26381",
    "arxiv": null,
    "url": "https://doi.org/10.1002/qua.26381",
    "kind": "journal",
    "failure_modes": [
      "confounding NNP conformer ranking error with training-DFT functional/basis error",
      "poor single-point correlation across mismatched force-field and QM geometries"
    ],
    "claim": "Across 708 organic conformer ensembles scored against DLPNO-CCSD(T), single-point energies on mismatched geometries correlate poorly and DFT-trained ANI models remain bounded by their training DFT accuracy unless coupled-cluster transfer learning (ANI-1ccx) is applied.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "GEOM-drugs revisited: toward more chemically accurate benchmarks for 3D molecule generation",
    "authors": [
      "Filipp Nikitin",
      "Ian Dunn",
      "David Ryan Koes",
      "Olexandr Isayev"
    ],
    "year": 2025,
    "venue": "Digital Discovery",
    "doi": "10.1039/d5dd00206k",
    "arxiv": "2505.00169",
    "url": "https://doi.org/10.1039/d5dd00206k",
    "kind": "journal",
    "failure_modes": [
      "Hamiltonian mismatch when scoring 3D drug conformers with classical force fields inconsistent with QM reference data",
      "corrupted valency and preprocessing metrics in 3D drug conformer benchmarks"
    ],
    "claim": "Standard 3D drug-conformer evaluation on GEOM-Drugs distorts model rankings by scoring GFN2-xTB-trained geometries with mismatched classical force fields (MMFF) alongside buggy valency tables and fragmented molecules.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A framework to evaluate machine learning crystal stability predictions",
    "authors": [
      "Janosh Riebesell",
      "Rhys E. A. Goodall",
      "Philipp Benner",
      "Yuan Chiang",
      "Bowen Deng",
      "Gerbrand Ceder",
      "Mark Asta",
      "Alpha A. Lee",
      "Anubhav Jain",
      "Kristin A. Persson"
    ],
    "year": 2025,
    "venue": "Nature Machine Intelligence",
    "doi": "10.1038/s42256-025-01055-1",
    "arxiv": "2308.14920",
    "url": "https://doi.org/10.1038/s42256-025-01055-1",
    "kind": "journal",
    "failure_modes": [
      "extreme-value false-positive enrichment near the stability hull",
      "misalignment between regression MAE and top-k discovery precision",
      "cross-dataset training leakage requiring compliant vs non-compliant splits"
    ],
    "claim": "In high-throughput stability screening, models with low formation-energy MAE can still suffer high false-positive rates in the lowest-energy discovery tail near the convex hull, and external dataset overlap necessitates strict compliant versus non-compliant benchmark tracking.",
    "evidence": "failure",
    "citation_checked": true
  },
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
      "global-minimum over-stabilization skewing relative conformer energies",
      "benchmark ranking inversion under different QM reference levels"
    ],
    "claim": "On drug-like gamma-fluorohydrins, ANI-2x systematically over-stabilizes global-minimum hydrogen-bonded conformers—skewing relative conformer energies—and apparent rankings against classical force fields invert when changing the QM reference to MP2 or experimental NMR J-couplings.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Differentiable sampling of molecular geometries with uncertainty-based adversarial attacks",
    "authors": [
      "Daniel Schwalbe-Koda",
      "Aik Rui Tan",
      "Rafael Gómez-Bombarelli"
    ],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-021-25342-8",
    "arxiv": "2101.11588",
    "url": "https://doi.org/10.1038/s41467-021-25342-8",
    "kind": "journal",
    "failure_modes": [
      "gradient-driven optimization into volatile high-error PES regions invisible to IID splits"
    ],
    "claim": "Gradient-based adversarial optimization readily drives molecular and host-guest systems such as alanine dipeptide and zeolite complexes into high-likelihood, high-error extrapolation pockets despite low in-domain validation error.",
    "evidence": "failure",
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
    "doi": null,
    "arxiv": "2508.02641",
    "url": "https://arxiv.org/abs/2508.02641",
    "kind": "preprint",
    "failure_modes": [
      "extreme-value selection bias in organic crystal screening",
      "out-of-distribution diazo functional group error"
    ],
    "claim": "Relaxing and ranking large random crystal candidate pools purely with UMA recovers all 74 experimental polymorphs across 38 rigid and flexible organic molecules within 9 kJ/mol of the global minimum without false-minimum domination, except on underrepresented diazo motifs.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Efficient Molecular Crystal Structure Prediction and Stability Assessment with AIMNet2 Neural Network Potentials",
    "authors": [
      "Kamal Singh Nayal",
      "Dana O'Connor",
      "Roman Zubatyuk",
      "Dylan M. Anstine",
      "Yi Yang",
      "Rithwik Tom",
      "Wenda Deng",
      "Kehan Tang",
      "Noa Marom",
      "Olexandr Isayev"
    ],
    "year": 2025,
    "venue": "Crystal Growth & Design",
    "doi": "10.1021/acs.cgd.5c01001",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.cgd.5c01001",
    "kind": "journal",
    "failure_modes": [
      "extreme-value selection bias in large-scale organic CSP ranking"
    ],
    "claim": "Target-specific AIMNet2 potentials trained on gas-phase DFT n-mer clusters accurately rank large candidate crystal landscapes in the Seventh CCDC CSP Blind Test without succumbing to spurious low-energy false minima.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials",
    "authors": [
      "Laurence I. Midgley",
      "Chenying Lin",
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
    "doi": null,
    "arxiv": "2605.28905",
    "url": "https://arxiv.org/abs/2605.28905",
    "kind": "preprint",
    "failure_modes": [
      "extreme-value false positives in industrial pharmaceutical CSP candidate pools"
    ],
    "claim": "Decomposing intra- and intermolecular interactions in CSP-MACE-A achieves B86bPBE-XDM-level polymorph and harmonic free-energy rankings across large AstraZeneca pharmaceutical candidate pools and 28 CCDC Blind Test compounds including salts and cocrystals.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAxQF_1NIWyHZZW-jIFqlQLGBz7z7NxEXp84HME00ymZefBQI_qVLh5Ti5_hAUeaWBmxpcXieck8x_jUrNeK4Y6xjtSzVFPee0KFvRMH6S4KskM7XgGw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH28OH9VcsCMNxvBVVrf5GrTYMmM6HDbS6ePe3OSrUHqsZhiFdapYZUTgYNiy_JSI1Zswf3US5f1WcxQKEDQKtJuzdmhRlaV9NVbnSR6LvIb0b11mcI)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFToV55caNps-9jVsi_b4wfIhAEEco96ktw8TZz5BOEblD26U6N-XcG511Q8fSSVSNT4ah3lcHhGTKa5gOmco0FUEOX15PQJN-sVorM0H9sBiK2RcWP)
- [proquest.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGFYjXg42gBHLeGbUt5W3xRyLiOk79ZNS3JVai9bhAmXj3aoBfV0DHbM2-SH3PHGezo4AaO76MZM6ScknOOOdDfCf6TQ3pNDh8No3qcSzoruA8Z399Mo7fy68e03ik6o8GTntKpjlYwEeuoSU1ocMgjzt0Y2qqdYOZsPD2NYN4VdiDLsK9YghUGTuKvwo3yABPb6kTFnnr1osk7de65-g==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9321WvXHWRvzF3ytl6BKPdlBblIQGSXjUDduqpTcrICCgRP5V82nxBzQ4bxGKX1Aom_ii3kw4U5mMbWGmFgr6QotA227R6yc55Ga5YmSYjvmnTb0iGYhZbxOwNsyEHrqL0kzyVch5tzH-ECABlE5pdoe6m192zLCobEs=)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFcChw5N-WZwrUAhvK55B9c-I49NPZzPSZYn5q6UALnA9i5n-tbIB-CTle6iD-t8P7BMjvjCkb0C2y-0ZRaIhGhf7CFp0UGzkm9_wL9yHnL_KYF7dEs9I6mEdcetp8AeeYbZNMkYVFLXy-tomPYozCaFbpiBw71XF1HHkwd)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-L_x89ZzYKzne15PtuHEwPav0Ije2WIwcHphJqAePEpSyMkgfm35zMGJNv67fNJGppJukhyqWjpzoWBQnOTtuscXpFoUdX9tkN1YYcaPXlBaXWZFhV8bWXPjxWwqvrKHEdS8wnYVs87ybDXRJQiNb51qtZ_8tICTncco5w89kSyfuMZp-Ai0SepLb5pc_1fuyOusooyXuIp_W0Pjc_-cpVZv5s8iJHekTUd3HtTmfOxMpexVShyH_5_-S_Fp_IyMNizBKjHSy40iPe-LEN-MUNWfPQgJqR3Se)
- [githubusercontent.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsZ5sYqYU7sPuzUdhpkrCbUtqUjw3YNqmnZ02qLcpa-m3NAmTUbAHqt_MjBJbtB_n6M6EDRll90MPja1nCFI1y6UywxPzWEBJSirkiEUehoW4KxeMEjdbJKHqyYABW1L2m42y_IbamfsG0Y1i3uGxl2YMft_uhNK-fTa5lXlQGZG3E)
- [githubusercontent.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFdoDJyDlNa74icMyJ1g0lOFrs8D8Za_307uxjGhMC7Sj89Z8jnXqeAo4uSBKVqOoq9dNY8HIF755O-YRzAB1Z9rRxOyDv8cDD0IAROi4Vuwd2iccmRVXPrgSURYYEL9_JZ-jGws_tvSZsoDrNI0b7GrJmJoXshSso7SlQElZ3GXMy3B3Qss-s=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGI_7kqumPwNpM0Bk_2U3MZo6vONKMXyWxCQrg6b1J_SvMjX9aIAyMt08sp15qCgYqJln_gP0Qy--Sh9_yHMuBfRTI5ejLl7mqIAnZWXAoJEzteUb5uCY-Nc67AbyrrMUn5f4Qf9Uw4UR0B3RK41PJuzhBdZcDAMouAzNqhzOEFC_d6SFiaj4dmRguQCjCWda-KEcVlAAAHn6E=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFi9FOHW482aPx1vRO8KtUOSOy1HhjZTxCatY6SyEhM3im2TipDn2bfWZN3p3M9mCwJ-QsMUiEG_LPXXTx8dov9iIS0ITAAwQhAbdp5Fn4Ijg-IEkVDmeapAQaSPl07EI9HixAhVR3CeH53Vx4I-tTvL8Zxp0FcLFShIHAB9elwP55LyeHZ50KRQJ90IqjKEpWBOG5umCyHDAW_DXc3PxnWNg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOJS9Np7e_f1V4AsP_DmZkZiPxn7vZICft_XKqTuWcZh_avp7B4eW8EJ2m5q3Ph3UwJBlNEhfaNhXWp0km1tY08SjBl0KLk16rlFzJjDrrWfnPAfAbryLOGxIJ915PJkW__GYqBvePmMNaCS8=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0yR2c45ELSITCXf3S5-4aOa8Jmn4v779ZIiMwVRwW0NJ0KeXUDDqaRu7BZByyNOhwaiWOrJrnzdMntAfcCevUucRzT9zoBy55s2BTekJ_6zQ_KeD6EgST64usAeT_M8u34SW6o7Jt0h_k1sL1NrvxPLvua1QC5eXi7JJ0A3xZ)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGKwzRHpYaxBSkbctig-w2o8A89zKZpTAXxsUqAQJWT2YNToc7TQqA1HgVcOBTmmE6rBdQCxp3eudJm9LI8yhckCe9Gh5NTal-y0k5_pKwNxCVCUj71ijkI9NOzbug=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH629z-0MEroyjHWgc6bj5AIkznHaYJTM42yZt5p2HjhgEDz3KKLTMjoH5ZOr3Yg8ulZeA-or-R7A8cimJaARay0HomSlIjwiQu0lyY-l7sVz56EqtGkA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNtUIYqXTWILPj0WuF3h0QAuc5lR_EfVxDita_S3Ewqx42FRjnarjfksSZTHHnz-Y0Xcto3ubQk4iiAi4M57uw5A7jwA5aNGn3emONsK6fphFURfHXlnjqaeHEdjlZi9klkNs2zc2IMX1FwdTeNw-yE0x64RwafRHqnzCLipmi9zWHvGdFh182Ay0iV9fkHOyU88VZ9ADJDZdN)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFIsSdLb7HtI96D3JZ1h1FH2N1PpHwewkMYGbhzcYFvRk6noD7DjbKKvU-Dww5_9EHQemoOMH5yoKV2Z-ASbxvYj3FY9MqACrEtYZNoFMgFeRqTp9ytYMUaFjgpqHP3LPQ=)
- [zenodo.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFKYUf5iAEnX4CAS1933LOBaEKQbpnEOwQZSLd3cpmtNtWl4pEec33vEiUj5XbjI3SPrZRcykQ216PKwtolQRDj9OEV-csPz53Ll-cIBDYY2MSl1i_hDVQ=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHA-Dhi_be_tlBjQYeZD55tJEkAnBUgHjNyXttulUVqWB42917WUwUEzH82kBjlagox9rif1XJFjDTtpXAXijmYd4c7fsvwcDd4kZDuBWIlggBOER47l_TCB3GRTWNCEo6nF6t4p3lR9QXnPXB0HInxtuZVOSHRvOwKF1jWVkBMpNOjbJoWo6hpeFRsHe3QzDHo7ln5kMCjvcmYKw3)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH63bWWfdCVRXsUWHOnv5OOGpZP3w9Zf5Gen5fiAi_UxuomHIuYTkzsoIhhEIJeNa3Dt3ZNLyZrFIQY43ZXWBb2o3MAKImkJImEHLG_hX7B3MWwpmMOx4VQywCUTa6i0w==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHX2iJ13uQZ5h1ULIJIB1Gf-zpNGcWGmjdVGJbrmU687sQMw76Bo0--c-I3Js5reA2vFsLOqUcmpT_fl43AhZwCUn-KmXQbuspC7WuXvrfY_AYmn4XrFrI7LdDD54SlrOWWhl2gngUNrgAQu7UzlGwurWpu6u-IjTOWaJc6P-EtUAZOBD6OhmeMkGtSodqjQzSJ_edyMRd8KolxDpHm-PPfVBKolZUMP0YS3-28NElCQVLhMiou-KM=)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFAEw-f9wxeMxvSQRsXKQlMklX3VVmde_w_fdnl8k5RGF-Ztouaw5fzvzCASTdDMncieiLO95EAJhpKwNRs5R9orYYXa78HSc8MCUq97t-Y_pIL32o2Ke8EGsxhqoY5t1MaYMXzAZfRnFw0LSDoTKGJ9VJwN7zDOn-IKlCnU6qc9s_-drMSvpqXDTVAGWu_0NTfWYU85OgWJoSF5REgCTm35iVNZq_VpQ6rS7Zn-vcFsT58TWUp_XUREy1_0uxMOGlkQODHEnUHleg3W7eu4Z46FMmG6lwFsFEEWGnDMfkcSPsGQ6-cov3mqo4O839-4DNSTcaXA==)
- [uni-stuttgart.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECvrfyrh23KSY8vPiude0Je43t4iUUhRpkq_zmULLLuM9aZtbDozHMBAOvKXCsRBbNm4SBaqsRrtwC_9ME-zP31FmNmaEfwpDQecVUO854XDO0-Chn3h8pYDJD9ozcBAEa4QxDzOWC0V6KGqz6sgR7mRH6O4whPM6yWNMMKH3lcKa2getZ)
- [proquest.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQNXF8YwWVftXnJsCXEulD1EdlkX7I8MfBavppiqQAAfl2IWTZVa4voKt7VRaldCG3l_lM-5rQkU0S-y3JfTZuf7jNNJWZ2WYx4pZW92_AiI1XQu-xM-2bKr7x9IY2luBBrfLIju_CTkNnS1sGlIIwuUzcpW6BliHcqcAJU-Db7bsIbZIHJ0r3qMe9L0T6kZPT00gQ9c9X7kgASokRvA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuU4SYuFYDBu9C2pYDYwLAhDdkH9jW3XAGL0qvBt0142K6NFQsTMuA1wYfBEfDqENltbto6Ozax4IMjP7ndSsGkMEB6EM6hdeyBhF1pcHUrWt6sqMSidFviY8gu6ZFYeNHXqjK8zYyAEneiYrII7Y=)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpIYZvwVMShQDmcNggRi4H6Phj1YVkWH4aXcAvNqO-Jfn_VwUxopY1Pj1h-b3pNlP0mZvnZMf_xKic2I-9yLf55hXWFKoxBxDpXL0HCRkeL0kUtQ2ll4Xvrfm7cmV1isXW_nnIyk_lSmLGGJIh5Mf1z3EYHENlOO3iAvBr2dwX-vzJ7e8ewPQ_2XIvNQ5dQ24Fx4EPZn2ZqJKMhZw=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFLyipQnJ3QVclbbzA9STDlPsVZOk1RLGAZfiaP5WQiIuBEzns_njOMBMICQshyMC3tBVqKs-xIK5UCo6IH2NA8JA9rzliqWzyXtbKx11NOpe91gDvBdA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpjQUszZ_QAEXzTHzdPG7F2U8MIF_sko7JNTGwoG6wNwiyX-a_WAf47h1haSuc5Mi6dON6HiuuGBf8CWymOq2XnVuoxL037I1qzspazRzUZQzEenBcdLU3ew==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGK6_yg3F1T-BWDIfmRlAB-EMuZArESzBfliggB4pxTzojXEwBE_e0IP8lzDRpwbPugImfyOKl7vEIAm-WO7cFekrG9-maE2GKT1E5d84AFNqEYfGcm4aWdkA==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRXEphPTKIIIE1rZ0IGB-SiCM96Hsw6-co2gY0XgKEyv9eaiQASNWQwab6-zWaB9UwUbK5OzYVUyKincZGc_hAc2EF6991xBz2IsW8CgUUvdggwQ6d3ZlgdmtIe64HExQgS-dlwc77Xnvk4wJnhaBSnk84R1C_BjS2Go3277MEKxNFayhk3Oe_AbOEr7a-bIUah-gfuRiMfsewdv8=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGbNhOWx4LUSspHjh61BkcTQOpg41_uxZG_UwHI2sVnwGO2gD9Yr_67L0IO5hlPJp2bfEIPcC7350ouZS3lyNGowryCb0DWbTL8Q0h8q0XR8afGtZ_aq5cffke55eeGyWV-jmZn4ptzZAWvSyCd0g==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHlpgwqTgKwp8Bj1FSXuaF0J3XhtYtuKhIjkEHk9znKCldH4orTtyOK6LPK4Lehg7UYIfg_T1wAc1Vc91L-o05s8YtQmZqbDNjdIFd79b8D3FJ4M9jY5EldPkUERO6DrRsKFLDoga727cmXD1mwwZ48y3eNPpIQOsZ2yevr6a18KMwlCqRxdLCp8tfCGUmhzquxcv8OUJlBT15jGNY=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4v1tXkVshAWAetFsgAinUeYz0a4v3r3-DIVhHANfe1g0gs_hLtK6iZe9dr_f_9FfAMKAKs0T39l19hsZxhvxVNBJAEVI7nhNdqQITcxMqqLhz9EwE1mBzNL4nul1yrmoPk1t_nGmwlQeEQxuoH3e0rlsDxo_kP0cJiyob3rWgbhT6jhGr-i5gpILD9ezifloC3EHBVzmXyWbOnNRQPjEUCioSCS6UNrLeLVvZvK57qbjh530BeIWQN8wU)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEIv2IJ28F9zjIEuntVzq8Wbzq187kdjfDGPP_F1EtT36egFWpzMfAclFWCk1-2YawfV4jfETybGdh9zXYRHCFBrftnAQkWZ_D56PG2gFbV-G7_5E6PTse-s-Q_gp8rLQj9eDuO627EMCZII__pKZT8LbHWVujhwMoEW80sQYnvCOXhhW3s175sET8fyFYo4lRubE3GtBedmLlDh0dfZF1HFOq6MlCLs9juMMyENPJYk1cR_uhmYLC0Ib8=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHgFUE5MZpGZrTGMCrSrUvd-HBGmX72_LN_ryAd-9-SUM3ANL5cojFnAZpfMmrLflSQvr-sj9yatz8M57yFqFziUeYqtaaihmWAPwC7vUeE-JcqWzdTwg==)
- [scispace.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHa-7Sv4FLua9BXbpJLSb811Y4FxtpHl7ap-3TSiwCBCo7snCOlpfQ3raW9nI8PpJxwNm_zOAE9JGCPsOUJpdw5uGXLZPA8OFJIbT3sA9uulji5WARuPNstQ4mlz0FjURnq47cC0CKYsxer8tiMURQ4AJPxBRWMbpWN22kcGSIswedD4Da8hBA)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVBcVzDqYrSmWGIoE5GLvKqzQvdAmeNtAXGqiy_g1c66o4afmATA0Ch5Og46MYBhlWTcouj1dT4jMJd79Tf_cKQFsGR0cgmKWH-bwF4Mp7Yfx9EB482n3_RT7I3pDsprux1FVp40SUQE47sQ5-uBJ2HXOCHIb-YjRrgaBUkKwaLc6ewRRaM6OXYN8qXUwC0zJHwD6Qv-MnZgA2Iw9USbwbduNRdWyHbeMDI5Pes2sfRNwa-bgQCu667ft1)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFuzSLa9wZDVcojwfyT7s4vuu4FtV34NWrcA_TTvGj1w7PhNBtgH17Og6p0U0pVeq0MKyyzINBxUcqAZbbH3klnnqjDaq-0a3qgXFDX9N7enN_vXCvQtQ9D_9-kfW_iOzc=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVvTtUrI6rUXPa8-iIknbbviK-qT-OO-NdOXVLTW89gwTPfnaDbgnduVfXA8SnS7sxqIx1rqYVXC6HPGjpBIns4ES-ISfBgWQ1tT6vgZIgdj-c0s4huSDXwl6LvW9ezJ36ixayOfi6VHvxvm-QxtY142N4vq2oLXHIDeaSsJ8f3FGcyP5Aw3AhU7Zc79AMnt63aaEx2cRb)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQMoHdtKbwoWpsjwrMgaxvTZyW75dWUiXeUK0QI_yZEBIFV1P7r7RnvZMgXHeqSJxkjKd7KISSZr1ZTjDam_OuL20fCrtagiE7cTdhKvrUZqCLfwmIVg==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCj3ALH5tSTDMldzKgOF4u2pFFckkX42iuvAyAkwMyIGbDuWN6eFj1jbivLSURReazjXJeCsEST4vffBqWp5jF_fgs4EGy4xNtzwRvxkqLeQaFBdePeWm9BwnGFEX788vPsRaJFhtmw5W_oWLfcz-2BW2nYwLwImR9ClY40fKhTH3BJQEqTlDsUZ-6eH1H06SQlXDzRMrb)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLMtcP9TU1LlIBDS0ukS-iZiHYO3EtpwyI1f5x-YwBjcCHX1WghwaNXWI-XUsnotW77BVvFPM9QnK7y7GiHljtpDT5r3tlRuYffe2_8HXsdbzOi4cYisIgpHtTmy-EPnwqMYVdUBezaSqTvAEKQBpm8jJxNorUKewxX5InIg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH10uLypSuIVaFtVzCFxcEzugXIVgKAzIojAyCsqeOQIYYHtb2BgK5VZwTNmYvOSykASEC52dfqtf-hVL1dXYcRCoR1PDP79I7PL_D4bVtJ6RH4OnqKbZOFmrZut_chwg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGBsIFyvfkr4vsVKQ3SNvyNu9597CSU78ZVXUtnwh0dBaDqqUv-FA33MK8D67V65l_JIn0xSKpbYHmPbW6BHokYkE4Fz2whF3YXdgDnlOGEmyLkZ8uTXjjZPA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFcsgsRZgrochLlGxbKSYhWufWDg1UeNtlb5WbNwfxTvOBLMHF_wJUb7lPiiutHpw4rSDXVcLjPtxhBpVbvH-70TJ94PVwCBhtLjXd7p9XGhpXMG0Eb6A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAqPoA7jxjtP60c1hQZdBuJ5OYgytIN9Plu80lPfulAlkoi2p3tTPEsYDq6PpaE63FJdqP3OzZu3li1NDbuj6pTC4Pt_xsuEt86T9eRycCUR08bzCiHfUrvA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYtHuyb4mNP3JMi3GdSl2wIEt-PIh-Yf3wK3t_mHwxY55XyzqFwJgBETbrTmbfZJy1xVs4NUOoVB9EXNL3pp0ruIt9jDEpuFs2kaWZ7m22_NF5yiEAmeYPDSE2YronfopnAKbIsiXdo_5OIXZksXbb6BA6Fr7syFGbR8cqzvYsH3UWcZy34Gl3VtwO2mng9E-6Y9li8B4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHUFacImMgrpbHi8E6ZXiKUGx0MwiLbOXDYkkhDFxgaavT_BOYslzZ2CwpfwRVYebg0K8XTy9ZCdgyagBhVvNEtWgDilOFRX1n8GLUnPMgZyG1bH9Vhcw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6I_us_8eMvQ2qu79DZYdCSFKHzP1AE7znSMRoSiEcI5QgwxjCxqNxq-aYbMSfWuSUQJoBAOO8x9ZyFr8wzMJLM77jkNF2dTCcV1QYnj7Ec5DqyBhF4ESayg==)
- [anapub.co.ke](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjl_dbc2QrqTvc3zJ9GuZf-GlMw6M6TU-nsZ6_vrVvj4XPR9KYXvRpbs1WSXEExseD-svB_Xhn3FgVudAjLoYc1CAUqjvpEkcQp9sX_5zIQmOGKF3lOSZgR3yuhve20vBNzbY1R7j0ID0E_8TBXdkJLA==)
- [pypi.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFc6C3xA0LXSNyuzOVK-3thwF_hI9GaG91mepPhvHnX0D47WZ1as90grN1kjACEC0wiklYzcEMDfmyP3RzGGHkhQMRd0-Jz9c-Rl30YveRi5wdT0a4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEY5mCdqf9fSP8iNhFpG2wy8jLK-Up56_KFNvrAtqABakfNIwZhb5qBzkarV0gni6Hb_RmYTyJXU1ZXmcK7qpVLYmyIaJwxR1BIv4UTC8_tJEKgsWk4)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE5Th6NHmWJzw3cWe6dVtczKyK3xk76bhBR79m_mVyMUeONPnk0xCtm5qsQelh47MwTDaRcggEnofEQOiaaFANr21SvTNdGUJkmodGzMSBccW65pA-zuYRk)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2t9Oue8JYgbN7Kf4bNMPZSlOZLzdKr5oTu7NKXEK-dWmipN5MoaHsvLs3ZDFDZ-j3Li9g4ZLOvzQ8J8PDVE12Ha766OE42SKbHo4tnHIDQnvZQu0cww==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzkEneSAtEmEqYJc2kEE1hhYdgNdDdw4u5GV795kwUYbNxLXOyZS6cENhvVwuOTuFiETiLJoXZoJlmsPns4X6d-NkG4mdI6WSefod5bgF-4gl9peNZjA9n-A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGApIkDI5Si_v2q2OwE1hX1NwEbjQ_yoiQgTUnkd0ZjQKpRl8V5Kh7GWgk69MrSJeDXwpo9Nk0li2lAjK7akDE30xcpTuokpaQ0GWS8P9J7ELo4ZeUSSgxf)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFAiOieY5NSlfPN7iOm-7lNhK_GhzI3CB-G7Aw3dj0UIABsCblJVgbUw9eRoAQFg6oDnVrAZCLQRlkT8aGN2PLsRUBQg0ojInIgh20WGBA14y3oRS2iOyl3okwBIflLZyQReQKbiTmkAwPzR7FE3Ze_Jt-rgPHflgj2AmdzQ3TwdBmIZNuHnhVaXwYc1inoXA==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYXSTjxB4JjRZ_bs_1VXdt2pGHl2wcTkW4NE-rD7v7ezqgtDDadAm4GASQJwMW6liH0n_vn9IDi-cHbVo2ay3TTj3Q1F4xARh5yteUNN5Uf_wPzZKnaYg=)
- [biorxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcUK6_CXBwpVd2izAbu-OfmXg1fmmOoML4KK5Fsdit1Eyq4NtiJhK2qtTEp0zsHyJ3sNlN0Y3T-0_OgaEPHXPq0gB4dUr1_QFyq45yzSbS2l5P9PhzBxPAkQ4yE2dwbhy9Xe3TTUBy6TShbmz_FJAHi1C640kEhd1TT_ny)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcbaZyPfjdRvK2HIdyzanCAVMVeuu7g9KTZ2WqNgsVUAFbQ-7yptv3OhdvbJFLKVb9vQEWfCy3Cdy3xv0j_-ES4CiLprHhwDrTzqYtXI6z4gTGuArf_VrGEdkVEBiC8t-TGVIxU6BL69yoG6vIkYmwuuYrMIGd09IxDjT_VDbcl_NSwqc0DlU0WMzm2YxUA85-fvzsfP46Iar_h4kCz7XxlvUH55BrzZHS51_t2HQjUdL1MyQFKRvounzh2vgnwBhRQAjiUkHexJIZFjX1oa_FZreH)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNZH7wvqfRFo7Q4iao0KAjA4ms87H01eINbS6f6fSeOmOXytHhQ5X89GD1IUnwj1x0JktG3mHn_EAFhSZAi5qCtlwzxqy5fUB_ZdTCDT8dfARZ7GHdsMv6Nvw55PUay3AgUVtvfFyEeDod8_hp2StIipFSY8BA-_dx-CuCBz5VcPE1hbZ_0iFGlCbNqB6fFA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkyooO7V0BQfkeeg34yEO67LIxTaY7pddjghKKPWjfYluREW6zfUkSGHuaPTqNQaWmtlYV0BZWLRV7Kq4oGmfWIh-h9RIZzK7EIdBqMQHz-djEJZx_aNQrJYLO1ZZx5V-cESUwWUo8DRR3h-U=)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEPPP7a9BirrBzfudc0XHa-UYg7D2tswtjcHJrFAyn0CdwsAj3MsHsaBpi5WMV2QVkqzZ6dATvQeQl-votmVaAAK2rwa4sQkbchgxQic2HyPKFALlHJ4Ei0xeCc1t_2LL9RtNgJCnTDl-b9oJKvY7DmQf1G-Wm__zTGEU-kRxbz6_t5ZeoypoUWelQZkDUtqW90pXKkcbl-ofXsLMBiA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcOnFeCgb6yUcUjFmeQFtvm3tJz8hc9VsnRmJ9T-FaFc2Q8j0p30kiP1Hrsrqls2CHI7oo9Pm3iTLUucFgXZwgSZeuIUDCRe8J5K9vwKyrZ9iT6VQzVC7p-Fx7qoKFfo_dpduiwY7xYA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGuQCOBwAQJLe3hxp5o8mRwSOM53uH5OrALXSZ6HNpmIy38bch6ypxgmyuE7-Dd3ixHxDIDwbbhRvfaPW4sDdrkKxsHNxZIJ6Lyg7ZdowFAsZVqwQ_ndJlg7yaW_rB_1TnlJYvC1u3nTzkhYudBRQmqPWH0J2vLxfr_j0w58siQ8gaqwlY-2k5OIVJuQP_V69NKUhvLFvvzBiJMZQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOrfp73CEIkst3MJs3I1KvkLogBD04cAoyMIwgsJs5d7wcrZXtp7B5HpYimdUwSm_JkEKuddhBSkQj2Ql9Y64p1YdpES-OUBMhaR9BIeo4eiWhL9CMD5kr5R0TAI58R4fYRyajVoUNlpYY14yod4WS_YiC17Ibn4PO4DksgvIMp37HaKA-nzHEUdIYg9TvqQ8_)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFGY0wUK4deNBgrwAvoLccjHs76vWbD5GZSxxJfiogkTkHrA_sVS8cWFb4RGhmq66jxlShYTe3ebIs96hoYKafg2N4tD_Fwp7iI0bjKMTva8LcxIrHOpPl2YXh5jhn)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEscwcraLFcpDJWMfGQ5vxd3UoERGrVUCJuqdI9zmZu-WxUG00Ty4Ed3eTR0xdTDl2lb7YWTs_WBToNO1dDJTj91mcZdg9dxovvVTtuFoIZ5EBF_w4Y8feRBuaOZAo=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHLnhIxsxDFt-XPNVTYMreDQMmEplKpskb91GpJlDKLkrhnuQ1VJXcApKdbWlMrJ_G4_SXzY5CmOucqkqiguF3TydB2D2vAM_c2SByHGe4psiYQpzCekDKZZA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExjulOAuAUYQpmbHNATWbFBxmWCFMP90l9u9lcdpRDDXXq2KiRW5uFcXlip5Slks63ngP0ghEQRFyNaZre0k8LQ8Hf4KvEy2z4JB5Ex9Fp1XdGnQlyHLkBRg==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLWXF6_5SqyLvuMm1is2w4Q3gmNoLaEc67e7NjTP7m3k5-LPPIn2Dlnf9D-jhXWXYYXh-Vr8hofCGFy9Sk-ANf2VmVadqzHSmBLeyLKcAXmI0An9m8uzK0ej4uKwQz2urpf--w25gEiubu4o4u6QdEAdyK4GTBhSA2xgI9jjMt-Ls=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNrJHfIj37RhoTGEnu1LXQ-2C3d87yxktytuXvkVwA0vMXoUkZh1gC73LjYdPI18jjP22Z6x4hfmtUyLbenPZ8MSxQfdExVPr1crjq3uPcPr7yPt569tDouw_9FdSkeuGOYohWCB64jbuM1BiOJKkE2Cr_AIG-L_Siiq4xpTiMzJhdi5tbs_nTRKxEu44pyZSZgY7rcxnLlVPRKmGDDoZMopeHq-_LzWsLCKa-RIba-ZkhShgw4lBDdfya_evfWw==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTAqxXg8I_e5puc5a7QuZ08a8CSStPl9kga9QQ9VfPyD9BIzM7_S2tAJ6pzM58sqbTP9kFMK5_WWyBhxAbDMr9XxETrea_BSliBhWypYkgPwNiaJQnGMlaTjMkrl6pE1X5Pfz299NJByIo3DH339t31HI=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5zJy29VsLmQUz9k5dIMe7XoKqKJrrSLsat-XoStoKxj2VHlsu4ExNW_jXaDwG6nrT5nJx50-H3B_e7fFkeirSnMst-07R15uzVILoWb8fN_EDyTn0_91-HKw=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEr8hhTLzY2NYr7gviwAq7UVh10WQYzeGFQguhTFdkS3fYhY1nZ8CzHWjQ_cfhSDwIQAsfVcmaXjOqP5iNT-otqiG5Uxw7O0tzxql4rI9-kQ5-6Sqvs3ebAUfUHzZaRcKl0xxNx7JzB5YpBjVQucGXVVyWNlU_mI3_h4FJ9IhU2Bf_1x_EQfvuZbmTMy3-v_xuQ-7SCN4psLFe7)
- [phantomsfoundation.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAQ2bhLGEyeHaBRaorC3MBxzYHjJ_8Eb2yaVUKppcVrJMv2QyMzdu4cKJJkl3FntjdbFya3CBGY1rPgt63C78_m5jIcvgBMaSGvlEAC_BRX5_0gH2nrgXHKcytGSIKr5bHeTJJfijQpjdJgfxz4DCzANk1MhAf6jfv4YN9pwm_sFx8hjIyEgFq)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmFL4LIc5DtC2y8u5YZgMh3S4ESmF-C_LIQiVnFxVhHfsStOE_Gk0FF4Z5hOVbAbH7tJmBZJpqlAmQbQ-1ulg4-vPLQI8lW7t-dAm-_X08VCc6L84HAgVkuQvJw4u5_mEtwomu6esQ_Tnyu2Uxw6Pv3nyIykUiImu6ZnKCS3jslAXS)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQET0ZLwaFv50iPmOSB2VVogvGpsq1Bgvefk6fofWWLc3usAQ5Y8w8bddUCs4fGXL7j8cEjeGcCTtqR_Hr3OrCnt1yA0JQpciB7nRfp60z4aoFLFo-1Y_s7uFwL1Hrsb)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJW8tabk6hyQwuezD7d2OV2pTzC8bnOPtKqpJA8Pv6FJAnGAkSTF9bB3HwFIxnvmp5pdQhXpK-ARODt2O7IMsjf-Y7EcyN9VACybjK1T--uaGJyhbAvhymEY30CjOhLKIQBSCc_8HABw==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOaHSy1_lxxpqEAIgTTq25eWbUPd1uLHfW9ACccG-kUqATGiT9kXbTggL55pcMRyeuXuElgeF_Re6wQfnRBubV1rNWoYb36SdWXYYPyU2BDLHD1vyMALxU-1DAViiU)
- [uchicago.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMsUwQfWvxvDs8yemZjM4Tz3xiBOdwN6lOlcc3jcCLR3JdfesIjCtsjsd6y7V_f0if24m4nEZLbD43oV2wSgCH8yJu8GngtQmvSBIF_MYqu8eu7RKAZAaeGHFzmOsF1KH9E67a3C-RUA==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQjJMvBmHEKWQsmOSa4oYmiqWiIkc9CsQh5keAIBEOkzBcg1bPju96kyyJiVsx9LezbP2-lypXF3KtGZRclUoEAPjcqs7u1Y2djeS_BgO62luTsVm52vTvqBE5)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIa56heMBtVDD2kNZgNY4LR8EZsMCvqc0O5zHGWv2tZtsnRmxxM5nLgiqTZKxY3KgZmrOayDdm48mXNC7pSQj1jLTJzH-jqxy_jv1SFfsyxA49H2DD7Q==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHY68Gx3FfS_mnfOfmtZNNzyzQSOJugFySPe9omdlimfYfsiV62bl1o9WEY_O28apsXKCgjSONINiw93HrACxgzDbIywQys3MXJpaLRuBlgHSAxPxakEA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHgE-BNMPDSfdONZSKUIVdam_fZniwpD0lsFbvFnqfaXZUm1g2Rn8kufO1LVTMiBgcGTWJ0ygvh55A75i6wN7YQ7fG0rKt_NPVMv0L6Vvo0b5Em6VGQHIXql3QM2WCjxJ7_Tnl6_db1N5jN4cP17K_f-Un1y7hk7MSRv4dbv4ASeYpHVOxMkx2bT2WjNq0AwWNtJND05W-4-TzUXuAiUGwNcvM8E7klcIEOPu63Xp9Xyw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmmsopb71HxkqAwYBDimiyi_toN8uSbZjD75ddVRKKD8Wn2uLnfnbmW6sJ4UxL1R-KEwso7En3sRwE10PJzHoHnjUYJpcMfCej6EzM7h-PAjV6PFwMrwEUUxmVZnmSfPxYbMKdM3EKnGjltEqZU2i5KnnWOdmV5f4d7q4ryg==)
- [uchicago.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGs1sicSZG2IiAX2pmfZN4DGzZ9Ii4qBeH3DqHx3tpQlaWof-4de-4ax4kkzzsnD0gOO93tW2xW04P9NIpi-tzFi2PviSRPX3EUE5X52GOGaYIwXgjLAanioAhkjSIqMaphfDDiz8TK0A==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-SPWd_zrrsejRbHAIYEt8n36HlXkWKUu0gdejSQp5tA4Wws9pcIhkkydHvbBjgrLJkhvGEGWSgD4cLZjb1-aEr57tOfmw_EVvzaaEn-uWDMcQEak2cQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFI405i1HDFW6hDFdZsCJRyg7NU8MiWSuxTWahJNKGBozL5D45dHgkrZBlxe25gOIlSVdKkX005s2orw4eCr8M8BXs12ESfUJk_i3ab8aYdeX9AyO9IDqOJJ6sSnOtDSU3rG59BI9fFNA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBZtVaHRTAB7DUqLPhrXTMSJIvR_iiq0ZFgJBRvPn-EutYD6B_zNXD-RjnXoopYd7ReXXqR02CR1W4cXH7HBR1UNnN3MTVZoq1HszrtTP6vHfAFyDwnUcgu_JrpKvEgqGVgQIW8R8VdhHywfo=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF37KxknnkEh58saQFf4DeikGDMgAYL4LSWnSXpPBMS_sipvrhAOhUtuY3aqfip35X-fILH_b16szl9PDXBxTqE-byXE3FZmx51Z8Z8ABgc_l7Pr1iWTG_GaBwkDkEWOy5XnSkp20sJLPfBpHw=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQETG4tGCPuyCtsHBEhNDRrL3x9zWRV5XToC8fhzFMI0daHFSzqTYx5D4dWNvNnJU_ux2kET3aSp5ZDG3M1n914InoPGRYSztrYBgut0J9Oh2CK6A5NZ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCsNidHhq5We_y-X0Cnxxogeq9J1Vs8WOl5CRQQYze_7lA4RZvpb453VCN9G65wAl63wNdvtKkHa8pfy_pf5Iv-bKEJLdFwTvAgPCITmXU5aoI8aUTc2e-)
- [hunterheidenreich.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGjB53bTkThQ7EXEI_IW5OAn7bquPO-eYa2-lIskZj9f1-fPu2TCVTLov2Y6YA7nuAVdi0DkSSSUEY-KowSuBfpjlNQwBtPrurm3coFmgeJ-32X6rw3zTdfN_6Uv7v_sFmGmTM8YK4VQXXb83mLOMYPsJPnVLMMiw9Yw2bHYYbnht1QM0dbj_P8IFkhb5FuX21zI4YAG56qC0A1Ha2j3cPLHiNXKIAm7KZzMNCkWQ==)
- [icml.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWvRIgRnfP_LW3JhKdLt-iJtkuYUAwlJfrMcryl68VgeectdP9B8CqRnboPDYeg-FHSnUEPzEg7xYDTH4-G86iI9sZFYyVa7WnWkvgbYTbngARMTSLIbkXZLI6iWCDFw==)
- [mlr.press](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGph2YY_klZwAcI7-rV44_Bl4BEBU0oxnygbng2EUpwleLudsGvWbrby5leCqZiRnu3QBaObubZMTmRJsOj7rdpvg3CNvbqut-QVFDpiLE62Qi4C8M1e1rQx-i_E_pJ6QPRFpMQ0A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXo4dWmFiBTnjKk7gtzaXanj8ooRb76SYQxLL8fuZnBtdhV1jTKuiBB_932DW3Pmm3wsYXHBr4af6sOy7JNmwk1S0fyy53WZyVap3yfcXUWDXCUIOXXw==)
- [hunterheidenreich.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGd83IazdIEO156dasE6HQLTToLHUSkAGCpi6c_k9XBBLZihJHoiMJgch00N4H-QVB2izr94ScvaATzKduMee_qfUf3uCkB6Ys0JnnVdJeJnpFIqSFCYgEUJKLmEona7IGovxjftIICxD1ZrwWGF3oEjFJZl6MErNTeHBjti80zbJHlJkey4tHTKhwcRmSCXvG_jg3k4ncpUdN5SA==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFgFswMyZcCd0j0qGUf0IGmgIRcsG9fVf9H0jAHDocjmP5Ufl8ZOaBPmFqveN-lLUVLLV07J0auPLOpss4FLd3SrRhTpoVRL4NlsqAY8SaG-RN6RqzosE6FfNeOSwZAh1o4D-XkMyvw21wL2_aX)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQENLJMVyy6ysoXC-XvociiRXHOSmtSW8BZMasJ--_UNCo7yTZHEEukC-WUkKkcK0AX3A_kNfYua0tFxIF0VWf8HPHmmTLE9NPC-5fJajxbTR1RidvYzQ22v)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbvvXAr1DpjVH1oQSkfVuhHZuKiDywPXFTibbdYpp_OECee3qvpM0XVYE-XcUnLsepgHfjJEZkfaFS1zU5BjsMxRiSo2RlSbi7ETeKbAu83Z_RORren3ymGa2N8rWQjuroCGZtL7P4WXIel3uq6stdUVpqityz4rqSh0YC)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMFC1KgxhqA5WF3TMqV_oh8wsW5nDUfq8rmdHx_gbTl0w3fvdBchh7DtTn5IdvjL6RTKNuHU4sRWNhTu8tjSwcvXO296gTxeSpNPUm2yS93LlhP6OnxagRa2gdoasHzwSHz0Arydor1lUdEFZgSujRcyae3w==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvmNTUPXSw0RFnbvDYEaPGZnKvu3BTcBqBfvmz0R5f0t8raJYNf7_VvlKxWJhUemV1-IBMhkLD6KvcqjFWLt78VmKifn4-ZpLSL3Uj8Rrh5ut2_5Sxt5MWnva_vXRU7xKLJiMevEXwCD-UbnMlDIv1G6O7uaTuQhdu0_6len1zNI154K57stwE5CjYxIibh0Nk8zJ9ePoD4MjBcxsc1b7FXm_pq7KTz0DRUh4I47_o6fI3xWAkmnuf7Q5bmIejFVTzBCKULiKhEvAZYv6j2B9OI3Caz0y_Ry4v)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFCGrNSLC9ASvo5og2t3ClghD4SV-1_7sKHBjtr0LAkjKt-hYOy37MmNzYBSHvoXJfIfuabByAN-YAzl3llb42S7VttR3DxkPT_tDTRYPF1lmIA7rsP7ndVmLE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEsgW9nKwFVv5dgIee_9ZaFTOZaZs9Veksg5NbhB-1SfJffzVnp-6_3rHTniXSDygOX_AB26S4ZZDmqG7T2LHohZw3NH50Yhl3l89oH4XMC0HGmK8l2qQkw)
- [nourollah.me](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHJIMWJBpAVgqcSA39PQ8rLF0MbhLu2L_vL_ZTDlBPi1bU70pU0uL7ih_tzB83QFjv-w4UkJFhwInwH-b2eC-5iROWztXxzuyFUMw==)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOfJxlaXvocs8O4DBgXXu8jNQaxr3aSIDT_Vc3atW4l6uLMlUWxXiBq0r1ZdLPQEFhaklUEU0AIxB-quHEUl0QgMyDgeSHDHvcLAzZUwQyGxe9gliwlBDLA8jVtsHtSCTlimBjXB8ORHVVZlQnDiDOG4Sfe1Tl_3zDf8SeHwcVFr4GHnxGXB1QHJYVKfbmKw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHP2TpCTHdTm612_jxFgcQNluVFIzkEAIlZl0ZLX_6AUQLYhDg0X7RoZIaVGPECZa4wMGvaFfLfamjB5xpx_R9qCa3QZMo79X-8D533OyQx2Glh-LhHS5iIxntIx9JYXWIL683EL_ix7Kja8_f_DaPsHcGiOah5afW77MvNQw==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH51eUpZfhWEkvmQZxU-vj9do3n1FkVqKSSW7mcPSLsncMvObXOWgS2aVamrhDGtHTRFkTgXIe5MdXe4oBZmhboAtoBNZykLmQq0rY98K63uxsoVYKx2uWRdR6khpY=)
- [matlantis.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG78LGX5DtYWI_NuvzSEk9FD89Vrs5lGXp-Uf37bk_IoGi-X9ziA6cG5ewxdk1E3bH41siOfJwIPY875MxJ6L3EP5zlWA4jFSOXpJgDtoRQA1ElcNpDDrsO4ZQrfoL24gsLxY9Z6w==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHl9JwMqDJ--jCJOs3RMYoFjnKXKFoXpcRfNjP5t9C7bWn2heJTF6sWERHsRROHwKZGPIbCK7xSOsk9K9RNnanv51gYU9dbP-V1RNzYPPgVjnS0JFz7L9X-UXELu3Z5UCe2xT6ENmNYjwA90mmZHzWGEVOhNQoyeADHzOhs5fldfCRZw8goNqKpUyn0G18mHcS1BZkFgYqKtR8N_mz20xQ_kfs8IkakyTBZUEfEldxA1DGj9sZ4262yWmuxucKSfFb1WuId82zNEeNE2PwAaQApU-OIxET858hIFfydORkWfxnS5bq4ncX-ntzEbg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHUeNvy0Qo1SO7_zEUpJW0M_xUi4ucK0JmTAsv84NtTuRAuwuKVNy-6nhUOYV5yfZaQFsKSGFd5jLZg_d4lsxwAEYJjuf5lkCWMn1zo3D97RVSKnkw_U59VeA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEV_yubWR7UVgasWnTMlJhcbfVJhzQjm4n6VdLTj_zA0dBd3c83C0dl0Ewc-P7oalGtu3MGOfnmey5VSjv-PyBj6LKna4ac9yoECuI1P54OnnWoictRLSVBb9H2rtLxw==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPvZ3Wyq7a7naj1WSHzGLa02Oqnp7I0OIVc2YqFAgGRgdnuyutIswZkftolj8F-9s_W3vqrvGQGiKiG4y5R7QTBl8sRKSELEN1LVAsm716TyV0Z0Mbw1coZ7BN9TkLco-wJqqapA8OVFm8Z9aJoAmEGGEcn9ddAI3z3KqO5uUdbvl0HPvfG4s1gVmdkn4CiYqrrpdv0g==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyRLDAhDhctHwYXPsZ1AEmxxh0xCX6bhPpPljyu-G1HHi9Pm8mPEubrU6hsPhsU0n8v6VACw0kqjIKpZL1X3ktBsdXoO7ess0fjxuyco47nhsX1KhdfCBQ1W1t0UrZ1QhqQw7Lr0rnKQumbh8oYc_F_4lAKlt0n-eK3IAwLnAX0XL6UlhIrirEG0N59bGSg5YQOZeBvA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGp92jcpg8vYw-owH-DIzFTslC_P_QXkZD9KINlfZZT1N-uCU_JhL4_fTFJgMg6f51IO3izNbQiwSPpLeYvyEWVe4ROz10Z9nv8Ae_k8VJcdJM2YGJU4A==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOMVb2qLHIT0jRyX-1Q7mmiX7OnQ0i6QRdIFL0UeUNkG1CAfHzzGPpxeUC8pwyrzhiEUKGPdmmfFUGVWaGVjWq1WsHVHV4IaLfTpiYoZKEP2uJdo_nE-W6gbFDq01kL-zwexv4vHodTzIXPD5HiWB-ebb2Ai-8fRV52TDOyWj0Dy8WSyDJPkjHIR9nRQuPju89RKjQhzypEEgog-s=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1oRZvtLvrtXps4-Zhpqp-FwjClgb_oO4qFIK3mMovMVSAFHJL32ufnKRbzPynOT8V_bbEXc6iTCaGWh1miYCuzM_8evIOtGbgg1WueYKM0c_Ufmf0dnuVjJ4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHf4F00HsxEPoO1Gv-XmFCSOmoT-XNJ5TjKwwfsAzdn3wZalIolaiz6Z-6XngrI_x8sTyyFZaV1tE8MJfvCg_ooK0yqw46dhUIRLlOzMAPKMM_GP8G6)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE5e8_gHKjp6B5YGrJT8FLQTFRZBODWxXBJX8kA8QmmhK5Z7gxCdLqER2E3zW8drS-KU-DTuYKFwnB9hHSGuql-bgn6a2o8c7ys30h9LmQdMFDFoSpgZXlOunnLoSgeZg39TDVi1ytXMDsnwcLf8yiFksc3UdCz1x1_2bA0aTf0HYxGzvLjSh9Qb_5yIn8Xm8r9OuvJRQVJ7ZhQCXYBJAmkrTgVihP7FVO1x3798reikjgk86NOblsp)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHM6HNABUZWOCtws1HYOQ15TDLY4z5wTE3pLwfnZxrh6EbTuzoy_KPgKCyst1MCjypgyNKAK_LvG0zPpwxzZoC1Q0IQN_1F1zugFvb3aaKsBZL2ljE4tbM2)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFTGileqKXBsB061yn40IZipbyCBn-qbC6n6N9MaxeP9chK4oBTX1wQmBDqQnDMjdzezcmA1LDpUMzA5NnJXUJaIeEvwOWXss4U7eYUPjZ1MIh6zjW_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErMCBT46rFIeLqHrdNmjFoqau1PfWdLs0yQroiSO2l2kbS9cvxGSsCBVUJwV4uHWUHZgx9NwNIUFj0uSU0LSMYAYn-zHT9a0GK4aHknAawpU1ML9pOaw==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjwE5bDx--xISjjhJ9ovspTQ1eeKj02ndtV1NGR9qAEzarXWZLA3dU_cngpVxqYqPu0t0JDjdGDVePaWHXGX7AXsfDKjb30ErceIxnrqBD1NMhr7uWlp3Y6AfBO8zvBt8n7cebWoShp5n355O5ExU44PpgNqP9CKQ2T5sVV4nnEjcGgGQ7jug8sCiMCyT0uqw=)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-mJU0G0mFeDpHfrddnotyXzMGoGWqHMMMj2uD96Td_yrih1RaF7fT9oJDReZ7w0STPg4c5ByKan9yhWHUbhQ_RcUZJAmP-q53gyBw11sBMEb-AJ_6SopvwEs6n2BJcNUK)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHbm9_pq1oj6RNmE4HpzH--cUXzuGyhcadtP1jKGIFLkYdK5-tuz7XQysaTOFmKM6z3x1pzBT_vXyKcjpNrA1CxNZIIuw43aVOWc7VGMXjZC-W_h_jBgWhMlQFTG5ol39zTUi1TY9_Ff-sfd0zjT4ozrBDIxAB-VNxW62lk-VJ2KsN5WIKmFBIy-S11iLP-GdafOIKiO2llwNfSgVzRdkOdNDd_HL3zAMGRFOAGdVVP0jOVSRikE2Vr4js7PDw=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIB6frE4ZuQBfVXS9q5oUnAqXoAxW4Hk9rtf4zBbggRKiWXotJXqxxOrw0I3DndtpV8A6z3vWpYU0XMnsauoWTScmD0o_uwCNNbvo5mqflez-CRrGq1U4cWAvsB-pUp2O_CnAEr5oSxiinCJ9VWV_0egU2mh715yhzOk2Jd6r_IHhS39G0PJk=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQER6IbY2GzQz_kxa9KEHS15Q839m_A9MeGP4ibSlxgnM00VdcfMiQA_6OFTJZADeYLPWYqNV600QxoLEFcMw3GfTh44jGzsurQ-AL4CBMs09m7Kix4Rv2gxOwnDMC7LWbmkiuHVUvSiTM6XSOUG_k9KPZCYWVv2IlwPj4Eq0_-NBk5uefgYncfGHJb-h4yVX_uP36R5Fbi8XcXWgPNRhS3nvC5AyMPYd_WXUcGHzIGJFTYv8UY0D1hvIUz29ks=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBw4rm72yh9wauoZILCy8uoAYCsknNS3vhsCBxzEc9rWbTu0Giq-A8Mk_X16xWS0-O7qd4j5l5IqhY7ErjqXpWw40L1JfiTdpfDrjAUYobuePIxFUGQzaXzTkbyLFLNjEmEqA=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHiHgCzEBN9pakAz8cFE1kMk7Lvnu1nWEItKeBDQlIkEK1TQHQy7kEGA2lk-zgt7yJhT0NOrqm-ciJG6t2zyK-Gt7BO_m0pAjM1VuYz-L_UUuZUiqiZNuBQ5_EzQeCZAsz2qWdSWTM27MMTuC6g)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQETlb4xYCHiwCHgv74JN0CJBSv0d_emjovSu2DjTua-FD9_YmEoMqQerxu24PkTEm2Lxr09gVVfYDgdrEw6vu5nPYHtlIiLoddKWCyCglxy_g8eoyeVwz4U0gq2P6mqk2Em-TRoTeFHVhN8jgY=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhRY7Fl4hYzSvvYgwxsCy2ihN-CVzIADC0Tz9241Y2oP_OkAYkfg9V29FuCaELK8n-LyR8loZ6QSb4Rws2szxi5eb5SPXMLlBA4VowZ8k1r6zO4892oHY1tXU0_yEeSO0y)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH74B7UN0O0RfDFfmD4vHAFWFxFxXTjLKdGH4msQQJW5dSmOH3ZnEyMbftz8z0_CakAjaF1cP-8Gn8qwcSCWEidtE5IPDQNdStRZqHOsRsBnq_ShNVThSux_yLpzkLeQsXzbDoX_UTV4kypUCAMsw7vzkqoIaGoeSE6zt5T2IHzpw78jP55keJKnYjBPbIKFAuLOQ==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEsIcpsoTyWXuVhyB__wycoIkzCFp9kd31O64fX3_Jk232VNBf_TmLcsrL6rGKDiuL0DOynH6q0DJ-Y4XRAs2B1qAmXGskAJIW3Qo14NMX4KPYowGenHSA8MeT4MwGIwl0VUk4cBa7nAWMFlMy9eIP4acNnl8s3bcH1Sf20oiB5w6_4dBQdVNwtKSTEu44fMTFN)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqc07pN_AhXjrEuBEoJ_YUlFlfItCGGxMmOFq_feu6pDGxaJ9UYdb17__iijw8Lhd66Lzbmz-zO-rrHC7nXhHekxu32HjQKBbtIvk0Ue-A9_0c-zMSmw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmddP95IGcKYsQO4GzYJjX_iwj7yuY0ZB_Y-Z4u3mhbrqufMC08S9GR-iC-frzpOWW5MBDdlTxWfH4O0CNgs6KEY_9-zQ7LpOF16yPsd2FOF1o44gjTAINEHtctac3)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlwGybj5d3j4Ci0gFMBSXSqRnwacFYdP0oGcLj8MlHr4JDMFjvUNu5Ml15vnGVA9LNLuibnM0mh5TdGxJAGGbEqcUNfwwrdkTie5Tp3SOPwkhEg73bzmlonBxmzkQpXgl6-7FudzykqU_vp2TfZg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG21upWfkUzRGCVbDMoUbm9TTHFJGhPT9OAqtpQjD_XhceQ4fMwgcoqoYa05Loun0fDAi07sTzWIFFeGy4wxmhP0vHv4VzFERVZwWCpOJJAAqKslXdjoosgZQ_tWwoakxiv1MaQbKRS8NvU_s4643OXoA12XjfoC7yJCX-TxV1avZKaFKMC7ePVSkOKoPD1eynMEQQekTiFdEXvDEhp8Wz2UvWHdRNLZ7KigU2pnC0D)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOkpspMhTacEdNLxZdyM1o5U_ArTZoCSHvX_m1ztqmBaIRoAd9dXY3ua-B_8kikJaZZ517v7EuukXa0hK2mLZUVkPCOD_ibr6sa1yzQk6FvOJx-DqdrbGKVGj826PEv4wGEw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHlCQx8mZ_5EQSA24ArhKCZPXdrqmrfyzE-7m6PGE87Oy5gNwN4nPLtuQpS8hpnEnCpDREdR-kd46HqczctoUSA9sr1hQF2NaOtj_b5VKpHBqSzDaNjhQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG_VUB7VW9Qv5fEPaqUFaakoISA2MA-m9E73siP-mTVm1JdWy5WrZOUxClZ_ZhbqhSnbU4Xhs92SoM-otzZthJRGP16D6RUdWldgitUT_vOkipfjCVx6ysL)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEIx0HJtxuFAARAxyLja5odKWNtNEFCcm4Tu2anVSVZqoQgoLef-5WmfAKhqUU-UsOdvfQPSdVZiPJmtMhWp2cctLGRhVBkmPbFiOzlc6FWJM4QwgJ2j06L)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjh0tMqwZOu20JtuLBNbLgu_iXRShDdJXkhfmEJEzvQkh1FEb0_0x0-_AB6TXKgrxQvqWJrk5R7DB2l8-iEbPkJgVgmlDOer0dCZMlGhwKOtM-obyimCTorUyn_tIbHhV3M4Lh_dEo4Rj6PbZnoeIHFejDYVtpdkHDBkZiKhrocdJyDOBeSKUKYFyJIiEjnp9qU-QQqard1Jtgsy4hk5hX5OHS-0uy)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOgF6RJFe2hFbSAeG2iOO13Lbi3n7_ugAv2Vt_g2cF-1gOA9OunJ9tms1GEd7iIGkaEFsAKXFnQaOWzfdy8baL3yWkrqG3M1cqLbd4dgARtTfdVg8-RfN0Uw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECtNrsKC72OUHjtm6fwNs-tFXbAo59644rP3dSrESuUKIYmgmNUs5Vye_-5qwsmTSr-9K51Jqh-Y3dbCmBBrjYRFodVWxSUPpnZIU807tboaVjYhbN7fc0s_hX6S4k)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFelSzADc-8F5MurPvnfh6e5keKk8rMFB9zRx8t-EpwXkyrtC4Fbw-ydNPFkbhUFxp0Ry8NJ_YYhTupia1yJNReEGZIje3tcQ_0909kD06bIkRgC25zuZ3hCx8N_rAw)
- [dblp.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwaqfMUc8x4qyhj3eZzxZNA9NMAVYvKSsAN0GdlbnmlwW4A-yHRhDS30Khv3eIcolNM3mhMCK5z4s744w76J4rdOHZ-JCgif4SKj1ulDCR4AHo)
- [astx.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmH8ZoYUT7ABpaYgaXnlZnuLs6HI1Un5MZ8IVGZmDjAd6hkOdE-lX2hoeEDodkFPhmfAuN0A_hhL4X8Tk_4GVvVDkWOL9AUb8rgNF4aIoTghTi96nvaNCgJswopTs5-SBBYDoiUECAxYq1TIWqDF1zO9WhIOJfBjtC4nBExf_WQbPDln89iD2yW3bTh94Tb3MwZXyMzfPa0ZQYmwR55h5dQUORHyQL8C1JgFVJdvQJiaTgRK9G2F5k1l1rpi69kBf95eiUi0ducPgXfqJrHzkatmJ0JxelQ_VYxD1K0_Y_dWLpQIFKP5fh)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhs5ZvABuhBjxFCowHCMftXHph17b3_jTCyfC6pzjYst79acvvYDJLNJQjL1PBK3M4XY5pGTk0Sj9Co8pu13SBGdDK-4yWXjR_Qg_ce8-Af4MSfL9E1-vmw4E4C9BYyQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHR5Om5Xc0cV2W2G70JKbhSImf0inIoC5MUEEAUQqOzIaS32-O9iAgHGJACG1Or6o67opZ8-J-Y2vBupbnkv2peqKRzfKAY4b-SpTwRoehCN0gdlGHcbA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFRtxQ7auzzQL3DEIYVjti5NVuL0kEQANgOSDFsnZH77n5gHnVlfJ3YfgRCTjCm_VOomX4gFsCTb8vCfFESVOmO6UrIbOma3fXnSkbtzffPGMfQvmMYVr-RP9F3ykNAJHJ1wWIErzkjel4bwPoaO_qDxmcDDGM9J4XZ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiPDJcApeGOR6bxHXP8adRIDJNbdrWyijknYWO6l5Kt_rkwQT3BJd_UFWTMWdY8UVDB9ZSF7EgSs25ZV0A_bcOgX18CWyyerhY4tbCgtcAAG5jowfqf2RxSA==)
- [meta.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHZMXm1ahzydyjIllq3GtVIYOHkb6GE_rIW54OysUdEV6CpVHZ97Oy7oX6ukUSyH0Zez0TgIIQHwZC5re6x-B_klxg9AOcK-H73ypDJGc36Pycb4tqauybHu_zYwYQIEGlzXHGVmd9uGgxJY2I3J-35uHqPQJqpDhwwXLqU8H1oQmIO_-4768QlZ5tMLTBbH1OSfPta6hpRx53jH8XuuNByH7k-uVZwcx5yNqGYR31mUnFcwVqVzoMVEYb)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwRhD8tNKug8CGCo1FcnlcqUmtLekwur470c1LNyda8uuKmR26EbNdH8vUFzO9DFk5DE4WIWZgM0aR9pYp3wz-xNn4O3aKgSaK-tYB0dJlUW2054jl594WQw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVqMRGHURmxAMVCPOqHZx7j7eFjCCn4J03pOMCxdHczfbKU84EmmO8GWiH6u-9maDGOkP6UKc8XWc30hdzJ0aokCUw9-zK3gDhd1NsD08t7kqGI8o4li_x)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlgPYlDP_U3OUAj671TVYJ79SSorHTNlKjDQXfnrvgscTOv9IK4OKm2UwToBPW_h3qGRX9YcnEkHMFqIrM5-A2GtZO2FrvypZTh-k4i26EkNzGzHcGJ8rF6V3RYK87CCQxo35ds2ue7TYgQH_j9ODSV-R-oCfEIF0shm8agTLs6zKUEsH7G7Ki1LeOgiC71sIyATu6Tp75JtDk7cU=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOQ32uKqYKShKb78AzCRunLFbdvEbLiTrn_oqIsUOn05X31bmpBYKbdCm02vRog4RQLdLl6OaCcQscFa8NRlSipJJBHIyTCuo3GazYTvhd-GRdaMScUW6KOI9N6qoI)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_BYCuwhfottqlxDPNQLdewq76GUNaS0Ynuml4lGVulLx2_Ly9tBuZB1RVSo_YT0pjyX8gKveysfBdyKiMypEnatlV26NI56TKeGiyr1kcUC497JGZnrGWb8y3U731RQSIXMFHbdmFdeao)
- [olexandrisayev.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE9Ec9rySH4qPqOwctnI2YMiAvAfugqEQPmvQXwGdPbyB61PTfmNTcW2CpQj_YivRo7NrJMFYpDZA1z0kDAPqBbe6SPvprpHMBkn-ulDCf7_IGVWDN8hH8S3HAHRXEQo0GXSSdzfJ61)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEI7EQ0QAsPDd3D5L5dddPcZLp71erz1KV2rnE5Xgzx0gtSTOdPE98BjqNHNBRUhngIBGo6CzUtiwfyRSYvoYZnmTAwMOr06-FcnD3uoW_aL_-RBT_loA==)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTe5_wYtI0n4oJbPgmVCmhRavUwG36rjRnK4xVsUeMyEeSiA3zrE6zzArLQsgBivkNhgDjj4N1yMi-pDwyL2YrmUHXwcCiyjvY-luXiJXOA9gwoz8L9Q9RgaqB6I_TdO7p81lhweTP9RGclSZOQD5-6c7p73AMmGwURQAykOxNsiNKqvdxE_BXcEaFZHcWrET1QOxJmSrGAIWAD0VXiD7U4Gqv8MUkBXxOzYR725doEZv-h-5yRxJDJv7Hw9ab7AmCpB0=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0xOTMnGqGpuUF72myiNSM-HkvUssKfXGJJnWDzY7frQ7eDRDJuEppRenjHQLF_8qbmADGiw_wZXTrwMjfkVJ0dLVZl8Hox38_CjBTQe5mSxjzX5DkCWyJtw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHV0Wkp3pGVjJumzYEiIZrQGjOaUUc3JVyI446V10CWIC1bvExKQ36yPJjzZRk3_wnm1nR-S3ecv_BqY8fQkAQxBh-tWCH3mujx7AGLgZ5a9rWbl6vZKA==)
- [emergentmind.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDpGrzZ18deSnc0n4YqDWN5oL_1TFhi6VEC9QUcYnkDhuVTWDdqyhB6MlHYsMZpRGqRK3CsdNVGo8c2lqI0CgxQ8g87xmQRl7Pl8vcDI0CkYPVHCM2-CLGE9VKQ-F0nzo2fe3s)
- [https://krastiona.site/?_=%2Fpdf%2F2211.12484%23lirKEvczM7%2FdAdMJloYeBfk%3D](https://krastiona.site/?_=%2Fpdf%2F2211.12484%23lirKEvczM7%2FdAdMJloYeBfk%3D)
- [https://bytez.com/docs/arxiv/2310.02428/paper](https://bytez.com/docs/arxiv/2310.02428/paper)
- [https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2025-4mbsk](https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2025-4mbsk)
- [https://fetcher.alphaxiv.org/v2/pdf/2502.12147v1](https://fetcher.alphaxiv.org/v2/pdf/2502.12147v1)
- [https://arxiv.org/abs/2412.11569](https://arxiv.org/abs/2412.11569)
- [https://chemrxiv.org/doi/10.26434/chemrxiv.15000203](https://chemrxiv.org/doi/10.26434/chemrxiv.15000203)
- [http://arxivdaily.com/thread/72039](http://arxivdaily.com/thread/72039)
- [https://rsc.66557.net/en/content/articlepdf/2025/cp/d5cp00593k](https://rsc.66557.net/en/content/articlepdf/2025/cp/d5cp00593k)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC10170518/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10170518/)
- [https://par.nsf.gov/biblio/10609850/media/xml](https://par.nsf.gov/biblio/10609850/media/xml)
- [https://github.com/table9/daily-arXiv](https://github.com/table9/daily-arXiv)
- [http://arxivdaily.com/thread/70155](http://arxivdaily.com/thread/70155)
