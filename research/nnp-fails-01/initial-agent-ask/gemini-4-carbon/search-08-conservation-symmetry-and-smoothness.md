# Gemini (gemini-4-carbon): search 8, Non-Conservative Forces, Broken Symmetries, and Smoothness Artifacts

*Gemini (gemini-4-carbon)'s literature search for area 8 of 13 of [its brainstorm](brainstorm.md), "Non-Conservative Forces, Broken Symmetries, and Smoothness Artifacts" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 10 min 35 s (15292 input and 24084 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched journals, arXiv and ChemRxiv preprints, machine learning conference proceedings (ICML, NeurIPS, ICLR), universal potential release papers, benchmark platforms, and technical blogs using multiple phrasings around non-conservative direct-force prediction ($\nabla \times \mathbf{F} \neq \mathbf{0}$), broken rotational/translational/inversion symmetries, `max_neighbors` ($k$-NN) and radial-cutoff discontinuities, activation/grid smoothness artifacts, and reduced floating-point precision (`float32`, `TF32`, `BF16`). Coverage in the 2024–2026 literature is unusually strong because the push toward faster foundation models (`Orb`, `EquiformerV2`, `EScAIP`, `PET`, `UMA`, `eSEN`) sparked an intense debate over whether exact symmetries, conservative gradients, and full radius graphs are necessary. Alongside the mechanisms in our brainstorm, the search uncovered three additional failure modes in this area: **(1) broken Newton's third law ($\sum_i \mathbf{F}_i \neq \mathbf{0}$) in node-wise direct-force and unconstrained heads**, producing massive center-of-mass drift even under a thermostat; **(2) broken parity/inversion symmetry ($\text{SE}(3)$ vs. $\text{E}(3)$)** in unconstrained or proper-rotation-only architectures, which breaks exact degeneracy between mirror-image $(R)/(S)$ enantiomers in gas phase; and **(3) spherical-harmonic grid discretization (`S2Activation`) and piecewise-linear activation kinks**, which inject high-frequency derivative roughness into otherwise conservative, equivariant potentials. By contrast, we found almost no empirical benchmarks testing whether GPU scatter-add non-determinism or mixed precision corrupts exact detailed balance in Metropolized Hybrid Monte Carlo (HMC) or free-energy reweighting.

## Non-Conservative Direct-Force Prediction ($\nabla \times \mathbf{F} \neq \mathbf{0}$)

- **The dark side of the forces: assessing non-conservative force models for atomistic machine learning** — Filippo Bigi, Marcel F. Langer, Michele Ceriotti (2025), *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, PMLR 267:4384–4414.
  - **Identifiers:** DOI: `null` | arXiv: `2412.11569` | URL: https://arxiv.org/abs/2412.11569
  - **Claim:** Direct-force models perform non-zero work around closed configurational loops ($\nabla \times \mathbf{F} \neq \mathbf{0}$), causing catastrophic secular heating in microcanonical (NVE) MD, severe equipartition violations or suppressed diffusivity under NVT thermostats (e.g., in 300 K liquid water under stochastic velocity rescaling, `Orb` equilibrates H atoms at 336 K and O atoms at 230 K, while strong Langevin coupling damps water diffusion ~5-fold), and lower geometry-optimization convergence rates with L-BFGS. Abstract quote: *"We identify and demonstrate several fundamental issues, from ill-defined convergence of geometry optimization to instability in various types of molecular dynamics. Contrary to the case of rotational symmetry, lack of energy conservation is hard to learn, control, and correct."*
  - **What was tested:** Conservative vs. non-conservative variants of Point Edge Transformer (`PET-C` vs. `PET-NC`), `SOAP-BPNN-C` vs. `SOAP-BPNN-NC`, `Orb`, and `EquiformerV2`, evaluated on QM9 organic molecules, bulk liquid water, and solid-state systems against DFT reference potentials.
  - **Relevance to us:** Directly tests gas-phase organic molecules (QM9) and condensed-phase liquid water; species-resolved temperature splitting between H and O atoms under standard thermostats directly corrupts explicit-solvent biomolecular and drug-solvation MD.
  - **Proposed fix:** Yes — two-stage pretraining (fast direct-force pretraining followed by conservative $-\nabla E$ fine-tuning, cutting training compute by 2–4$\times$) and hybrid multiple time-stepping (MTS) MD where fast direct forces are corrected every $M = 8$ steps by a conservative potential at $1.18\times$ direct-force cost.
  - **Citation status:** checked.

- **Reference-free certification of machine-learning interatomic potentials** — Jonas Hänseroth, Christian Dreßler (2026), *arXiv preprint*.
  - **Identifiers:** DOI: `null` | arXiv: `2610.00585` | URL: https://arxiv.org/abs/2610.00585
  - **Claim:** Grading 64 pretrained universal MLIPs across 14 reference-free mathematical probes (exact symmetries, path-integral curl/force–energy integrability, virial/configurational-temperature equilibrium, and regularity) reveals that models with nearly indistinguishable held-out DFT force errors span two orders of magnitude in certified physical quality ($S_{\text{overall}}$ from $0.95$ for `MACE-MPA-0` down to $0.02\text{–}0.23$ for `Orb-v3`, $0.10\text{–}0.12$ for `EquiformerV2`, and $0.01$ for `Orb-v2`), with direct-force models cleanly flagged as non-integrable. Abstract quote: *"Applied to 64 pretrained potentials, the suite resolves two orders of magnitude of certified quality at comparable reported accuracy, and flags a fine-tuned potential whose reference errors improve while its surface degrades until molecular dynamics fails."*
  - **What was tested:** 64 pretrained foundation checkpoints (including `MACE`, `GRACE`, `NequIP`, `Allegro`, `SevenNet`, `MatterSim`, `eSEN`, `UMA`, `DPA`, `PET`, `AllScAIP`, `EquiformerV2/V3`, and `Orb-v2/v3`) plus fine-tuned `MACE-MP-0` models against exact Born–Oppenheimer mathematical identities and an analytic Lennard-Jones control ($S_{\text{overall}} = 0.99$).
  - **Relevance to us:** Although several probe substrates are crystalline, the certified failure mechanisms—non-zero closed-loop work ($\oint \mathbf{F}\cdot d\mathbf{r} \neq 0$), force–energy inconsistency, parity violations, and fine-tuning-induced PES roughening—are universal mathematical defects of the model heads and backbones (`UMA`, `eSEN`, `Orb`, `MACE`) used across gas, liquid, and solid organic chemistry.
  - **Proposed fix:** Yes — provides an automated 14-probe certification suite (`pescert`) to audit pretrained or fine-tuned checkpoints before running MD, and notes inference-time parity/frame averaging for broken inversion symmetry.
  - **Citation status:** checked.

- **Speculative Sampling For Faster Molecular Dynamics** — Arthur Kosmala, Stephan Günnemann, Meng Gao, et al. (2026), *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*, PMLR 306.
  - **Identifiers:** DOI: `null` | arXiv: `2606.02455` | URL: https://arxiv.org/abs/2606.02455
  - **Claim:** Standalone non-conservative direct-force models cause unphysical non-conservative heating in bulk liquid water and cannot even be used as proposal Hamiltonians in standard Hybrid Monte Carlo (HMC) because Metropolis–Hastings energy acceptance requires an explicit conservative potential. Abstract quote: *"Inspired by speculative methods in language and diffusion modeling, LSD uses a draft model to propose fast simulation steps and verifies them in parallel with a slower target model, applying a transport map from the draft to the target distribution."*
  - **What was tested:** Fast direct-force/small draft MLIPs paired with conservative target MLIPs across bulk liquid water (radial distribution functions), gas/solvated alanine dipeptide (Ramachandran free-energy surfaces), alanine oligopeptides, and solid electrolytes.
  - **Relevance to us:** Directly addresses liquid water and peptide conformational sampling (alanine dipeptide and oligopeptides), showing how to exploit fast non-conservative draft models without corrupting canonical Boltzmann populations.
  - **Proposed fix:** Yes — introduces Langevin Speculative Dynamics (LSD) with speculative force-error correction, achieving a $3\text{–}9\times$ wall-clock speedup while provably sampling the exact trajectory distribution of the conservative target potential.
  - **Citation status:** checked.

- **UMA: A Family of Universal Models for Atoms** — Brandon M. Wood, Misko Dzamba, Xiang Fu, et al. (2025), *Advances in Neural Information Processing Systems 38 (NeurIPS 2025)*.
  - **Identifiers:** DOI: `null` | arXiv: `2506.23971` | URL: https://arxiv.org/abs/2506.23971
  - **Claim:** Directly predicting forces avoids autograd overhead during pretraining across ~500 million structures, but deploying a direct-force head sacrifices energy conservation and thermodynamic consistency; conversely, conservative autograd training from scratch is prohibitively slow at billion-parameter Mixture-of-Linear-Experts scale (`1.4B` total / `~50M` active parameters).
  - **What was tested:** `UMA` small and medium models across organic molecules (`OMol25`), organic molecular crystals (`OMC25`), MOFs (`ODAC`), catalysts (`OC20`), and inorganic crystals (`OMat24`) against DFT references.
  - **Relevance to us:** Covers gas-phase drug-like molecules, solvated clusters, reactions, and organic molecular crystals (`OMol25` and `OMC25`), establishing why production molecular `UMA` checkpoints remove the direct-force head for conservative inference.
  - **Proposed fix:** Yes — adopts a two-stage training protocol that pretrains with a direct-force head and then removes the force head to fine-tune conservative forces and stresses via automatic differentiation (`-∇E`).
  - **Citation status:** checked.

- **Orb-v3: atomistic simulation at scale** — Benjamin Rhodes, Sander Vandenhaute, Vaidotas Šimkus, et al. (2025), *arXiv preprint*.
  - **Identifiers:** DOI: `null` | arXiv: `2504.06231` | URL: https://arxiv.org/abs/2504.06231
  - **Claim:** Provides **counter-evidence / mixed evidence**: systematically charting conservatism, rotational equivariance, and neighbor-graph sparsity (`max_neighbors = 20` vs. unlimited), the authors argue that well-regularized non-equivariant, non-conservative models can still accurately capture many higher-order finite-difference physical properties at $>10\times$ lower latency and $>8\times$ lower memory, while acknowledging that strict energy conservation and unlimited neighbors yield the smoothest PES for sensitive derivative and long-MD workflows. Abstract quote: *"Contrary to recent literature, we find that non-equivariant, non-conservative architectures can accurately model physical properties, including those which require higher-order derivatives of the potential energy surface."*
  - **What was tested:** `Orb-v3` conservative vs. direct and sparse (`20`-neighbor) vs. unlimited-neighbor models across Matbench Discovery, MDR phonon/thermal-conductivity benchmarks, and molecular/materials MD against DFT.
  - **Relevance to us:** Forms the exact architectural backbone of `OrbMol` (trained on `OMol25` for organic and drug-like chemistry), explaining the speed-vs.-smoothness trade-off between `orb-v3-direct` and `orb-v3-conservative` variants.
  - **Proposed fix:** Yes — releases optional conservative (`-∇E`) checkpoints, smoother radial embeddings, unlimited-neighbor graph variants, and `equigrad` differentiable rotational-symmetry regularization.
  - **Citation status:** checked.

- **Open Challenges in Developing Generalizable Large-Scale Machine-Learning Models for Catalyst Discovery** — Adeesh Kolluru, Muhammed Shuaibi, Aini Palizhati, et al. (2022), *ACS Catalysis*, 12(14):8572–8581.
  - **Identifiers:** DOI: `10.1021/acscatal.2c02291` | arXiv: `2206.02005` | URL: https://doi.org/10.1021/acscatal.2c02291
  - **Claim:** Comparing direct-force vs. gradient-based GNNs (`ForceNet`, `SpinConv`, `GemNet-dT`) on large-scale structure relaxations shows fundamental trade-offs where non-conservative direct-force models violate energy conservation along relaxation trajectories and exhibit inconsistencies between force MAE, relaxed structure distances, and local-minimum energies.
  - **What was tested:** `ForceNet`, `SpinConv`, `DimeNet++`, and `GemNet-dT` (direct vs. conservative variants) on Open Catalyst 2020 (`OC20`, 82 small organic/inorganic adsorbates across surfaces) against RPBE DFT relaxations.
  - **Relevance to us:** Gas-to-surface organic adsorbate relaxations demonstrating a general optimization failure mechanism: decoupling force heads from scalar energy heads breaks line-search and local-minimum consistency in large chemical spaces.
  - **Proposed fix:** Discusses energy-conserving gradient formulations and off-equilibrium rattled/MD data augmentation to stabilize local relaxations.
  - **Citation status:** checked.

- **Machine learning of accurate energy-conserving molecular force fields** — Stefan Chmiela, Alexandre Tkatchenko, Huziel E. Sauceda, et al. (2017), *Science Advances*, 3(5):e1603015.
  - **Identifiers:** DOI: `10.1126/sciadv.1603015` | arXiv: `1611.04678` | URL: https://doi.org/10.1126/sciadv.1603015
  - **Claim:** Foundational molecular demonstration that training a non-conservative vector-valued force model on identical samples, descriptors, and kernels introduces qualitative curl artifacts ($\nabla \times \mathbf{F} \neq \mathbf{0}$) and unphysical MD trajectories compared to an explicitly curl-free gradient-domain estimator (`GDML`), which achieves $0.3\text{ kcal/mol}$ energy and $1\text{ kcal mol}^{-1}\text{ Å}^{-1}$ force accuracy from 1,000 AIMD geometries.
  - **What was tested:** Non-conservative kernel force model vs. conservative `GDML` on a 2D synthetic oscillator and AIMD trajectories of gas-phase organic molecules (benzene, toluene, naphthalene, ethanol, uracil, and aspirin) against DFT references.
  - **Relevance to us:** Gas-phase small organic and drug-like molecules (aspirin, uracil, aromatics); first clean controlled proof in molecular MLFFs that non-conservative force regression degrades accuracy and MD stability.
  - **Proposed fix:** Yes — constrains learning to a curl-free Hilbert space of analytically conservative gradient fields (Hessian kernel of scalar potentials).
  - **Citation status:** checked.

