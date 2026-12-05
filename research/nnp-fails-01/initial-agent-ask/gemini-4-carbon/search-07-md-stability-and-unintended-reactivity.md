# Gemini (gemini-4-carbon): search 7, Molecular Dynamics Stability, PES Holes, and Unintended Reactivity

*Gemini (gemini-4-carbon)'s literature search for area 7 of 13 of [its brainstorm](brainstorm.md), "Molecular Dynamics Stability, PES Holes, and Unintended Reactivity" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 14 min 43 s (60080 input and 27722 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched journal articles, arXiv and ChemRxiv preprints, machine-learning conference proceedings (NeurIPS, TMLR, SC), foundation-model papers, and technical benchmarks from 2019 through December 2026 using queries targeting molecular dynamics (MD) time-to-failure crashes, potential energy surface (PES) "holes," short-range nuclear collapse and Ziegler–Biersack–Littmark (ZBL) repulsion, unintended proton transfer or bond scission, stereochemical erosion, timestep instability, and biomolecular simulation throughput. The literature covers most of this area thoroughly: benchmarks between 2022 and 2026 extensively document the disconnect between low validation force MAE and nanosecond MD survival, short-range steric-clash failures, unwanted proton transfers in drug-like ligands and charged peptides, wall-clock throughput limits, and—an additional failure mode surfaced during our search—integration timestep ceilings ($0.5\text{–}2.0\text{ fs}$ vs. $4\text{ fs}$ in classical MM). By contrast, direct studies of silent $sp^3$ chiral racemization during all-atom enhanced sampling of drug-like molecules remain absent from the literature.

## Short-Range Repulsive Wall Collapse ("Nuclear Fusion") and Steric-Clash Instabilities

- **Deep learning inter-atomic potential model for accurate irradiation damage simulations** — Hao Wang, Xun Guo, Linfeng Zhang, et al. (2019), *Applied Physics Letters*.
  - **Identifiers:** DOI: `10.1063/1.5098061`; arXiv: `1904.00360`; URL: https://doi.org/10.1063/1.5098061.
  - **Claim:** Standard deep-learning interatomic potentials trained near equilibrium fail when atoms approach closely, necessitating an analytical short-range nuclear repulsion prior so the model can *"capture the right physics when atoms are extremely close to each other"*.
  - **Tested:** Deep Potential (DP) vs. hybrid DP-ZBL and EAM-ZBL against DFT on face-centered-cubic aluminum collision cascades.
  - **Relevance to us:** Solid-phase inorganic metal, included because its smooth ZBL-to-NNP interpolation scheme became the standard architectural fix preventing short-range "nuclear fusion" in organic and biomolecular NNPs (such as Nutmeg, SO3LR, and MACE-MP-0b).
  - **Proposed fix:** Yes; smoothly interpolating a screened ZBL nuclear repulsion potential with the neural network at short interatomic distances.
  - **Citation certainty:** checked.

- **Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning** — Peter Eastman, Benjamin P. Pritchard, John D. Chodera, et al. (2024), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c00794`; arXiv: `2406.13112`; URL: https://doi.org/10.1021/acs.jctc.4c00794.
  - **Claim:** Without explicit short-range repulsion, an NNP encountering overlapping atoms *"could just as easily produce a very low energy, leading to unrealistic and unstable situations"*. Adding ZBL repulsion yields stable small-molecule MD trajectories, though the authors and subsequent benchmarks warn that Nutmeg fails in bulk liquid water by forming persistent vapor cavities.
  - **Tested:** Nutmeg (TensorNet with injected Gasteiger charges + ZBL) trained and evaluated on SPICE 2 ($\omega\text{B97M-D3(BJ)/def2-TZVPPD}$) across drug-like molecules, peptides, and liquid water.
  - **Relevance to us:** Gas- and liquid-phase drug-like small molecules, ions, peptides, and aqueous solvent.
  - **Proposed fix:** Yes; adding an explicit pairwise ZBL short-range repulsive term to alleviate close-contact MD instabilities.
  - **Citation certainty:** checked.

- **Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery** — Kavindri Ranasinghe, Adam L. Baskerville, Geoffrey P. F. Wood, et al. (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c01150`; arXiv: `2503.11537`; URL: https://doi.org/10.1021/acs.jcim.5c01150.
  - **Claim:** Public and in-house potentials show architecture-specific simulation failures: *"some MACE models with a reduced number of parameters failed to produce stable molecular dynamics simulations in the gas phase, and all MACE models exhibit unfavorable behavior during steric clashes"*. Furthermore, condensed-phase MD with `ANI-1ccx` freezes liquid water into a nonphysical solid with severely distorted bond and angle distributions caused by spurious energy minima invisible to static validation.
  - **Tested:** Public `ANI-2x`, `ANI-1ccx`, `MACE-OFF23`, and `AIMNet2` alongside eight in-house ANI and MACE models trained on the ANI-2x dataset, tested on 14 benchmark organic molecules (large normal-mode displacements and gas-phase MD), steric-clash water dimer scans, drug-like molecules, and bulk water against QM and experiment.
  - **Relevance to us:** Gas- and liquid-phase organic, drug-like, and aqueous systems directly in an industrial computational drug discovery workflow.
  - **Proposed fix:** Proposes a multi-stage gas- and condensed-phase stability screening protocol (normal-mode large displacements, dimer clash scans, and bulk water MD) prior to deploying NNPs in drug discovery.
  - **Citation certainty:** checked.