## Broken Translational Symmetry and Newton's Third Law ($\sum_i \mathbf{F}_i \neq \mathbf{0}$)

- **MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform** — Yuan Chiang, Tobias Kreiman, Christine Zhang, et al. (2025), *Advances in Neural Information Processing Systems 38 (NeurIPS 2025 Datasets and Benchmarks)*.
  - **Identifiers:** DOI: `null` | arXiv: `2509.20630` | URL: https://arxiv.org/abs/2509.20630
  - **Claim:** Node-wise direct-force foundation models violate Newton's third law ($\sum_i \mathbf{F}_i \neq \mathbf{0}$) as well as energy conservation, producing center-of-mass drifts up to **six orders of magnitude larger** than conservative gradient-based potentials during MD (even under thermostats) and losing conservation rapidly as trajectories move out of distribution (such as in a 1 ns reactive hydrogen combustion MD test where several models fail to finish).
  - **What was tested:** Major pretrained foundation MLIPs (including direct-force `Orb` and `EquiformerV2` alongside conservative `MACE`, `SevenNet`, `MatterSim`, `CHGNet`, and `eSEN`) on homonuclear diatomics, reactive gas-phase $\text{H}_2/\text{O}_2$ combustion MD, $\text{CO}_2$ adsorption in MOFs, and extreme $T/P$ ramps.
  - **Relevance to us:** Gas-phase reactive molecular dynamics and porous organic/MOF host–guest adsorption; uncompensated net forces ($\sum_i \mathbf{F}_i \neq \mathbf{0}$) cause "flying ice cube" linear-momentum drift that steals kinetic energy from internal molecular vibrations in gas-phase and droplet/solvated simulations.
  - **Proposed fix:** Diagnostic benchmark platform (`MLIP Arena`) quantifying curl/energy-conservation drift, force rotational equivariance, center-of-mass drift, and PES smoothness prior to deployment.
  - **Citation status:** checked.

- **Orb: A Fast, Scalable Neural Network Potential** — Mark Neumann, James Gin, Benjamin Rhodes, et al. (2024), *arXiv preprint*.
  - **Identifiers:** DOI: `null` | arXiv: `2410.22570` | URL: https://arxiv.org/abs/2410.22570
  - **Claim:** Because `Orb` uses an unconstrained Graph Network Simulator backbone with a direct per-node force head rather than $-\nabla_{\mathbf{r}} E$, raw network predictions neither sum to zero net linear force nor guarantee zero net torque under rigid rotation, requiring explicit post-hoc net-force and net-torque subtraction (`Section 6.3`) for gas-phase small-molecule (`MD17`) and condensed-phase MD.
  - **What was tested:** `Orb` models evaluated zero-shot and fine-tuned on `MD17` small organic molecules, crystalline materials, Matbench Discovery, and surface adsorption against DFT.
  - **Relevance to us:** Directly evaluates `MD17` organic molecules in the gas phase and highlights why non-conservative node-wise force heads require explicit momentum/torque projection for isolated molecules or nanodroplets.
  - **Proposed fix:** Subtracts mean per-atom net force in periodic/molecular systems and projects out rigid-body net torque for non-periodic molecules, alongside rotational data augmentation.
  - **Citation status:** checked.

## Broken $\text{SO}(3)/\text{O}(3)$ Rotational and Inversion Symmetries

- **Smooth, exact rotational symmetrization for deep learning on point clouds** — Sergey N. Pozdnyakov, Michele Ceriotti (2023), *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, pp. 79469–79501.
  - **Identifiers:** DOI: `10.52202/075280-3478` | arXiv: `2305.19302` | URL: https://arxiv.org/abs/2305.19302
  - **Claim:** Unconstrained point-cloud transformers (such as the base Point Edge Transformer, `PET`) violate exact rotational invariance/equivariance, and naive frame-averaging based on principal axes or nearest-neighbor triplets introduces catastrophic discontinuities whenever eigenvalues cross or neighbor distances swap. Abstract quote: *"These constraints include smoothness and invariance with respect to translations, rotations, and permutations of identical atoms. If these requirements are not rigorously fulfilled, atomistic simulations might lead to absurd outcomes even if the model has excellent accuracy."*
  - **What was tested:** Unsymmetrized vs. exactly symmetrized `PET` on organic molecule benchmarks (`QM9`, `rMD17`) and solids against DFT/CCSD(T) references.
  - **Relevance to us:** Gas-phase organic molecules (`QM9`, `rMD17`); shows that naive coordinate-frame canonicalization creates $C^0$ energy/force jumps during conformational changes when principal moments of inertia become degenerate.
  - **Proposed fix:** Yes — introduces a smooth, weighted ensemble over local neighbor-pair coordinate systems with smooth radial/collinearity switching so exact $\text{SO}(3)$ equivariance is recovered *a posteriori* without discontinuities.
  - **Citation status:** checked.

- **Probing the effects of broken symmetries in machine learning** — Marcel F. Langer, Sergey N. Pozdnyakov, Michele Ceriotti (2024), *Machine Learning: Science and Technology*, 5(4):04LT01.
  - **Identifiers:** DOI: `10.1088/2632-2153/ad86a0` | arXiv: `2406.17747` | URL: https://doi.org/10.1088/2632-2153/ad86a0
  - **Claim:** Key **counter-evidence / mixed evidence**: testing a conservative `PET` model that learns $\text{SO}(3)$ rotational invariance only approximately via data augmentation shows noticeable rotational-symmetry artifacts (non-zero net torque / angular-momentum drift and orientation-dependent energy ripples) in extrapolative gas-phase water clusters, yet **negligible consequences** on structural, thermodynamic, and transport observables in bulk liquid and solid water. Abstract quote: *"We focus specifically on physical observables that are likely to be affected -- directly or indirectly -- by symmetry breaking, finding negligible consequences when the model is used in an interpolative, bulk, regime. Even for extrapolative gas-phase predictions, the model remains very stable, even though symmetry artifacts are noticeable."*
  - **What was tested:** Unconstrained conservative `PET` vs. rotationally symmetrized `PET` across gas-phase water clusters, bulk liquid water, and ice polymorphs against DFT references.
  - **Relevance to us:** Directly tests gas-phase, liquid-phase, and solid-phase water; demonstrates that while conservative learned-symmetry models are surprisingly safe for bulk explicit-solvent MD, gas-phase cluster/conformer energetics and angular momentum still exhibit measurable rotational jitter.
  - **Proposed fix:** Inference-time rotational grid averaging (or exact `PET` symmetrization) systematically suppresses residual symmetry-breaking errors.
  - **Citation status:** checked.

- **The Importance of Being Scalable: Improving the Speed and Accuracy of Neural Network Interatomic Potentials Across Chemical Domains** — Eric Qu, Aditi S. Krishnapriyan (2024), *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, pp. 139030–139053.
  - **Identifiers:** DOI: `10.52202/079017-4412` | arXiv: `2410.24169` | URL: https://arxiv.org/abs/2410.24169
  - **Claim:** Provides **counter-evidence** on strict equivariance scaling (with caveats noted in peer review and subsequent smoothness benchmarks): argues that hard-coded high-order Clebsch–Gordan tensor products bottleneck scalability, introducing `EScAIP` (which feeds unit edge vectors into standard multi-head neighbor attention with rotational data augmentation) to achieve $\ge 10\times$ faster inference and $5\times$ lower memory on `SPICE` molecules, `OC20/22`, and `MPTrj`, though at the cost of relinquishing exact architectural rotational equivariance and underperforming equivariant baselines on data-scarce `MD22` biomolecules.
  - **What was tested:** `EScAIP` vs. equivariant GNNs (`EquiformerV2`, `MACE`, `NequIP`) on `SPICE` drug-like molecules, `MD22` supramolecules/biomolecules, `OC20/OC22`, and `MPTrj`.
  - **Relevance to us:** Directly evaluated on `SPICE` drug-like molecules and `MD22` biomolecular fragments in the gas/cluster phase.
  - **Proposed fix:** Uses 3D rotational data augmentation during training to approximate $\text{SO}(3)$ equivariance in scalable attention layers.
  - **Citation status:** checked.

- **Learning Inter-Atomic Potentials without Explicit Equivariance** — Ahmed A. Elhag, Arun Raja, Alex Morehead, et al. (2025), *arXiv preprint*.
  - **Identifiers:** DOI: `null` | arXiv: `2510.00027` | URL: https://arxiv.org/abs/2510.00027
  - **Claim:** In non-equivariant Transformer potentials trained on `OMol25`, energy and force accuracy are directly bottlenecked by residual latent $\text{SO}(3)$ equivariance error: energy error scales nearly linearly with equivariance error, while force accuracy exhibits a two-regime threshold that only improves sharply once latent equivariance error is tightly suppressed beyond naive rotational data augmentation.
  - **What was tested:** `TransIP` (with learned latent $\text{SO}(3)$ transformations) vs. standard data-augmented non-equivariant Transformers and equivariant baselines on `OMol25` (`4M` training split and `2.76M` out-of-distribution `Val-Comp` split covering small organics, biomolecules, electrolytes, and reactivity, plus 100 ps NVE MD on 10 OOD molecules).
  - **Relevance to us:** Directly trained and tested on `OMol25` drug-like molecules, biomolecular fragments, ions/electrolytes, and reactive organic species in gas/cluster phases.
  - **Proposed fix:** Yes — introduces a learned latent $\text{SO}(3)$ group-action loss in embedding space (`TransIP`), cutting equivariance error and improving accuracy by $40\text{–}60\%$ over standard rotational data augmentation.
  - **Citation status:** checked.

- **How simple can you go? An off-the-shelf transformer approach to molecular dynamics** — Max Eissler, Tim Korjakow, Stefan Ganscha, et al. (2026), *The Journal of Chemical Physics*, 164(9).
  - **Identifiers:** DOI: `10.1063/5.0295035` | arXiv: `2503.01431` | URL: https://doi.org/10.1063/5.0295035
  - **Claim:** **Mixed evidence**: pretraining a minimally modified Edge Transformer (`MD-ET`) with neither built-in rotational equivariance nor energy conservation on $\sim 30 \times 10^6$ `QCML` molecular structures yields competitive NVT observables and approximate NVE stability on small molecules, **but retains systematic rotational biases and suffers runaway total-energy increases in NVE MD on larger molecular structures**. Abstract quote: *"While our model exhibits runaway energy increases on larger structures, we show approximately energy-conserving NVE simulations for a range of small structures."*
  - **What was tested:** `MD-ET` pretrained on `QCML` (~30M structures) and fine-tuned/evaluated on `MD17`, `MD17@CCSD(T)`, and larger flexible organic molecules (`Ko2020`) against DFT and CCSD(T) references.
  - **Relevance to us:** Gas-phase organic molecules; directly shows that unconstrained, non-conservative transformers that look stable on tiny `MD17` benchmarks (<25 atoms) suffer runaway heating as organic molecule size increases.
  - **Proposed fix:** Applies post-hoc net-force and net-torque removal plus inference-time frame-averaging to mitigate translational and rotational drift, though large-molecule NVE runaway remains a limitation of non-conservative prediction.
  - **Citation status:** checked.

- **Pushing the limits of unconstrained machine-learned interatomic potentials** — Filippo Bigi, Paolo Pegolo, Arslan Mazitov, et al. (2026), *arXiv preprint*.
  - **Identifiers:** DOI: `null` | arXiv: `2601.16195` | URL: https://arxiv.org/abs/2601.16195
  - **Claim:** **Mixed / counter-evidence**: analyzes which physical symmetries can be learned from data (translations, permutations, proper rotations, parity/inversions, and energy conservation), showing that omitting inversion augmentation or pseudotensors yields $\text{SE}(3)$- rather than $\text{E}(3)$-invariant potentials (breaking mirror-image parity, e.g., between chiral enantiomers) and that unconstrained `UPET` models slightly distort high-symmetry minima during geometry optimization, while direct-force heads yield asymmetric force Jacobians ($\partial F_{i\alpha}/\partial r_{j\beta} \neq \partial F_{j\beta}/\partial r_{i\alpha}$). Nevertheless, when conservative forces (`-∇E`) are retained and trained at scale with rotational + inversion augmentation, unconstrained models match state-of-the-art equivariant accuracy at much higher inference speed.
  - **What was tested:** Unconstrained `UPET` (`PET-OMat`, `PET-OAM`, `PET-SPICE`, `PET-OMAD`) across `SPICE` organic molecules, `Open Molecules`, `MADBench`, and `Matbench Discovery` against DFT references.
  - **Relevance to us:** Directly evaluates `SPICE` and Open Molecules organic benchmarks; highlights both chiral/inversion ($\text{E}(3)$ vs. $\text{SE}(3)$) parity requirements and asymmetric Hessian defects of direct-force heads.
  - **Proposed fix:** Yes — enforces conservative autograd forces, two-fold inversion augmentation, and optional inference-time rotational/inversion averaging (`rotational_average_order`) for tight geometry optimizations and vibrational calculations.
  - **Citation status:** checked.

## Neighbor-List (`max_neighbors`), Cutoff, Grid, and Activation Discontinuities

- **Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction** — Xiang Fu, Brandon M. Wood, Luis Barroso-Luque, et al. (2025), *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, PMLR 267:17875–17893.
  - **Identifiers:** DOI: `null` | arXiv: `2502.12147` | URL: https://arxiv.org/abs/2502.12147
  - **Claim:** Static test-set energy/force MAEs fail to predict downstream simulation quality whenever an MLIP violates NVE energy conservation, and four common architectural shortcuts cause orders-of-magnitude higher NVE energy drift and corrupted vibrational thermodynamics: **(1) direct-force heads**, **(2) spherical-grid representation discretization** (such as `S2Activation` in `EquiformerV2`/`eSCN`, which breaks continuous $\text{SO}(3)$ smoothness and degrades vibrational entropy and heat capacity), **(3) capping `max_neighbors`** (which abruptly drops/adds edges inside the cutoff), and **(4) omitting smooth polynomial cutoff envelopes**. Abstract quote: *"In this paper, we propose testing MLIPs on their practical ability to conserve energy during molecular dynamic simulations. If passed, improved correlations are found between test errors and their performance on physical property prediction tasks."*
  - **What was tested:** `eSEN` ablations alongside `EquiformerV2`, `eSCN`, and `MACE` evaluated on NVE energy conservation for `MD22` large organic/biomolecular systems and `TM23`, plus `SPICE-MACE-OFF` organic molecules, `Matbench Discovery`, and `MDR Phonon` against DFT.
  - **Relevance to us:** Directly tests `MD22` biomolecules/supramolecules and `SPICE-MACE-OFF` drug-like organic chemistry, and provides the exact `eSEN` architecture powering `OMol25` and `UMA`.
  - **Proposed fix:** Yes — introduces `eSEN`, combining strictly conservative forces (`-∇E`), continuous equivariant gated nonlinearities (eliminating spherical grid discretization), full radius neighbor lists (no `max_neighbors` cap), and polynomial cutoff envelopes.
  - **Citation status:** checked.

- **From Evaluation to Design: Using Potential Energy Surface Smoothness Metrics to Guide Machine Learning Interatomic Potential Architectures** — Ryan Liu, Eric Qu, Tobias Kreiman, et al. (2026), *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*.
  - **Identifiers:** DOI: `null` | arXiv: `2602.04861` | URL: https://arxiv.org/abs/2602.04861
  - **Claim:** Standard $k$-nearest-neighbor (`max_neighbors`) graph construction, sharp radial smearing, and unsmoothed attention/activation choices introduce step discontinuities, artificial local minima, and erratic force spikes along bond deformations that standard test-set force MAEs completely miss, causing downstream MD instabilities. Abstract quote: *"This efficient benchmark probes the PES via controlled bond deformations and detects non-smoothness, including discontinuities, artificial minima, and spurious forces, both near and far from equilibrium."*
  - **What was tested:** Multiple MLIP backbones and `MinDScAIP` architectural ablations evaluated on the new Bond Smoothness Characterization Test (`BSCT-SPICE`: 485 organic/drug-like molecules from the `SPICE` test set scanned across 100 steps from $0.5\times$ to $2.0\times$ covalent radii for $\text{C–C, C–N, C–O, C–P, C–S, N–N, N–O, N–P, O–P}$ bonds at $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$), `SPICE MACE-OFF`, NVE MD stability, and `MPTrj`.
  - **Relevance to us:** Built directly on 485 `SPICE` drug-like organic molecules spanning key medicinal chemistry heteroatom bonds ($\text{P, S, N, O}$); shows how `max_neighbors` rank-swapping creates spurious PES kinks during conformational or reactive bond stretching.
  - **Proposed fix:** Yes — introduces the Force Smoothness Deviation (`FSD`) metric (~40 min on 1 GPU vs. ~40 h of MD) and a Differentiable $k$-NN (`Diff-kNN`) soft-ranking algorithm combined with a smooth radius cutoff to eliminate neighbor-swapping discontinuities.
  - **Citation status:** checked.

- **Smooth Dynamic Cutoffs for Machine Learning Interatomic Potentials** — Kevin Han, Haolin Cong, Bowen Deng, et al. (2026), *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*.
  - **Identifiers:** DOI: `null` | arXiv: `2601.21147` | URL: https://arxiv.org/abs/2601.21147
  - **Claim:** Truncating atom graphs to a fixed neighbor count (`max_neighbors`) via naive hard $k$-NN cutoffs destroys higher-order PES differentiability and destabilizes long-timescale MD, which previously forced conservative MLIPs (`MACE`, `NequIP`, `TensorNet`) to retain dense fixed-radius neighbor lists with high memory and latency overhead. Abstract quote: *"For the first time, we introduce a dynamic cutoff formulation that still leads to stable, long timescale molecular dynamics simulation."*
  - **What was tested:** `MACE`, `NequIP`, `Orb-v3`, and `TensorNet` with fixed radius cutoffs vs. smooth dynamic cutoffs across both molecular and materials datasets and long-timescale MD simulations.
  - **Relevance to us:** Directly implements smooth neighbor-sparsity in `TensorNet` and `MACE` on molecular datasets, relevant to crowded condensed-phase liquids and solvated protein–ligand boxes where fixed $5\text{–}6\text{ Å}$ cutoffs create memory bottlenecks.
  - **Proposed fix:** Yes — formulates a higher-order differentiable per-atom dynamic cutoff radius that smoothly adapts to local density to cap neighbor counts, cutting GPU memory up to $2.26\times$ and inference time up to $2.04\times$ while preserving NVE/MD stability.
  - **Citation status:** checked.

- **Directional Message Passing for Molecular Graphs** — Johannes Gasteiger, Janek Groß, Stephan Günnemann (2020), *International Conference on Learning Representations (ICLR 2020)*.
  - **Identifiers:** DOI: `null` | arXiv: `2003.03123` | URL: https://arxiv.org/abs/2003.03123
  - **Claim:** Standard step-function or cosine radial cutoffs applied to radial/spherical Bessel basis functions are not twice continuously differentiable ($C^2$) at the cutoff distance $c$, causing discontinuities in forces or second derivatives (Hessians) whenever interatomic distances cross $c$.
  - **What was tested:** `DimeNet` evaluated on `QM9` organic molecules and `MD17` molecular dynamics trajectories against DFT references.
  - **Relevance to us:** Gas-phase organic molecules (`QM9`, `MD17`); established the standard smoothness requirement needed for stable quasi-Newton geometry optimization and vibrational Hessian calculations in modern GNN potentials.
  - **Proposed fix:** Yes — introduces the polynomial envelope function $u(d) = 1 - \frac{(p+1)(p+2)}{2}d^p + p(p+2)d^{p+1} - \frac{p(p+1)}{2}d^{p+2}$ alongside smooth `Swish` (`SiLU`) activations so energies, forces, and Hessians vanish continuously at the cutoff.
  - **Citation status:** checked.

- **SchNet: A continuous-filter convolutional neural network for modeling quantum interactions** — Kristof T. Schütt, Pieter-Jan Kindermans, Huziel E. Sauceda, et al. (2017), *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*, pp. 992–1002.
  - **Identifiers:** DOI: `null` | arXiv: `1706.08566` | URL: https://arxiv.org/abs/1706.08566
  - **Claim:** Foundational deep-learning NNP paper showing that discretizing 3D atomic coordinates onto voxel grids breaks rotational/smoothness continuity, while standard piecewise-linear `ReLU` activations have discontinuous first derivatives that produce step-function kinks in predicted forces ($-\nabla E$). Abstract quote: *"While convolutional neural networks have proven to be the first choice for images, audio and video data, the atoms in molecules are not restricted to a grid. Instead, their precise locations contain essential physical information, that would get lost if discretized."*
  - **What was tested:** `SchNet` tested on `QM9`, `MD17` small organic molecules, and $\text{C}_7\text{O}_2\text{H}_{10}$ constitutional isomers against DFT references.
  - **Relevance to us:** Gas-phase small organic molecules; established continuous radial filters and smooth `shifted softplus` activations ($\ln(0.5 e^x + 0.5)$) as prerequisites for differentiable molecular PESs.
  - **Proposed fix:** Yes — continuous-filter convolutional layers operating on exact interatomic distances paired with infinitely differentiable `shifted softplus` activations.
  - **Citation status:** checked.

## Floating-Point Precision (`float32`, `TF32`, `BF16`) Roughness and Optimization Floors

- **Numerical Accuracy Matters: Applications of Machine Learned Potential Energy Surfaces** — Silvan Käser, Markus Meuwly (2024), *The Journal of Physical Chemistry Letters*, 15(12):3419–3424.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.3c03405` | arXiv: `2311.17398` | URL: https://doi.org/10.1021/acs.jpclett.3c03405
  - **Claim:** **Mixed evidence**: standard 32-bit single-precision (`float32`) evaluation introduces severe microscopic roughness in neural-network PESs that causes finite-difference Hessians at small step sizes ($\Delta \le 0.001\text{ Å}$) and 3rd/4th-order derivatives to break down completely, corrupting anharmonic vibrational frequencies and proton-transfer tunneling splittings; however, `float32` remains sufficient for standard first-derivative MD trajectories. Abstract quote: *"Increasing the numerical accuracy to double-precision gives a smooth PES with higher-order derivatives that are numerically stable and yield meaningful anharmonic frequencies and tunneling splitting as is demonstrated for H2CO and malonaldehyde. For molecular dynamics simulations, which only require first-order derivatives, single-precision arithmetics appears to be sufficient, though."*
  - **What was tested:** Single-precision (`float32`) vs. double-precision (`float64`) `PhysNet` models on gas-phase formaldehyde ($\text{H}_2\text{CO}$) and malonaldehyde intramolecular proton-transfer tunneling against CCSD(T)-level reference data and experiment.
  - **Relevance to us:** Directly tests organic carbonyl and intramolecular H-bond proton-transfer molecules in the gas phase, explaining why `MACE-OFF` defaults to `float64` for geometry optimization and vibrational/Hessian workflows while allowing `float32` for MD.
  - **Proposed fix:** Yes — train or cast/evaluate the NNP in 64-bit double precision (`float64`) whenever computing tight stationary points, Hessians, anharmonic spectra, or tunneling splittings.
  - **Citation status:** checked.

- **Which Optimizer Should You Use With NNPs?** *(Blog)* — Ari Wagen, Corin Wagen (2025), *Rowan Scientific Blog* (September 4, 2025).
  - **Identifiers:** DOI: `null` | arXiv: `null` | URL: https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps
  - **Claim:** Despite matching `UMA` and `eSEN` on single-point `OMol25` energy benchmarks, `OrbMol` (`Orb-v3` architecture trained on `OMol25`, whose default `"float32-high"` mode uses reduced-mantissa `TF32` matrix multiplications) failed to converge optimizations on 25 drug-like molecules within 250 steps at `fmax = 0.01 eV/Å` using Cartesian `Sella`, and quasi-Newton optimizers generally struggled more on noisy/non-conservative NNP surfaces. Key quote: *"OrbMol matches the performance of the UMA and eSEN models trained on OMol25 for single-point-energy-derived tasks, but it failed to complete optimizations of 25 drug-like molecules using the Sella optimizer with 0.01 eV/Å fmax and max. 250 steps."*
  - **What was tested:** Four NNPs (`OrbMol`, `OMol25 eSEN Conserving Small`, `AIMNet2`, and `Egret-1`) plus `GFN2-xTB` control paired with four geometry optimizers (`Sella` Cartesian and internal, `geomeTRIC` Cartesian and TRIC, ASE `FIRE`, and ASE `L-BFGS`) across 25 drug-like organic molecules, checking convergence rates and residual imaginary frequencies.
  - **Relevance to us:** Directly tests 25 drug-like molecules (including clinical drugs like brexpiprazole) in gas-phase geometry optimization and vibrational-minima verification.
  - **Proposed fix:** Yes — switching `OrbMol` from default `"float32-high"` (`TF32`) to `"float32-highest"` (true IEEE `FP32`) with `L-BFGS` (up to 500 steps) converged all 25 drug-like molecules, and using internal coordinates in `Sella` or ASE `L-BFGS` maximized convergence to true minima across NNPs (corroborating Bigi et al.'s independent finding on `QM9` that `Orb`'s default matrix-multiplication precision setting degraded strict optimization convergence).
  - **Citation status:** checked.

- **Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations** — Peter Eastman, Evan Pretti, Thomas E. Markland (2026), *Journal of Chemical Theory and Computation*, 22(12):6108–6117.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00130` | arXiv: `2601.16331` | URL: https://doi.org/10.1021/acs.jctc.6c00130
  - **Claim:** **Mixed evidence**: benchmarking 15 pretrained molecular and universal MLIPs across `SPICE`, periodic water boxes (2–6 nm), and a 400 K solvated organic molecule (`WP0` in 212 waters, 686 atoms) shows that all 15 models survive short 100 ps solvated stability screening when run in full `float32`/`float64`, **but explicitly warns that GPU `TF32` mode must be avoided because reduced-precision tensor-core arithmetic is insufficiently accurate for molecular simulation applications**. Quote: *"We avoided the use of low precision modes such as TF32, because it is insufficiently accurate for many applications."*
  - **What was tested:** 15 pretrained MLIPs (including `UMA-s/m-1.1`, `Orb-v3-omol`, `eSEN`, `MACE-OFF`, `AIMNet2`, `ANI-2x`, `FeNNix-Bio1`, etc.) on the `SPICE` test set, liquid water boxes, and solvated drug-like molecule MD.
  - **Relevance to us:** Gas-phase drug-like molecules/dimers (`SPICE`), bulk liquid water, and explicit-water solvated organic molecule MD.
  - **Proposed fix:** Explicitly disable PyTorch/CUDA `TF32` matmul modes in molecular simulation engines so GPU inference runs in true IEEE `FP32` or `FP64`.
  - **Citation status:** checked.