- **A foundation model for atomistic materials chemistry** — Ilyes Batatia, Philipp Benner, Yuan Chiang, et al. (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0297006`; arXiv: `2401.00096`; URL: https://doi.org/10.1063/5.0297006.
  - **Claim:** While `MACE-MP-0` generalizes across chemistry, the first-generation checkpoint exhibited short-range and high-pressure MD instabilities and isolated-atom/diatomic artifacts, prompting the `MACE-MP-0b/0b2/0b3` revisions incorporating ZBL core repulsion and high-pressure repulsion regularization. With these fixes (`MACE-MP-0b3`), aqueous, ice, $\text{NaCl}$ dissolution, and $4\text{ GPa}$ nanoconfined water MD runs remained stable.
  - **Tested:** `MACE-MP-0` and `MACE-MP-0b3` (+ D3) trained on MPtrj (PBE+U) across homonuclear/heteronuclear diatomics, liquid water, ice, aqueous $\text{NaCl}$, carbonate electrolytes at interfaces, and crystals.
  - **Relevance to us:** Gas-, liquid-, and solid-phase systems including water, ions, organic carbonate solvents, and general foundation-model short-range physics.
  - **Proposed fix:** Yes; adding ZBL pair repulsion, high-pressure repulsion regularization, and compressed training configurations.
  - **Citation certainty:** checked.

- **MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform** — Yuan Chiang, Tobias Kreiman, Christine Zhang, et al. (2025), *Advances in Neural Information Processing Systems (NeurIPS 2025 Datasets and Benchmarks Track)*.
  - **Identifiers:** DOI: `10.52202/085713-4410`; arXiv: `2509.20630`; URL: https://arxiv.org/abs/2509.20630.
  - **Claim:** Benchmarking foundation MLIPs *"beyond static DFT references"* reveals widespread physical pathologies—including short-range PES holes, force-derivative flips, high tortuosity, and unphysical energy jumps on homonuclear diatomic scans ($0.01\text{–}6.1\text{ Å}$), as well as instabilities during extreme-temperature/pressure MD and reactive $\text{H}_2/\text{O}_2$ combustion.
  - **Tested:** Pretrained foundation MLIPs (including `MACE-MP`/`MACE-MPA`, `Orb`, `MatterSim`, `SevenNet`, `CHGNet`, `EquiformerV2`, `eSEN`) across periodic-table homonuclear diatomics, WBM bulk equations of state, extreme-condition MD stability, and hydrogen combustion.
  - **Relevance to us:** Gas- and condensed-phase diatomic short-range walls, reactive gas-phase dynamics, and general foundation-model stability diagnostics applicable to organic elements.
  - **Proposed fix:** No model fix; provides an open-source, DFT-reference-agnostic physical soundness and MD stability benchmark suite.
  - **Citation certainty:** checked.

- **Molecular Simulations with a Pretrained Neural Network and Universal Pairwise Force Fields** — Adil Kabylda, J. Thorben Frank, Sergio Suárez-Dou, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.5c09558`; ChemRxiv: `10.26434/chemrxiv-2024-bdfr0-v2`; URL: https://doi.org/10.1021/jacs.5c09558.
  - **Claim:** Counter-evidence showing short-range collapse can be prevented by design: *"SO3LR... integrates the fast and stable SO3krates neural network for semilocal interactions with universal pairwise force fields designed for short-range repulsion, long-range electrostatics, and dispersion interactions"*, enabling stable nanosecond explicit-solvent MD of proteins, a glycoprotein, and a lipid bilayer up to 200,000 atoms on a single GPU.
  - **Tested:** `SO3LR` trained on 4 million neutral and charged PBE0+MBD molecular complexes, tested on MD22, SAPT10k, polypeptide folding, crambin, a glycoprotein, and a lipid bilayer in explicit water.
  - **Relevance to us:** Gas- and liquid-phase organic molecules, charged complexes, peptides, proteins, glycans, and lipids in explicit water.
  - **Proposed fix:** Yes; combining equivariant semilocal message passing with a ZBL-inspired pairwise short-range repulsion potential, QEq electrostatics, and dispersion.
  - **Citation certainty:** checked.

- **Regularity priors for the linear atomic cluster expansion** — James P. Darby, Joe D. Morrow, Albert P. Bartók, et al. (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ae55fa`; arXiv: `2601.15072`; URL: https://doi.org/10.1088/2632-2153/ae55fa.
  - **Claim:** Demonstrates a critical general failure mechanism for body-ordered potentials: *"Under compression, holes are present in the potentials... despite the dimer curves... being repulsive at close-approach"*, causing predicted energies to drop by hundreds to thousands of eV/atom into unphysical high-coordination clusters that explode MD. Checking 2-body diatomic repulsion alone therefore does not guarantee protection against multi-atom steric collapse.
  - **Tested:** Linear Atomic Cluster Expansion (ACE) potentials with varying smoothness/regularity priors trained on full and 10%-subsampled silicon DFT datasets under isotropic compression and phase-transition MD.
  - **Relevance to us:** Solid/liquid silicon testbed, included because the mathematical mechanism—unregularized high-body-order basis functions creating deep false minima during multi-atom crowding even when pairwise ZBL/dimer repulsion looks healthy—directly governs ACE-derived organic architectures such as `MACE-OFF` and `GRACE-OFF`.
  - **Proposed fix:** Yes; imposing SOAP-like Gaussian-broadening regularity priors on higher-body-order ACE basis coefficients *"eliminates spurious false minima in the potential energy and enhances stability during molecular dynamics simulations"*.
  - **Citation certainty:** checked.

- **Improving Reliability of Machine Learning Interatomic Potentials with Physics-Informed Pretraining** — Qianyu Zheng and Victor Fung (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.6c00826`; URL: https://doi.org/10.1021/acs.jcim.6c00826.
  - **Claim:** Standard pretraining and fine-tuning datasets contain almost no atomic pairs below $\sim 1.5\text{ Å}$, causing fine-tuned `TorchMD-Net` models to learn a substantially weakened short-range repulsive wall (e.g., on $\text{O–O}$ close contacts) that compromises reliability off equilibrium.
  - **Tested:** `TorchMD-Net` and `CGCNN` pretrained on analytical empirical potentials (such as EAM) and augmented with compressed diatomic geometries ($0.5\text{–}1.5\text{ Å}$) vs. standard DFT-only training.
  - **Relevance to us:** General GNN molecular/materials mechanism (`TorchMD-Net` is a primary backbone for `OpenMM-ML` and drug-like organic potentials) showing why equilibrium-only datasets leave short-range walls soft.
  - **Proposed fix:** Yes; physics-informed pretraining on analytical potentials combined with targeted short-distance diatomic data augmentation.
  - **Citation certainty:** checked.

## Nanosecond-Timescale PES "Holes" Invisible to Static Force/Energy Metrics

- **Differentiable sampling of molecular geometries with uncertainty-based adversarial attacks** — Daniel Schwalbe-Koda, Aik Rui Tan, and Rafael Gómez-Bombarelli (2021), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-021-25342-8`; arXiv: `2101.11588`; URL: https://doi.org/10.1038/s41467-021-25342-8.
  - **Claim:** Neural network potentials *"are only reliable within well-learned training domains, and show volatile behavior when extrapolating"*, harboring high-likelihood, high-uncertainty PES pockets that crash or corrupt MD. Differentiable adversarial maximization of ensemble uncertainty locates these pathological geometries directly without running long MD until failure.
  - **Tested:** `SchNet` and `ANI` ensembles on ammonia inversion, alanine dipeptide conformational landscapes, and organic molecules occluded in zeolites against DFT and OPLS references.
  - **Relevance to us:** Gas-phase small molecules, biomolecular dipeptides, and host–guest supramolecular organic complexes.
  - **Proposed fix:** Yes; an active-learning loop seeding DFT recalculations with gradient-optimized adversarial geometries.
  - **Citation certainty:** checked.

- **How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?** — Sina Stocker, Johannes Gasteiger, Florian Becker, et al. (2022), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ac9955`; URL: https://doi.org/10.1088/2632-2153/ac9955.
  - **Claim:** Evaluating `GemNet` on organic molecules demonstrates *"that low test set errors are not sufficient for obtaining stable dynamics and that severe pathologies sometimes only become apparent after hundreds of ps of dynamics"*. At the same time, it provides counter-evidence that increasing training-set size on `QM7-x` eventually yields highly stable trajectories even at elevated temperatures.
  - **Tested:** `GemNet` potentials trained on subsets of the `QM7-x` organic-molecule DFT database in long, elevated-temperature gas-phase MD.
  - **Relevance to us:** Gas-phase drug-like small organic molecules (`QM7-x`).
  - **Proposed fix:** Yes; expanding off-equilibrium training set size and diversity across `QM7-x`.
  - **Citation certainty:** checked.

- **Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations** — Xiang Fu, Zhenghao Wu, Wujie Wang, et al. (2023), *Transactions on Machine Learning Research*.
  - **Identifiers:** DOI: null; arXiv: `2210.07237`; URL: https://openreview.net/forum?id=A8pqQipwkt.
  - **Claim:** Across state-of-the-art architectures, *"the commonly benchmarked force accuracy is not well aligned with relevant simulation metrics"*: models achieving meV/Å validation force errors frequently collapse into unphysical bond-breaking or atomic-overlap states mid-trajectory, making MD survival time ("stability") an independent failure axis.
  - **Tested:** `SchNet`, `PaiNN`, `ForceNet`, `GemNet-T`, `GemNet-dT`, `NequIP`, and `DeepPot-SE` on `MD17` organic molecules (aspirin, ethanol, naphthalene, salicylic acid), alanine dipeptide, liquid water, and LiPS against reference AIMD/MD trajectories.
  - **Relevance to us:** Gas- and liquid-phase small organic molecules, aspirin, alanine dipeptide, and bulk water.
  - **Proposed fix:** No architectural fix; introduces the open-source `MDsim` benchmark suite evaluating survival time, RDFs, free-energy surfaces, and diffusivity.
  - **Citation certainty:** checked.

- **Uncertainty-driven dynamics for active learning of interatomic potentials** — Maksim Kulichenko, Kipton Barros, Nicholas Lubbers, et al. (2023), *Nature Computational Science*.
  - **Identifiers:** DOI: `10.1038/s43588-023-00406-5`; URL: https://doi.org/10.1038/s43588-023-00406-5.
  - **Claim:** Unbiased thermal MD wastes substantial wall-clock time oscillating inside well-sampled basins before abruptly encountering poorly sampled PES regions (such as high-energy proton-transfer or distorted geometries) where NNPs fail.
  - **Tested:** `ANI`/NNP ensembles on glycine (including intramolecular proton transfer) and acetylacetone against QM reference data.
  - **Relevance to us:** Gas-phase organic molecules and amino acid (`glycine`) proton-transfer landscapes.
  - **Proposed fix:** Yes; uncertainty-driven dynamics (`UDD-AL`), adding a metadynamics-like bias potential on ensemble disagreement to steer trajectories directly into under-sampled PES holes during active learning.
  - **Citation certainty:** checked.

- **How to validate machine-learned interatomic potentials** — Joe D. Morrow, John L. A. Gardner, and Volker L. Deringer (2023), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0139611`; arXiv: `2211.12484`; URL: https://doi.org/10.1063/5.0139611.
  - **Claim:** Physically agnostic MLIPs *"which extract the nature of atomic interactions from reference data"* cannot be trusted on numerical RMSE/MAE alone because global averages hide localized PES holes, unphysical dimer asymptotes, and finite-temperature MD instabilities.
  - **Tested:** Kernel/GAP and neural potentials on carbon and materials testbeds using dimer scans, random structure searching (`AIRSS`), and MD stress tests.
  - **Relevance to us:** General validation methodology demonstrated on elemental/materials systems, included because its hole-detection workflow (dimer curves + random structure relaxation + hot MD) directly applies to off-the-shelf molecular foundation models.
  - **Proposed fix:** Provides a structured physical validation checklist beyond test-split MAE/RMSE.
  - **Citation certainty:** checked.

- **EGraFFBench: evaluation of equivariant graph neural network force fields for atomistic simulations** — Vaibhav Bihani, Utkarsh Pratiush, Sajid Mannan, et al. (2024), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/d4dd00027g`; arXiv: `2310.02428`; URL: https://doi.org/10.1039/d4dd00027g.
  - **Claim:** Benchmarking six equivariant GNN architectures on forward MD rollouts shows that models with low static force error still diverge or destabilize when generalized to higher temperatures or unseen organic molecular graphs.
  - **Tested:** `NequIP`, `Allegro`, `BOTNet`, `MACE`, `Equiformer`, and `TorchMD-Net` on `MD17` organic molecules, unseen-molecule splits, elevated-temperature MD, GeTe, and LiPS20.
  - **Relevance to us:** Gas-phase organic molecules (`MD17`) and general equivariant architectures (`MACE`, `Allegro`, `TorchMD-Net`) used in drug discovery.
  - **Proposed fix:** No model fix; introduces rollout energy/force violation and RDF stability metrics for dynamic benchmarking.
  - **Citation certainty:** checked.

- **Crash testing machine learning force fields for molecules, materials, and interfaces: model analysis in the TEA Challenge 2023** — Igor Poltavsky, Anton Charkin-Gorbulin, Mirela Puleva, et al. (2025), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d4sc06529h`; ChemRxiv: `10.26434/chemrxiv-2024-ctdm3`; URL: https://doi.org/10.1039/d4sc06529h.
  - **Claim:** Across 12 independent $10^6$-step ($1\text{ ns}$) MD crash tests terminated whenever any covalent bond broke, *"even when both the dataset and the descriptor seem appropriate, it is surprisingly common to see MLP-driven simulations fail"*, especially at elevated temperatures or with incomplete reference sampling. Kernel models (`sGDML`, `SOAP/GAP`, `FCHL19*`) frequently failed outside sampled regions via unphysical bond scission, whereas equivariant GNNs (`MACE`, `SO3krates`) largely preserved trajectory stability.
  - **Tested:** `MACE`, `SO3krates`, `sGDML`, `SOAP/GAP`, and `FCHL19*` trained on identical TEA Challenge 2023 datasets spanning flexible organic/biomolecular molecules, molecule–surface interfaces, and periodic materials against DFT.
  - **Relevance to us:** Gas-phase flexible organic molecules and condensed-phase molecule–surface interfaces (companion MD observables paper in *Chem. Sci.* 2025, 16, 3738, DOI `10.1039/d4sc06530a`).
  - **Proposed fix:** Recommends cross-checking trajectories with multiple distinct MLFF architectures to flag silent or overt extrapolation failures when DFT verification is unaffordable.
  - **Citation certainty:** checked.

- **Stability-Aware Training of Machine Learning Force Fields with Differentiable Boltzmann Estimators** — Sanjeev Raja, Ishan Amin, Fabian Pedregosa, et al. (2025), *Transactions on Machine Learning Research*.
  - **Identifiers:** DOI: null; arXiv: `2402.13984`; URL: https://arxiv.org/abs/2402.13984.
  - **Claim:** Force-matching MLFFs routinely encounter out-of-distribution PES holes during long MD trajectories of flexible peptides, small organic molecules, and water, causing catastrophic structural blow-ups despite low validation force errors.
  - **Tested:** `SchNet`, `NequIP`, and `MACE` backbones on `MD17` aspirin, `MD22` tetrapeptide (`Ac-Ala3-NHMe`), and all-atom liquid water.
  - **Relevance to us:** Gas-phase drug-like molecules (aspirin), peptides, and liquid water.
  - **Proposed fix:** Yes; `StABlE` training, which uses differentiable Boltzmann estimators during simulation rollouts to penalize visits to pathological regions and align equilibrium observables without additional quantum-chemical reference calls.
  - **Citation certainty:** checked.

- **MOFSimBench: Evaluating Universal Machine Learning Interatomic Potentials in Metal–Organic Framework Molecular Modeling** — Hendrik Kraß, Ju Huang, and Seyed Mohamad Moosavi (2025), *npj Computational Materials*.
  - **Identifiers:** DOI: null; arXiv: `2507.11806`; URL: https://arxiv.org/abs/2507.11806.
  - **Claim:** Benchmarking universal MLIPs across 100 nanoporous crystals (83 MOFs, 7 covalent organic frameworks, and 10 zeolites) reveals catastrophic structural optimization and NPT MD volume outliers across models, which *"suggest possible 'holes' in the potentials, where models predict incorrect forces for certain configurations due to high uncertainty, leading to unphysical configurations"*. Non-conservative architectures and models trained without far-from-equilibrium conformations (`MPtrj` vs. `OMat24`) are markedly less stable in MD.
  - **Tested:** Universal MLIPs (including `MACE-MP`, `Orb-v3`, `MatterSim`, `SevenNet`, `GRACE`, `MACE-MOF`) against new DFT references on 83 MOFs, 7 organic COFs, and 10 zeolites, plus guest–framework interaction energies.
  - **Relevance to us:** Solid-phase hybrid organic–inorganic MOFs, purely organic COFs, and small-molecule guest adsorption.
  - **Proposed fix:** Identifies diverse out-of-equilibrium training data (as in `OMat24`) and conservative gradient-derived forces as critical to suppressing PES holes.
  - **Citation certainty:** checked.

- **Physical Embedding Machine Learning Force Fields for Organic Systems** — Junbao Hu, Dingyu Hou, and Jian Jiang (2026), *CCS Chemistry*.
  - **Identifiers:** DOI: `10.31635/ccschem.025.202506780`; arXiv: `2509.10270`; URL: https://doi.org/10.31635/ccschem.025.202506780.
  - **Claim:** Application of MLFFs to organic systems *"is often hindered by structural collapse during simulation"*: baseline `MACE` models trained on limited molecular datasets exhibited **59%, 22%, and 77% structural collapse probabilities** across three organic test systems due to under-sampling of high-energy covalent bond-stretching regions.
  - **Tested:** `MACE` and `MACE-OFF23(S)` across organic liquids (ethylene carbonate, ethyl acetate, dimethyl carbonate), polypeptides, and pharmaceuticals against DFT and experimental density/viscosity.
  - **Relevance to us:** Gas- and liquid-phase organic solvents, polypeptides, and pharmaceuticals.
  - **Proposed fix:** Yes; a GAFF/OPLS-topology-guided self-adaptive bond-length sampling scheme that passed 100/100 independent $100\text{ ps}$ high-temperature MD stability tests using only tens of single-molecule configurations, paired with top-down intermolecular equation embedding.
  - **Citation certainty:** checked.

- **Reference-free certification of machine-learning interatomic potentials** — Jonas Hänseroth and Christian Dreßler (2026), *arXiv preprint*.
  - **Identifiers:** DOI: null; arXiv: `2610.00585`; URL: https://arxiv.org/abs/2610.00585.
  - **Claim:** *"Universal machine-learning interatomic potentials now reach held-out energy and force errors so small that they no longer predict how a model behaves in simulation."* Grading 64 pretrained potentials across 14 reference-free mathematical/physical Born–Oppenheimer probes resolves two orders of magnitude in PES regularity and *"flags a fine-tuned potential whose reference errors improve while its surface degrades until molecular dynamics fails"*.
  - **Tested:** 64 pretrained universal and domain-specific MLIPs (plus fine-tuned checkpoints) evaluated on 14 reference-free symmetry, integrability, statistical-mechanical equilibrium, and PES regularity probes.
  - **Relevance to us:** General mathematical certification across molecular and materials foundation models, directly exposing fine-tuning-induced MD crashes that held-out DFT test sets miss.
  - **Proposed fix:** Yes; a 14-probe reference-free certification suite runnable before deploying or fine-tuning any NNP for MD.
  - **Citation certainty:** checked.

## Unwanted Bond Breaking and Proton Transfer in Non-Reactive MD and Relaxation

- **Scalable hybrid deep neural networks/polarizable potentials biomolecular simulations including long-range effects** — Théo Jaffrelot Inizan, Thomas Plé, Olivier Adjoua, et al. (2023), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d2sc04815a`; URL: https://doi.org/10.1039/d2sc04815a.
  - **Claim:** During equilibrium `ANI-2x/AMOEBA` drug-like solvation and host–guest binding simulations, *"ANI-2X being a reactive potential, it is sometimes able to produce intramolecular proton transfers in some specific cases, i.e., when donor and acceptor functional groups are present. ... Therefore, an intra-ligand chemical reaction would desynchronize the two potentials and therefore stop the simulation"*.
  - **Tested:** `ANI-2x` coupled with polarizable `AMOEBA` in `Deep-HP`/`Tinker-HP` over $>10\,\mu\text{s}$ of aggregate MD for charged and neutral drug-like ligands in four solvents and SAMPL host–guest complexes.
  - **Relevance to us:** Liquid-phase organic solvents and aqueous host–guest/drug-like ligand alchemical free-energy simulations.
  - **Proposed fix:** Suggests falling back to a two-step BAR free-energy perturbation from pure classical `AMOEBA` trajectories when `ANI-2x` triggers unwanted intra-ligand proton transfer.
  - **Citation certainty:** checked.

- **Force-field-enhanced neural network interactions: from local equivariant embedding to atom-in-molecule properties and long-range effects** — Thomas Plé, Louis Lagardère, and Jean-Philip Piquemal (2023), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d3sc02581k`; arXiv: `2301.08734`; URL: https://doi.org/10.1039/d3sc02581k.
  - **Claim:** Because the initial `FENNIX` potential was trained only on neutral small organic molecules and dimers, charged protein side chains had to be artificially neutralized before running gas-phase protein MD, and subsequent condensed-phase testing (cited in Kovács et al., 2025) showed `FENNIX` fails on a solvated 28-residue peptide due to unphysical proton transfers involving charged residues.
  - **Tested:** `FENNIX` on gas-phase dimers, bulk water with nuclear quantum effects (`adQTB`), solvated alanine dipeptide, and neutralized protein MD.
  - **Relevance to us:** Gas- and liquid-phase organic molecules, peptides, and proteins.
  - **Proposed fix:** Workaround in this paper was manual neutralization of ionizable groups (later fixed properly via charged/reactive training in `FeNNix-Bio1`).
  - **Citation certainty:** checked.

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099`; arXiv: `2312.15211`; URL: https://doi.org/10.1021/jacs.4c07099.
  - **Claim:** Mixed evidence (counter-evidence on unintended reactivity, limitation on throughput): contrasts `FENNIX`'s unphysical proton-transfer failure on a solvated 28-residue peptide by demonstrating that `MACE-OFF24(M)`—despite being trained strictly on neutral closed-shell molecules—simulated explicitly solvated Crambin (42 residues, four charged side chains) for $1\text{ ns}$ with backbone $\text{RMSF} < 1\text{ Å}$ and *"no bond breaking occurred, and the secondary structure motifs remained intact"*. However, throughput on a single A100 80 GB GPU was limited to $3 \times 10^5$ steps/day ($\sim 0.3\text{ ns/day}$ at $1\text{ fs}$).
  - **Tested:** `MACE-OFF23(S/M/L)` and `MACE-OFF24(M)` trained on filtered SPICE + QMugs + water clusters ($\omega\text{B97M-D3(BJ)/def2-TZVPPD}$), tested on organic liquids, X23 crystals, Ala15 folding ($300\text{–}900\text{ K}$), and solvated Crambin.
  - **Relevance to us:** Gas-, liquid-, and solid-phase drug-like molecules, organic liquids, molecular crystals, peptides, and solvated proteins.
  - **Proposed fix:** High-body-order equivariant local descriptors + force-error dataset filtering ($>2\text{ eV/Å}$ outliers removed) prevented spurious proton transfers in Crambin even without explicit charge inputs.
  - **Citation certainty:** checked.

- **A Foundation Model for Accurate Atomistic Simulations in Drug Design** — Thomas Plé, Olivier Adjoua, Anouar Benali, et al. (2025), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-f1hgn-v4`; URL: https://doi.org/10.26434/chemrxiv-2025-f1hgn-v4.
  - **Claim:** Counter-evidence showing that training a hybrid physical/equivariant foundation model (`FeNNix-Bio1`) across neutral, ionic, and reactive synthetic QM datasets resolves the unphysical charged-residue instabilities of earlier neutral-only potentials while supporting physical proton-transfer reactions and stable nanosecond MD up to one million atoms.
  - **Tested:** `FeNNix-Bio1(S/M)` tested on liquid water, ion solvation, $>600$ FreeSolv hydration free energies, 30 protein–ligand absolute binding free energies, enzymatic proton transfer, and a million-atom solvated virus/protein benchmark.
  - **Relevance to us:** Liquid-phase water, ions, drug-like molecules, and solvated protein–ligand complexes for drug design.
  - **Proposed fix:** Yes; multi-fidelity synthetic QM training explicitly covering charged moieties and proton-transfer pathways alongside long-range physical electrostatics/dispersion.
  - **Citation certainty:** checked.

- **Benchmarking machine learning force fields for geometry optimization of high-energy molecular crystals** — Musiha Mahfuza Mukta, Osman Goni Ridwan, Romain Perriot, et al. (2026), *RSC Advances*.
  - **Identifiers:** DOI: `10.1039/d6ra08562h`; arXiv: `2609.07477`; URL: https://doi.org/10.1039/d6ra08562h.
  - **Claim:** Trial organic crystal packings frequently contain *"short intermolecular contacts, strained molecular geometries, poor hydrogen positions, or large initial forces. Under these conditions, MLIPs may encounter configurations not seen during training, resulting in potential unintended bond breaking, proton transfer, or formation of new bonds"* during structural relaxation. While `MACE-OFF` and `UMA` succeed on most of $>14{,}000$ crystals, rare connectivity-breaking failures persist when relaxing raw trial structures directly.
  - **Tested:** `MACE` (`MACE-MP`), `MACE-OFF`, and `UMA` (`OMol25`) with and without classical `GAFF` pre-relaxation across $>14{,}000$ high-energy organic molecular crystals.
  - **Relevance to us:** Solid-phase organic molecular crystal structure prediction (CSP) where strained trial packings are relaxed at scale.
  - **Proposed fix:** Yes; fixed-cell intramolecular pre-relaxation with a topology-preserving classical force field (`GAFF`) before full unit-cell MLIP relaxation systematically eliminates failed/connectivity-broken relaxations and lowers cost.
  - **Citation certainty:** checked.

## Integration Timestep Instability (Sub-Femtosecond to 1 fs Ceiling vs. Classical 4 fs MM)

*Note: Added beyond the Step 1 brainstorm. Classical drug-discovery MD routinely integrates at $4\text{ fs}$ using rigid `SHAKE`/`LINCS` $\text{X–H}$ constraints and hydrogen mass repartitioning (HMR), whereas unconstrained anharmonic NNP stretches and NNP/MM boundary forces destabilize above $0.5\text{–}2.0\text{ fs}$, multiplying simulation cost by an additional $2\text{–}8\times$.*

- **NNP/MM: Accelerating Molecular Dynamics Simulations with Machine Learning Potentials and Molecular Mechanics** — Raimondas Galvelis, Alejandro Varela-Rial, Stefan Doerr, et al. (2023), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.3c00773`; arXiv: `2201.08110`; URL: https://doi.org/10.1021/acs.jcim.3c00773.
  - **Claim:** Although hybrid `NNP/MM` accelerates protein–ligand MD by $\sim 5\times$ over naive implementations, NNP ligand bonds cannot straightforwardly use classical $4\text{ fs}$ constraint schemes, restricting stable integration to $\le 2\text{ fs}$ (with HMR) and forfeiting a further $2\times$ speedup.
  - **Tested:** `ANI-2x` in mechanical-embedding `NNP/MM` (`OpenMM-Torch` / `ACEMD`) on protein–ligand complexes and ligand metadynamics up to $1\,\mu\text{s}$ aggregate sampling.
  - **Relevance to us:** Liquid-phase solvated protein–ligand MD and ligand metadynamics in drug discovery.
  - **Proposed fix:** Partial; applies HMR to reach $\le 2\text{ fs}$ and optimizes GPU execution, while noting $4\text{ fs}$ constraints remain incompatible.
  - **Citation certainty:** checked.

- **Enhancing Protein–Ligand Binding Affinity Predictions Using Neural Network Potentials** — Francesc Sabanés Zariquiey, Raimondas Galvelis, Emilio Gallicchio, et al. (2024), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.3c02031`; URL: https://doi.org/10.1021/acs.jcim.3c02031.
  - **Claim:** In alchemical relative binding free-energy (RBFE) simulations using the Alchemical Transfer Method, *"Classical RBFE simulations were run at a 4fs timestep while the NNP/MM runs were computed at 1fs timestep"* to maintain stable integration across alchemical replica-exchange trajectories.
  - **Tested:** `ANI-2x` `NNP/MM` vs. classical `GAFF2` MM across congeneric protein–ligand RBFE benchmarks against experimental $\Delta\Delta G_{\text{bind}}$.
  - **Relevance to us:** Liquid-phase solvated protein–ligand alchemical RBFE calculations for lead optimization.
  - **Proposed fix:** None in this paper (uses conservative $1\text{ fs}$ integration; later addressed up to $2\text{ fs}$ in `AceFF`).
  - **Citation certainty:** checked.

- **AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules** — Stephen E. Farr, Stefan Doerr, Antonio Mirarchi, et al. (2026), *arXiv preprint*.
  - **Identifiers:** DOI: null; arXiv: `2601.00581`; URL: https://arxiv.org/abs/2601.00581.
  - **Claim:** Mixed evidence (counter-evidence at $2\text{ fs}$, limitation above $2\text{ fs}$): `AceFF-2` and `AceFF-2-OMOL` improve high-frequency PES smoothness to achieve stable in-vacuum and `MLIP/MM` protein–ligand trajectories at a $2\text{ fs}$ timestep (halving cost relative to $1\text{ fs}$ `ANI-2x` runs), though documentation still warns that *"NNP/MM simulations are not very stable at larger timesteps"* beyond $2\text{ fs}$. Also notes `AIMNet2`'s $O(N^2)$ CUDA-graph implementation runs out of GPU memory above 1,500 atoms.
  - **Tested:** `AceFF-1.0`, `AceFF-2`, and `AceFF-2-OMOL` (`TensorNet2` trained on proprietary $\omega\text{B97M-V/def2-TZVPPD}$ data and `OMol25`) vs. `AIMNet2` and `ANI-2x` on `Wiggle150`, Schrödinger ligands, batched MD, and `MLIP/MM` protein–ligand MD.
  - **Relevance to us:** Gas-phase conformer MD and liquid-phase solvated protein–ligand `MLIP/MM` dynamics covering 12–14 medchem/biomolecular elements (`H, B, C, N, O, F, Na, Si, P, S, Cl, K, Br, I`) and charged states.
  - **Proposed fix:** Yes; `TensorNet2` architectural refinement + broad charged/strained training data + CUDA-graph integration enabling stable $2\text{ fs}$ `MLIP/MM` MD ($36.7\text{ ns/day}$ at $1\text{ fs}$ on RTX 4090).
  - **Citation certainty:** checked.

## Stereochemical Erosion and Isomerization Artifacts in Enhanced Sampling

- **Challenges and opportunities for machine learning potentials in transition path sampling: alanine dipeptide and azobenzene studies** — Nikita Fedik, Wei Li, Nicholas Lubbers, et al. (2025), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/d4dd00265b`; ChemRxiv: `10.26434/chemrxiv-2024-8w526-v3`; URL: https://doi.org/10.1039/d4dd00265b.
  - **Claim:** Although equilibrium $1\text{ ns}$ MD trajectories initiated from *cis*- and *trans*-azobenzene are stable, enhanced transition path sampling (TPS) of *cis–trans* ($E/Z$) isomerization fails: *"Inability of HIP-NN-TS to correctly describe the energetics of major rotational pathway in azobenzene isomerization highlights deficiencies of the reference method in describing the electronic degrees of freedom"*.
  - **Tested:** `HIP-NN-TS` and `ANI-1x` against $\omega\text{B97X/6-31G(d)}$ DFT and classical force fields on alanine dipeptide conformer transitions and azobenzene *cis–trans* isomerization in TPS.
  - **Relevance to us:** Gas-phase peptide backbone transitions and $E/Z$ isomerization of photoswitchable/drug-like diazene scaffolds under enhanced path sampling.
  - **Proposed fix:** Trajectory-seeded active learning improved alanine dipeptide TPS barrier accuracy by $\sim 30\%$, but fixing azobenzene $E/Z$ rotation requires multi-reference quantum training labels rather than single-reference DFT.
  - **Citation certainty:** checked.

- **Mapping Still Matters: Coarse-Graining with Machine Learning Potentials** — Franz Görlich and Julija Zavadlav (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c03035`; arXiv: `2512.07692`; URL: https://doi.org/10.1021/acs.jcim.5c03035.
  - **Claim:** Mixed evidence on stereochemical erosion: in coarse-grained equivariant MLPs of capped alanine, omitting the $C_\beta$ bead removes chiral distinction so the peptide *"freely switches between the L- and D-enantiomer"* during MD, and overlapping bonded/nonbonded length scales trigger unphysical bond permutations. Conversely, when biasing chirality-preserving models along the improper $C_\alpha$ dihedral with well-tempered metadynamics up to $18\text{ kcal/mol}$, silent racemization did *not* occur—instead, *"further increasing the bias factor renders the simulation unstable before any transition can be observed"*.
  - **Tested:** Equivariant MLPs across atomistic, united-atom, heavy-atom, and coarse-grained mappings of liquid hexane, capped alanine, and polyalanine in NVE MD and WTMetaD.
  - **Relevance to us:** Liquid-phase organic alkane (`hexane`) and biomolecular amino acid/polypeptide MD and metadynamics.
  - **Proposed fix:** Retaining chirality-defining $C_\beta$ sites and non-overlapping species encodings prevents spontaneous L/D switching.
  - **Citation certainty:** checked.

## Wall-Clock Throughput Starvation and GPU Memory Ceilings

- **Scaling the Leading Accuracy of Deep Equivariant Models to Biomolecular Simulations of Realistic Size** — Boris Kozinsky, Albert Musaelian, Anders Johansson, et al. (2023), *Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (SC '23)*.
  - **Identifiers:** DOI: `10.1145/3581784.3627041`; arXiv: `2304.10061`; URL: https://doi.org/10.1145/3581784.3627041.
  - **Claim:** Strictly local equivariant `Allegro` achieves stable nanosecond biomolecular MD up to a 44-million-atom solvated HIV capsid across 5,120 A100 GPUs, but peaks at $100\text{ timesteps/s}$ ($\sim 8.6\text{ ns/day}$ at $1\text{ fs}$), demonstrating that even exascale GPU supercomputers remain orders of magnitude slower in wall-clock sampling than single-GPU microsecond classical MM.
  - **Tested:** SPICE-trained `Allegro` in LAMMPS (mixed precision) on solvated proteins and the 44M-atom all-atom HIV capsid up to 126.4M atoms on Perlmutter.
  - **Relevance to us:** Liquid-phase explicitly solvated proteins and large biomolecular assemblies.
  - **Proposed fix:** Strictly local (non-message-passing) equivariant tensor layers enabling $O(N)$ spatial domain decomposition across thousands of GPUs.
  - **Citation certainty:** checked.

- **OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials** — Peter Eastman, Raimondas Galvelis, Raúl P. Peláez, et al. (2024), *The Journal of Physical Chemistry B*.
  - **Identifiers:** DOI: `10.1021/acs.jpcb.3c06662`; arXiv: `2310.03121`; URL: https://doi.org/10.1021/acs.jpcb.3c06662.
  - **Claim:** Running full-system biomolecular MD with NNPs is prohibitively slow compared to classical MM, and even hybrid `ML/MM` (treating only a 53-atom ligand with `ANI-2x` inside solvated CDK8 kinase) suffers severe PyTorch/Python dispatch bottlenecks unless custom CUDA kernels and CUDA graphs are used.
  - **Tested:** `ANI-2x` in `OpenMM 8` / `OpenMM-Torch` on solvated cyclin-dependent kinase 8 (CDK8) + ligand and GFP chromophore in water on an RTX 4080 GPU.
  - **Relevance to us:** Liquid-phase solvated kinase–drug complexes and chromophores.
  - **Proposed fix:** Hybrid mechanical-embedding `ML/MM` partitioning combined with CUDA graphs and custom PyTorch neighbor-list/radial kernels.
  - **Citation certainty:** checked.

- **Accelerating Molecular Dynamics Simulations with Foundation Neural Network Models Using Multiple Time Steps and Distillation** — Côme Cattin, Thomas Plé, Olivier Adjoua, et al. (2026), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.5c03720`; arXiv: `2510.06562`; URL: https://doi.org/10.1021/acs.jpclett.5c03720.
  - **Claim:** Evaluating expressive foundation potentials like `FeNNix-Bio1(M)` at every $1\text{ fs}$ MD step creates a severe throughput gap relative to classical force fields, while naive distilled student models can lose stability over long protein runs without active-learning refinement.
  - **Tested:** `FeNNix-Bio1(M)` paired with $3.5\text{ Å}$-cutoff distilled student NNPs in `Tinker-HP` across bulk water (648–4,800 atoms), solvated small molecules, and solvated protein–ligand complexes across outer timesteps of $2\text{–}9\text{ fs}$.
  - **Relevance to us:** Liquid-phase water, solvated drug-like molecules, and solvated protein–ligand complexes.
  - **Proposed fix:** Yes; a RESPA-like distilled multiple-time-step (`DMTS`) integrator evaluating the foundation model only every $3\text{–}6\text{ fs}$ plus active learning for student stability, yielding nearly $4\times$ speedup in homogeneous liquids and $3\times$ in large solvated proteins.
  - **Citation certainty:** checked.

- **GRACE-OFF: A Machine-Learned Interatomic Potential for Organic Liquids Using the GRACE Architecture** — Anna Katharina Picha, Johannes Karwounopoulos, Linus C. Erhard, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01169`; ChemRxiv: `10.26434/chemrxiv.15001529/v2`; URL: https://doi.org/10.1021/acs.jctc.6c01169.
  - **Claim:** Benchmarking condensed-phase MD throughput and stability across consumer (RTX 4090) and data-center (A100) GPUs reveals sharp practical trade-offs: `UMA/OMol25 (S)` is substantially more expensive (and fails to run in several memory/precision configurations), `ANI-2x` requires markedly longer NPT equilibration times, and one-layer `GRACE-OFF` shows mediocre accuracy whereas two-layer `GRACE-OFF` matches or beats `MACE-OFF` at higher speed.
  - **Tested:** `GRACE-OFF` (1- and 2-layer), `MACE-OFF`, `ANI-2x`, and `UMA/OMol25 (S)` across `TorsionNet` (500 drug-like molecules), six organic liquids (water, methanol, acetone, benzene, *n*-hexane, *N*-methylacetamide), gas-phase `Ala15`, and explicitly solvated `Crambin`.
  - **Relevance to us:** Gas- and liquid-phase drug-like torsions, common organic solvents, peptides, and explicitly solvated proteins.
  - **Proposed fix:** Uses two-layer Graph Atomic Cluster Expansion (`GRACE-OFF`) to improve `ns/day` throughput and condensed-phase liquid accuracy over `MACE-OFF` and `UMA/OMol25 (S)`.
  - **Citation certainty:** checked.

- **Universal Machine-learning Molecular Dynamics at the Speed of Empirical Potentials** — Tiancheng Li, Jianming Xue, Linfeng Zhang, et al. (2026), *arXiv preprint*.
  - **Identifiers:** DOI: null; arXiv: `2608.19041`; URL: https://arxiv.org/abs/2608.19041.
  - **Claim:** Mixed evidence (strong counter-evidence on throughput starvation, caveat on short-range repulsion): co-designing the one-hop equivariant `DPA4C` architecture with tabulated/compressed CUDA kernels achieves `MACE-Omat`-comparable accuracy at ~2 orders of magnitude higher throughput (and $1.8\text{–}2.5\times$ faster than empirical `MEAM` on single V100 GPUs), though the authors note its radial functions are learned over $[0, r_c]$ *"without an imposed repulsive core"*.
  - **Tested:** Five `DPA4C` variants trained on `OMol25` (100M molecular DFT structures with charge/spin), `OMat24`, and `MatPES`, benchmarked against `MACE-Omat`, `NEP89`, and `MEAM` up to 2.048 billion atoms.
  - **Relevance to us:** Gas- and condensed-phase molecular systems across the `OMol25` chemical space (including variable charge and spin) where MD wall-clock speed is the bottleneck.
  - **Proposed fix:** Yes, for throughput: single-message-passing-layer equivariant descriptors with quintic Hermite radial tabulation and fused device-resident CUDA operators.
  - **Citation certainty:** checked.

## Not found

- **Silent $sp^3$ chiral-center ($R/S$) racemization in all-atom enhanced sampling of drug-like molecules:** We found no papers reporting or auditing silent tetrahedral $R/S$ inversion (e.g., of labile $\alpha$-chiral carbonyls, pyramidal sulfoxides, or $sp^3$ stereocenters) contaminating all-atom NNP metadynamics, replica-exchange (`REST2`), or high-temperature conformer trajectories without crashing. The closest published test, Görlich and Zavadlav (2026), observed spontaneous L/D-enantiomer switching only in under-mapped coarse-grained MLPs missing the $C_\beta$ site; when chirality-preserving models were biased along the $C_\alpha$ improper dihedral in well-tempered metadynamics, the simulation crashed above $18\text{ kcal/mol}$ rather than silently racemizing.
- **Automated stereochemical integrity ($R/S, E/Z$) trajectory benchmarks across foundation models:** While `MLIP Arena` (2025), `Ranasinghe et al.` (2025), and `Hänseroth & Dreßler` (2026) audit short-range repulsion, bond breaking, and mathematical regularity, no benchmark systematically tracks Cahn–Ingold–Prelog stereochemical retention during long or biased MD of drug-like libraries.

```json
[
  {
    "title": "Deep learning inter-atomic potential model for accurate irradiation damage simulations",
    "authors": [
      "Hao Wang",
      "Xun Guo",
      "Linfeng Zhang",
      "Han Wang",
      "Jianming Xue"
    ],
    "year": 2019,
    "venue": "Applied Physics Letters",
    "doi": "10.1063/1.5098061",
    "arxiv": "1904.00360",
    "url": "https://doi.org/10.1063/1.5098061",
    "kind": "journal",
    "failure_modes": [
      "short-range repulsive wall collapse"
    ],
    "claim": "Near-equilibrium-trained deep potentials fail at very short interatomic distances unless smoothly interpolated with an analytical ZBL screened nuclear repulsion potential.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning",
    "authors": [
      "Peter Eastman",
      "Benjamin P. Pritchard",
      "John D. Chodera",
      "Thomas E. Markland"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c00794",
    "arxiv": "2406.13112",
    "url": "https://doi.org/10.1021/acs.jctc.4c00794",
    "kind": "journal",
    "failure_modes": [
      "short-range repulsive wall collapse",
      "condensed-phase liquid cavitation"
    ],
    "claim": "Without an explicit ZBL repulsive core, NNPs can predict unphysically low energies at short interatomic distances and crash MD, while adding ZBL stabilizes small-molecule trajectories with Nutmeg.",
    "evidence": "mixed",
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
      "short-range steric clash instability",
      "gas-phase MD instability",
      "spurious PES minima in condensed phase"
    ],
    "claim": "All tested MACE models behave unfavorably during steric clashes, smaller MACE variants fail gas-phase MD stability, and ANI-1ccx freezes liquid water into a nonphysical solid with distorted bonds and angles.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A foundation model for atomistic materials chemistry",
    "authors": [
      "Ilyes Batatia",
      "Philipp Benner",
      "Yuan Chiang",
      "Alin M. Elena",
      "Dávid P. Kovács",
      "Janosh Riebesell",
      "et al."
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0297006",
    "arxiv": "2401.00096",
    "url": "https://doi.org/10.1063/5.0297006",
    "kind": "journal",
    "failure_modes": [
      "short-range repulsive wall collapse",
      "high-pressure MD instability"
    ],
    "claim": "First-generation MACE-MP-0 required explicit ZBL core repulsion and high-pressure repulsion regularization in the MACE-MP-0b/0b3 updates to ensure stable MD across close-contact and high-pressure regimes.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform",
    "authors": [
      "Yuan Chiang",
      "Tobias Kreiman",
      "Christine Zhang",
      "Matthew Kuner",
      "Elizabeth Weaver",
      "Ishan Amin",
      "Hyunsoo Park",
      "Yunsung Lim",
      "Jihan Kim",
      "Daryl Chrzan",
      "Aron Walsh",
      "Samuel Blau",
      "Mark Asta",
      "Aditi Krishnapriyan"
    ],
    "year": 2025,
    "venue": "Advances in Neural Information Processing Systems (NeurIPS 2025 Datasets and Benchmarks Track)",
    "doi": "10.52202/085713-4410",
    "arxiv": "2509.20630",
    "url": "https://arxiv.org/abs/2509.20630",
    "kind": "conference",
    "failure_modes": [
      "short-range PES holes and energy jumps",
      "diatomic derivative flips",
      "MD instability under extreme conditions"
    ],
    "claim": "Evaluating foundation MLIPs on homonuclear diatomics, equations of state, extreme-condition MD, and combustion exposes widespread short-range holes, force flips, and simulation crashes invisible to DFT test errors.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Molecular Simulations with a Pretrained Neural Network and Universal Pairwise Force Fields",
    "authors": [
      "Adil Kabylda",
      "J. Thorben Frank",
      "Sergio Suárez-Dou",
      "Almaz Khabibrakhmanov",
      "Leonardo Medrano Sandonas",
      "Oliver T. Unke",
      "Stefan Chmiela",
      "Klaus-Robert Müller",
      "Alexandre Tkatchenko"
    ],
    "year": 2025,
    "venue": "Journal of the American Chemical Society",
    "doi": "10.1021/jacs.5c09558",
    "arxiv": null,
    "url": "https://doi.org/10.1021/jacs.5c09558",
    "kind": "journal",
    "failure_modes": [
      "short-range repulsive wall collapse",
      "biomolecular MD stability"
    ],
    "claim": "Coupling the SO3krates network with universal pairwise ZBL-inspired short-range repulsion, electrostatics, and dispersion in SO3LR enables stable nanosecond explicit-solvent MD of proteins, glycoproteins, and membranes up to 200,000 atoms.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Regularity priors for the linear atomic cluster expansion",
    "authors": [
      "James P. Darby",
      "Joe D. Morrow",
      "Albert P. Bartók",
      "Volker L. Deringer",
      "Gábor Csányi",
      "Christoph Ortner"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ae55fa",
    "arxiv": "2601.15072",
    "url": "https://doi.org/10.1088/2632-2153/ae55fa",
    "kind": "journal",
    "failure_modes": [
      "many-body PES holes under compression",
      "MD explosion despite repulsive dimer curves"
    ],
    "claim": "Even when two-body dimer curves are repulsive at short range, unregularized higher-body-order basis terms can create deep PES holes under multi-atom compression that crash MD unless smoothness priors are applied.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Improving Reliability of Machine Learning Interatomic Potentials with Physics-Informed Pretraining",
    "authors": [
      "Qianyu Zheng",
      "Victor Fung"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.6c00826",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.6c00826",
    "kind": "journal",
    "failure_modes": [
      "weak short-range repulsive wall"
    ],
    "claim": "Standard training sets lacking interatomic distances below 1.5 Å cause GNN potentials like TorchMD-Net to learn overly weak short-range repulsive walls unless pretrained on physics-based potentials or augmented with compressed dimers.",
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
      "out-of-distribution PES holes",
      "volatile extrapolation in MD"
    ],
    "claim": "Molecular NNPs show volatile behavior outside well-sampled basins that can be exposed via differentiable adversarial maximization of ensemble uncertainty and repaired through active learning.",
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
      "delayed hundred-picosecond MD crashes",
      "disconnect between test MAE and MD stability"
    ],
    "claim": "Low test-set errors on QM7-x organic molecules do not prevent severe GemNet MD pathologies that appear after hundreds of picoseconds, although large training sets eventually yield stable hot dynamics.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations",
    "authors": [
      "Xiang Fu",
      "Zhenghao Wu",
      "Wujie Wang",
      "Tian Xie",
      "Sinan Keten",
      "Rafael Gomez-Bombarelli",
      "Tommi Jaakkola"
    ],
    "year": 2023,
    "venue": "Transactions on Machine Learning Research",
    "doi": null,
    "arxiv": "2210.07237",
    "url": "https://openreview.net/forum?id=A8pqQipwkt",
    "kind": "journal",
    "failure_modes": [
      "PES holes crashing MD",
      "disconnect between force MAE and MD survival time"
    ],
    "claim": "Static force MAE is poorly correlated with MD trajectory survival time and physical observables across MD17 molecules, alanine dipeptide, and liquid water.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Uncertainty-driven dynamics for active learning of interatomic potentials",
    "authors": [
      "Maksim Kulichenko",
      "Kipton Barros",
      "Nicholas Lubbers",
      "Ying Wai Li",
      "Richard Messerly",
      "Sergei Tretiak",
      "Justin S. Smith",
      "Benjamin Nebgen"
    ],
    "year": 2023,
    "venue": "Nature Computational Science",
    "doi": "10.1038/s43588-023-00406-5",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s43588-023-00406-5",
    "kind": "journal",
    "failure_modes": [
      "rare PES holes missed by unbiased thermal MD"
    ],
    "claim": "Standard thermal MD spends most steps inside equilibrium basins before failing in poorly sampled high-energy regions such as proton-transfer barriers on glycine and acetylacetone.",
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
      "PES holes masked by aggregate RMSE/MAE"
    ],
    "claim": "Global numerical force and energy error metrics conceal localized PES holes and short-range instabilities that must be diagnosed through dimer scans, random structure relaxation, and finite-temperature MD.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "EGraFFBench: evaluation of equivariant graph neural network force fields for atomistic simulations",
    "authors": [
      "Vaibhav Bihani",
      "Utkarsh Pratiush",
      "Sajid Mannan",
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
      "MD rollout divergence at elevated temperature and OOD molecules"
    ],
    "claim": "Benchmarking six equivariant GNN architectures shows that low static force error does not guarantee stable forward MD rollouts on unseen organic molecules or elevated-temperature trajectories.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Crash testing machine learning force fields for molecules, materials, and interfaces: model analysis in the TEA Challenge 2023",
    "authors": [
      "Igor Poltavsky",
      "Anton Charkin-Gorbulin",
      "Mirela Puleva",
      "Carlos M. R. Rocha",
      "Alexandr Fonari",
      "Ilyes Batatia",
      "Gábor Csányi",
      "J. Thorben Frank",
      "Stefan Chmiela",
      "Klaus-Robert Müller",
      "Alexandre Tkatchenko",
      "et al."
    ],
    "year": 2025,
    "venue": "Chemical Science",
    "doi": "10.1039/d4sc06529h",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d4sc06529h",
    "kind": "journal",
    "failure_modes": [
      "covalent bond-scission MD crashes",
      "high-temperature extrapolation failure"
    ],
    "claim": "In nanosecond MD crash tests across flexible organic molecules and interfaces, kernel MLFFs frequently crashed via unphysical covalent bond breaking outside sampled basins while MACE and SO3krates were substantially more stable.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Stability-Aware Training of Machine Learning Force Fields with Differentiable Boltzmann Estimators",
    "authors": [
      "Sanjeev Raja",
      "Ishan Amin",
      "Fabian Pedregosa",
      "Aditi S. Krishnapriyan"
    ],
    "year": 2025,
    "venue": "Transactions on Machine Learning Research",
    "doi": null,
    "arxiv": "2402.13984",
    "url": "https://arxiv.org/abs/2402.13984",
    "kind": "journal",
    "failure_modes": [
      "PES holes causing peptide and small-molecule MD collapse"
    ],
    "claim": "Force-trained SchNet, NequIP, and MACE models collapse in long MD runs of aspirin, tetrapeptides, and water unless regularized against visiting unphysical phase space via differentiable Boltzmann estimators.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MOFSimBench: Evaluating Universal Machine Learning Interatomic Potentials in Metal–Organic Framework Molecular Modeling",
    "authors": [
      "Hendrik Kraß",
      "Ju Huang",
      "Seyed Mohamad Moosavi"
    ],
    "year": 2025,
    "venue": "npj Computational Materials",
    "doi": null,
    "arxiv": "2507.11806",
    "url": "https://arxiv.org/abs/2507.11806",
    "kind": "journal",
    "failure_modes": [
      "PES holes causing NPT MD and optimization collapse"
    ],
    "claim": "Universal MLIPs exhibit outlier structural collapses during optimization and NPT MD of MOFs and covalent organic frameworks due to PES holes, particularly in non-conservative models and models lacking non-equilibrium training data.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Physical Embedding Machine Learning Force Fields for Organic Systems",
    "authors": [
      "Junbao Hu",
      "Dingyu Hou",
      "Jian Jiang"
    ],
    "year": 2026,
    "venue": "CCS Chemistry",
    "doi": "10.31635/ccschem.025.202506780",
    "arxiv": "2509.10270",
    "url": "https://doi.org/10.31635/ccschem.025.202506780",
    "kind": "journal",
    "failure_modes": [
      "covalent bond-stretch structural collapse in organic MD"
    ],
    "claim": "Baseline MACE models trained on organic solvents, polypeptides, and pharmaceuticals suffered 59%, 22%, and 77% structural collapse rates in MD until augmented with GAFF/OPLS-guided self-adaptive covalent bond-length sampling.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Reference-free certification of machine-learning interatomic potentials",
    "authors": [
      "Jonas Hänseroth",
      "Christian Dreßler"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.00585",
    "url": "https://arxiv.org/abs/2610.00585",
    "kind": "preprint",
    "failure_modes": [
      "disconnect between held-out MAE and MD stability",
      "fine-tuning-induced PES degradation"
    ],
    "claim": "Auditing 64 pretrained MLIPs with 14 reference-free physical probes reveals two orders of magnitude variation in PES regularity at similar test errors and catches a fine-tuned model whose DFT errors improved while its PES degraded until MD crashed.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Scalable hybrid deep neural networks/polarizable potentials biomolecular simulations including long-range effects",
    "authors": [
      "Théo Jaffrelot Inizan",
      "Thomas Plé",
      "Olivier Adjoua",
      "Pengyu Ren",
      "Hossam Gökcan",
      "Olexandr Isayev",
      "Louis Lagardère",
      "Jean-Philip Piquemal"
    ],
    "year": 2023,
    "venue": "Chemical Science",
    "doi": "10.1039/d2sc04815a",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d2sc04815a",
    "kind": "journal",
    "failure_modes": [
      "unwanted intramolecular proton transfer in MD"
    ],
    "claim": "During hybrid ANI-2x/AMOEBA solvation and host–guest simulations, reactive ANI-2x occasionally undergoes unintended intra-ligand proton transfers between internal donor and acceptor groups, desynchronizing the MM topology and halting MD.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Force-field-enhanced neural network interactions: from local equivariant embedding to atom-in-molecule properties and long-range effects",
    "authors": [
      "Thomas Plé",
      "Louis Lagardère",
      "Jean-Philip Piquemal"
    ],
    "year": 2023,
    "venue": "Chemical Science",
    "doi": "10.1039/d3sc02581k",
    "arxiv": "2301.08734",
    "url": "https://doi.org/10.1039/d3sc02581k",
    "kind": "journal",
    "failure_modes": [
      "unphysical proton transfer on charged peptide residues"
    ],
    "claim": "Neutral-monomer/dimer-trained FENNIX required artificial neutralization of charged side chains for gas-phase protein MD and failed in solvated charged peptides due to unphysical proton transfers.",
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
      "unintended proton transfer and bond breaking",
      "wall-clock throughput starvation"
    ],
    "claim": "MACE-OFF24(M) simulated explicitly solvated Crambin (including four charged residues) for 1 ns with zero bond breaking or spurious proton transfers despite neutral-only training, but reached only 3e5 steps/day on an A100 GPU.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Foundation Model for Accurate Atomistic Simulations in Drug Design",
    "authors": [
      "Thomas Plé",
      "Olivier Adjoua",
      "Anouar Benali",
      "Etienne Posenitskiy",
      "Corentin Villot",
      "Louis Lagardère",
      "Jean-Philip Piquemal"
    ],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-f1hgn-v4",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-f1hgn-v4",
    "kind": "preprint",
    "failure_modes": [
      "unintended proton transfer on charged residues"
    ],
    "claim": "Training FeNNix-Bio1 explicitly on charged and reactive proton-transfer quantum datasets eliminates the unphysical charged-residue instabilities of earlier neutral-trained models across solvated protein–ligand MD.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Benchmarking machine learning force fields for geometry optimization of high-energy molecular crystals",
    "authors": [
      "Musiha Mahfuza Mukta",
      "Osman Goni Ridwan",
      "Romain Perriot",
      "Marc J. Cawkwell",
      "Ghanshyam Pilania",
      "Dibyendu Mondal"
    ],
    "year": 2026,
    "venue": "RSC Advances",
    "doi": "10.1039/d6ra08562h",
    "arxiv": "2609.07477",
    "url": "https://doi.org/10.1039/d6ra08562h",
    "kind": "journal",
    "failure_modes": [
      "unintended bond breaking and proton transfer in strained packings"
    ],
    "claim": "Direct MLIP relaxation of strained trial organic molecular crystals with MACE, MACE-OFF, or UMA can trigger unintended bond scission, proton transfer, or spurious bond formation unless preceded by classical GAFF intramolecular pre-relaxation.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "NNP/MM: Accelerating Molecular Dynamics Simulations with Machine Learning Potentials and Molecular Mechanics",
    "authors": [
      "Raimondas Galvelis",
      "Alejandro Varela-Rial",
      "Stefan Doerr",
      "Roberto Fino",
      "Peter Eastman",
      "Thomas E. Markland",
      "John D. Chodera",
      "Gianni De Fabritiis"
    ],
    "year": 2023,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.3c00773",
    "arxiv": "2201.08110",
    "url": "https://doi.org/10.1021/acs.jcim.3c00773",
    "kind": "journal",
    "failure_modes": [
      "integration timestep ceiling",
      "NNP/MM throughput overhead"
    ],
    "claim": "Hybrid ANI-2x/MM protein–ligand trajectories cannot use classical 4 fs rigid-bond constraints on the NNP ligand without instability, restricting stable integration to at most 2 fs even with hydrogen mass repartitioning.",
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
      "integration timestep ceiling in alchemical MD"
    ],
    "claim": "While classical MM alchemical relative binding free-energy runs stably at a 4 fs timestep, hybrid ANI-2x NNP/MM simulations had to be restricted to a 1 fs timestep for trajectory stability.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules",
    "authors": [
      "Stephen E. Farr",
      "Stefan Doerr",
      "Antonio Mirarchi",
      "Francesc Sabanés Zariquiey",
      "Raúl P. Peláez",
      "Giselauzer",
      "Gianni De Fabritiis"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.00581",
    "url": "https://arxiv.org/abs/2601.00581",
    "kind": "preprint",
    "failure_modes": [
      "integration timestep ceiling",
      "GPU memory scaling limit"
    ],
    "claim": "AceFF-2 and AceFF-2-OMOL stabilize vacuum and MLIP/MM protein–ligand MD up to a 2 fs timestep (unlike 1 fs ANI-2x runs and >1,500-atom OOM-limited AIMNet2), while remaining unstable beyond 2 fs.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Challenges and opportunities for machine learning potentials in transition path sampling: alanine dipeptide and azobenzene studies",
    "authors": [
      "Nikita Fedik",
      "Wei Li",
      "Nicholas Lubbers",
      "Benjamin Nebgen",
      "Sergei Tretiak",
      "Ying Wai Li"
    ],
    "year": 2025,
    "venue": "Digital Discovery",
    "doi": "10.1039/d4dd00265b",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d4dd00265b",
    "kind": "journal",
    "failure_modes": [
      "E/Z isomerization pathway failure in enhanced sampling"
    ],
    "claim": "Although equilibrium MD of cis- and trans-azobenzene is stable, HIP-NN-TS fails to describe the rotational E/Z isomerization pathway during transition path sampling due to single-reference DFT breakdown along twisted N=N geometries.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Mapping Still Matters: Coarse-Graining with Machine Learning Potentials",
    "authors": [
      "Franz Görlich",
      "Julija Zavadlav"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c03035",
    "arxiv": "2512.07692",
    "url": "https://doi.org/10.1021/acs.jcim.5c03035",
    "kind": "journal",
    "failure_modes": [
      "spontaneous L/D enantiomer switching in coarse-grained MD",
      "metadynamics crash before chiral inversion"
    ],
    "claim": "Coarse-grained MLPs omitting Cβ spontaneously switch between L- and D-alanine in MD, whereas biasing chirality-preserving MLPs along the Cα improper dihedral in metadynamics causes simulation crashes above 18 kcal/mol rather than silent racemization.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Scaling the Leading Accuracy of Deep Equivariant Models to Biomolecular Simulations of Realistic Size",
    "authors": [
      "Boris Kozinsky",
      "Albert Musaelian",
      "Anders Johansson",
      "Simon Batzner"
    ],
    "year": 2023,
    "venue": "Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (SC '23)",
    "doi": "10.1145/3581784.3627041",
    "arxiv": "2304.10061",
    "url": "https://doi.org/10.1145/3581784.3627041",
    "kind": "conference",
    "failure_modes": [
      "wall-clock throughput starvation"
    ],
    "claim": "Strictly local Allegro scales stably to the 44-million-atom HIV capsid on 5,120 A100 GPUs, but reaches ~100 timesteps/s (~8.6 ns/day at 1 fs), restricting full-NNP biomolecular sampling to nanoseconds.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials",
    "authors": [
      "Peter Eastman",
      "Raimondas Galvelis",
      "Raúl P. Peláez",
      "Charlles R. A. Abreu",
      "Stephen E. Farr",
      "Emilio Gallicchio",
      "Anton Gorenko",
      "MM Hanson",
      "et al."
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.3c06662",
    "arxiv": "2310.03121",
    "url": "https://doi.org/10.1021/acs.jpcb.3c06662",
    "kind": "journal",
    "failure_modes": [
      "wall-clock throughput starvation"
    ],
    "claim": "Evaluating even a 53-atom ligand with ANI-2x inside a solvated kinase severely reduces MD throughput compared to classical MM, requiring hybrid ML/MM partitioning and CUDA-graph optimization.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Accelerating Molecular Dynamics Simulations with Foundation Neural Network Models Using Multiple Time Steps and Distillation",
    "authors": [
      "Côme Cattin",
      "Thomas Plé",
      "Olivier Adjoua",
      "Corentin Villot",
      "Louis Lagardère",
      "Jean-Philip Piquemal"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.5c03720",
    "arxiv": "2510.06562",
    "url": "https://doi.org/10.1021/acs.jpclett.5c03720",
    "kind": "journal",
    "failure_modes": [
      "wall-clock throughput starvation",
      "distilled student MD instability without active learning"
    ],
    "claim": "Foundation models like FeNNix-Bio1(M) are prohibitively slow at 1 fs steps, and accelerating them 3–4x via RESPA distilled multi-timestepping requires active learning to keep the short-range student potential stable on solvated proteins.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "GRACE-OFF: A Machine-Learned Interatomic Potential for Organic Liquids Using the GRACE Architecture",
    "authors": [
      "Anna Katharina Picha",
      "Johannes Karwounopoulos",
      "Linus C. Erhard",
      "Anton Bochkarev",
      "Esther Heid"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01169",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01169",
    "kind": "journal",
    "failure_modes": [
      "wall-clock throughput and GPU memory limits",
      "slow condensed-phase NPT equilibration"
    ],
    "claim": "Across organic liquids, Ala15, and solvated Crambin, UMA/OMol25 (S) suffers high computational and GPU memory cost and ANI-2x requires prolonged NPT equilibration compared to two-layer GRACE-OFF.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Universal Machine-learning Molecular Dynamics at the Speed of Empirical Potentials",
    "authors": [
      "Tiancheng Li",
      "Jianming Xue",
      "Linfeng Zhang",
      "Han Wang",
      "Duo Zhang"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2608.19041",
    "url": "https://arxiv.org/abs/2608.19041",
    "kind": "preprint",
    "failure_modes": [
      "wall-clock throughput starvation",
      "missing analytical short-range repulsive core"
    ],
    "claim": "Co-designing single-layer equivariant DPA4C models trained on OMol25 and OMat24 with tabulated CUDA kernels accelerates MD by roughly two orders of magnitude over MACE-Omat to match empirical MEAM speeds, though without an imposed analytical repulsive core.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEyc5r66W3YyMC21i-S--J5Z-nO7XXF2Z78Ai91GLcDn4uAJGriDOBgteAHPScakFSLE86PotV_toBXSRixV1shsMZ7-DEcNo-XvW6Uosxi2GRudv7HsQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJyXFFigpZ-GkV_THS3oPd5UT1BhuhY1zZWxPGdYAdK9vtn8CuIwDWq0YgFehUHZgVL9lYkU6GrThd8PVB1W8SU0u2nCqGnbmmEIe9ZRL5tik9yoIZhnfAxNz1CknxPqkxHhLxSP0ynnF97aue-BxH3ztNvBjFV63TdA==)
- [pku.edu.cn](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHaclmDeLlVmQJB-uF_NJOYfdzhLXcwDsnQH4Z7Pe4mKjHEPWedW9HhA8OUL7YEoq8hhwgYEYMquBMiOcxTe_67670TDKaPMpl9oGyCx1o-DT1zrVVI_eBPSaCnFiKY5M_iVQAb5Cc=)
- [pku.edu.cn](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEHFeVazj-VHZbmAzoqB__ZB7tJHv7nY_tEJJTTuO6weHlipfZkwfmW_6Mn4JijGnG536HPcD-iP_7XxWoMyOuP_G4V6w5Qs_d_1PMIahpjBNb7SX0CCnvhq-Dw7MYpjOtIjuyQiaw=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4XGITAW1xwRRbNtiBFZFagiPgmpko0mjxznQvS9bObNW_izpn9HWf12vTKuR-h7bxQo9BdzgUiVFas-2QjrRZgYvmJ3KF6J_zbP7u5Xn_vq0d3OPPxtnhTpPjR0k16FnJmfJ-59xdLA==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEDKN27VQUFBmHIbcscMIIks_5WoxRdYN64Y6X-Gz3ucnQ7GSGZWT_0W9WV0NYlVoS0x20MQN6XLbdzUV4ADBjCAfu8GdqkO7gA91n6fiXYSkCgh1u4uk2ihDYpM7v7UZm0onBlyxTm83nfq5zZKJaY7tpxvZ9MQRrsrrt-KsQpMMe63WdBSvJTBqwSCxrt9x7H0xsZSoHm)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG9nPwYY2GAWO5qXRY80W7Bd_2lRzzKQlFQbKB0FxtTCZEy8csPNCostyWHtDUKid96pxYy4Yvy0uThRCDwikLkp1lZOdXnqeYRkz-1lec17ab2PHwCWeK365mL8mb699rJXnnhAceT5Ocvf7O1FB9IfquTlfsIgwF3ZUoQWeivqY5PnZpZi7fsKsmaWffX3oB-WdFIDapis9bA4HxF)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVqFYPzfW30YQa6Hv61Gxlh5eHvSu45-9fJfnVyRESjMc69IxhbEScfnmcxzrxYyN3yTIpdtdutPTwKcsc2D97jw8x1o86byxG7IznJQCsUpinhkUI)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGexK6yZzkTNz6pWOJ-6K7xt4eDp2rsIfzjFf-P-MtA1mY0V75QD84ErJJY06vRF4gkguuqSycvuJIFhp6tHgWdGi5NQVIFMytsiFwbSUrxrEWfDywqNPGymxw9mbXk2080AWPc8lYEyXUZ)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHaMTuvW5Dw379bdVrTBDLhB98O2IU1Plt3j6vsD6-V5oU6DoymQ7risLW4A68lHtRHkbMmE3BOKgwZoLw13rzI2QTgHid44b64dVcpH_3iQ9fy89ZGmqVdTScNS_5MFwH0OqmLR8wZcYJXNK7THQLER8yTcTxu4d1UlYfuNl24gRF-h8IHmnojDb2QT2U4HoodSet-eksk)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEX1Hq-qHRYKo_w8QTTuTQQqCPiCGhttCWEbYHnd3itLxpoGrQxjo68KFUEuM7T1XFUdCfia2MzYtOHhDCtYQZSzBShyv90TZfKrUTcZvt9nome-hAD)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGhgWDMqrOv54ZIb3H7_XziEpyGohCrPQOCfrSM90Q0-4GbyKYXgESKb2VA5HJd4q3K3ANo8TlqyhAJ69AQ79ZRkb60EtqPq46gsi1bvTZF5AEiusOFuOdTz59niCK_z4DH3ie7-EuqvOCm32CWB7Lh9SnkylZKUmvlhYx4xO8NQRb5sXI66H89vsjDRg9sLhtem4mkhDHmjwQOeeMROBNo6c=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFI0PlHyK8RwXcAQngwnHHHOo6uDPXK1-EaBqGysflSZKwbxYBQlowXUDFFL4kxCdjAUv3i9n7hqx0xfBHDXyeIQraFsQNk7F9FF5ZS0sN2wYjBfNlMsTtmfERgKw6zFQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHcNUF1oBhg86-4X4zLDYk2M4S6POWOlS6llcsdv9-VAain1jaK8yGNX4MwWMj7XmaJt23VwjgpkH7bboqsETlKEHZIfoXqldNiboPUrSEgBI-1crdjvA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQp-3XuH6VaM42VzMScR7lghFWj1dYhHpGnsy2heNIHa99MzBFJPQGFpvx9Konm1XmgrfYf-5xe80tArr7Cs8fbGp6NCDQzQmp1g1QsJzQ-PP7hXWckIBScQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEHBfvkgrsh9-9jaeUjguzauq2fUqQE7mkHeXZoSRA2W2oSj7Nbabboz6UQveYcd-iFmubpLydxhwJf6zPBXRZIsadjmSTO-273p0dcpGabGVfeghuZdRlH3g==)
- [lbl.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJ4Ku_yr4WvgA17WZncIfVAfKywA4ysfo8yfyT_sxfin257Ikltjqy-HmDx6IGhGRi7QtmQrTU3P460aRSwwo0bWT4KJAuqq9r0Wfu8UhyhNgUmT_S00jMyyfdyT95tv65ayq072OAVsLrZBWCMD0tfnsAbIaJYkPau5sk)
- [ubc.ca](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQq7BKQC_2XA_Cv5jIxJw6whLyDLeQG3UYXn6KHCOAyLHg3AkiSnrfrI45FiHo7QEDYSCSdgI8Faf_Bznn5g5ceqoQdsWpMLss_UkLVKd1G5n4tU-5uSp7UZA7aX0YBG58-ukmxF-pNw==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHDnqFpM429_RIQPEpwqV9gCoxNYDUvmJXY39qk-Ty7ibVItuG-aFllOlYI4HEztf7TcpRNSoItoDOY28RETCuyffwZVekQ65BUQURVxSolk3y9p-8wt0GdNYDk2p1eb5Re1UHK4w7DQ0rlkxcQUrUlYrM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGbrmVqicUq-gItS1DWlc1CkkPrWCmU_UPKfZdEPnX7ZM8SEqQIMIkcKlP_5pu3o_QJRizXKTAntA-ta3hJnkRACRn2LDdkgo3M10MZbGLRjn7myVFbBawYOQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERSDMfcFl8YMkws6v-2sSFaxwB3NZjrirc4NVVv-4QMi9iN2iWQv-PpnAXrtZvIi1YFhDxDe4zmRq49a58js-a-xYGzbYbr4ZObfY4aGB1lEMfq9bowreWbTl6liaUhfZId-FuEx4xoHxFaKU=)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKZGbBL20lrTEj1XkAgKTsOo43rYo7necosKR-TVvuVG0EpQOEME-B7OqzqwR06L6WgzsvAh_8Eat4IMAKoYZt5yOZ900xHOJLD28558bv4ZvDPLDS4Dly0O1hX3JWNxvc_VWIBW9G-EkNQLumu8S8QhlPVd_-1p3uJeLA1iHcl8HQBkKdMQaNpTBkhvaNzxqr5ry-TkuscpGxrA==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEkP8zTW-1-Mi31AtV4Xh5rwDShqZAVdp0uS7yixr1uzL6z3Ojfq1C19g6x9t82Sjj3YtVYgejN1ZBSkzKQOzYUo7E-qIPAwNHRUTsyY9gIjKaj-cbgSZGwzGGYHns47yGU3aYszv4pDuJjLuFCRa8MY7Bsg9UtRvo9ArIJlMchXMPHqpKvePMu08rvCCSxlo77qXGwvLZQb9IBSA==)
- [nips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxv-w3Xf3XIWjnnnp6pzE50JDoDnPS_ftJevZeoRClxQwkJ5MG6w7T1yL2AW_9n-G2d5PCM70XMmz-vFIDirPGcic7RUTOmzqTv55dek4pk8Ie590jchV356FvnCsfqqUoPGZ_PlFUwkiP8ZXk3dL1eK_Krka7kEIfbEy6NbZf_WF4len-Amyf0WE57kTLI-m1KCaYRL3DY1dDZdGd9V4g0jCk5wI2ND6xYGyVbMKFwMHTB9-4)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6ObKtMMY6nebAGs08e44aK8Jjhge9DxEw53ZBWhY3ETsi5Gu0v9WYc5AsLRPSO6pTihlQthV9N-DTRKHA_4iL3fYiCPR4BJuMekZfhG-SyStyuu_u1g==)
- [acumen-data.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFTWkDaCvjk9snQVMbXNUTp0-ukHFK3YEyWFbtYO-SWATBJguvAczAvVS5ArDtgE1DEEHqpT8kvIAFFti0Q6eADBppmrmKrU9lZPpR8S4ZlH5GPq4O3e19l8Aw0U7qEA81xWGwDx6vxuS4GVjGa)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-HNBGFM1hWDtc5TQLOkncfa6jwyxgpMVpas_9kyDJptZCdlfAffNE0on4AqEkXWSw1V27HvF0KcTlikc2qeCjjL7gc5pwnLJ1GtIL1Qfi4-4ONOAW4Kmw0AtowaGVLGs=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZCwXBNwlIVnO4sssEpNTFHtjcD8R0VA9N6xCLr2mOQZdrgTOG5A6oMS6rxAH1YDUYLXspWnoCe_h_wC_n5tNVIpvP8-QPjuGeHOcb36HOVopn39nYjr_pew==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOCCXFa_iZFQrpxEfrMxyIbEttKL8aVvfyYT6KGDdC6zv99YBc7NE39h4hr8qB68FgAl69ceKkPNylKTHuTq7ssIoqNtnfNNCdA7Cu6h64uE72NmhUM9mn436HIblvCsppXoJYZ-gquTqQTADaLD9gNvJ6tX2givizo7MTUWDOLFKBmLWZduTwsrfTHENSGQ7UM6SRbpjRLSUHbAAEfTg=)
- [matlantis.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHMwHs5Ka-22qoCOELe1Dro-dPEtl4oZN4wf4gM8rzotgqBfNWISA9yCMY3KduNc5u6y-j_kQkYSI2bEl9mmbkFnsiM5v_QFA-7M8luytMdlFJVAjdid3c5ZXxnyp1d2V9ENykEpwU=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-SDW20Ji3F5K0GgCLvOehcOjU5RVM73yq5dGLRV1V0ahY51_k2HVUKjfKL-oa6cFGRX_H03sTrFK9IoA7kvIv3mr4bDg58dFnwXOdtytsWBn3wf7X42fNncwtH2J24Q==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKzQQDENpYhxSZ6LIz81tSWSFmGgIXDi3Qb5TvCqfSLHEdrdSb-QCWoxkJfu3LLOlAGxcoWtC7-8XO-92Yw0OA7W7El5zKVYNwhMKSbt4FwuC6BJSXruvthzfr-4IStYFSiEFbpJozTCFBBRY5QlherBEwJD0HglVwScfsqSyYKMC6LyHZcCWMfKIXq8v3pfscqCi6RHtzGqKoZzxiPEDiIRQoF6E9oZHY6AIs8gPly2pWL6FiNVWXMLjsePcXa6Ke98i6)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQwvuFAzkXSJCBGGhj8wylfJ7BXxj21STffHcI4vyRLMWVjWIRKLKYb5CNsiVmcal5RlNQYLQ4GvOZG_rRSAhEHRLBra5TDETpvPQtF4M8KQGLFNkvzNt5l1h95Xt18I61T7nyIGtwnEL481SA4mLG9RxK25PaUdhm7S38YOQRJ_2heF2RvG_KxK_JL_KKGpp7MOi8q0bPkEhljo3T)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFx6ThjOs1OLRSTMJ0oPrAPFf4kWEPRiohLNdfOlGvzhsBZx8xCJdQzIdO3kQ9BCj9egOrHGZAkVGkibD18Sj83zH5n9Zjp0ZRLkzHCKlym11lQG8p6uCA_9gnIQ9X46o10rF-vYIBiYA==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmrVwxTrHrb7_2hgpc_9J_8U55sbKRzcLOjPgurECsZ0D7r7aVAP9_EVTUBBw_E-Yizc56FtYbeeFHJhUWwqDaBlPrsnBG6jTho_F-Eq-ryRJRwuIl4z543nOZ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHXwOdJ2zn55DyH7blB0rJUQ8afzbd2yP_4oXsBkHIAR1DH0Nf6HmMuGzs8jvOY0pF4sgzkw8qoFK68inxW2Y-SU6iydhy3QM-O-SNurAb9Q8WCZUdeZQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjV_eOKACkgUK6guPAC5KIt6jcjTwxdsLDgUoSwJ6xSAr7zjpUNy4AxIZD13sjZ98_Q67QRECkk_Q6V37LIJO4GcbUHdgnYuMhafbE3MVYZZuEX_fcHn1eCA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4OuW71A7-6Bh7YA7BIeBdTo4Th5rTdtr1DB9T2tESwUF3RGMNbob8DtuLAgfLOuT7UuQrPOCCEplThimQhct37rRKZtp92-50KpVSq0kSFdFMdN8y3Glmxg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmuJWw8sE9j4xZDBu7dmsd3ugPjTWy2j9EZmUTvDK0xlJypZcfBdHAAfksDtIrMEgB7Ep7fCZiRRP9rmU7pek1ygHaqd5u00jIMtLJ9UYUnDisepAgCPTcXHXTXNrvPrqPb4XIR1_2QhIIQ88UIhAGiJATvYw7Bqi11uVXAGHHZVwt286x6k0vHk5eHGAXRhWGff8DBb2r)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFa5bMPX69aAHBMhJ4t7Hxce8c_7CNGnObJlF-WFyYJfVPEU47IuH1NTpeoH1A__yvXaIBN0iLZwdhvECrp4u7ef7lfBSP1cZ4bKvonj-0l9XTAyqX1xgOd1g==)
- [uni-stuttgart.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFuhRIcndG4WsIJwfMnEI1-6fcm1gkWpbzu8AZG8iM4BEd1cPxz_X6OGNLiaKBDiF5F9PB0vWZZXFL02LtrIpIc-lLvQVEIpFQN1bOwgzHQhb-aDx4zZcQq9dabUQPaF9aWZlewdyQ3XOPySa2NeIAZgoJ1hgJcbj3f2yUswR75qS9tdml4IA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHU339QF6Mxsd0MnDzOGapZ5-eS8cses5JRAvd9ZNPzOePoIqgk5-9YYE75YW4p3KRTbVmPceVm-sGW_8l6IabcqBQ-XsAbve-MRbmyLn2b91DgQ5YvXAsCBdmQKYotZ57OLj0SeClHvgdFvaNXHwp89u3uEs4_stCY2f3yRWDurLmshJeHMIU2KiyNLxtQX5gDPLSy6Lu8)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGS-KCUsPcTn_yK6A14WkFZw8FGHgblwror2_7BYUsb6oAbwb7sMke_4oetWvdZN7vocVHXD9kiKuvMvNnMW-ZQDDJ7UeqRe2AXpRL3wXhvDq7L-vc2SRSH5m7ZRmAn48jEDnADoPQ=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHvt2AJDyhbFKkzTRznO-lIj0e6HNDzrnvRdQQgjfZrYbdyS2IH6jsdzo4SjdruH5utSClv2kRCpfkdVsv4mkW17Ky-gbXccBPc-XE6XTcmm_1r9qdtwPlZhwZlwnbx0Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGw83Hf9aOT5XNzXFldXm5awPgT1aOyR5tfx3vE3MnuobaZWP9JSDqQ6nhpz89O4_Woxsos8sbzFI5tAGu4ChrYvkj173hLTjWc8itwnrI-t_Sn6AG790mQnjr6vz92yw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1Y5RfD7VszrbDXZQJIWsYbCyRp4XhRHTOPMmyBiJ9OJOBo60ODGBtBgoqecY9AZBrZwy2xFJIo7-LkkdwzQD67I5On1-lyBBYTES4Ndn0ADkQ5lLzqg==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGc3DzkQNwlPfD--MsHGoUzUsyZ-EhJg61lblGqGNdoZ4kp2iq4grYfXAmyYKG72RfXcC5q5spwuYEUAdEx9_hC26HG_OpYs7UxdAp7bt3YnsY_tAx2AegU9O36cx-aofvmNvBqDRbgrX_a2VmxvX0P8nWXvoYF_kU6)
- [proquest.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHfiZA9UcHB8sxooQxwZBCm8ibCoczoB6J2V4mdecNgcpEr2ykUfpwV2wGwXJBFOgq-qoZNupNOVHfH4Pyj8M7vTq_SGf4PumG1ff5Pnauq5Uuw56nhr3s72IcXAyKcFKsv5W7TfoyNakklc4se4Uy7k6PX7Cdf_FKjQjFzeH_LMaeXVHq4-7iqpHZeFx2VM5nxA1JiKEhfYFSFG1x_9Q==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE78qO2dGQQFNqqfLNF99CxPmaagqpzCgB4-2nnJyQp-XDIdb9mXjBlUg3hz_wkis646JWiutQ_vNjymwFU_h0SPJUa2umcf1RRnx_hw20rXB3xbORqS5FVG7MchVHoPOjSeamZ-78ppWPgrIEG5NQ=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-TV1Srgnk-Q3SeKHDLa7rP9uy8kbaXrH8e13J8P321fyeSy0UP4ACoMNZvZCGOfbqeoGOFsr-08T4CD2gFebwi26gs3WPBA4rptjhyW5kDokgZDBhCw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9Byle-uSbvbsRxDR0gIqyTjzArb5FWo3Rkp5Sx3BM1Fr8WIpPnA_QBVhQAltsYFGhJMEL4LlCHNQykFJ7GyrHpnL8bH2hlEZkk9k4FeGb76hGjIvaU69XrGj9NUTrOzA=)
- [pnas.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFyZxdK3BQ8FAQigZtu5-Koce4Cb37-HA_f6kZwYgEHCOMfnVUsWWjH17pU5bFlLr6U4FOvDiIFR8d3nVNAcuOCrVS6RhQJG-WT4wtnmU_S3g0wGyBg4Dh0kP7lYn8wxqskpxvesTg=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8rCIjafQj9SWEqnr7h6cPaHyBYMssPWIzU05d0Tf9aGnnRiuwaMoUrtZc78KX8XURQFjI23ipeNmL53XBdNPSYzG_44cDPe4nK_qLnNReuCipunWOz-OOkQ4vWVDPcQgvnyWapKjNmkedn5JH)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE7gZGUhBPgeBgR0jbIIDZh5yxXgzEPniABN3uXWFd5BVu5fNosxbEmG3Dq2fdBPwd80uVhyyYC-8_0dUFTRTVX7nY-t1DcJfTGocHLAm65xoD6f4pM1hZPAlkvcV4riI-fE8by0Y-na9-kT0zjXCttPlgD0mMD9bzA-I9FBFGBOg8F4zbawH0fN6L-7s6K5N4qXpOl-zV9_nbTFRTGEBcW9SAr4RCdBZo9v04qsCUFRDZ-RqdCewc9psP7oc4SX76j9TNSz1tXGc3IVf2vOs5apCbYGmT0JfD92tMZruk=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEz1CT9qGHKwFryHzwT_7tMQ7oNKs286ETijqqQcH5k0e4U3CWJjMlXE-GEPtJSen8E-EyDqwoUEAH5y78aHBzM5bM4k8dC_0SfY7eGuFfRX7jjs-3CDo5nTexVU-ANkQ==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHLFVt1TQNBVMBfZNhh-LY1U56BoznYBJXo-bZ8q0oGP1srdOHRaoyLX-LN2Eb4otSn0qAf6TJoYegI67AibGk90O9qgRjSlZDlZGQ7Mx7QMWtcoa1UMjrZ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFa5aRNXaoX9BIH-4oUpqyYCGfWQrXPjvpw5MwtCesLbpcOi7pTPdF3CsgJp233TRx6UI3ggsNVgfJvKIwLqwkcLZHAqj6GFzQgZpYzOAhGLCMmk3-IUJxjDw==)
- [berkeley.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE09byjXuSFsZDGLhLXIJLTlZdxDv2qNXSZIvqI4rAoomu7Rlx9ZX7AoTW7_2i235DlZR-GSS7BQPpIadw0fEf1-aumTbQ_RKwrCAFcXWS-cWSJ4vxYAnUBNVos4_QcnUwp5_0N-f4PovRHdC0PxKhMRAkMw1o=)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFr1rETxP1bEadPkUV_4NV1phnXicIQVeOEKtBy1cl7d9sv3990fN5ofPQQoyV5NZkZ1z9S8ixwBMqlrRI5nV-ZtT8HgS_hDnnWJ-uWby5pgF-wAFcwG-krNQ==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGufvCEeqAa6pxVC4YoczRwVAfjBF1KqKKVZaOtu-KtdHRkz7KkMDOynfT3_R6PpL0I7HpsUWlMN6idYYvGugbfAonPnHnhFCCG_8sULbn_qU8va9TeiYL3BjnV-nIdrkEnRLy-Yu67p0qDH-yeLyqQURZyqKmhxygZdOqVBIlIIwHak6JrD0lWOjw5RgVwCUartYcy9_8bn9Y6cok=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEaYhRh9CeQivfYwcokOeK_QSXMCVocPLIW8nW9Dj_qAYKNzp1k08F8zfHkJheMUjKt1mZGklZzMVgQl60Mq78dgWOt4jyfIdQA49fhbUnEq8odeZ0akA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXZI9dq4vwyspxRKBdvX2MBeQZtbji4vGv660k-R7dHT3F0Ip3RImlyy8glDOot5G5Jc64GDcyYlITck_3BB0KA0GT_hNmbmtsJ4uQWeyVx5JUgKZkjjKr3cx_KFgjnQdO1MH2XmMVsqZ5E0HFww==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFhWKcZszhOyaGpdHmQgbba5Gz0bhVyFIryrrwMx1oKlCSVfVIgWtuS7dueAoz8oHelC3RSlHDADMMMuPd3T8Dn86JiLk8o_f0MtleyGGI02lW58vJ7zmIBvrFwl53trg==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwMKIQjv5_0CCQ5Nd730fxVZxA-Vb1WQZ6BaYUHtz9_hV3-H1j9UBtT3Z_6uN-IFspgKi4LFY2ppQWlFdgDCdusxScGUpXQkuMQ_34ng6_IpIn_eBmYQ41L23wX2hrxSlgzPftZPykhSrlE_j7YV5mbK4zmlWHdFAxaQWYligK3U37zfBbzwJyCrgqzkX63pu0XyU6hvrs)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGXTp0z8UNa8MzOikVbh0mXh6_o6Q9VXCHQLAimHOE_g_BFIeN5mgL7vxrkL11O_wFOKksHIQdQ4RbFRZ5-VAIfZIlSA02bQf6VsyUxbpuhaqBZClW_lb_tdi0DAwQyB-8=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7eV78_pFwOi1h4QyUhsTweWhT4MI3pCXZhYmaUsmDPpX1_Kt87hB_SXxPDoL0V6lCJzrUjaaQ6N1AzPHGyZZID0c_C1_4APDXaguYGYiewLMG_doA8g==)
- [iitd.ac.in](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwtXCX6rolkaB3gncyTXtH76a3mV4lMjsTxuKNqb6wiXqLcGt83ObjOE-ch8dBcViZY7z7fbMqYfN1KbdEWz6h38vIRh3sfYdRZDwFmmyxzAmGnHK7UNJtj75dVn-rb-FJKn0rJXYsFRE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZSMllhEu6zMS9Xqi7eKBue87TIqRurxNelOVh7H5s4tiNts_yqOKo8SIRuneZ7gzP_xox9VDoI_7IfXdP4bUjW-mZ0Pf5WHdqghCSlFCz1MnmHYsDncywqA==)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHSCpCe1KYPadXL5aB2e-Z9O3z5fm8DugVigEr9z2VcPhJIRAegQvIBpjzacbYHQhY1LJOlamoMblteEcNCbGK19Cgth6B81NG353kiRM6KDxzTbRxtjdDS71dg5c7LtWIcsdywZnMCjL6hzH9gpcTVr2XgqrjX)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyMkMfnY0mYF9ivQbPOAzsIr5UkUz080IHlnVu_z60lCd2yTGUAn4wmgODKndwOojgt6M23pqJukE_bOE9otpg_YLGYpMDOZlENWF9r0qfv3a9Cl2u-Zrme7DfFDaqOik=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEL1fpecWv5GLhNuDPHpHWtACZwS0AKddlSyZsDZVvspxlJ_a0k8l2iP1nDpNTyz12GRxTv4evmxHnH0UAocbiZOKPTl5AcuMSn7M59JXpRb9E8l3AxURXu0vsL6Qo=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRBwaF_wykabZceMy7HkrpN2hRUVTZqLuab3WkBwmfZMs3BfzjiabXwRctzvNhrUAbvoC_DFvfVQx9k60027fu9SpzrP8kHUjXYCgGHMnJ64nDkhcCVA8G6UV5Trs8ivlShBXrzYiFeqmM)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFg1Rjz_Px7XiVvx-0id8auUUOqxZmRuGPXEX6buAQu9kUWV6OeF5cKhx08r-umbYtZS5kPb2aRTW-Kp5ltCqLr5rlVl_0ucywmbgm54L1vE6LMvRodfPaFtJ6j2N4XjLJqT_TBpVZwgA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGFegjWdNQNTaYTwgEwAytvynwylnqMk-K8EsMP6nB-CdHYL7oqN1BxR8rPnt3jVipNpzxQc_3iRvyANqdNI4nUV4nMaM1iqTVqVgZKrEH2ZZt1QJQD4-nCB8IFIAz4_ZVt3ADXs3jU0lNKS8MDqIqvnz254qdc3q8ds-J72fHGaT7kICQ9WJRwD_R4saAd89wBy6jZs20HXNtCCTLyZ4ALkqORj7gwHfciaQZUNA9D_Nl9hYvVvSRPkz8L1LWxlGPNUlMsNNU6Zj4XTvLi7Abxl_3CPrkXpffmnMVLCkyEXHlvSucp)
- [uni.lu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECGW3L_3leu5IrfR4_TlyR3wVeOTlmh2-j-GcCy2yahvQhqAK8T_UhSnPzM-evybw6H1nQcUOjQddxQfyFnr51g_yNCqe9UAq75ggg6Az5tIqKDKyuJX_4zCNpank9)
- [list.lu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmVdcivFo8fqBhSYqe2220QCaT09EUCRibNhUCM9OtkWsPsUOUIB29HmtHKuoPMmaTBfnZQ3uwhQ0pvcNCRVTjNPUtfScmxX4OIIjQ-1OOQfzYH0-lY3cCJXg5fKsNHdEMQOQ4Yh9SLtttBTWDeenjM1NIYnhacr3uyf2_QVZ6MI8Qg2RYvBL0h7lNitM8vba3WUJDc8M_ptZLkWjyIB2Senn2vmjzJA0Z8Au5fIfMY4z0YLLrfs_FLisN3xPPE7GWJ0ik-Miz7-IhaoNMzKQc1Bu8cZPIYTqMKZxXMPVX_nMqsAJrGWE=)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNbdeElnplLKTxtqp7GekRc__h2d0mVEASReiKSFeHSAa9Pr3S8huGLvwDwulkdzztVXzWDNyqQzAve1Hx-3elcyJsUTm0bD-Cl3waRJvVIlFs2WEXyhS9eqigtU05GMk=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-Gm-yYcuRFvQktc5q1X21XaBFKWVwqaZnjB0tOVvRJV2S29CvBbyPiHGGzi7IKZ3_W6xH2-bmrmPxr5aQwxw2peWIlCg5kNUDkkM-HsKBnuSBRBHK1r7fbglt1zDV10TkB1iR5w==)
- [google.it](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRpy5g_ue_ZBf5TarZvmFoN_bHLERAMh1nDq9Ym8XYRvv1EtmD3Gu4qEDwvTIzNpOCukcO5PWYS3mR-wABJtPpkq4qQ8SJp9HSDgO265Wf4p5upHK0x647Ehb1TvoIEV7WoYVO4vykal7p5mZ_9ESPQA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwnyw4Guf27kS_8-kx-iGLmB14vv78L0gc6Yba4-UbPayme4YkHOaEN7AAOGOhCLKDC2hG5x_YdxoEg-983rVD80_MyWpqejP1svcNXOSUCZbW2fHhaA==)
- [ml-quant.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHALxC-LUT6ZW_n5WI3l2pmHSUF-dn2pYz3v71hQdASvliifvTbH-MAL0OnzA8-05kB8xUCG38mrgNxu3LQfdKTfKpP7vpXc20tIEkm2uzUottGIG7xVxKNUe3WAZYtwzIhiyTscSNn)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF93OM4fUuabEGV5916tQAeJs-vq5-yLVO-C98B5o7G-L2QGpeVJ6XMYJe8BZrtVtl5Rz6211AOublsE39dFADwDORIoszPAVdpzkCBDNX8KOlxf6xNOu8ynUs=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFeMaYb6-yLqt6WgaDqN4rMpJs5RoBkKPm9rp8N_DeC4xwTOfP8MqzKL9TlsdgQQLJiW1MX_MRdo-3OCFNoJMG7E6uLDGoHBm0VNvRSkUwMnQIfvXEw_g==)
- [google.co.cr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhKc9zvhYMOIO1bBeLz_w331CT7-Hn6ZTKrOkYTO2d81mZIjgeRYrh8VoYgTtVTtqef9GrOzu0II63SpCM-N1Uvj_8mP80WwrECyaGoVXM9VJeEWf9L2xtfRHv1Pk6-vMP_RaeS6jYQNmRPsEWAy64Fk2ApQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG8NMPKwNesXqIG40cEB8ltvbEPdLjopCzinm7FOB_tf7PVAd0Bn1CdnTe2RHdv54VNPzW2pReTVADyPfsZxXCv1GJ7zvtAllbHs4Vu-LGHk1eKNkeVDreGEA==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOW-jM-U4vu7h_84Q3kxbj5YGi1zlpjTRLz_tKlrYAoTxrumbkeqPLfBvzS2_w38JqLIsTSWUrklTUE09aTc2j0U1lBmiuHdxO5mORpsnoVpqo1jWLLKfJMTAzx4k=)
- [openresearch.sh](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH8WfamM4IDcfA7Q_lQioNe0Ed0JabWKw4rHEXvjef9D3Rp6TxtcIlHxT3Vn5ownNnU66Ai0ru5NnrLW1O_h2hUUmfSfgknI1WzqIZg1JOVaKqMT2FH-VX5PphBNw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTKRC86QSwMCyu5zE_YiI2Z1CoIYNyKcvID8cJsFEbI4TSm1mu_iq5RjjZurtfUW2YgTkyT410zf5W2cjPHXLMHfiiK2SMh83a3bBUxVx5l6O6tc5mdrhOIA==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGX1WsO9NH3JrVAI3yXbGT1hHM5l8GWSvXDIYaYC_4RYW2UhZWOnNHH3Xgq9T1jM9-3J8jCXgueSODZoYWAdUwPx1_rFIxokcd5xlETYgubseYHaK2OQyZi8ajxKhU=)
- [chinesechemsoc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFt7BaSTI3qd4PHJy6l58M0llBf_YUuCaQaQyFirt53trpz9vN7vp1zRPVfGpYUSnl-MHdDj9Gppm-qZQsO9eljFvBIWBgnlM4jhv7Bws78fTDFOwLHn_zjZUMlrfgLFO_d95MsPDyABmiZwSmx9JThRiphZkt_cNGx890=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhLVe8O5TUwc8fn3xuNFWpHMHQDNAVm8Ot5Tx1UI_Lq3rhDjEz23y5eBk30iqtgKpH4LVe278heYq3h9wDzE4AJ40Y1K9OviAkvnrTGVzYHpfe2-k08w==)
- [eurekalert.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOJKc4WnD6RQXnSTQmyWfwDf34J-qDTjrntxZ9Zf3ymWZCxqsjYj3eyADtIgcdhl7a4nE0A35nIfd1igW3FFA10Ectx-9xsCr_6Zn2dtcxSgCtlpC8mY-CnTEaUC6yeLeA9900jKc=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPi2FRF2STaCjEqhWGxbBrDtn9dV6a3B3a06WpAluFd2tP143YnWPnM3zbu6_pZa6SOB1RdvMWG0VJ5L-u2hbZP84KGVeUxoo37NvEtgjfBxjtYEv_QypUbw8BQd3RxEnMjjx0gizpOdstuzfofICOq-qVeTpLY4Q9m291ZnNDpw==)
- [chinesechemsoc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZLFcmQd6Xkm4KUqNaAC9I2VRmRAybZBvrUsXILQuiqjoJkNKriPIbZAmttaQaFrGhIaVKtsVYo6NxTmmkqqQodHDG5aP8DWX5WOSOSaB7WWFghslxe107y8Lb_w2bmz9DaTUo8jk2EvdbT89szsusbji7BZbldA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuj32VrIoTv5h3giTplcZCQxetg_J8pSYqusxxGE_FSTzzSYfHW1BpXb0BpIg6Qy8P4QgB_iHGQzp2gLZKu1625T81VE2gERfNztwCv6S_S_-gsvmU-Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcUIrSRs7760u7iJRDQbdwR46OGmmx7gdACbVU2Jlcr9hfCrN269vj3s7lGO2NTjeXr1I7o6SfNS2xAi5Ms1jjSA1GPRslnew5jNN4MA58cNOiGWR12Y4aZxwaPVjtCw==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAX45VYRANsJn1cDaqh2pv5k7gL6g7Mh06TTQypeIOigrvCaIMGiGixjoLbGjaFIKd8gyaFTnwbhkOCjHKnnypynkSNDueZfKfMYKGPQyOfugnGimyTi8rNsLNycEephFKzREN_Bt7QL6Y7__tdA-MOocXAKMCDCULwZnXZ6b5owFC93mMSP0NRv1g0CMBRfFAb6BW48JM2g==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEu_UgFm-js33swlp4vq4y3Kxfgk2zzAsiHfZlhuNzi7IibjwmZ2vPhjIcLt0yJhJOJds-fCgMoyzXNYUIgbgAwB4vpShitmigvFXf5BNFfzBQPrq0nRCVDzHAAwWjhvw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHSmBLkAOrtQFNB3ML8qgSuCtUN4d2EOoGcT4yh9oMMnWPEgJXQal-w6SvLXgZSGM7rHJLjiHIcP0_UwBpyeS82TLSsnxDgtUwF5L0P8U_y4hgB0gU2jg==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQ0Z6ettr-EzvMkmyCt01pgQJZQRNkAGCwNEGgjZ58ZWJOKW0F1DEUTn-PPLewC_t-T0k5Gywa3k_gZm6URr5pha_dn55RtcXwwNOWgy6u0Fn52I8jARy33F4I95ZE9CcyVIcRGHP6q7DUY-WQqPgw87qZutHLZBVr21l0AchxJzrT3a70w-zJf3MKCes5GBkXd05RPIP9kDU=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhnPV025oQycVrMj7sE6tJpnfRlLd7qwVRh_jCcQ4Ue-REoT870eeUrro7xJJKsQqegrfbc-Yq-2kccch_WGof_wp29sXokLqKNYws3uuvPEKSxM2ptpUfHJuuBeDrah2LYnyLbLQ=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-4H770trO6p2Uj_PneORahYHCjLnAEv00ftkURpcwf9_v_uJVUSGl8_9UGrn9eEuuytjLrdhwkZKDb2aBTGgqIAylEdxQzWQTy9wk4Ahph1EunaYUeo3t2ZjdpoiXQ7Gw789kDt1knt-xrCgcphzvMd77)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1ivhgxClXyYROx-IyPSGTdzFQAu6Z8Wq5pdEDaKVLHym5aF_FhoPl57dpuq3uO2vOh4yGsPMJ_X9pl8Db4JBVKm_U20E7PhiBlsCft8Lm8_G6zcy0iko2JwNlBHhYZynvXzorrKPG2nGKcA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFho-pKI6sgztXJAT71gAPQnruTJhf1UYFrdH88_xv8hX1GFwkHM931McADb3fTb_wXD8EMoFlsavnacGshiyaqGtpxhHEZ8PGLLxhR_ADJs9mFFsE__xvMF5f41zYrig==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS-y9igccbNxggSQI1EC5YlnbO1Q7D0xgYlTREY2LWKJW1U-xjoEi4o6GwAVQHDLN8AWVNW8fK4zNROBAqCC6QRVOvn48ojQ6MRj6MTJ1K1aZko3gkSNuOqgKadxZTKRoxh4eEbeTucqssv4s4s9YVyw8ILe2f0zGSv0xeg_WTSI0W_i-WknFI7fid4soF4CGVb0uwVfWZf9f5P7QSNrr4UQ==)
- [cbirt.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkCKEZ1NHbff8Jlokkwt6j4atSg0FITfMKjomGE4yLr2XGcfaj_XamuHBhWSJOLCFwZztsdLaPScvckp8APc1Hg80Dtx-n3WuPPDqdXNWM_Pwyw2w2LOiVKwWS_w0yhJBslKxcorNnoac-71SGGMA9CQFzk9MY4lEJJ1OcrGmUiAq_xIUV5_TA5oSuZUNPXzOcyckXUGIiigTYBqkvSqrTBbkhMWuilg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGb6uORjjjG6xxLJsxsVL5V4AG1La9ExJTfkXGAq4q5YkOYuA9wsmc2VABPRU1mTBgPmWuidkPdyPpF0g4F3Kn4_1RomB8ONfjEJ2vOIrJ8zaz1odlpHSVgynoT6QnaYEBCWqAkAPNfhrhb5HkNhFN0R421UmJ2aU-YJGNFnvYjAkzremyk3eDdy-0mxomxXvfsqXcZZKowp0E2EUdh03Nb3dCm4hH2rMQxIkpd-F-SOHYzdYoEmgxA5_Jqh-4rTQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHK49ZiH3X6Gw211Un6ze-EtfVP7zF12jTeBTSuW60k6G1_jjQa81fwRVCt1vIrJfUmBfFevtrTzycfyJo9EXbjwR5GTONik9-dqZRbW1jqIXtGiUZCY4q2-4nOblFu0KpNOFAQNCyPlFFoRntOl0CoAmj_)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzfBNkVCCGvsUQOZYqnTjhSqkNCbSGO7XRKv45Cu-FqeF3BnNAqL6V-k-0Qvk3aWz_v1AiotNeMl0dwsFsCDbP2oBE4MDGuRzjWhQE55ipEtTVfrdKrtsI_GutOxyOeid4wraDZA==)
- [qubit-pharmaceuticals.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEFYVEHzkYUMryoHe_pzDP8gqxQPLwwIYYHruCgokq6nOFc1Cq1UFkjU0YI3EMzh6xcm9eT3AU7D0d4KOomO7dL6tYiBTpOwaIWiVFcWPaG4gmsi_DhzLwhquMwEK8AvNVccumfIZfBxCzwC7uadaXxZcmqkc-9otxQSXvR_8kDy0XzCOFlmatdAQPBUwnpY6fuy_htfjsA0hLu2L5Nma-wbR-77n93nqOJ2v_BFigEm67JiFJH4FQp)
- [drugdiscoverynews.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFho6KiajDFBLtNiQ1-XzzIAkopVKFIZ_NrT8EK7XM_fgHc7BV2P3oQ0uPt7140iLjAVqRQ-3WUYy0PO6Pw7Vv9qW9XzKApsZXJXJziRLVmkg3nLre6-pYHiP4BGg-NPM518CoAXblsHX3zOT3Hujl_zb50KPjYyynzMGbHru9Xy3SCUva5MyDZcnt4zBEltgua67z5oMN7OfDLVp0=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAIhI991O6TX8AKNltbQup4XsUrmj8VQ8Ykn46LCDjwItR0bKdFyu8oCw747TnAHC5rumIW2Z5YEaUlKw8TfuEwTN3D8GF8cDNpi4cGkU-vNMmmVAHgPe1wRz0FE8suNCd4UyCh5KutjdRyp4P3c-yiLdM)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4EPqqleNh38Q8o7CVPgZdor823JtXCqs8N9yt3q3ekqE-_t7wdtqaMIYE9K7RK-474tzqyfI6tPt-AZoQ_Tn43L5yp2vZiq5jxi_L-Jz4-BgO8_AuqXYS6057xbFqp3udKs6g2AE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH55JDU4VwXowGy5hsqIPwKAuHVmBnLX9Ub-Hyyd5upgBxSnc-zfWwIpc8TF7R-Qrvs7iRuwXu2WSzjsIfW2M3nZmIWW5csyPgg7y2-kRxX9Ygm_brS5g==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFq80vx9RsYWdvRsn2YlEqcbUIU21zSZCaacxBShgIls9jbnM4Kg9UNhbvkmgeh_159xCtouUn1tovhTcBd6D-h4WO5wjNDf0UsXvIfBdmprP5TLfA55D23pRTl6GyCOPwMax_m7zv_WnmBcB-LWdBgavSzA-CS2i3VnEaL8nfKrRtZv-qqXzdpjq6mBkz1MEyhhU2nn8pxVJmPucSJrLUALDT-)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFliQLQQJDQR3hY1ZDR9Hm6Sv799p2coQpT_DSdj1A3XEpfZv6dGvJgZfsDlrCwvV3h8paz8bDDAZgAa16t4cokW49aDkio2bSd6tIjrB_gl1vMdMJ_cF571brv8hTdWMrQfvIYttVxEDhhee9gFqngDmReHasS3xEbHI08679jtnsmrNcZVKe-0c5f2UNl_9EUP_6x83loDnZPg4ByNB9ymbnU)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxtyMKyl9DFT2MTUhsB9sHAyCRRkP7Anh5vMM3mDT06KTjjXwAe4Rmuo1f0wDHw01_1mtSdT3XQFifRYLvYLxiruDuKxFsDUbKDsVNriYakuqOfnPQqA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFbCaUfrmSEJb6kvELJ-BS2299EOTh2_kJN-_XSTAKjA3y1wQ4toTpjc3dOfjnXxavdXpiE2S0xzajGpld3P-hlkCOBcsoZtxpWetavSUJTdW6gmZSazHsGJ8dMQ0Bw7w==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXAuEnBG7SN2rbJVKZkBY-DOS0gjFgcz9hgM96Wo1B7wouyZNNIxOKPAplFcHAA-34m6CGcTgoolCTFQ3EAhHVs-HPQBxEKdbO7-aBxqxx4RZulpkXTVwUnqqT4CB_EJkKtgNOugDLbySateolpD9LELv-Affn22SV-rPBS74ff3y5qy102PakmmlXcgeoErMIMYwlGlx-46PSg5-c22odv3oRE177lLy-tHhyblI6BHR90ZIze0EXST0cONmisH8MdgDmGtjhkpw6Fu8=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkMFt_b41UHg4Rz1AQc551DxMa2lH-WamgxRpbvdwHD_vgvdjtG0LFjH42PgHRoBIerL7OruVU-pLI3G9sBzVLNAs5F0gj_WYCQoOjG9zKhukutEwrt1nhGoBvbeZMb9-C1QPB5cgCRQ==)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE96Qdg5v2oWrPx9GM3Ee1vkm-cDGYyHlRHdUTO9fkYdNIDeNZlz3166fqzSEfT9NuZazSmlMXlGIh2YXldPgCW5nZGGxzQjNVepFnsKsBhYXEkeX1wtrOQZouUnHZnfsCvvJmPSATtyiP5Z9_AXy2PRD7F-lEUbgSJ)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGmeZYfbUDW5k20B77y-BZ9LBzusjRQSBsNt7vjcYbSxllknfBpXzK3K5zi4WIv2_NnyxX0rSzF8kzvJ9HvStjms6QvFEi_pjkWHhRmMyBRIubExeCV2We8y6ZjNfr0g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyacVtx6T57TAYwOA2CJd3fn4phHIdRYcHbPVoYP2AVnAOmSRFYmodRKaRXqjOIewnWELM-g2R_NWEMJwqi_fRWUdR_qz1wn4KHq32w3f-EF2r77DibEaWNA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFWnz5IkuPEFxKBMSPfvr8q2injv2FXDjwYheh2bY0MSHPoW0O6COwf8cM_z2jhoi9zVYjoeNEOQTuEDmGjKSYbq-vd2KpuclBt-CgUr4jAiOiam5K7IIinPC6q_2HzgsXMl-n1cxCKy5PjA==)
- [frontiersin.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNype8JqGenNzmh5FgOUnFHsgF5aVoI6rFIPMg8i_hwOTXvhmcaZEOgFwFBx_Tno8vj9V1ysCFpSf3JSBHTgTMDY45vGag6XeHUTJemDOY-UYxTMZQ_p70MzCDlGeFiIq_1vJBAeH_jiGgRw6jHbeMHuFjpVPXeYkSUBMQ9f8G3qqOvreIP-hthwf-41Ik)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZ8P0O4dN-q9gHHyTTfrBKqAX_loYncRhSTN85D_UY251GpkNVKHsGkkgBYEHBttH5dkhq3ZhDhm_lPIZjwtwTo6sKAO_ZV11WFOggiCHSLI9Ofkm59w==)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdxS_wdN6MxHo_ymbAqtrPYEMaGK8Z6QsP5naXpjh6mzwp_64G5Hli-ihhStF8rura0eXzo0bENnb_vdqdRy1wbc5Sp2gcYhFqOweK6OhWkIBOGIf4eI8gXVhRcxkokxHX8FtE)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRo3j9UDnTWxbf3uiVibmL4gBHy-U0B_Di7MScaPxDtAkmeuHAKrtHGgADbBFi9Sq3TzKSNjB70rNXMx-18DsGPHPONfMgcbxLYc977NYN0elhD3p9OZFQGQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGfOYRCDyNrw7C3ivB9L_7X5ISAZXw6fuKtSrlFYQcwmDGCNhXi2957VO3ZCy8CiST-hOaWNNLszknapDwjKhpjr7au8uogTAbW5KGMD8zqpRULjlSPmIAg-OOz3sYJlfx5UfypyRUdl4blAEKdyAsSniuwgtQPmqD40ghpm6D47DfUwbnmLXjrPNNvbYhH4y5FTBI3fLR1L-jOJfpnleukG4TcufUxXKervGRQrcOaw==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYk95dXxz3Hq3GOkYYyUqKipdMP-yVSyuTbm2SdgfnNSxzFKslGRTH59uGbhWhlk31zw5KCY5XOL3xRv5ohCT7yXN9YYCqOSYvelXjuTcvHpxImBA49JFYg6Q0AGqQHHNwIA==)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHbMTp9hnlmlUDx_36CEYB_gtjJLIGSYetCze74NSmCQbc-KhzOHB2s2QIO8Z9aSvxp_6Vr36wSasawRyBygvgqvOJ4BeHpgAOPSpHv8oxBdbMh8COahj8gjCMQhY5-RKj8ChvSsbsG2p7csQh8Wtw-WYoBqyvbqfS1uJrFNKKH11sHNpmSf6aQTopvYcd7jtIDzEwjkw1rNX-t)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQp94hJy2CGnRDIE4F7kzIPDHX1GMcSl_cJQYzpqZ1ISax0_Tw6rVTf1S6ATElkD9YmrS2q37TYiMybQoezoAQZwXdET5fgR1LQ2Bv8AB--aR4QJCHBQ==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFN21un3T6IrKGHceIjdAUCAxVC2n02eu8LZY6UITnzmCtG7UjVy-EyvoJRwd5aecJ1gmiE7Oby0FZPMiWsH3bzql-ZBI5qGI6z3R0G2PpF7iN7vQ1AyFyy8KI_)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5D6xIL3GUJxrQkljRzOcVueebPlDgGeGm1X6g8-7N0OpeSi-z2sHjMv-lCQzNidYjsUOCoXDkWqKKE59xeE6lWhEIpqu8HHNswiiOyiYuM0khhdhz-GmuAT7fUbIM0k8hxUx60BTWWUaPIqmH7l3UbfkeSlS2kXhXEfCHJfsdMWIDY24hux5bJ4Dt3BYYOkfZYzgzJbLw)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF769jp5lSSeFbaroGoz951Y422xgNFgUUiTtopJvPeeCuGIq5n98w8YC8zIKCv15ZtO7RcpBtmZYI5-Vo3pi1iHZvdhYYqBvf3R7jxlf-p53ausS_yqaNwJmgD0lgZ0JS7T69nevHYsCDUTIdaSD1VAv-7Ir0_1pJJUnwmD2axa77Vmud32xmwPjdqaAd_-3PdfQN0QmaL)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFM1uor5bKw_A5kXDTXawPwZVJZ8PSAezkglU-rSqQHUOSrb1DjW-fQDXqJVOKHl5tTaaQesGuHKyOYW358Axvtx6khTWuKSzsv4sUY-5Y_ZUKvqJ2dsN7Tbt-6AinvlETtR3tdBLyHij8fny8BF9-j6_5V-g53nVt6kyo1p0jtV4dPm0Iq34bjJnypbOz33reaj9w2BY=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNrkSmWMAwdOKpf-YWMdHWe4c5OFPleIOMlwqUMhCw_hbSrUsj6zjul5qeMlx0rcNbK1ipS1YtnnLK1qB-C9CvIbIN-aNXIdqCCjZW2LCR0-3G6_nEOCGtGHq7pXcn2w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZmpTiaSNymqn6mRxHVcXI5td0xkhrZOdkeyPpkSX9K4hnVqzPX5TTy8ZrsLWsvopy1ljITtu6HNtlvUKQEAnEpyhf8AiQ_t3CcxTHdbCSIctPnEL6KA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEA1WCMKjAYUp2rTHwiRt3lLk2PDIjdIX-SR9Jp8jZJtV4w2NB4-NkVM83WPLMlGsam-YdFzzdHXb39lLOGgSGrVk33M87MI9uVwqoIVIbLdto4DbgsjQK7Njo4PJLDitw7PupTW_cPyQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUCYouvdlB-kk41fSBr8Ro1oxqalBVSqI6qys-74fB5TQ7JPFy7U6OyGeRcm2AAtEIZ41xImBWGSRhm8wP4LebyHon27Fr2mulKgXTUIEfDME6nlavFTpyA3pnsxsF2RIOXPqgjp78GZAs2a5aCwENtr5feCl0WWK8jpCfuPqSHTwvROLNVdt6fr0AI7nYaygZrhfAmHuRTU-oVXBiOsvSeR2PxOLru06UjKpQ8YcL4bnfIruYIQWd7Q==)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdM3SoKh8Ht48jJ1NQQnnrgeJFbqI51uuE7MX5vfRv8Uzhq2PbP1a82BpRuiGKGihFx9NpZtd0C0qtVryFSBt9F_GvEsA4P2w-WwSAWjYctWQ1d3_AJri5GdYQU5skS0MvTU4jK4sm9RkiB0qsLWeTtFUVne-m5LELfRAv0HbrQFuqHIuMf-03SgeJTQZftu-CrD0TUJw7J4rPlLwfIMKPZCelzDykENBlHpANUrjoq8_6I4Zwu7MxTdREaJMIUf3sHxzALjZ61Xg6CVc=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3mXRep7x1mhn1bihiEshxU_7P_04kjy--PvDGhp15Y2PacOHeseZW5azHiQ-Py_kDGU18lhPaApP_ecABTrRC5W5svQYCWFW2o26SxQRyF1ANElr926bi-WYj)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFINILnhYSCft4cMF-aHkvXZFLgIKvVzgzOXA9We7clkmGnJvekqHW5lrJngE2igcnyMbhJWHnxa9BEp31Ow6GCSDtFf_s5gT-pU1cF87wq5Uw76_T8cw==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF0CPZz_3SlW2yFZeBwD0jGfhD-PDj-q6ajz99W-HhQ3gjQGkFo4mc0xnfLjIE_F6X2kpidjCDOW5WNA4nzF7Ar0SsJYwcYI-Hp6L8bXf5u0VOj42thO06CerTug7DQ2KDzTAjnvsSx2IQ2352ysSDZMkfwIoepb_yJnQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpK_VPb6QBCFNbEfG0nOwvdVGw0K5zMqi3upqEgRcJHrvfsRjdNctbRm4UqG-c6ydka8F7wwFpnZt7h2cblCHX9Jiwgh6O6o0mPdov-x7jm0QUUOno2A_LovN3jIsc)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQET3I4aF3SVB6-SJNoWF4uD3rfxRr26mXHQZRdIXX0PcjgLoAS4sXlaEcNllomomxuitH2Grs7adg5BIelI-fP2c7UlH1xBtnu9hsBT4onFl9GjUVX9)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEF7ooLGYApJtOBM5_onZzvinc0enalQorbbMcnT5z7BvtGTbzxBtXarQrj8Da6jcws_jsMjru8PdLCOGTtxiaPfDZkf0W3CH_qrfEKahuuG7O8D68bj-WOG3SNG6o9AHWk0MXeNWso)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFm659BAm_xo6XJDDCAHxfebVHWjDv6L37CPfbrTN0U8qVRV5D3FWHs0f4EbsSddY6XIx0uUoOFZeCAzQfn_vI_bDV9SqkhoQ51wnO-GRqk3asx7z4DHxbmxfCYfQ==)
- [choderalab.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyiwklWVKsyxeqlkTZlV1ZKr5pgNbYiObNy94ZcDBsyI4d7Skb36QaQMk8gxMOZv4YCAFwVSxGqmjuoXn3p9P-iFc-AnkU2gfQwmwT3iudwj-TWSgdi8J9rSZZj2Fe4u6SuJ57Xxd8RzgsxeprVxvWLo95hQlonseNBpqRh3oEMRIT1w_Xsg_wbWOVQGjweA03CbBZYBkesE9DFsFpZUQJO-l5J4kiPvvZTZY_bps=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFx0YvIpV828FLHL_04MKXKbJufmr5T4Asym0y7q59NY8WEU0KMpRDbKHUcDi1mfqF7NuPbxkFsKl-AMCpNo_GE3Sanoz9xtiu6yG-hkxuLJi9tTBuuOsajeFaq47wPBQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmztXhBdvEhazHmxiEOdB2Xt86hXKF_fDv0kKQkCo3Dy90bJvkn9LWfbHi-IL8_6E5pecrFq7uPqEvnYFquJB7iePjwLVeuDrxgTZtKFkmCCVsvVXREA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnwd4CMHepQ8AMrGn1kWzF_UCOjrg9lVs1cXS8HB_KtK0QLifT_MVfLtUtIKkS63Sbgz4pij2INY5o-p56lJGxOU94XnSGphfVJejJpFKJPo3sBJvCKxEPpvuN8JmOYotbyM-zsl2zOsVQZCrGqA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcjHVsrv85QzIVEgwsELSYPgY0NMOwUYEydzJNotO2fVnOWYHBZLvVVMz0WEZSsu8U3qKeLHxaBVTvt0DbJXhvhRrp9Lo4yPtGsaeEQRO1tVOgspILsFkjHMDw9IH-3RDLof-JyLvT7vet4sQ=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-qXaoqwcGf87boTJmUVX8sWOXdNPrXZF3YvSwXEHIrWSxUsOsWA1FZMcULhYt7Y6hZiGaaI5WgornXASh7166ktGQnI6GYbJzL4jnBTKvZO6_Tmw7NChjVaN750J-0aVGKqWLY2iJaapx)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFdHCkGaKDETweD19fUiPrsa_bCbcQAOgWGGlsxsd19_0ZOoEObtmrRQ0KxbgGBxYOcFRxm6zKiQlYrlRKRwpJ99cyO9Ci0QB2awyy88xRlu48ugzbU4OWb3DCSe1DXCxY4pNNuEBZnOmJdiPMpNCwcy_DWsn4PNfrFhWZDEiVftXyb1wzFRkdpWtG8chYDkwwxHL6eFLSoqZBRXjTFRRDlX5Xxxb5sxQ==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVXKAGda2I3u5Bb39io9JULsgr-ZqBtPAUByV8H_A7EooGTWEvkvy2vsdrA6Nqv2q4SEVtOHD3piCNgUbXjZiJW26Nzi9nTUg7wdQEbNqlE4X9LhetYQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGzFbdNC2470DEMgcwguhtQeN1Vso9gYsoHJ_5D5YA2a3ZOyCv48KGPjvmYw8QIKPnDYRjdjlFGJOXGOz_SxjMhwGmNvAPLbbqHmF18d2F8agpdXwyz0DKlSUbkRTPB4_GLpgNLGKJtHB2Ooz4AsapY7rtFk672LcfiNW38kBRuhon8XTUK5J4tDv5HFdHzSe33hXSKeK4q3qipxMRgKA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIZYOmxJXBedNOOmMFdjLaIRWnkk7uhwOOw3TY7WTHri-Nr-tNbzcCLEgYE7xph5iGgTedKAWn_iIKi_7pQ0uk10WwF4S9FaSE7ig0tpCdcRMDeiR4BrNqaZl6dlkO3v0CrxVf-AHjUzr6CXQY0WS8Ccs-9NqkFXAHSCXCTwzPWy5XT18x5zRX_gdUylhPF32qIO_SmrGCbC0elIRgcw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6g1qJuz2yqPADvy1qPLAK4xat3PKVU3ZoPEwZ1M9vRyI5DttFzyvlCi76uwvwkCN0FTF-Ly4WDiMjNkKr87vZOKh6fffBAr4v3RBGU4M7NvhLbT-wIoEz_pvXdgVvx7BOAu_6pDazvvnrEN1HO3ANMfeXDUZnOeRTmVLDTuF4rgcCrJ6GkJ6EB8jLRSo5_3m3HIfkgVjwIePD2BNRBQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGfhCIlMOvRpVZXrqK4IDKTz1eWk1NW8GWBgdmhZ6170pbu7js6Hm9rFnSp3sEUvwW3l1MluHuOQTSIH5oyw_0uK2EAcXf3vsAUBqyxPIf2Wf1F2xRlh7Ut9WuFtuhkduAMN9YqCWweIMfX8-n2Ggt1bD7nb72Enp2ZSzrDu8g5R8UY8fTfONddjCl-png952IwthrQYHQYfyfVJUE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdsdQcI_L5owT_XLz9NEcwYz7yNLE6D08jdHqtgNmx-jfRfNSSxLnY1Ig6xCD2JOfJZVhuci9c0CmFPoJza847BJRpdbjeiiuFMQPwg2ULwSdaNhazPg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHaEDTg5tYn4ZiCvvAdRadHiKsiG7bPhzYx01MLm2BXBNG_N1EZM5EmOKqJU8kNS2Q9fvPRD5e5hoxiqqH0jODhOxeAYlxx26hi2LEOTxvtLHO91SVUfEDkig==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFSXl7l2CBuKaw_BHdJUFv0KTa57JpDkhhrNqRkOZ5xbsvw7iFwiHrGPdC3fNwhuezVuiVTf0JGW3aAwwVsiHJdqeSGv99-jRCEZDP2eShUe3bGpssJgNd7Q==)
- [aissquare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEBusJlXGsIMB3RbQRkOtveP8vcFeQdNGPVSzrWu20N_MX31WBqeuuPgEq1KW4Wcqe2BekU--v_YI9R6NmfwC7TipytdmOr_usI9WMhjLNIzi8lmYQ0N7aMfGQr5WM7AJaTPAAjKulkwKOmMnvbxAXIYMqcAgyZ_coYpAlE1HFAu1Uq6MJ8INfV2jF)
- [https://appwritefunc.yet-another-testing-domain.com/api/grab?url=https://www.scribd.com/document/909439719/Kabylda-Et-Al-2025-Molecular-Simulations-With-a-Pretrained-Neural-Network-and-Universal-Pairwise-Force-Fields](https://appwritefunc.yet-another-testing-domain.com/api/grab?url=https://www.scribd.com/document/909439719/Kabylda-Et-Al-2025-Molecular-Simulations-With-a-Pretrained-Neural-Network-and-Universal-Pairwise-Force-Fields)
- [https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2024-8w526](https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2024-8w526)
- [https://github.com/Chrouos/RAG-base-Automatic-Peer-Review](https://github.com/Chrouos/RAG-base-Automatic-Peer-Review)
- [https://github.com/oasci/brain](https://github.com/oasci/brain)