- **Unlocking Tensor Core Performance for Machine Learning Interatomic Potentials** *(Blog)* — Anoushka Bhutani, Atul Thakur, Erica Tsai, et al. (2026), *NVIDIA Technical Blog* (October 29, 2026).
  - **Identifiers:** DOI: `null` | arXiv: `null` | URL: https://developer.nvidia.com/blog/unlocking-tensor-core-performance-for-machine-learning-interatomic-potentials/
  - **Claim:** Evaluating the `PET` interatomic potential on GPUs demonstrates that standard single-pass `TF32` tensor-core arithmetic roughens the potential energy surface, introduces systematic total-energy drift in NVE MD of a 192-atom liquid water box, and **causes structural relaxation of a 539-atom slab to stall and fail to reach force convergence even after 1,000 optimization steps** (whereas `FP32` converges in ~220 steps). Quote: *"In a separate NVE simulation of a 192-atom water box, FP32 and TF32x3 showed comparable bounded energy fluctuations, while one-pass TF32 showed a larger systematic drift."*
  - **What was tested:** Point Edge Transformer (`PET`) evaluated under IEEE `FP32`, one-pass `TF32`, three-pass `TF32x3` (Ampere A100), and nine-pass `BF16x9` (Blackwell B300) on a 192-atom liquid water box (NVE MD), a 539-atom alloy slab (structural relaxation), and 17,280-atom supercells.
  - **Relevance to us:** Directly tests condensed-phase liquid water NVE energy conservation and tight force-tolerance geometry relaxation, showing how silent tensor-core `TF32` defaults break both energy conservation and optimizer convergence.
  - **Proposed fix:** Yes — multi-pass Ozaki-scheme tensor-core FP32 emulation (`TF32x3` in NVIDIA ALCHEMI and `BF16x9` via `CUBLAS_EMULATE_SINGLE_PRECISION=1` in cuBLAS), which delivers $1.5\text{–}1.7\times$ end-to-end MD speedups with errors below the model's own GPU non-determinism floor and full `FP32` relaxation convergence in 218–222 steps.
  - **Citation status:** checked.

- **FACTO: fast atom-centered tensor operator for accurate and efficient foundational machine-learned interatomic potentials** — Siyuan Liu, Chang Han, Sheng Gong, et al. (2026), *arXiv preprint*.
  - **Identifiers:** DOI: `null` | arXiv: `2611.03276` | URL: https://arxiv.org/abs/2611.03276
  - **Claim:** Running 500 ps microcanonical (NVE) trajectories with a conservative equivariant foundation potential (`FACTO-OAM-M`) under native `TF32` tensor-core arithmetic inflates detrended RMS total-energy fluctuations **$7.4\times$** ($31.74\text{ }\mu\text{eV/atom}$ for `TF32` vs. $4.276\text{ }\mu\text{eV/atom}$ for strict `FP32`) and increases mean absolute energy drift **$15\times$** ($0.1727$ vs. $0.01151\text{ }\mu\text{eV/atom/ps}$).
  - **What was tested:** `FACTO` checkpoints under strict `FP32`, `TF32`, and three-split `BF16x3` tensor-core emulation on 500 ps NVE trajectories (64-atom Si), `MLIP Arena` (including reactive $\text{H}_2/\text{O}_2$ combustion), `Matbench Discovery`, and `MatCalc`.
  - **Relevance to us:** Although the NVE precision ablation uses a crystalline silicon cell (plus reactive gas combustion in `MLIP Arena`), the numerical mechanism—10-bit `TF32` mantissa truncation inside dense equivariant channel mixing and neighbor reductions—applies identically to molecular equivariant GNNs on GPUs.
  - **Proposed fix:** Yes — combines custom register-accumulated neighbor reductions with three-product `BF16x3` tensor-core `FP32` emulation, recovering strict `FP32` NVE conservation ($4.141\text{ }\mu\text{eV/atom}$ RMS fluctuation) at $1.44\times$ faster inference.
  - **Citation status:** checked.

## Not found

- **Detailed-balance violations in Metropolized Hybrid Monte Carlo (HMC) and multi-state free-energy reweighting (BAR/MBAR) caused by GPU scatter-add (`atomicAdd`) non-determinism:** While Kosmala et al. (2026) point out that HMC cannot use non-conservative draft potentials because its Metropolis–Hastings step requires an explicit conservative Hamiltonian, and Bhutani et al. (2026) explicitly note the baseline GPU non-determinism floor of `PET` force evaluations, we found **no published study** empirically measuring Metropolis acceptance bias, detailed-balance breakdown, or BAR/MBAR free-energy hysteresis caused specifically by non-deterministic parallel GPU scatter-add rounding or `bf16`/`tf32` jitter in molecular NNP simulations.

```json
[
  {
    "title": "The dark side of the forces: assessing non-conservative force models for atomistic machine learning",
    "authors": [
      "Filippo Bigi",
      "Marcel F. Langer",
      "Michele Ceriotti"
    ],
    "year": 2025,
    "venue": "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267:4384-4414",
    "doi": null,
    "arxiv": "2412.11569",
    "url": "https://arxiv.org/abs/2412.11569",
    "kind": "conference",
    "failure_modes": [
      "non-conservative direct-force prediction",
      "NVE secular heating",
      "NVT thermostat equipartition and diffusivity corruption",
      "geometry optimization stalling",
      "TF32 matrix-multiplication precision loss in optimization"
    ],
    "claim": "Non-conservative direct-force potentials exhibit severe NVE temperature drift, violate species equipartition or damp diffusion up to 5-fold in thermostatted liquid water, and suffer higher L-BFGS geometry optimization failure rates on QM9 molecules and bulk water.",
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
      "non-conservative direct-force curl",
      "force-energy inconsistency",
      "broken rotational and parity symmetries",
      "fine-tuning PES roughness degradation"
    ],
    "claim": "Across 64 pretrained universal MLIPs with comparable held-out DFT errors, 14 reference-free mathematical probes reveal a two-order-of-magnitude gap in physical consistency (from 0.95 for MACE down to 0.01-0.32 for direct-force and unconstrained models like Orb-v2/v3, EquiformerV2, and PET) and catch fine-tuned potentials whose surface smoothness degrades until MD fails.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Speculative Sampling For Faster Molecular Dynamics",
    "authors": [
      "Arthur Kosmala",
      "Stephan Günnemann",
      "Meng Gao",
      "Brandon M. Wood"
    ],
    "year": 2026,
    "venue": "Proceedings of the 43rd International Conference on Machine Learning (ICML 2026), PMLR 306",
    "doi": null,
    "arxiv": "2606.02455",
    "url": "https://arxiv.org/abs/2606.02455",
    "kind": "conference",
    "failure_modes": [
      "non-conservative heating in bulk water",
      "incompatibility of non-conservative potentials with HMC acceptance"
    ],
    "claim": "Non-conservative direct-force models cause unphysical heating in bulk water MD and cannot be used directly in Hamiltonian Monte Carlo, motivating Langevin Speculative Dynamics to verify fast non-conservative draft steps against a conservative target potential.",
    "evidence": "failure",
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
      "Kareem Abdelmaqsoud",
      "Vahe Gharakhanyan",
      "John R. Kitchin",
      "Daniel S. Levine",
      "Kyle Michel",
      "Anuroop Sriram",
      "Taco Cohen",
      "Abhishek Das",
      "Ammar Rizvi",
      "Sushree Jagriti Sahoo",
      "Zachary W. Ulissi",
      "C. Lawrence Zitnick"
    ],
    "year": 2025,
    "venue": "Advances in Neural Information Processing Systems 38 (NeurIPS 2025)",
    "doi": null,
    "arxiv": "2506.23971",
    "url": "https://arxiv.org/abs/2506.23971",
    "kind": "conference",
    "failure_modes": [
      "non-conservative direct-force pretraining vs conservative inference trade-off"
    ],
    "claim": "To avoid the lack of energy conservation in direct-force models while mitigating autograd training cost across 500 million structures, UMA removes its direct-force pretraining head in stage two and fine-tunes conservative forces and stresses via automatic differentiation.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Orb-v3: atomistic simulation at scale",
    "authors": [
      "Benjamin Rhodes",
      "Sander Vandenhaute",
      "Vaidotas Šimkus",
      "James Gin",
      "Jonathan Godwin",
      "Tim Duignan",
      "Mark Neumann"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.06231",
    "url": "https://arxiv.org/abs/2504.06231",
    "kind": "preprint",
    "failure_modes": [
      "non-conservative direct-force prediction",
      "approximate rotational equivariance",
      "max_neighbors graph sparsity vs smoothness trade-off"
    ],
    "claim": "Orb-v3 reports counter-evidence that regularized non-equivariant, non-conservative sparse-graph models can still accurately predict many higher-order physical properties at >10x lower latency, while releasing conservative unlimited-neighbor variants for strict energy conservation and maximal PES smoothness.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Open Challenges in Developing Generalizable Large-Scale Machine-Learning Models for Catalyst Discovery",
    "authors": [
      "Adeesh Kolluru",
      "Muhammed Shuaibi",
      "Aini Palizhati",
      "Nima Shoghi",
      "Abhishek Das",
      "Brandon M. Wood",
      "C. Lawrence Zitnick",
      "John R. Kitchin",
      "Zachary W. Ulissi"
    ],
    "year": 2022,
    "venue": "ACS Catalysis",
    "doi": "10.1021/acscatal.2c02291",
    "arxiv": "2206.02005",
    "url": "https://doi.org/10.1021/acscatal.2c02291",
    "kind": "journal",
    "failure_modes": [
      "non-conservative direct-force relaxation inconsistency"
    ],
    "claim": "Comparing direct-force and gradient-derived GNN potentials on OC20 adsorbate relaxations reveals energy-conservation violations and mismatches between force errors, relaxed geometries, and local-minimum energies.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Machine learning of accurate energy-conserving molecular force fields",
    "authors": [
      "Stefan Chmiela",
      "Alexandre Tkatchenko",
      "Huziel E. Sauceda",
      "Igor Poltavsky",
      "Kristof T. Schütt",
      "Klaus-Robert Müller"
    ],
    "year": 2017,
    "venue": "Science Advances",
    "doi": "10.1126/sciadv.1603015",
    "arxiv": "1611.04678",
    "url": "https://doi.org/10.1126/sciadv.1603015",
    "kind": "journal",
    "failure_modes": [
      "non-conservative force prediction curl artifacts"
    ],
    "claim": "Training a non-conservative force model alongside curl-free GDML on identical samples and descriptors directly introduces unphysical curl errors and unstable molecular dynamics across small organic molecules.",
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
      "Elizabeth Jin Weaver",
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
    "venue": "Advances in Neural Information Processing Systems 38 (NeurIPS 2025 Datasets and Benchmarks)",
    "doi": null,
    "arxiv": "2509.20630",
    "url": "https://arxiv.org/abs/2509.20630",
    "kind": "conference",
    "failure_modes": [
      "broken Newton's third law and center-of-mass drift",
      "non-conservative energy drift under distribution shift",
      "broken force rotational equivariance"
    ],
    "claim": "Direct-force foundation models exhibit center-of-mass drifts up to six orders of magnitude larger than conservative gradient-based models during MD and suffer worsening energy-conservation violations as trajectories move out of distribution.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Orb: A Fast, Scalable Neural Network Potential",
    "authors": [
      "Mark Neumann",
      "James Gin",
      "Benjamin Rhodes",
      "Steven Bennett",
      "Zhiyi Li",
      "Hitarth Choubisa",
      "Arthur Hussey",
      "Jonathan Godwin"
    ],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2410.22570",
    "url": "https://arxiv.org/abs/2410.22570",
    "kind": "preprint",
    "failure_modes": [
      "non-zero net force and net torque in unconstrained direct-force heads",
      "approximate rotational equivariance"
    ],
    "claim": "Because Orb predicts per-atom forces directly from an unconstrained GNN without energy differentiation, raw predictions do not conserve linear or angular momentum and require explicit net-force and net-torque removal for molecular dynamics.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Smooth, exact rotational symmetrization for deep learning on point clouds",
    "authors": [
      "Sergey N. Pozdnyakov",
      "Michele Ceriotti"
    ],
    "year": 2023,
    "venue": "Advances in Neural Information Processing Systems 36 (NeurIPS 2023)",
    "doi": "10.52202/075280-3478",
    "arxiv": "2305.19302",
    "url": "https://arxiv.org/abs/2305.19302",
    "kind": "conference",
    "failure_modes": [
      "broken SO(3) rotational equivariance",
      "coordinate-frame canonicalization discontinuities"
    ],
    "claim": "Unconstrained point-cloud architectures break rotational invariance while naive frame-averaging introduces sharp PES discontinuities when neighbor distances or principal axes cross, requiring a smoothly weighted local-frame ensemble for exact, smooth SO(3) equivariance.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Probing the effects of broken symmetries in machine learning",
    "authors": [
      "Marcel F. Langer",
      "Sergey N. Pozdnyakov",
      "Michele Ceriotti"
    ],
    "year": 2024,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ad86a0",
    "arxiv": "2406.17747",
    "url": "https://doi.org/10.1088/2632-2153/ad86a0",
    "kind": "journal",
    "failure_modes": [
      "approximate SO(3) rotational invariance",
      "gas-phase rotational jitter and torque artifacts"
    ],
    "claim": "A conservative potential that learns rotational symmetry only approximately via data augmentation exhibits noticeable symmetry-breaking artifacts in extrapolative gas-phase water clusters but has negligible impact on bulk liquid and solid water observables.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "The Importance of Being Scalable: Improving the Speed and Accuracy of Neural Network Interatomic Potentials Across Chemical Domains",
    "authors": [
      "Eric Qu",
      "Aditi S. Krishnapriyan"
    ],
    "year": 2024,
    "venue": "Advances in Neural Information Processing Systems 37 (NeurIPS 2024)",
    "doi": "10.52202/079017-4412",
    "arxiv": "2410.24169",
    "url": "https://arxiv.org/abs/2410.24169",
    "kind": "conference",
    "failure_modes": [
      "approximate rotational equivariance via data augmentation"
    ],
    "claim": "Replacing strict equivariant tensor products with rotationally augmented neighbor multi-head attention in EScAIP yields >=10x faster inference and strong SPICE accuracy, though sacrificing exact architectural equivariance and trailing equivariant models on data-limited MD22 biomolecules.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Learning Inter-Atomic Potentials without Explicit Equivariance",
    "authors": [
      "Ahmed A. Elhag",
      "Arun Raja",
      "Alex Morehead",
      "Samuel M. Blau",
      "Hongtao Zhao",
      "Christian Tyrchan",
      "Eva Nittinger",
      "Garrett M. Morris",
      "Michael M. Bronstein"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2510.00027",
    "url": "https://arxiv.org/abs/2510.00027",
    "kind": "preprint",
    "failure_modes": [
      "residual SO(3) equivariance error limiting force and energy accuracy"
    ],
    "claim": "On OMol25 organic, biomolecular, and electrolyte systems, non-equivariant Transformer energy and force errors are directly bottlenecked by residual rotational equivariance error unless latent group-action regularization tightens symmetry beyond standard data augmentation.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "How simple can you go? An off-the-shelf transformer approach to molecular dynamics",
    "authors": [
      "Max Eissler",
      "Tim Korjakow",
      "Stefan Ganscha",
      "Oliver T. Unke",
      "Klaus-Robert Müller",
      "Stefan Gugler"
    ],
    "year": 2026,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0295035",
    "arxiv": "2503.01431",
    "url": "https://doi.org/10.1063/5.0295035",
    "kind": "journal",
    "failure_modes": [
      "runaway NVE heating on larger molecules",
      "systematic rotational equivariance biases",
      "non-zero net force and torque"
    ],
    "claim": "An off-the-shelf Edge Transformer pretrained on 30 million QCML molecular structures without built-in equivariance or energy conservation achieves stable NVT and short NVE runs on small MD17 molecules (with net-force/torque removal) but retains systematic symmetry biases and suffers runaway NVE energy increases on larger molecules.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Pushing the limits of unconstrained machine-learned interatomic potentials",
    "authors": [
      "Filippo Bigi",
      "Paolo Pegolo",
      "Arslan Mazitov",
      "Jonathan Schmidt",
      "Michele Ceriotti"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.16195",
    "url": "https://arxiv.org/abs/2601.16195",
    "kind": "preprint",
    "failure_modes": [
      "broken inversion/parity symmetry (SE(3) vs E(3))",
      "slight symmetry distortion at relaxed minima",
      "asymmetric force Jacobians in direct-force models"
    ],
    "claim": "Unconstrained potentials slightly break point-group and inversion symmetries unless augmented and symmetrized at inference—while direct-force heads yield asymmetric Hessians—yet large-scale conservative unconstrained models match equivariant accuracy on SPICE and materials benchmarks.",
    "evidence": "mixed",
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
    "venue": "Proceedings of the 42nd International Conference on Machine Learning (ICML 2025), PMLR 267:17875-17893",
    "doi": null,
    "arxiv": "2502.12147",
    "url": "https://arxiv.org/abs/2502.12147",
    "kind": "conference",
    "failure_modes": [
      "direct-force NVE energy drift",
      "spherical-grid representation discretization roughness",
      "max_neighbors truncation discontinuities",
      "missing radial cutoff envelope discontinuities"
    ],
    "claim": "Direct-force heads, discretized spherical-grid activations, max_neighbors caps, and missing polynomial cutoff envelopes each degrade NVE energy conservation on MD22 biomolecules and TM23 by orders of magnitude and corrupt downstream vibrational thermodynamics despite low static test MAE.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "From Evaluation to Design: Using Potential Energy Surface Smoothness Metrics to Guide Machine Learning Interatomic Potential Architectures",
    "authors": [
      "Ryan Liu",
      "Eric Qu",
      "Tobias Kreiman",
      "Samuel M. Blau",
      "Aditi S. Krishnapriyan"
    ],
    "year": 2026,
    "venue": "Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)",
    "doi": null,
    "arxiv": "2602.04861",
    "url": "https://arxiv.org/abs/2602.04861",
    "kind": "conference",
    "failure_modes": [
      "k-NN / max_neighbors graph rank-swapping discontinuities",
      "spurious artificial minima and erratic forces along bond scans"
    ],
    "claim": "Probing 485 SPICE organic molecules along bond deformations (BSCT) reveals step discontinuities, artificial minima, and erratic force spikes from standard k-NN neighbor caps and sharp nonlinearities that static force MAEs miss but strongly predict MD instability.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Smooth Dynamic Cutoffs for Machine Learning Interatomic Potentials",
    "authors": [
      "Kevin Han",
      "Haolin Cong",
      "Bowen Deng",
      "Amir Barati Farimani"
    ],
    "year": 2026,
    "venue": "Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)",
    "doi": null,
    "arxiv": "2601.21147",
    "url": "https://arxiv.org/abs/2601.21147",
    "kind": "conference",
    "failure_modes": [
      "hard neighbor-count truncation discontinuities in MD"
    ],
    "claim": "Whereas hard neighbor-count caps break higher-order PES differentiability and destabilize MD, a smooth higher-order differentiable dynamic cutoff in MACE, NequIP, Orb-v3, and TensorNet cuts memory up to 2.26x and runtime up to 2.04x while preserving long-timescale MD stability.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Directional Message Passing for Molecular Graphs",
    "authors": [
      "Johannes Gasteiger",
      "Janek Groß",
      "Stephan Günnemann"
    ],
    "year": 2020,
    "venue": "International Conference on Learning Representations (ICLR 2020)",
    "doi": null,
    "arxiv": "2003.03123",
    "url": "https://arxiv.org/abs/2003.03123",
    "kind": "conference",
    "failure_modes": [
      "lack of C2 continuity at radial cutoff boundaries"
    ],
    "claim": "Step-function cutoffs on radial and spherical basis functions fail twice-continuous differentiability at the cutoff sphere, requiring a polynomial envelope function and smooth Swish activations for continuous forces and second derivatives.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "SchNet: A continuous-filter convolutional neural network for modeling quantum interactions",
    "authors": [
      "Kristof T. Schütt",
      "Pieter-Jan Kindermans",
      "Huziel E. Sauceda",
      "Stefan Chmiela",
      "Alexandre Tkatchenko",
      "Klaus-Robert Müller"
    ],
    "year": 2017,
    "venue": "Advances in Neural Information Processing Systems 30 (NeurIPS 2017)",
    "doi": null,
    "arxiv": "1706.08566",
    "url": "https://arxiv.org/abs/1706.08566",
    "kind": "conference",
    "failure_modes": [
      "spatial grid discretization artifacts",
      "discontinuous forces from piecewise-linear ReLU activations"
    ],
    "claim": "Discretized spatial grids and piecewise-linear ReLU activations destroy rotational invariance and smooth differentiability of molecular potential energy surfaces, motivating continuous-filter convolutions and smooth shifted-softplus nonlinearities.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Numerical Accuracy Matters: Applications of Machine Learned Potential Energy Surfaces",
    "authors": [
      "Silvan Käser",
      "Markus Meuwly"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.3c03405",
    "arxiv": "2311.17398",
    "url": "https://doi.org/10.1021/acs.jpclett.3c03405",
    "kind": "journal",
    "failure_modes": [
      "float32 PES roughness in Hessians and higher-order derivatives"
    ],
    "claim": "Single-precision (float32) arithmetic introduces severe numerical PES roughness in PhysNet that corrupts small-step numerical Hessians, anharmonic vibrational frequencies, and tunneling splittings in formaldehyde and malonaldehyde (requiring float64), though float32 remains sufficient for standard MD.",
    "evidence": "mixed",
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
      "geometry optimization non-convergence under reduced precision (TF32) and non-smooth/direct-force PESs"
    ],
    "claim": "OrbMol failed to complete geometry optimizations on 25 drug-like molecules within 250 steps at 0.01 eV/Å using Cartesian Sella under its default float32-high (TF32) precision, whereas switching to float32-highest with L-BFGS (or internal-coordinate optimizers across NNPs) restored convergence.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations",
    "authors": [
      "Peter Eastman",
      "Evan Pretti",
      "Thomas E. Markland"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00130",
    "arxiv": "2601.16331",
    "url": "https://doi.org/10.1021/acs.jctc.6c00130",
    "kind": "journal",
    "failure_modes": [
      "insufficient numerical accuracy of GPU TF32 mode for molecular simulations"
    ],
    "claim": "Benchmarking 15 pretrained MLIPs across SPICE, water boxes, and solvated organic molecules shows stable short MD runs in full single/double precision while noting that low-precision GPU modes such as TF32 must be avoided due to insufficient accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Unlocking Tensor Core Performance for Machine Learning Interatomic Potentials",
    "authors": [
      "Anoushka Bhutani",
      "Atul Thakur",
      "Erica Tsai",
      "Kristopher Keipert",
      "Michele Ceriotti"
    ],
    "year": 2026,
    "venue": "NVIDIA Technical Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://developer.nvidia.com/blog/unlocking-tensor-core-performance-for-machine-learning-interatomic-potentials/",
    "kind": "blog",
    "failure_modes": [
      "TF32 NVE energy drift in liquid water",
      "TF32 PES roughness stalling tight geometry relaxation",
      "GPU inference non-determinism floor"
    ],
    "claim": "Standard one-pass TF32 tensor-core execution of the PET potential causes systematic NVE energy drift in a 192-atom water box and prevents structural relaxation from reaching force convergence even after 1,000 steps, whereas multi-pass TF32x3 and BF16x9 emulation recover FP32 smoothness and convergence.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "FACTO: fast atom-centered tensor operator for accurate and efficient foundational machine-learned interatomic potentials",
    "authors": [
      "Siyuan Liu",
      "Chang Han",
      "Sheng Gong",
      "Yanping Yang",
      "Tianze Zheng",
      "Yu Xia",
      "Kuang Yu",
      "Shenzhen Xu",
      "Wen Yan"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2611.03276",
    "url": "https://arxiv.org/abs/2611.03276",
    "kind": "preprint",
    "failure_modes": [
      "TF32 tensor-core NVE energy fluctuation and drift inflation"
    ],
    "claim": "Evaluating a conservative equivariant potential under native TF32 arithmetic increases 500-ps NVE RMS energy fluctuations by 7.4x (31.74 vs 4.276 micro-eV/atom) and mean energy drift by 15x compared to FP32, whereas register-accumulated reductions with BF16x3 emulation preserve FP32 conservation.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdwJb68ysYWZiz_Br9JTKrqPBtG7UqWIeKWqY6hrEF-smGAj0FdYR8Z9j0lo25qQMaOCeelp7L6OkKMluFDuXIAMNcFp2D8CwMy3j6MW8m5-w8L2ueCDxNpg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELZYq2jbBBQlgFR_7Ni_52puYLKZshpxJf-FJTCl-NysCskcn5_q5-a32JZtj30ONvBPGcXQCO-ZF6YrjvUZ2I6V9U4jUDcbZQZFaTd3Hn4-NYWlyH)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzeu-snTdA6QtsopeZ5NNSSFSDg0mLwM55YiwzCfqFzvaDgtVHUQnwYC3XERm0o-oFU-YD4046e76bNVG7o5V8EcSWpWpqMIY9uFaLUuo43V88diAt)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEsWlQzlVXD7ND0b-Jnv6-x2AGIplpPTGiIPEhtrk1aoW8zFz2M_FCeXGmNYx8UShwlVTYlTBF-zReDMW6dZ-3OvhZl179oCHyu3Ios2Ia7hbRul-un8A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFrldL4e91fbl2ewrogi8vOIpO3sbGec3hBO1nyg7TjKATcHx-Y8PH7J8srRt51TXKOTLqTv6HfqiT7o_nkBwyczHL4To-uaJp7uEj1EdsTR_BsLLc0m1I5)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHaXvRnuL3yVZ3btP95JBiiJMM3mEXuWSBMEp-6e96vNfxQBPAdGJ65tN0hzsb2uo1eOYeIbGzkgYJr2pzgLtVkWNHolOwxbaoMHD2MpRUTvJD0UfmAk5m5EIfhMof_OlT2kQ6Kvrsp3sSBaGuQohsvFZ_CdO-cYAzxZE8eU9_0HdlJazOEy6vdiImK2QMJyyBhnH_49Q==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvaoHZ5IPoLaE8v7K41q0WwJv0vKuyXxlkOqAMtPT2SpX_gHYqtWsET99chyLSY0clY-WphIu0t6T2uutqcYMRI2RUN91KuQgezxThn3fTDrsdzNam0EyFAQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFtVMXPY2R7WO5UIf0ft64mSesZtjIcFxl8AXxyUmIPwdTG4sm797Xe3pguayEqOtWineA4pGwwZzWThv7SFfgoXT7xv_GdwleRbyXVPatKai-dM8D_C7l6bw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKNOCbxbkVA1Qzl932tAcGu2vfzjjUkiNIRqS4_djp8II5HO2umviJUH1_b0bkp9vg1MMOdbydkzGt5gNM1syuKSu0S6DWEgsBEAhkza6XN2uuhT8WqwRC-w==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHebOxv4x-V61uInBtTSAzwlDzijEmyhqIQm_uxwlhp-K1e0aiOAV5bKUt1h0hF0xR-xNAVQb5QGHMragQDlXD4RlRH687A3-1rDZvKSzVv9M9Nchgh8w1jq6plj1c0lg==)
- [mlr.press](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEciOocjtg52o5tjr5XmEbiOal-z9_HbyLGctEWmxtxJ35Pvcurp7tjDKi2UWSS4W6VGoePTp4WyJfI5tUrhl93KqeEKBTcppz2dOp6AjQXrTYIpJzK8ghCBdv73ymBk2P6euoxmQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHoq_i_Awi71f9VnKoRGp1pNCRcwFnjIFEe0-vrpzF4Q1cp8QouVhNAjScYQ0tgnaC2ODUXJVHk9pNSFMI8BzzxxBO_JlRJx68feFdeT2aPx1Yfu4eMsA==)
- [hunterheidenreich.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwCSdtoyWFXRhY35QGUNpnXmg84wojltmSeiGJrfZjwSFGFwuBGhl-gqla1hQV9Mck32BCb6lvnwGz8e5n5azaROqNF8pi7ugCEK80HVYmekHqndwfq_WOHXA-q6TJ2sYw-OL4jS4wDzbC0VHjfw5WGlR_i07VedWmUMfp2bO2pvyACc6pVHoXnF3k117y2NZ3B86rPd2XPRaaBw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFN2QLsOA89gMYO3QwVgawQpLttjZ2_TBTWLtRiVFOViP9Qt6qQN2R7Eu0wFUoiV5swYS9TqHMCmdVdRxgWsSOkoh6k70qNtpOsyqCFKHx88Bjeic9pDg==)
- [openresearch.sh](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMAMmNxDGJ3vj-psGEXOlIPSEwpISqSUGYRayzZxGhJJyw-m8P3RNt-U4gPUMcGbe-0Plkq3-GQWFFuLKXm1-xq4Ao6XXL6NvkeY8gf3XvcrwUP_M6TTSBGSFLWg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_RuFE6sZl3YJO5QTdB-vqHtgIN7AzREC9t4NEMglH51k73TFcnWY9cO7Sh1G6x_FDbMikWSW39bKEd3Z9bD5BqKuNqqUeQ9CTRVo9OjwlsSMAvLpNR5p0Qg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgNPz6ox1sxMqfhyJ8FINoOUkQ7eFe37iJMaWskPnbitz6RZFIoKJBO3D2mr9S8zVBGGhertpmQlqr9VjxvWUYeTWBvcPgb5QCOFyOyNSE2r0ya5Pd-g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRRejjQZV3vqLe_yqlvDtS0d7iNSBjSCCX41pi_Q52YLFvfHkNlhNOeEao7hDPbKWRCkhtF4SPp2DhFLFjjLo8UM-M1fx9yA5Wwi9xqJKkdLIPGEROZZIG)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvCmJQE0cdx73n_Yh4kF5WIsYWeapVwQogvGT0kTakVGZheF5EOeQpWRTgm8VXiGIwf1zDYt323PLuuuTg0YlaD3fm_aoN9zNSt_nYLaX6tZXL-XheXw==)
- [tum.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEq2LVE5Q4tpBNimDWF25S-_GXJI9pdhfSUokaMOQv9MaakBgguXgkJAKq_jlgtacj67UIS2wQ8cGTtS4xot1v3u3A3hJU1lWVDl7d8a3YH7bRm3D-i7a_FV7pfQVo1vlJ3HunJoXejPo-aSVcIl_qDDNnecnk2ckL3kYVl8bdol9WS7fyvvPC4KoQT4nAol3CK5kc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0UaoA-OoE1Z-G7Zk4wu55CYngqMdLWzW593UDAKHTacd98mv5V3QbAkHIQ_CnDYrWczNL1pTfal-RmvaAU6rb7l-ca4na3Q_d2g6hQUca1AmNFeQGiwA53A==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpbpnRFK29hZp10JRrW_nSxKpcxDyR5SVIFDhMe4bV0gGdoSfolpPXfM1amSz5ipY8n_WwKpVilzxqaEjWXdEmNh7tXFOh74ndR5yFdT9CNPIuW2_nB6tvztffHpIUOtjigmtz9z9KrPzYvvhBrxMeF9q95TLIXabpDGiwI-TY8cvNOg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHP-4MU8e5Ln2hdNEMR2NX2Fy3vgUwl4n3HGYcC7CEknc_kDKG5SxmOo3tAsxx-cuwwptzs-p_Qfc4jM193dUWja4kKSoTcIFpvL1CD8gtDQI1mRkznR4aFhA==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHDBzYansrl4TtcueOCjrh8SEugrwO9k96DimzDXoecYT9n9z-jRKBnt0Jn6Tm7qM5wH5mDtPItoAie0Xs087tK1gwbZbRwm48W2hvx2jO3vNJJM1thlMUw8xRR0QXqLWsnGZWHGazvvga1XH_AYayWkQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVdJjc_kkhXvqno7ZoeSAAhOY1STZ6VdRJMVus_YRqylb-6aOwAGjGTNfJiLzpTrNKZSPUSbNfpX3MnkB1rtZzi36Z9LgBpQw1XI0qs9RmDOBREHyN-g==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEeWF8inQ_Ibu61Tu6hW21xQdSh3zzaxw8lb02nHifydfK20Q7EaKO3XGIzuL-i_77yJLJxuK11QgTU8J86Mbq9DY6ysCsbo1u48m8KXjDvf7baZwRP3XQgzkQxqDxz)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEehSKvFyxlSCQgik3fGzXgkjeQqjWsE0zfZ3n2_Ke1jTUgBaS9gBzZI0ce1xo-IW38iYJLQ7B7k7HQMSuZOWKyNx6ePCRs9whQ017Um57wcN4uRDz3CjkNfQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFv_-J3pCmbgpxrokhnWdkztQUlIwulnd2Dnc2-Tl-Oa8JzqDpIYfWub9WRYOxswhqTPNlX2z85kcqhbebStlRkp10zERcT0wydYOwVzpMqiUhP1C7ERmou)
- [ouro.foundation](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAHMcfj4naRkGgS-u0DYIoMuPEtDiJqdVr0YeB2pD9Ev8S_dFEp4oVQCRmG_jU-RRSihry7zbdJd_mDLgLEtYzv9HqGqvimFxdeMiBI1JrD8CN5mZT4Nrb2jTXElABVfZR64xdetNTLiaMjTHhFvp9DTwDNsvBvBcgl3YqSqIDaC72NCThSyOxjy0xjw==)
- [orbitalindustries.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGysgRIL7uq6LwIR8XDGKQJfq9fQJ_lJBXfZxlIK4Ue9PY0fRVCmIN03jVnAFZRSOX1712MYrbNbKXbVMsNgdzFWda-3fHn58gF8Yw2zLLtxmG-LVncAsiYm1EzoDfZAe4lzTgtzmm0G7Jf_bOkejWs_XrG4Vfwk8xFrapA-GTJ_MOjZTD_)
- [corollary-labs.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvWQalgxx749zG9uKW9W_g7ZkFXEhfNSVqn1DaODm3gOR4ewbeKaBmo5N7zwiyJBumezLoFr-MpztT-hiLaoqMBQ2pFzbkq3Boun1c2siQoaFbXmCy_Kn2eBnVZbmRwEB7hl7oyEA=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHiw271I9kCPgbSIIFMhr2n96T1-QQt0fl2pI5i1E5jo-p0TgZ0CSXFEFLOU_gE4jS1HNiIrXEQUgn6gFMMzkAv1T5oWG9rHEJnqEJoFsL12dFjJIA4MW0srXq3W2dCynacuUFrQ9pISPAO-x3F1QAkXSpGBWmG7A==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFki0hYy53Zb8X2uehCn0AMLd3YjuODC6YBGctzdmA5pZjl9rEYS7oOVclSVrC0kJ2qtQP2e5Dr_IgtiEa01yqOTGSfyhqKJy_x_j0QDZwMSQSXN-mM1c40AbRx_Knc3H5H9VpMUv0pIvksRbz0tVcCBW1ZTPiWMC7BDyY=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcBeg8wUK_41XxhF2OS1V0EL7PpeeiF3c_XJSrR2COyjlsy-kqKEx0MLBJwNGcJ4ygdhPxzjJqkRWb57RT59B0cYUUviTMePzL4L8HH8-H5O7E_KWXuKxlFvoDJoPrRjAEncrxPZSJ7XW48A==)
- [cmu.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKYmht8wtLlY6mZul-cXoNKYm-ZhBdTfYgOG_u3m-5pXgmfKNRmvE-_4omwsuhRNTc2zEdADVvt_D3ba6cQGk8e5ymbk-Rjn0Ngn7rvqs0RB2_TqvkqyECuUJGk9lOGdNGbt1Lb9vbTcUA2z8=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy9OqAs_jz20XzgunyfD1ea27Hgse4YyM0YEbNuxfCz-rAvCWrifrxq8P0sjJ4rKAxBdPKUa-LiaaLBKNbowyE9lLWs5lu217jHAQZC6ksIzTbswgW6Q==)
- [sgdml.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGaGeK79vD-Wqc2LQowVeLfOQRqwtxxqWclAK_ccaMADKoUareU64cwcIC_FDrBitUBxk-bxrS8O7afZl8DedMo0BrHPCWxino3KuNg)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS5O6PaOdG8vaE1JCzKRLuVF5xtFOkMqzUXy2UQLxMCXompC_dkHnqQjZgzgoFQUx63Kd7XY_zMKyIy8g_wsK-oLBQm2BMEJ1LaLMPNmNvjaV_x1xrKQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFhHi0pYIiklKI9b5nwTjf-ZbNFGjVKmcTYQaNJIsV3g-zI6Dpo-QtstJI_ZChWeRg-kXV9LB0mYx3EUnU4CZ9qyYG5n1gK9_QxE2oM6T9LJYGGdEawG97FnfRxD1PTWiTvi74qHUft)
- [acumen-data.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9t7jNlWHAeFnxu8SleqO73JU90dlFlQt6ywPg-h5l3nHZyFfXkah49BsewXcx0XWbYc3oxPqB_ZVD5ZYVIxohcqMHK-t8NjYi1vfAn1wb26zK6A91KB1IrCT9YXjz_mzbJG6q4_-3AT3G4U3H)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYHDYYnzaoiU4ETlL-UC-itV3MqXJpS85QzOaNV80CEaC_QishCo-Ql97lZEdHbdOe0GdURzUs3kkZ5d1OTtuMHUMwHVm11X-lN1_aSyZeA1kJt2k2hw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGKm0i0x3vN4vfGHauxS0QXPl-CuGndX1dSx1QjLpx7FP6T5S7_6UaQAyBAerwokJ-XY56cb1HTaNpFwJSlPwYMUxBkegxaDEXoyefKS99RoaXLFPdQOhkh5XB9khe5DFQ=)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOnz9O7IqRwD11u8ZAtLp3YdDeJH7nFjataUtQ59qxZfk3M11JBaiJxYiv5otOo6GRhXoWPif1YJDQrRkYdHch0-5NDWb0rQzzdqLkXQlDHDmzrCxB38tamQ45g2fs_R1kBBGCdSjOhFOEjnuPuxmni14=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRva701eVqFNGXCPtjpb6LYGua9QUrnP5eGpVBBiTv3jbhEOfhPQFcTwJwV8wtGoX1ezsEzRvD3qb-Y-EPDSAponuV7SBL8PqOaj05UvLowN3X6bPB8lAFvA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGN-Ickgmez8NoDadlV7jRG3zk_yLmKNJrvEsSzV2aDfAF9AAelmDYBuU7dw1VgVQKkA1Gl8240nrgroQHMkDJ_cQbVwnqFYisxYbMi1steSTziiyEIv8LUAA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkV-MwZ75gVMdz11A_r-Bci3C3uQYOIknbVeFANUS2DsvFpIYVG2LtpvfuRkmbHQyNVmrnWoJgu9gMCB-61laKd8jNf6Of-urzmf8O2AfjRmoZZlWY)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-TcpJUgp7qCpswef_vD0gnDyuVHP_cZCS04wUia3c8X9NYpO1LczRq_GaEfeefJbRG1xIPAoGKuCpmcQWBiT9354EbbvjRxY6P4gN-2KgRriLBw0VDIw8)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEk-5H7Wd0qad5ta-psaczsWhhtfHLrAfT9pZn5tawhaZ6qylBlRvmnLrbSvnRD4BfzjAQQ69sdC_F_DLI4HTzTd4ZOTDiSHYl49OwZZPva-dzF7qJ0C3q891dY3pIp_0PIx0xSiX2t-odRmfSvMASM)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH__BhQJQ3XHDwXnXEV_T6v2BYF2cjOysPDbS9Z3D2-PgMVcsnizGCHsiqIIC2VeQsvJk2asyEWcO6K547Yt6Bl789Vw2nysqyo7QkJTrWknjqgarkO7WOje5UhT_U=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGk_EmP5-ip1XzTcXOolvZl2XTiK2EXZKeI-wXkcYXgegyFw0yf0cAxgeJJ_JOI6jBwAMbIsVBXR_IIrgmYkdReyX1Fm3tw3QDmlzovO8SC_9P8f4GNRg==)
- [proceedings.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVpmNiFsdCTq0X0u0dC9S7p08IZ6ELmyDSzr5YG_NbTj2qYLEIt9sayoODVhucFK0FHTCw98wX37qeHzn1y6Jx1NJbmwyU1Vruotzl-97a9UnHDlFnLf0_wK2oK7V62eydTA==)
- [youtube.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH2Iv6BgOODeod-hyZILhQVk_KYJc0Xpp3E91yKTm37Dx7SHkUvrhkznrioz7cEbO8BTIxJWo692Ts8VnAK7W59qemDSHC-XiAqJ4oTd53etMM1gmcoKcZOJ3k4EF8CcMIR)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6P_lQwoKAivwjjCEvirKgUw5FS8lpaIdxyV6GntlQy62TI_a0P-H_HPzaPTG4j0FbFY8Fdsp1NTQWIAYQ16g2eM4XkI5wDuVSIGCLnDPIX7OWdfXjZo6WrKOVn-X9nJOGSIc8v81JUCZIM9C9IUOVQx4OnUQ6xFB2C4862tPrl9ViuyVwjZYbK7dfaCafe-NuZfaNQ1548vdcqSRTTonbdTFVjD2N)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDxdSz_MK8XhbU6NzffZ2pRPt3EqbbUdNfDCZPIDb9-FpxgxQ7AmCvk-Vfj_vWTp5p2bE4cD0Ov5UYQr4YdjFNTTgx6IAVxpgovBHB6JjH2lFaGdsqWZEZ0A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxwH0i3JNqh6-9mbuxutXfXObkKw9fFWxI_mxKHM0DbIkJQ43TNmQj9nQbFZWZrqSyqKi2-6vcYkXUTWn98HI_vWDZ0UL5y5XMKzGZRxCoIEvdekNMPQ==)
- [marcel.science](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWiQ7jQ1DvWCCc37JPCGxkLzhB1Jcx0sB8XY6LA9DmQ9PRJiOp7Hlj8g-e4wF89Sn6gUU2Es1l__1wA8ECYPCNA5ikZLBLVxNcthRcD8cRJW0=)
- [google.com.py](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQETZYGV8_5zK8-pZSVunjlIyUANA9_YMl5bJyI4TcuA5hVlO7KMCx2Qs2ZPIsEri5vMAqhoJVd1OYGeOjydjKl12brJK_E5uwkWUldvRl7DX2-uO0WAyiU5TuEP_esrBncaQf4iPNkpgbZJlz4bKcJHcjV3M2A=)
- [nips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEEbV8-WJPesCk3U8JAk0hRdjRceujGrrdsfHHgdILEcCiKY9IY4ABxY5yuXjRZqtLW97YCwl1297Ha_5kz8kDqhlkomssW5Prs0iEHpfQamPOb94oEBsTEfT0OUBk7nPM4kUrxQKTVqO1X0wVISuf2cP4NUN0zINSFEL2cgz8rDZt1F32Wb1cSOSd5kmP9hDlPN81ArymFQXi7AdFp6V22rg==)
- [proceedings.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOzJRy35zUw8DEU_GvfuF6Up1L7_mqpUNtyl8ZKe-rxfD4jNaa1cphW26G-Ncfx1nh7X0f-jFv67O7WMc3AV7VZ43-Z1EnkI8WfkOSHrFne5_bspRH0k_Z6FcSIApgbW07)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQQoEOfg6HktLOuqUCmYewqAJqOlGtXT0McrA0KbcXhHf3CpQdiHtzAQLS-spS_EjCkBwuJz-XvAwd00rHoVRDPYbyoybD4T1TI0cCP9cxkgEiYmUR)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGg1gIQpxWAZLtbQ8ZfmpfR9ZgNsnwkZrcoXPPyek1SdIMidClm4T1pqiYqIuDE6atXMtfOrHaDIkCyToUmodEpSLdRZQO4Be_oghYWorxHxk_wgxaccOgB)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFeWK8OQCvoXHSjn0I7aBgqSftX7LpUGqlWIc3mDGej9kqvqzURhtVh_CAg4FOIf70UHvyN1vRz4QsgzGeN1idzhbG3cflKIzxZ6qoZWvocTFYu0r5Z2V6KQmswC88uzQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7bGtO39mgqs_QJ2DLf9bFnRSHI9Zv60Ly7If7_i8EImDAYkA8WEo0vUQiZ6fmc8RNAj0JoksV0ELLMbCmQlRVHcgsdpYSUD1IC_i4qIaXHpSBRCGfqw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGzjGhAbB-jJaB8MuJGBd_ahEoamstaoMdVpffZvTICxbKpky8WsjklYEb73OVtKZYhzdEthZGfvqhCNp8-2gaj5BV7PlAzKEd708iRfjK474__DPmrHAVaDqqWQQvEFOk3w4b1csLtvwcfMad8ZBVdFpwbjRDe6KiVZ1ExOg==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-N9ST1-4t56dNlHMNrja3zxfHrHKbGYsMl6WHM1_GotKsXnBZqYBp0jQaiGWKKqyUcozrOgHf7wTjgxAffOHLMSgwggReygjPiEOJj66j1GIHJDJHjEbEGO_Vn-gvplxJ5WXx6BNoJcBfsaIO31Zhr5Ii-9mr-zelIGRUEEv5WKDMoii7pQd5Qxv8U685dClhmtrOC4lj-vSsV-hEq_zQXdk=)
- [korea.ac.kr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGiPIwndnRWFe9YuKCINVLl5dfRarCO3r0yin0foXHr9sUonP_GXo2LKkowc1whLJvpkbdPh-jNPh2G-vuwCpz8QDnGgEv4h5GTs4sD-eFVm-yUfZvdPkeciHJ_gHAEEkupHZ_3j2tzCSyiG3SIEkcaJcne2eM2M8NgF28cShsyPO3dWj1B9c8biPTuCWczVY-G2U2YIh6mjVuPvdbKhGQJ8Q==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_B0lH4K0W7Va3jXOLvUp5rWPk1YmNYQzQKyw5E9NPxVDjE-hB0bOGc8B2pkY45yI-g7dk_gUeTdUlka-jgt_ROtFD-fnrIlubwZ2tj6mIIvZ3jHbQG3PU9MXOY3UoTJP32I8KZJRbiXmHuVBEqqODzuGd6e8MkTichXiheKVNjV5P75COzAj-tZtUFFltGEgcH_1d)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElgtD0NJZ8We3fl3YqmuhEfph8Sa3dbDhY7Qu6cyTYfbZqF0XPQf4NhSBqpcLQXR66uH1hCvRlnZGeZz57vp2jEjpFRq0xbU_LwHYVzbuAQSogG0gQAg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAifDgjxqJps76cFezK9yvnSyKBJldnfRlf9gMwWc5hcf1ksjerh7nbiecWBp-QSD0Wa292BCvXtQfJdWvnTwoBvVoBJr4lEmCQ6EUVoWcu4UTlq6MnviS4w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHA1Q0Jw7ulN_CyKbp7ZWSaCcdUTl3EJ5pKLJ24VUOV8LKrqY-PG_EaxuPXT_4LFgoOCYPe5QJHvTeTmKgeI8T6zo8K3X4P94vBEUvEfsl2Cs_hgmGMVb9Wpw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1bFPpH80s2otCypG0RHwbrE_0Udf6sIOzFcoO3EDKgKOtgW8PmMOJ0LBIMyHjIVQVPqsw3Xj3jFrxsK__9t1Trvai7STjDhR6ywyXEwlHMuVy9dR_vw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHDQOY1aXZUZQeWMyyMh-4B_kAx82HW8Czb78cbFaXfuIz-MN9Z6d4gyDMNH41VKQnAOnhHNhLzAM0n4cf7WkgHuB27x_VPh9J-VZGCbP038g3TfZsPjy89nw==)
- [pypi.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHO4Eyun6x2Pv0GA87gkWdBHEfpCosYTc91CJQhBe-c1uGwlTH71b48y9BCrrLcY9cIeCVMJrDKfNRumj2jOvFb_0zQiQk8XOz1bTpRdBVwEh-Gepd0pkP2XEA=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFEjxSoz3zF8-TUZzBXgFZ200BsufyP72391rQZAkjBGTmDYg46ijMX1d8NtGe5jWS_pm2WcJquLwQFJ-tS7y_m0GwTq8XE-PE0jMnToRpOkNftYnARW5l_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQk510O8NJ84tjGHAdH3uAqOXmhrJXCD7Cehe6-v1jHMRlqh_YFkO5A3gdYmH5y5t-4iLWjS2cl8FIWeUSxlROnIfJ3BNNzTV6PHeR3rOOoCYGaodfLu0D)
- [hunterheidenreich.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEdiExP-bWIaL9sxnxlW0ruX4MgLDUSov-HUBJeewWDly8E7vQJ3IGWGpRgK93-7SjZq0iYGk_DPGDD4W8l4NAKYqfEPcoh2s4Wefp-7vwpPVpcL_AnCdeUBX6jIn6Am4IUVpQkeBtcHDS0FCyE5AlyL-4rU_PqVZCzfBLvGrsnbgmcPoVsQPK89mzVVpssSC7a8ahZStsRIju63XswZq9CVjFImU--9NN5iegUQ0E=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfBHXu2UFvryOjMV4TtoyTS4B9OrUB27OwXb-X-kB32dfe0aTFz05sE53GkrJStclv1RBt4a7Hao0RNIACoaptQM-Nb6itRRi5sm32BI3P3E2vdqd65tgHOS7e1I8=)
- [githubusercontent.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHf8VjVhstxGFkaPRpBrsks7EPmEvO13fQFbU_gGCiIAWxngzby8hTp-QhCTgqdme9v47UPZJ4fuDfnWEoX_X8qhO18J1nlulgq46B9XhKmStNq3V-7lbOCkzKRikvpbv39epZwuEgPIGMq7XQCX95rDHOfj70A5JcyILfDChBgylxowA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFFc8CZr8AFlQjhq-zNzxNG7x5iED_JRkOhrLfIugjaqm-swxYfYDAaVPwJSN-c9V3RlR9xEp9y1tzz79-Gk2vaAfWiZ2yeGPDSvuY12aIm2w61ZHMwLWcdUlhMwDZJFzpDG-qdRO2z2rxhXqKgsaDJQ==)
- [hunterheidenreich.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1Hr0EnUQZj2vagqzCzLBtuehYzjDap7mAcXnwns_dC4lbD3b9fudlbfj7utsp66oeLLTGmqfo0xxMza6eZg_S0qxd1dZx7lt0Ze4XAd_gOvi-eCOGv4GGSks2HHBdHRD90v3l9xZZuIFOgh8pgl1nCjeaJnOkc1tAEDcXM_BmsM1CC4UBayaESMbbj3KkPj5NdCCqaC4nSpV94K6UVHOd1pXhogORj1fNvsWV6eA=)
- [openresearch.sh](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7ccOXpohWNYsnCFSKmoN-W5lZuGkefBdHY95-s7-ZWlHTtzyKqHQYUtz0aOGMujeSY-FnyAl1cRGQeu7oW7_kQNjHgK5eDzC3K-jUX9WXpXfBP9fvIPopzggMDDuOzsxtrHwmmW_zmbzIQHj3UXaqoPMFKHtotFV0l8dzBUbKOUFzgVeI5xBxepFlZaFBQ3LZSaGyMKFDTovjzrd_2Iaqa-uTphPgofM2wpz4nAvyApWC53QSCWwTeg1a)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1RHVvQbPGbVJYzDG9EcpyVqf6yKqtZcVvs-F5WO75hPzVU6mW12jHGlJZlSMjG2_uxrTfKwNWXkEX7k7BlMdJryo9XfEnt1RBng9zlkLlcpAKrHC5sA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH7srQ3IVy3dPUL6oTAEyV6nFm8hRKMzRIUqZjqXyultUdSPbl73EPxNmUtF9gwkh9iXoaCl-WDHRkswn5_gxmwCCw2VMnBMYdqKVX2rrQvcBG7hUb2xI0uRw==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHpEzq8saOZH9w8nf3mwRWTMchUzrJQpEG1Na06_Apl-TLj3-4g05fKwCa7qQCFQXsY2hGEyBQxupvpiYRgk-xmdcHdEgO5A31_420Aam8K1-cLvQm6mGU=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHh_5GT06u-mwclTNw8sqn3tPcfWkR3w0G3EiwYrTz79t-Hic5NauvNJGnn_duXcXWVM6w9YDda5fHYDA0TNH19Nqat99lpeNpB5pRVgnnh_8XznWcg9mkggg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGD3j-E4uUgZ5py-sk6A8ldb3CkKyLs7roLTu72Y-oUkV5ctPQzX2Q4h4OD_OyeJ3-Mhc3HBrtFRaRlpYR2j5JHjLfYDGx1ZhIz2wPRQhdCZZR4UQMBdw==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQES6AWG4N3GHCurMSL9vRVp5mCdsFSlxoIJSgQSLWbqleHgPi8Eb2YIhJGm5JaFOfaqQD9AL44FsJ0GYfJPbVBlWAcsMqlnRRFik94G0Y5_EsI-7O5bMoKsQwm_5BlmB5CIl9TxaYFfOCs8yU3fdO4s8g4=)
- [githubusercontent.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGip2VF0nsiYg6TxntptubwPV0v7siC9rx6f2EVvd-6vTV9wbcaLN3h55kcnek5xyiXWL1QS9Jw5tGWiU_0nAGGSTcaQrnTAsL_RekWMtOsOtnzX__H6_rbxPOsII7e7QA2l877wHGPald_aVs8mHf5fiMEass9i75PkkSEHjWaSuMM2Q6L)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHc1XPcxcM8TI8CslTVzb6iwTMg6BkTuHKl-7flyj25pKAG0E3Stx-7SH0qzPpUgCNrl-NSrD42BQe8GUxj2vB0PXB0pRvVXGkApojsBdP6CHJZZrRf)
- [tum.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFS3xheW2b5yqO4zFX3PtpcMxlu0BcH4pHWe_3dGNgdNd76sgJhjZT4F4gh-miutkleKwdh4UfxZ4FJ_GCwSJ8_g8qe9Gaujm6lN6N2fBfOHaccT8gAFuNAEJFskQRytQ==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3yEz-kMzRw39HqtY9TVFYzlS3BCZSbZnA1jpueLZkOoLrYnzbQCfkvXnx-yV8qhUynNDhEzSA1zV1sTl-7b-r7yUWyfBP-rarqzZykSAIsQpa0ZvdcfELykQoD78=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHbJRabCNPl65eEm3WaSChcjOdqXq9NSsLBfatVWLyeh5fEcdPIyGxg0gyAht7pa02vLpykvdzHcgLWMzZnpolBnFo_p3L_Py39ioDIQ6iCDx9yhXt5ya15wjK08DXjOcoj1a9ZKjYjrcoTGyVoiY1gr2tLusC5W0Fn5dTP7OJYufgX7V5eOpL4iU5VAZHd5lLKgKs7jiUlfg==)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE70bWAUWvok2MgsYSbjspnai4YXvKEco0BLiqWTqXwZ_gYqzcEpgGllBQ04m3Cl9eqs-PAioBmKRxPPrwMsSZNMx72J6GTkF2Rr5OOmhYzdq1bWQRi5KsXnq7a6y46MoA2nhgs2n-qqI0JTE__wxLa_qrMfZlL5tJJJSo72qa6fMelSNS5QAmyGh_Yb2b7Tzzf5a3P3Zrp4xcv1P2CuB5yy0ZK_jezs-T1o3m2F7Db_XmE2IbyaFiV2l9p4FUaMHEpgjS7OjFKlw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHj9o173XVHDDwodhGOPmR5EBT-XTTH_wXI-kmea6bo1dx3HUldKJmUaO9F_85ItqLBW_L9GZWA8jU8lJLxGhloZYm9vFImhClxM7Vj_siPmo0u3mNLuA==)
- [summarizepaper.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF7fhSYDsu2CQBxNJ_6-Wv-F9KFOzui6p8uLes4Y0ci1RREyi21d3v1etAt5FOVr0SjED2v2hSj2xgdLUOzmP-eg3RkrM7fkO-q9doWO4gXOmva7gmzVfh5zAkO7fGQ1kjzOlOQdmXP2vy9)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5BIcIgvMiT1ZGRFCBYQxVoYu94dFxM6qW_cZzRpgmC3QEm6vKFkqisHd3ENO3nPCq1MaoQcLdK-0K1dwIVqWiY8pws6hqWhhgJqkUI_GHJCGbFhRg_FI44Xtl99GHT7UvmYRasi2ZalHzbQrZF-GNmNrpcz0HclpAV8TAMojEltHo7_TRhojk9nWM6EgkeWKIr1EPDMTBny6k8CxVmmFebYeq3lJDESduCi11OMU=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmmlLrvIq6-7O0XzrWmyhB0i2pav0P1pxtOMirNolBO4FzHE7YnC0u1H0I2AJ312bFSyUwArXVDBL5s6xz0J57y5xlv8NiM_KmL6f4kae1X8QdmHKZ1xUViI4uHrbBx3ZB2WB3TDYFEeBql7h09MMNeCj8J_Ev1bkQkXqfJGZYptTO-MQIYgEMgtcaJ_qcUUEXd-P3BD0e)
- [torchdrug.ai](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS9EXfUXTZE0HPlq4e792nkQPkrkalYP0tw9FD_XsVBx7OEdNf77xv4nFfAU7dnRuxfwLYUidv2vM05O7vVfoCaFYufrBp7hFxOOCd4yJjnHJGYnTh9iTrQ1fC5qWrZSyyojQrzWrTIz76ydm8TOVxFoea9Xk=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHvn2oGIkRuEqkREm8KqbOS2-PtKBsPy9KDPUfXL8pzxLEfvWcPfdq_mDv2UeRHh0hGVYYLg5MUIdbno-t5VLW04Feo7El_o9cJs1zj5TRVapgikKGZnrXQN34Ijv8Afq8k)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWIOwseePb83XkTJWeNW32_i-HAXtgkhyX7LK2g-8NWr-9i46suK3Y4DPH_oCQldCusSCBJEEehtXYmdvWo9pM3JZHBQVt3NaDpWkwhLyNi0pREHKtznJRygUX8ec1qUspg7HWPlEgfncjJzwPhA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHa9lhwDOwQMwBpdQ6IffQHeuNxAxSW1-D6geDRWbz_HgpbTY4-WsCZO2v1ua23xXJ3aL2_39Si8iHRCP0nlCRrPIaKNPR5ZoiYljAmcA09lIiJYeuiMA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFl7OULclwLK_oQAAYZQFnudKU00J_pV_ajZAlf1WbQ-gUwAQiSeLmMaJO3Q9B-fXsS6Z4isDFu6fwwfsWOOhDiNQSK6ksjdyntLhjOxbq1k9qILNmTUBOlf5aDFFywHiNfNvx_L_Pwio1UfT49yw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYVPLE7n9lUNZ6k6eMCHUt3gg1jPyq89MG6w6J21KyYTttfUK4jzzqlMispXv1g0_z8XxbtcuW8UWErdlplY0NW8d19aFOqkMJDCHa4G4qP6aNZi1clDrxUf-OAMoniAYzd_vp3RWpJKfQg30ld6-SfnbXOS07IJqQJM9k_Qc85PM=)
- [vercel.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGZE_3eaOVXxHqbSDPToo4OLDWo3OfQC04ukn5rYIcFQoCNwbP-Qmqbts7pcx9yr2UCuezRY4-3O9KaFyVcmFo03L9JyGABTogNsR4pNPmmtWwykFHjcOKKhAkhJdAEQbwdiuY=)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHd59Dh9WbkggaWvA8uawvfinj32yxyMx-VJxGyD4PPC0_3S9UESBu-3fxtsguQ-0uhVLuVvwmGa49P81hthNO7IATGkb1AmbuN_tXs_pBvfFbzT-ziHGnR5J6OnsXOHuFH29G931bRT5WN5U2Rlg==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdJz7vJhpnCCgsB77J86CsMhfOdnFYMTw-dCG97VuykhUnokXZ-cQOtxTjV2M9Es1upQHa2yqQiUW9OS2P5htdgqSsozPiJjc7OXLzGi9Bzmmfk-IUVR8bnBA0ys6k88JradNnAQ==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0JeAyYZ1J6pH2xgIvRoHvCwTRd9X88Ni1_qlL2b-4OsMrnAszP_GQcqVyjwqeh4WE9pmpSz-u5hFMUVjW_pUAECMASiInt7FmO9poqfX6gQheFt_Gsq37VM2yEwFEBNys96_pB3HFA8HcUTW43ub1yjYkXI0C1A7xTcf4)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGQdFrK_IkkZWerl3UKAABqLYoA1SC3J4BB0ta0HeFaE-QXiGfIe5EAIf8nWQRoLP5J2e7t7KjCaRVQHTSKdvvLI9KVn_w_8PjUOFW3uM3yPqZkLUwePeDhIHaZa7O_zzEvE76HTdTbBMQDVcmDuuKYKc9BVlhbtWlagXBliuQ7fCC9vHx7l57P70SfJz3RM8hky6ihdxsqJKJOD3Y)
- [marklandlab.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHq_VCoKWq2a2oqrKI0oPBAssNFsKRAq55Gfctr_PzspSdnzQiKQjkq_xUh0uZG7ny9-ZYJ2z0wASYqjZYPIiDFDfDOU6qITdLK_veuUK_WCHY4TPlAyJhGVAjaq4tQ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyiJ99Ml6sDah2aPwYXY25Eh6dyyzXgo9YRPcJkh3vUPPRwE81Ao2HEPyMBkqunY4CwCPwVK3vAPXJToM8JjDrQ8f9z2jyLWv1nQzs3dKP6oc5Xefzcg==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVueFXtOBncj3gY9IxLnTLY8kBQoG5KLG8LREbGTiTt5pRmaDS3tIUAInkcvV2a97uFibvGpueeWEmrRqXbYD-7EF0EDrjoEI7E2K5N9I3MjrykqwGysqnkuKFqn_JPX0=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpnQqZumf7GBL2Ix--w4eLnqaDqF8dFom8KIHgCwb8zVt3dLDCUEZ2QfwIX4KCJy99je1Vv3o4k0yA49bjpd9M7r1zKjiZ4TBbcvBNB-hcDezyTgesKeyWPQ9gDqBMyhXW2p3L5sa9pI_z5tZckwp594Uz9rP9aYzAaKTWVKP2IkKc9HDjITSQ_CyPSG_x0ZATN5yALad2qthmmhIg)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGXvNc2lkLfmNoAjsCZHmZG61DgMGAZDKEbPefZ2J55yCJ6TH055DNgehzZQMXi2ufrsEMb2KGuGQSiZ7GAiLCgUtOCJPfwRKVBa8SMRFrEkytq5fNo_ogT9GV-FWDN2GocgfkfWhNfuz3MgfQnvfTl2XgD2URn_8xqaElVuP-R7ib_WaW4EuQBcfeu3wzpE11vpVI7jAUSMWRdGIn)
- [aiforsci.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjhG2_WVdBc8aZqoA3v5AG39VM7bPNiB-rx3gX7E1_kXQ9rpEpcZjg7p6UlhQhuenRxBXSqoy2XqivMZWpNZ5qxQO3PbOeHnxDTjRypyKVWrWw6cJzTe6JP_4vK2SdIB_sudeOtSd7s8Y2WlJ0ytvZ2VPhQOazE2AP8TqyyQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4ArwnEMv6odWu_XGO_OKlhECX7TNjJjmSO4IREpiwF3Y5jKYVRaASGjuu_ODcJbGznx0WbR1vdBZrkKo8GPe_5zsOIMuTIvife-Y9jWQk7dbM7b5XcA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVbxjFhj0CoQjp2E0JTlv6TT74L0t53oLdb7lQsVr4DzUVd30x22C_ca9tqfWGl3r0zIq8mD8TZgo6ABI8VR4-7FXBQxZlJ1s44HYUPlRdne3lCR6B05OJ_S-EA-pwYNy5gA==)
- [nvidia.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFLychlkgAYmmGvEv1vbBpd1en8CBQn2hbjGWQp_mzL1z8JEPqN9KoVRVMZ0EEaMra11licJtbpOOK4917T5rnq3BbB0bCn0UWgHF89T3RDrEnrduJt6LqdNeiFt3ktYS9gsRQfn5A8q9Sj5vWqE_7wYJWyVXZsEnS8-_nIlF9GwPVXZsdXffOUH4UN3OKMnHXBnW37GvLlwlkM-s_D7YwMq4zSftyC)
- [youtube.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFuQe70oweX-qY-9_os2OjSQZvbrsnIuzN7IpU1kT6Y7F58UqHzNHdKeYUnpAlylHJeZ00vweLVlC-zOmyfk6bUoJ8nNhdIuwnrWdz1AktHXlXItfr1V0hYI_MWIHE6Ji8=)
- [ai-thai.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEr6GCodlooSVhJswjcp0LRFyNcL3Sk9Tj4cnqmH1cknfsNNGwaPJFYmpPMoVl10MyzZw18CB8DggAUJhDcybKIQebM5VfY05VKWmmRdglZZ8VkgHyB)
- [nvidia.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGjAPvQgZdeUK11XYNpU3D757dgDlyT6IUq-Rt4FlKIt4TCHC18CEjuUY2MV2P3Qz_8MFawu4-6jbtvZJ_bHEyipf2YfEpcyDeU18yQHzlSzvKAx4ixGG2b7gMMXmdnxZaN3BaBsJt6TK4hl5XGBZPtjyg76Ls1UaVMNVaoHKNA1e8rzQk9PbtbgsHRYx1SvCZ4WDVzLy9G-b4EshzESZpT9WHgy-Jo)
- [nvidia.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFP8cgaMjn36DRwZwHGvi5YeZpZxthn_N3aoIvA7UYVU2TXTOmf1JsFQjX81wLUa82zZIiD1tCqoViR2z-32zO62HSIHltgu84UbxTdVe-CGmKyb_AyVcQIyofAV_4tcT7onpkRcHgTrLFVCb0xJzJ2tcCzlIqH1FJvhNzP-y2RNVddjz03Hqy8bK5sgDGZ_znkSPmdIXS8nGU20c6gRDu4MDQ8yUn)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiVgnU2Z852UyXm1Mcmm04GU41XXiPnmntL2r-SrZRsU7qT908WcXAgVf-X_fQDhBrxfpygIUdjBznp4yhSBbdydxhTQS2wJmJZHipm8EQnWQu0xoy3Qw3dCHbN7zbbpMKfRw9Q7emxtX0gg0J73U5tGioGwvEJ_isISmObYJZ-ZhQhBfdVk6k9wmroEvBKdl_Og2Aq45ycYWCzUMhspP_dgGa2O0oGhQoUntVLqgW2eKrH5OKSiFStp8G-16d-XkZgm8ii4jSms4eRjSPYCpDJZ4iTGQWr21e1IVacrQNZw0=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS3VYiQ5TF-X34l3bOw80LrSh0bEAWJLcKxwwUEhP9UNNEznmKSY1NK9DCdOjQVHcatcStWVXumQmMpWOybchunlUEtU1Irf6oYpqeZEfF3_nl8GnW3ZUlCN5MxiV6V7KzgqOPtFLFUScc2dTkWAuiVBg=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFz-LCROpTwvFo-H0lDyA3ftuBTleI30RElAW9CfVGKjnsZP7TPJNzKQS5_EK7uCDqQjylc03F7UrIKBsTwHEosCDIhqv1I11ibfBPc_CZDOvs-K9rdvR4AfZINxhwhBW269_gl)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgdoGL2fkXFTtg2rBRxG771Q9kzFAIeRuUGXdB_2P2iTsB1zzCB204HjLmorFU29uNBTYo475fy__QajExkJTMcpC-o6Q_ahNx37ZdNRU_7heJZj_STM6z8-B6kQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFKP3rek_YOkSo2KU_l1GK3EpeVevsynkJnVwcOC0vwZwPuYdIBj2BnCDdn6GWt8q53zm0_Px5IZDE4JDKDJ8zGR8Q350ir0s5eaxTInBN93CoRyBNasSjkNaOOYCdX0H3NlkGfr5FqyKINSWO8t2W3zM78zoPhzH8AjTNiW9LodzVc0OjiS5eG_r1cyadkXSBOZ69f2tEaVTGmo9fyOEB-LoUEFJBCKu_ByjXlWfEmSpiuf_4g1xYNJPIuUdX7h78vAU-pOrech8GY5HiRST1QUNMs_RW1Bza1H6weJcIxQJo=)
- [https://www.arxivdaily.com/thread/62476](https://www.arxivdaily.com/thread/62476)
- [https://www.researchgate.net/publication/390602217_Orb-v3_atomistic_simulation_at_scale/fulltext/67f5eb5603b8d7280e2f8dd3/Orb-v3-atomistic-simulation-at-scale.pdf](https://www.researchgate.net/publication/390602217_Orb-v3_atomistic_simulation_at_scale/fulltext/67f5eb5603b8d7280e2f8dd3/Orb-v3-atomistic-simulation-at-scale.pdf)
- [https://bytez.com/docs/neurips/72420/paper?related=creators](https://bytez.com/docs/neurips/72420/paper?related=creators)
- [https://www.arxivdaily.com/thread/56780](https://www.arxivdaily.com/thread/56780)
- [https://fetcher.alphaxiv.org/v2/pdf/2502.12147v1](https://fetcher.alphaxiv.org/v2/pdf/2502.12147v1)
- [https://www.scribd.com/document/737879797/3294771-3294866](https://www.scribd.com/document/737879797/3294771-3294866)
- [https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps](https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps)
- [http://www.compchemhighlights.org/2025/?m=0](http://www.compchemhighlights.org/2025/?m=0)
