# Gemini (gemini-4-carbon): search 9, Hessians, Vibrational Spectra, and Thermochemical Entropies

*Gemini (gemini-4-carbon)'s literature search for area 9 of 13 of [its brainstorm](brainstorm.md), "Hessians, Vibrational Spectra, and Thermochemical Entropies" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 13 min 32 s (15290 input and 25610 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched journal articles, arXiv and ChemRxiv preprints, machine-learning conference proceedings (ICML, ICLR), dataset and model papers (`OMol25`, `UMA`, `Egret-1`, `AIMNet2`, `MACE-OFF`, `SO3LR`, `Orb`, `HORM`, `THEMol`, `Hessian QM9`), and technical benchmark blogs from 2017 through December 2026 using queries targeting analytical and numerical Hessians, PES curvature softening, spurious imaginary frequencies, RRHO entropies and ZPVE, transition-state (TS) saddle-point optimization, non-conservative Jacobian asymmetry, IR/Raman dipole and polarizability derivatives, anharmonic VPT2 force constants, and kinetic isotope effects (KIEs). Literature coverage of this area has expanded dramatically in 2025–2026: second-derivative softening, TS Hessian failures, Jacobian asymmetry, missing charge-flux intensities, and several newly identified failure modes—including universal violation of the Hessian rotational/translational null space at stationary points, catastrophic VPT2 anharmonic blow-up from non-smooth ($C^1$) activation functions, and small-eigenvalue perturbation instability in low-frequency torsional modes even after Hessian fine-tuning—are now thoroughly documented, whereas quantitative benchmarks of general-purpose NNPs on deuterated-drug metabolic KIEs ($k_{\text{H}}/k_{\text{D}}$) remain conspicuously absent.

## Untrained Second-Derivative Curvature Softening and Off-Equilibrium Vibrational Errors

- **Systematic softening in universal machine learning interatomic potentials** — Bowen Deng, Yunyeong Choi, Peichen Zhong, et al. (2025), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-024-01500-6` | arXiv: `2405.07105` | URL: https://doi.org/10.1038/s41524-024-01500-6
  - **Claim:** Pretrained universal MLIPs trained on near-equilibrium relaxation trajectories systematically underpredict second-derivative PES curvature, softening vibrational modes and underpredicting forces and barriers. As the abstract states: *"The PES softening behavior originates primarily from the systematically underpredicted PES curvature, which derives from the biased sampling of near-equilibrium atomic arrangements in uMLIP pre-training datasets."*
  - **What was tested:** `M3GNet`, `CHGNet`, and `MACE-MP-0` evaluated against DFT across phonon vibrational modes, migration barriers, defects, and high-energy states.
  - **Relevance to us:** Solid phase (inorganic materials), included because the mathematical mechanism—training exclusively on $E$ and $\mathbf{F}$ near local minima under-constrains $\nabla^2 E$—applies directly to molecular foundation models and organic crystals.
  - **Proposed fix:** Yes; fine-tuning on even a single or small number of off-equilibrium structures rectifies the systematic curvature slope, and broader off-equilibrium PES sampling is recommended for pretraining.
  - **Citation status:** checked.

- **Vibrational power spectra as a tool to benchmark universal machine-learning interatomic potentials for molecular systems: the OMOL-1k-MD data set** — Maximilian Bechtel and Julien Steffen (2026), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-026-02286-5` | ChemRxiv: `10.26434/chemrxiv.15000750/v1` | URL: https://doi.org/10.1038/s41524-026-02286-5
  - **Claim:** When universal MLIPs are benchmarked on finite-temperature MD vibrational power spectra—evaluating both relative vibrational peak positions and integrated vibrational free energies—every tested uMLIP performs worse than the classical semiempirical tight-binding method `GFN2-xTB`. The abstract concludes: *"The GFN2-xTB semiempirical method, however, performed better than all tested uMLIPs, proving the need for more off-equilibrium data in the parametrization of uMLIPs, where OMOL-1k-MD can be of high use."*
  - **What was tested:** Popular uMLIPs including `MACE-MP-0` (best among uMLIPs), `SevenNet`, and `Orb OMat`, plus `GFN2-xTB`, tested on 1,000 neutral closed-shell molecules from `OMol25` across 30 million room-temperature (300 K) PBE AIMD frames (`OMOL-1k-MD`).
  - **Relevance to us:** Gas-phase finite-temperature dynamics of 1,000 organic and bio-relevant closed-shell molecules drawn directly from `OMol25`, directly probing integrated vibrational free energies.
  - **Proposed fix:** Yes; parametrizing or fine-tuning uMLIPs on room-temperature off-equilibrium AIMD trajectories (`OMOL-1k-MD`) rather than predominantly local-minimum or relaxation geometries.
  - **Citation status:** checked.

- **Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation** — Elias L. Mann, Corin C. Wagen, Jonathon E. Vandezande, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2504.20955` | arXiv: `2504.20955` | URL: https://arxiv.org/abs/2504.20955
  - **Claim:** Mixed evidence: while MACE-based `Egret-1` achieves B97-3c-like harmonic frequency accuracy on `VIBFREQ1295` (~27.3 cm⁻¹ MAE, ~67.7–78.7 cm⁻¹ RMSE), existing pretrained NNPs (`AIMNet2`, `Orb-v3`, `MACE-MP-0b2-L`) perform substantially worse. Crucially, augmenting training with 784,874 equilibrium-only structures (`Egret-1e`) improves single-point thermochemistry *at the expense of degrading nuclear gradients and vibrational frequencies* because equilibrium structures carry zero force/curvature signal away from the minimum.
  - **What was tested:** `Egret-1`, `Egret-1e`, `Egret-1t`, `AIMNet2`, `Orb-v3`, and `MACE-MP-0b2-L` on the `VIBFREQ1295` vibrational frequency benchmark and bioorganic tasks against coupled-cluster/DFT references.
  - **Relevance to us:** Gas-phase organic, drug-like, and bioorganic molecules containing C, H, N, O, F, Si, P, S, Cl, Br, and I.
  - **Proposed fix:** Yes; maintaining high proportions of non-equilibrium structures when training models intended for vibrational analysis (`Egret-1` / `Egret-1t` rather than equilibrium-heavy `Egret-1e`).
  - **Citation status:** checked.

- **Does Hessian Data Improve the Performance of Machine Learning Potentials?** — Austin Rodriguez, Justin S. Smith, and Jose L. Mendoza-Cortes (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00402` | arXiv: `2503.07839` | URL: https://doi.org/10.1021/acs.jctc.5c00402
  - **Claim:** Conventional energy-and-force MLIPs trained only on stationary points extrapolate poorly to non-equilibrium PES curvature, degrading vibrational spectra, NEB reaction profiles, and TS identification. Incorporating explicit Hessian supervision restores curvature accuracy and reduces the number of geometries needed, at the cost of high memory and training compute.
  - **What was tested:** ANI-architecture MLIPs trained with varying combinations of $E$, $\mathbf{F}$, and $\mathbf{H}$ on small-molecule organic reactive datasets.
  - **Relevance to us:** Gas-phase small organic molecules, vibrational spectra, and reactive pathways.
  - **Proposed fix:** Yes; direct Hessian matrix loss terms during training (later made 24× faster via stochastic Hutchinson Hessian–vector products in their follow-up *Projected Hessian Learning* paper).
  - **Citation status:** checked.

- **Projected Hessian Learning: Fast Curvature Supervision for Accurate Machine-Learning Interatomic Potentials** — Austin Rodriguez, Justin S. Smith, Sakib Matin, et al. (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/aeac9b` | arXiv: `2603.04523` | URL: https://doi.org/10.1088/2632-2153/aeac9b
  - **Claim:** Energy–force (`E-F`) training under-constrains local PES geometry compared to Hessian-supervised training (`E-F-H`), especially for far-from-equilibrium and reactive structures, while naive full-Hessian training scales quadratically in memory and compute.
  - **What was tested:** ANI-type MLIPs under `E-F`, one-hot `E-F-HVP`, Hutchinson `E-F-HVP`, and full `E-F-H` training on `OpenREACT-CHON-EFH` (reactants, products, TSs, IRCs, and normal-mode-sampled geometries at ωB97X-D/6-31G(d)).
  - **Relevance to us:** Gas-phase CHON organic reactions, transition states, and normal-mode vibrations.
  - **Proposed fix:** Yes; Projected Hessian Learning (`PHL`) using stochastic Hutchinson Hessian–vector products matches full Hessian supervision accuracy with $>24\times$ training speedup per epoch.
  - **Citation status:** checked.

- **Hessian-informed machine learning interatomic potential towards bridging theory and experiments** — Bangchen Yin, Jian Ouyang, Zhen Fan, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2603.25373` | arXiv: `2603.25373` | URL: https://arxiv.org/abs/2603.25373
  - **Claim:** Standard energy/force-only MLIPs fail to capture local PES curvature reliably in data-scarce regimes, leading to poor TS search convergence and Gibbs free-energy errors exceeding chemical accuracy.
  - **What was tested:** `Hi-MLIP` trained via `HINT` (pretraining on ~9.6M `T1x-xTB-Hess` and ~1.7M `HORM-xTB-Hess` semiempirical Hessians followed by stochastic projection DFT Hessian fine-tuning) on organic reactions (`Transition1x`/`HORM`) and anharmonic solids.
  - **Relevance to us:** Gas-phase organic reaction TS searches and molecular Gibbs free energies.
  - **Proposed fix:** Yes; multi-fidelity low-cost xTB Hessian pretraining combined with curriculum learning and stochastic-projection DFT Hessian loss (`HINT`), cutting required DFT Hessian labels by 2–4 orders of magnitude.
  - **Citation status:** checked.

- **Machine learning potentials accurately reproduce vibrational dynamics in complex environments** — Chloe B. Starkey, Saptarsi Mondal, and Carlos R. Baiz (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0306072` | ChemRxiv: `10.26434/chemrxiv-2025-fcjgf` | URL: https://doi.org/10.1063/5.0306072
  - **Claim:** **Counter-evidence:** Meta's `UMA` (`uma-s-1p1`) finite-difference Hessians on solvated clusters accurately capture solvent-induced $\text{C=O}$ stretch frequency shifts and picosecond 2D-IR spectral diffusion without bespoke reparameterization. Quote: *"We find that UMA reproduces experimental observables with accuracy comparable to traditional methods, while offering broader generality and efficiency."*
  - **What was tested:** `UMA` (`uma-s-1p1`) numerical Hessians on first-solvation-shell ethyl acetate clusters across diverse solvents vs. an empirical ester-carbonyl electrostatic map, `GFN2-xTB`, and experimental FTIR / 2D-IR spectra.
  - **Relevance to us:** Liquid-phase solvated organic functional groups (ester carbonyls in water and organic solvents), directly relevant to biomolecular IR probes.
  - **Proposed fix:** None needed for frequency shifts (though optical response lineshapes still relied on an external spectroscopic response formalism rather than NNP-predicted charge flux).
  - **Citation status:** checked.

- **Accurate and Rapid Vibrational Spectra of Molecular Crystals from Machine-Learned Interatomic Potentials** — Maria Petrov, Johanna Kölbel, William B. Stoll, and Michael T. Ruggiero (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15011775/v1` | URL: https://doi.org/10.26434/chemrxiv.15011775/v1
  - **Claim:** **Mixed / Counter-evidence:** Across 11 pretrained MLIPs tested on low-frequency THz and mid-IR/Raman phonons of organic molecular crystals, older/gas-phase-trained models (`ANI-2x`, short-range `MACE-OFF`, `SPICE` variants) underperform on collective lattice modes, whereas periodic crystal-aware foundation models (`MACE-MH omat`, `UMA omat`, `UMA omc`) *"reproduce the experimental spectra with fidelity comparable to DFT"*.
  - **What was tested:** 11 MLIPs from the `ANI`, `MACE`, and `UMA` families on three dispersion-bound organic crystals (BTBT, naphthalene, anthracene) and three H-bonded crystals ($\beta$-glycine and two polymorphs of the anticonvulsant drug ethosuximide) against periodic solid-state DFT and experimental THz/Raman/IR spectra.
  - **Relevance to us:** Solid-phase pharmaceutical polymorphs (ethosuximide, $\beta$-glycine) and organic molecular crystals, where terahertz lattice vibrations govern polymorph characterization and vibrational entropy.
  - **Proposed fix:** Yes; selecting crystal/periodic-pretrained multi-head foundation models (`UMA omc`, `MACE-MH omat`) and pairing MLIP phonons with DFT IR/Raman intensities.
  - **Citation status:** checked.

## Spurious Imaginary Frequencies, Broken Hessian Null Space, and Transition-State / RRHO Failures

- **Reference-free certification of machine-learning interatomic potentials** — Jonas Hänseroth and Christian Dreßler (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2610.00585` | arXiv: `2610.00585` | URL: https://arxiv.org/abs/2610.00585
  - **Claim:** *(New failure mode: broken Hessian translational/rotational null space at stationary points.)* At a potential's own relaxed minimum, exact symmetry forces the Hessian to annihilate all 6 rigid translations and infinitesimal rotations (or satisfy the acoustic sum rule in crystals) with zero negative eigenvalues, yet **none of 64 pretrained MLIPs pass this self-consistency test**. Quote: *"No pretrained model reproduces the curvature at its own minimum. The Hessian null-space probe is the only column on which not a single machine-learning model reaches the analytic floor: the control scores 0.999, the best models reach 0.86 (eSEN-30M-OAM) and 0.84 (MACE-MP-0, large), the median is 0.61 and the weakest models (ORB-v2, the EquiformerV2 checkpoints, the direct eSEN variants) fall to 0.01 – 0.05."*
  - **What was tested:** 64 pretrained universal and molecular MLIPs (including `MACE`, `eSEN`, `ORB-v2`, `EquiformerV2`, etc.) evaluated via central-difference Hessians at each model's own relaxed minimum.
  - **Relevance to us:** Gas-phase clusters/molecules and periodic solids; directly explains why MLIP frequency jobs exhibit contaminated rotational/translational modes and spurious negative (imaginary) eigenvalues even after tight geometry relaxation.
  - **Proposed fix:** Proposes 14 reference-free certification probes (null-space, Jacobian symmetry, conservative loop work) to audit and filter models/fine-tuning runs before deployment.
  - **Citation status:** checked.

- **Hessian QM9: A quantum chemistry database of molecular Hessians in implicit solvents** — Nicholas J. Williams, Lara Kabalan, Ljiljana Stojanovic, et al. (2025), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-024-04361-2` | arXiv: `2408.08006` | URL: https://doi.org/10.1038/s41597-024-04361-2
  - **Claim:** *(New failure mode: small-eigenvalue perturbation instability in low-frequency modes.)* An E(3)-equivariant `NequIP` model trained only on energies and forces yielded a 42.44 cm⁻¹ vibrational MAE (4000–400 cm⁻¹), which dropped to 9.49 cm⁻¹ upon fine-tuning with second-order Hessian gradients—yet **even explicit Hessian fine-tuning failed to substantially improve low-frequency bending and torsional modes (<400 cm⁻¹)**. Quote: *"While fine-tuning significantly enhanced the accuracy of vibrational energy predictions for higher energy motions, such as stretching, it did not substantially improve the predictions for longer-range bending and torsional motions. In fact, we stumbled across a fundamental limitation in eigenvalue decomposition sensitivity to perturbations in the linear transformation matrix, and showed that small eigenvalues are inherently unstable compared to larger eigenvalues"*.
  - **What was tested:** `NequIP` architecture trained on `E+F` vs. `E+F+H` across 41,645 `QM9` H/C/N/O organic molecules in vacuum and three implicit solvents against ωB97X/6-31G* numerical Hessians.
  - **Relevance to us:** Gas- and implicit-solvent-phase organic molecules; crucial for drug discovery because modes below 400 cm⁻¹ dominate RRHO vibrational entropy ($S_{\text{vib}}$) and Gibbs free energies.
  - **Proposed fix:** Partial fix via second-derivative Hessian loss for stretching/mid-IR modes (>400 cm⁻¹); low-eigenvalue instability remains a mathematical bottleneck.
  - **Citation status:** checked.

- **A Large Scale Molecular Hessian Database for Optimizing Reactive Machine Learning Interatomic Potentials** — Taoyong Cui, Yonghong Han, Haojun Jia, et al. (2025), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-025-06350-5` | arXiv: `2505.12447` | URL: https://doi.org/10.1038/s41597-025-06350-5
  - **Claim:** Pretraining reactive MLIPs solely on energies and forces leaves Hessian estimates highly inaccurate around saddle points, causing frequent TS optimization failures. Quote: *"Across diverse MLIP architectures and force-learning schemes, HORM yields up to 63% lower Hessian mean absolute error and up to 200× improvement in TS-search efficiency versus counterparts trained without Hessians."*
  - **What was tested:** Multiple equivariant MLIP architectures (including conservative and direct-force `EquiformerV2` variants) trained with and without Hessians on 1.84 million ωB97X/6-31G(d) reactive organic Hessian matrices (`HORM`).
  - **Relevance to us:** Gas-phase organic reactions and transition-state searches.
  - **Proposed fix:** Yes; stochastic row-sampling Hessian supervision on the 1.84M-matrix `HORM` dataset.
  - **Citation status:** checked.

- **HIP: Hessian Interatomic Potentials without derivatives** — Andreas Burger, Luca Thiede, Nikolaj Rønne, et al. (2026), *Nature Computational Science*.
  - **Identifiers:** DOI: `10.1038/s43588-026-01066-x` | arXiv: `2509.21624` | URL: https://doi.org/10.1038/s43588-026-01066-x
  - **Claim:** Differentiating energy/force MLIPs twice via `autograd` or finite differences scales poorly in memory and runtime ($3N$ backward passes) and produces noisier curvature predictions than direct equivariant Hessian prediction across TS search, geometry optimization, ZPVE corrections, and vibrational analysis.
  - **What was tested:** `HIP` (`EquiformerV2` backbone predicting SE(3)-equivariant symmetric Hessians from $l \le 2$ irrep features) vs. `autograd` and finite-difference MLIP Hessians on `HORM` off-equilibrium organic reaction benchmarks.
  - **Relevance to us:** Gas-phase organic molecules, reaction transition states, and ZPVE thermochemistry.
  - **Proposed fix:** Yes; predicting guaranteed-symmetric SE(3)-equivariant Hessians directly from message-passing features without second-order differentiation (>10–70× faster and more accurate than `autograd` Hessians).
  - **Citation status:** checked.

- **Analytical ab initio hessian from a deep learning potential for transition state optimization** — Eric C.-Y. Yuan, Anup Kumar, Xingyi Guan, et al. (2024), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-024-52481-5` | URL: https://doi.org/10.1038/s41467-024-52481-5
  - **Claim:** **Mixed / Counter-evidence:** While quasi-Newton updates without exact Hessians require 2–3× more steps and struggle from degraded TS guesses, full analytical `autograd` Hessians from a reaction-trained equivariant NNP (`NewtonNet`) accurately recover imaginary TS frequencies for ~96% of 240 unseen organic reactions—though ~4% (10/240) still fail to match the reference DFT imaginary mode.
  - **What was tested:** `NewtonNet` analytical Hessians vs. quasi-Newton ML and DFT optimizers on 240 unseen gas-phase organic reactions.
  - **Relevance to us:** Gas-phase organic reaction mechanisms and saddle-point imaginary modes.
  - **Proposed fix:** Using analytical `autograd` ML Hessians at every step of saddle-point optimization rather than quasi-Newton BFGS/Bofill updates.
  - **Citation status:** checked.

- **Machine-Learned Leftmost Hessian Eigenvectors for Robust Transition State Finding** — Guanchen Wu, Eric C.-Y. Yuan, Kareem Hegazy, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2603.21323` | arXiv: `2603.21323` | URL: https://arxiv.org/abs/2603.21323
  - **Claim:** Quasi-Newton TS optimizers (`TS-BFGS`) suffer high TS failure rates when starting from noisy guesses, and single-model ML predictors of the leftmost Hessian eigenvector (the negative-curvature reaction mode) also exhibit elevated failure rates from occasional wrong-mode predictions unless guarded by ensemble uncertainty checks.
  - **What was tested:** E(3)-equivariant leftmost Hessian eigenvector (`LMHE`) predictors integrated into RS-PRFO vs. `TS-BFGS` and full MLIP Hessians on the `Sella` and `Transition1x` organic reaction benchmarks.
  - **Relevance to us:** Gas-phase high-throughput organic reaction TS discovery.
  - **Proposed fix:** Yes; ensemble variance UQ on the predicted imaginary-mode eigenvector with automatic step-wise fallback to full MLIP Hessian evaluation when ensemble disagreement exceeds a threshold.
  - **Citation status:** checked.

- **ANI neural network potentials for small molecule pKa prediction** — Ross James Urquhart, Alexander van Teijlingen, and Tell Tuttle (2024), *Physical Chemistry Chemical Physics*.
  - **Identifiers:** DOI: `10.1039/D4CP01982B` | URL: https://doi.org/10.1039/D4CP01982B
  - **Claim:** Attempting to compute harmonic vibrational thermochemical corrections to obtain Gibbs free energies with `ANI-2x` for thermodynamic-cycle $\text{p}K_a$ predictions failed to produce usable free energies. As noted in the text: *"Despite additional attempts to predict the Gibbs free energy using ANI-2x and ASE's vibrations module, these efforts proved unsuccessful as well."*
  - **What was tested:** `ANI-2x` (with ASE numerical `vibrations`) on small organic acids and drug-like molecules against DFT and experimental $\text{p}K_a$ values.
  - **Relevance to us:** Solution/gas-phase small-molecule organic acid–base thermochemistry ($\text{p}K_a$) in drug discovery.
  - **Proposed fix:** Empirical linear/ML correlations bypassing explicit `ANI-2x` harmonic Gibbs free-energy cycles.
  - **Citation status:** checked.

- **Accessing Numerical Energy Hessians with Graph Neural Network Potentials and Their Application in Heterogeneous Catalysis** — Brook Wander, Joseph Musielewicz, Raffaele Cheula, and John R. Kitchin (2025), *The Journal of Physical Chemistry C*.
  - **Identifiers:** DOI: `10.1021/acs.jpcc.4c07477` | arXiv: `2410.01650` | URL: https://doi.org/10.1021/acs.jpcc.4c07477
  - **Claim:** Mixed evidence: off-the-shelf GNN potentials (`SchNet`, `PaiNN`, `GemNet-T`, `EquiformerV2`) never trained on curvature achieve 58 cm⁻¹ frequency MAE and boost `Sella` TS convergence from 80.2% to 93.0%, **but** finite-difference GNN Hessians produce spurious small imaginary modes where zero/frustrated modes should sit, require an empirical offset correction to reach 0.042 eV vibrational entropy MAE at 300 K, and miss $>0.1\text{ eV}$ ($>2.3\text{ kcal/mol}$) of non-harmonic translational entropy in 94% of systems.
  - **What was tested:** Pretrained `SchNet`, `PaiNN`, `GemNet-T`, and `EquiformerV2` (31M and 153M) across 4,599 RPBE DFT finite-difference Hessians of organic intermediates on surfaces (`OC20` and `OC20NEB`).
  - **Relevance to us:** Gas–solid interface (organic reaction intermediates); demonstrates general mechanisms—spurious finite-difference imaginary eigenvalues, systematic entropy bias requiring offset calibration, and harmonic RRHO breakdown on flat modes—that equally affect non-covalent ligand/cluster complexes.
  - **Proposed fix:** Discarding spurious imaginary modes or replacing harmonic RRHO formulas on flat modes with explicit 2D translational / anharmonic partition functions, plus a linear entropy offset correction.
  - **Citation status:** checked.

- **Eliminating Imaginary Frequencies** *(Blog)* — Corin Wagen (2025), *Rowan Scientific Blog*.
  - **Identifiers:** URL: https://www.rowansci.com/blog/imaginary-frequencies
  - **Claim:** Practical NNP/DFT workflow report showing that geometry optimizations frequently terminate with spurious residual imaginary frequencies due to gradient noise in older NNPs, loose optimizer tolerances, or flat conformational saddle points, which corrupt subsequent RRHO thermochemistry if unchecked. Quote: *"Optimizations can fail to converge due to noisy gradients (common with older neural network potentials or some implicit-solvent models) or loose convergence parameters... occasionally removing imaginary frequencies can be quite difficult."*
  - **What was tested:** Multi-stage organic molecule geometry optimizations and Hessian frequency checks in Rowan's computational chemistry workflow.
  - **Relevance to us:** Gas- and implicit-solvent-phase drug-like organic molecules.
  - **Proposed fix:** Automated post-optimization Hessian auditing, tightening gradient thresholds, and displacing coordinates along the imaginary eigenvector before re-optimizing.
  - **Citation status:** checked.

## Asymmetric Force Jacobians in Non-Conservative (Direct-Force) Architectures

- **The dark side of the forces: assessing non-conservative force models for atomistic machine learning** — Filippo Bigi, Marcel F. Langer, and Michele Ceriotti (2025), *Forty-second International Conference on Machine Learning (ICML 2025)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2412.11569` | arXiv: `2412.11569` | URL: https://arxiv.org/abs/2412.11569
  - **Claim:** Direct-force MLIPs violate $\partial F_{i\alpha}/\partial r_{j\beta} = \partial F_{j\beta}/\partial r_{i\alpha}$, producing an asymmetric force Jacobian ($\mathbf{J} \neq \mathbf{J}^\top$) instead of a symmetric Hessian. Defining the pointwise Jacobian asymmetry metric $\lambda = \|\mathbf{J}_{\text{anti}}\|_F / \|\mathbf{J}\|_F$ (0 for conservative forces), the authors measure substantial asymmetry on water structures across prominent non-conservative architectures: $\lambda = 0.015$ for `ORB`, $0.017$ for `Equiformer`, $0.032$ for `SOAP-BPNN-NC`, and $0.004$ for `PET-NC`, causing ill-defined normal modes, line-search geometry optimization failures, and MD energy drift.
  - **What was tested:** Conservative vs. non-conservative variants of `ORB`, `Equiformer`/`EquiformerV2`, `PET`, and `SOAP-BPNN` on liquid water and materials benchmarks.
  - **Relevance to us:** Liquid water and general molecular/condensed-phase simulations; directly impacts any harmonic normal-mode, TS search, or tight geometry optimization attempted with direct-force heads of `Orb`, `EquiformerV2`, `eSEN`, or `UMA`.
  - **Proposed fix:** Yes; conservative fine-tuning to restore gradient integrability, or hybrid multiple time-stepping (MTS) pairing fast non-conservative inner steps with conservative outer corrections.
  - **Citation status:** checked.

## Non-Smooth Activation Functions, Numerical Differentiation Noise, and Anharmonic Breakdown

- **ANI-1ccx-gelu Universal Interatomic Potential and Its Fine-Tuning: Toward Accurate and Efficient Anharmonic Vibrational Frequencies** — Seyedeh Fatemeh Alavi, Yuxinxin Chen, Yi-Fan Hou, et al. (2025), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.4c03031` | ChemRxiv: `10.26434/chemrxiv-2024-c8s16` | URL: https://doi.org/10.1021/acs.jpclett.4c03031
  - **Claim:** *(New failure mode: $C^1$ activation function blow-up of higher-order PES derivatives.)* Standard `ANI-1ccx` uses the CELU activation function, whose higher-order derivatives are numerically unstable, causing VPT2 anharmonic vibrational frequency calculations (which require cubic and quartic force constants) to fail catastrophically. Quote: *"Surprisingly, the errors in anharmonic frequencies compared to the experiment are huge: mean absolute error (MAE) is ca. 1500 cm–1 with many negative frequencies (Table 1). This is far worse than DFT exemplified by B3LYP/6-31G\* (here and in the following) or MP2 which have MAEs in the order of dozens of wavenumbers"*. Even harmonic frequencies from `ANI-1ccx` are degraded compared to a smooth-activation reformulation.
  - **What was tested:** `ANI-1ccx` vs. `ANI-1ccx-gelu` (and fine-tuned variants) against B3LYP/6-31G*, MP2, coupled-cluster, and experimental fundamental/anharmonic frequencies of organic molecules.
  - **Relevance to us:** Gas-phase neutral CHNO organic molecules; critical warning against extracting Hessians or quartic force fields from legacy NNPs built with piecewise-defined activations (CELU, ReLU, leaky ReLU).
  - **Proposed fix:** Yes; retraining the architecture with infinitely differentiable `GELU` activations (`ANI-1ccx-gelu`) plus system/domain fine-tuning reduces anharmonic errors to spectroscopic accuracy.
  - **Citation status:** checked.

- **Beyond Numerical Hessians: Higher-Order Derivatives for Machine Learning Interatomic Potentials via Automatic Differentiation** — Nils Gönnheimer, Karsten Reuter, and Johannes T. Margraf (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01790` | URL: https://doi.org/10.1021/acs.jctc.4c01790
  - **Claim:** Numerical finite-difference Hessians of MLIPs are slow and exhibit finite-displacement step-size sensitivity that introduces precision errors and step-size-dependent imaginary frequencies, whereas exact `autograd` second derivatives eliminate numerical differentiation noise. Quote: *"This necessitates the use of computationally expensive finite-difference methods, which can furthermore display low precision in some cases."*
  - **What was tested:** Analytical `autograd` vs. finite-difference Hessians in `MACE` (`MACE-MP-0`) across 233 nanoporous materials (214 MOFs, 9 COFs, 9 zeolites) against DFT phonon frequencies and heat capacities ($C_V$).
  - **Relevance to us:** Solid-phase metal–organic and covalent–organic frameworks (organic linkers) and general `MACE` molecular/crystal workflows where ASE's default finite-difference `Vibrations` module is routinely used.
  - **Proposed fix:** Yes; analytical second-order automatic differentiation (`autograd`) in `float64` (later accelerated by an order of magnitude for large systems via distance-truncated automatic sparse differentiation by Langer, Hill, and Ceriotti, `arXiv:2609.20510`).
  - **Citation status:** checked.

- **VPT2 Meets MLPs: IR and Raman Spectroscopy of Eight Molecules, Including 74-Atom Cholesterol, Using MACE-OFF and MACE-MDP** — Saikiran Kotaru, Chen Qu, Paul L. Houston, and Joel M. Bowman (2026), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.6c05583` | URL: https://doi.org/10.1021/acs.jpca.6c05583
  - **Claim:** **Mixed / Counter-evidence:** Unlike CELU-based `ANI-1ccx`, smooth `MACE-OFF` potentials yield stable cubic and semi-diagonal quartic force constants enabling rapid VPT2 anharmonic vibrational calculations up to 74-atom cholesterol; however, standard double-harmonic `MACE-OFF` + `MACE-MDP` spectra display large errors for $\text{X–H}$ stretching fundamentals compared to experiment, and perturbative VPT2 still suffers breakdowns on strongly coupled H-bonded dimers such as the formic acid dimer.
  - **What was tested:** `MACE-OFF` + `MACE-MDP` (double-harmonic vs. VPT2 quartic force fields) on eight organic/biomolecular systems including 21-atom aspirin (`DOI: 10.1021/acs.jpclett.6c01186`) and 74-atom cholesterol, plus PIP surfaces on the formic acid dimer, against experimental IR/Raman spectra.
  - **Relevance to us:** Gas-phase drugs and biomolecules (aspirin, cholesterol, carboxylic acid dimers).
  - **Proposed fix:** Upgrading double-harmonic MLIP workflows to VPT2 quartic force fields for monomeric drugs/biomolecules.
  - **Citation status:** checked.

- **Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials** — Harveen Kaur, Edgar Olehnovics, Venkat Kapil, and Matteo Salvalaglio (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2612.05888` | arXiv: `2612.05888` | URL: https://arxiv.org/abs/2612.05888
  - **Claim:** Even with a fine-tuned foundation MLIP, relying on the Hessian-based harmonic lattice approximation for organic molecular crystals introduces systematic free-energy errors comparable to polymorph stability gaps, driven primarily by neglected anharmonic entropy. Quote: *"Across X23, anharmonic lattice free-energy corrections have a mean absolute magnitude of 0.85 kJ/mol, exceed 1 kJ/mol for approximately 40% of the systems, and are predominantly associated with configurational entropic contributions (approximately 1.00 kJ/mol of mean absolute magnitude), rather than energetic contributions (approximately 0.27 kJ/mol)."*
  - **What was tested:** Fine-tuned `MACE-MP0-b3` (at the vdW-DF2 level) comparing harmonic lattice free energies against single-shot normalizing-flow anharmonic free energies across the `X23` organic molecular crystal dataset (solid and gas phases).
  - **Relevance to us:** Solid- and gas-phase organic molecular crystals (`X23`, including oxalic acid polymorphs, urea, benzene, etc.), directly relevant to pharmaceutical polymorph ranking.
  - **Proposed fix:** Yes; combining MD sampling on fine-tuned MLIPs with normalizing flows to compute exact classical anharmonic entropies without multi-$\lambda$ thermodynamic integration.
  - **Citation status:** checked.

## Missing Charge-Flux, Dipole, and Polarizability Derivatives for IR and Raman Intensities

- **Machine learning molecular dynamics for the simulation of infrared spectra** — Michael Gastegger, Jörg Behler, and Philipp Marquetand (2017), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/C7SC02267K` | arXiv: `1705.05907` | URL: https://doi.org/10.1039/C7SC02267K
  - **Claim:** Foundational demonstration that energy/force NNPs alone cannot predict IR intensities because they lack molecular dipole derivatives, while training auxiliary charge NNs on quantum-chemical population/ESP charges (such as CHELPG) fails because partitioned atomic charges jump discontinuously between conformational fit minima along MD trajectories.
  - **What was tested:** High-dimensional neural network potentials (`HDNNPs`) paired with environment-dependent latent-charge dipole networks on gas-phase organic molecules and peptides (methanol, $n$-alkanes, protonated alanine tripeptide) against AIMD and experimental IR spectra.
  - **Relevance to us:** Gas-phase organic molecules and biomolecules.
  - **Proposed fix:** Yes; learning environment-dependent latent partial charges $q_i(\mathbf{R})$ supervised exclusively against the true QM molecular dipole $\boldsymbol{\mu}(\mathbf{R}) = \sum_i q_i(\mathbf{R})\mathbf{r}_i$, naturally capturing intramolecular charge flux $\sum_i \mathbf{r}_i \partial q_i/\partial \mathbf{r}_j$.
  - **Citation status:** checked.

- **Spectroscopy from Machine Learning by Accurately Representing the Atomic Polar Tensor** — Philipp Schienbein (2023), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.2c00788` | arXiv: `2207.08661` | URL: https://doi.org/10.1021/acs.jctc.2c00788
  - **Claim:** Predicting IR spectra via static charges or molecular dipoles breaks down in periodic condensed phases (where polarization is multi-valued) and in reactive trajectories where covalent bonds break or protons transfer (invalidating molecular definitions).
  - **What was tested:** E(3)-equivariant `APTNN` (`e3nn` backbone) predicting Atomic Polar Tensors ($\mathbf{P}_i = \partial \boldsymbol{\mu}/\partial \mathbf{r}_i$) on ambient liquid water against DFT/AIMD and experimental IR spectra.
  - **Relevance to us:** Liquid-phase water and reactive proton-transfer solutions.
  - **Proposed fix:** Yes; directly learning the tensorial Atomic Polar Tensor (exact dipole Jacobian including full charge flux), which is a physical observable valid in both gas and periodic condensed phases even during bond breaking.
  - **Citation status:** checked.

- **Simultaneous learning of static and dynamic charges** — Philipp Stärk, Henrik Stooß, Marcel F. Langer, et al. (2026), *Physical Chemistry Chemical Physics*.
  - **Identifiers:** DOI: `10.1039/D6CP00911E` | arXiv: `2601.03656` | URL: https://doi.org/10.1039/D6CP00911E
  - **Claim:** *(New failure mode: static Coulomb partial charges vs. dynamic Born effective charges.)* Long-range MLIPs that learn environment-dependent static partial charges to capture intermolecular Coulomb energies cannot directly differentiate or reuse those static charges as Born effective charges (APTs) for IR spectroscopy without incurring systematic dielectric-screening and charge-flux errors.
  - **What was tested:** Uncoupled, locally coupled, and globally screened static/dynamic charge MLIP architectures evaluated on condensed-phase MD and finite-temperature IR spectra against CP2K DFT.
  - **Relevance to us:** Condensed-phase liquids and solutions, showing why even charge-aware foundation models (such as `AIMNet2` or `SO3LR`) face an intrinsic mismatch between electrostatic-energy charges and spectroscopic dynamic charges.
  - **Proposed fix:** Yes; simultaneously learning distinct or locally coupled (`coupl_local`) static Coulomb charges and dynamic Born effective charges within a unified architecture.
  - **Citation status:** checked.

- **Efficient Composite Infrared Spectroscopy: Combining the Double-Harmonic Approximation with Machine Learning Potentials** — Philipp Pracht, Yuthika Pillai, Venkat Kapil, et al. (2024), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01157` | URL: https://doi.org/10.1021/acs.jctc.4c01157
  - **Claim:** Because transferable organic potentials like `MACE-OFF23` output no dipole moments, double-harmonic IR spectra require an external dipole-derivative engine (such as `GFN2-xTB`, which re-introduces $3N$ numerical evaluations); furthermore, `SPICE`-pretrained `MACE` models exhibit shifted harmonic band positions and low spectral matchscores on very small molecules (e.g., $\text{CO}_2$, matchscore 0.234) underrepresented in `SPICE`.
  - **What was tested:** `MACE-OFF23` analytical `autograd` Hessians combined with `GFN2-xTB` and ML dipole derivatives across organic molecules against DFT and gas-phase IR benchmarks.
  - **Relevance to us:** Gas-phase organic and drug-like molecules.
  - **Proposed fix:** Composite DHA workflow (`MACE` `autograd` Hessians + ML/semiempirical dipole derivatives), later extended by the same group to full equivariant dipole/polarizability prediction in `MACE-MDP` (`ChemRxiv` DOI: `10.26434/chemrxiv.15000716/v2`).
  - **Citation status:** checked.

- **Benchmarking machine-learned interatomic potentials for molecular infrared spectroscopy** — Nitik Bhatia, Ondřej Krejčí, and Patrick Rinke (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2605.22367` | arXiv: `2605.22367` | URL: https://arxiv.org/abs/2605.22367
  - **Claim:** While invariant MPNNs (`SchNet`, `FieldSchNet`) reproduce harmonic frequencies and MD-derived IR spectra for in-distribution training molecules, they fail to generalize spectral predictions to unseen organic molecules, whereas rotationally equivariant architectures (`PaiNN`, `SO3Net`, `MACE`) transfer substantially better.
  - **What was tested:** `SchNet`, `FieldSchNet`, `SO3Net`, `PaiNN`, and `MACE` trained on energies, forces, and dipoles for small organic molecules (both static harmonic and MD dipole-autocorrelation IR spectra).
  - **Relevance to us:** Gas-phase small organic molecules.
  - **Proposed fix:** Using equivariant architectures (`MACE` for peak accuracy/transferability, `PaiNN` for speed/accuracy balance), scaled up into the 80-element ensemble model `MACE4IRmol` (*Adv. Sci.* 2026, DOI: `10.1002/advs.78542`).
  - **Citation status:** checked.

- **PineIR: 3D molecular structures from an infrared spectrum alone** — Giulio Benedini, Pierre-Paul De Breuck, Miguel A. L. Marques, and Silvana Botti (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.34334` | arXiv: `2611.34334` | URL: https://arxiv.org/abs/2611.34334
  - **Claim:** Benchmarking three dipole-predicting foundation MLIPs (`SO3LR`, `AIMNet2`, `MACE4IRmol`) on unattended BFGS relaxation (`fmax = 5e-4` eV/Å) plus finite-difference harmonic IR spectra exposed severe reliability failures in `AIMNet2`, alongside unscaled DFT-to-experiment transfer gaps in `SO3LR`. Quote: *"SO3LR and MACE4IRmol converge on all 6517 NIST molecules. AIMNet2 produced results for only 2033, and already failed to converge on 16 VIBFREQ1295 molecules, so it cannot be used unattended on millions of structures."* Furthermore, `SO3LR`-trained spectral models degraded on small molecules and phosphorus compounds and failed on B3LYP/measured spectra without fine-tuning.
  - **What was tested:** `SO3LR`, `AIMNet2`, and `MACE4IRmol` on `VIBFREQ1295` (vs. CCSD(T)(F12*) harmonic and experimental fundamentals) and 6,517 neutral closed-shell gas-phase organic IR spectra from the NIST WebBook.
  - **Relevance to us:** Gas-phase neutral closed-shell organic and drug-like conformer ensembles (H, C, N, O, F, P, S, Cl up to 53 atoms).
  - **Proposed fix:** Using `SO3LR` or `MACE4IRmol` for robust optimization/Hessian convergence, followed by fine-tuning on hybrid-DFT (B3LYP) or experimental spectra.
  - **Citation status:** checked.

## Isotopologue Frequency Shifts and Mode-Subspace Scrambling

- **Paired-Isotopologue Hessian Benchmarking for Second-Order Validation of Machine-Learned Water Potentials** — Yihao Wen, Xue Wen, Baoxin Ni, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01692` | URL: https://doi.org/10.1021/acs.jctc.6c01692
  - **Claim:** Evaluating nine universal, molecular, and water-specific MLIPs on matched $\text{H}_2\text{O}$, $\text{HOD}$, and $\text{D}_2\text{O}$ isotopologue Hessians reveals that **low force MAE does not translate to accurate Hessians or $\text{H}/\text{D}$ isotope frequency shifts**, and near-degenerate normal modes scramble along isotope substitution paths. Quote: *"Model rankings differ across force-, Hessian-, and vibration-based evaluations, while the paired isotopologue response follows the broad vibrational ordering and remains consistent across structural sources... Along isotope paths, near-degenerate modes can lose individual mode overlap without a corresponding loss of the vibrational subspace."*
  - **What was tested:** Zero-shot `DPA4/OMol25`, `MACE-POLAR-1-M`, `MACE-OMol-0 XL`, `MatterSim`, `MACE-MP-0`, `CHGNet`, `MB-pol/MBX`, `NEP-MB-pol`, and adapted `DPA4` on 5,100 MD-sampled H-bonded water-cluster geometries (6,600 frequencies and 4,400 paired H/D isotope shifts) against ωB97X-D/6-31+G(d,p) analytical Hessians.
  - **Relevance to us:** Solvation/aqueous H-bonded clusters (`OMol25`-trained and universal models), directly probing second-order $\text{O–H}$ vs. $\text{O–D}$ isotopic curvature sensitivity.
  - **Proposed fix:** Using paired-isotopologue and internal-coordinate mode-subspace validation metrics alongside force MAE when selecting or fine-tuning MLIPs for isotope-resolved spectroscopy.
  - **Citation status:** checked.

## Not found

- **Deuterated-drug metabolic kinetic isotope effect ($k_{\text{H}}/k_{\text{D}}$ KIE) benchmarks and ZPVE-error propagation in medicinal chemistry:** No peer-reviewed paper or preprint was found that benchmarks general-purpose or foundation NNPs (`ANI-2x`, `AIMNet2`, `MACE-OFF`, `SO3LR`, `UMA`, `eSEN`) against coupled-cluster or experimental primary/secondary $k_{\text{H}}/k_{\text{D}}$ or $^{12}\text{C}/^{13}\text{C}$ KIEs for organic reactions or cytochrome P450 C–H hydroxylation ("deuterium switching"). While software such as Paton's `Kinisot` added support in 2026 for reading `UMA`/ASE MLIP Hessians into Bigeleisen–Mayer KIE equations, and Wang et al. (*Nat. Commun.* 2026, `10.1038/s41467-026-72904-9`) reported qualitative $\text{H}\to\text{D}$ mass-substitution trends in classical ML/MM metadynamics of a Diels–Alderase (which captures classical mass prefactors rather than quantum ZPVE), a quantitative error audit of Bigeleisen–Mayer or path-integral KIEs on deuterated drug candidates with foundation NNPs remains an open gap in the literature.

```json
[
  {
    "title": "Systematic softening in universal machine learning interatomic potentials",
    "authors": [
      "Bowen Deng",
      "Yunyeong Choi",
      "Peichen Zhong",
      "Janosh Riebesell",
      "Shashwat Anand",
      "Zhuohan Li",
      "KyuJung Jun",
      "Kristin A. Persson",
      "Gerbrand Ceder"
    ],
    "year": 2025,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-024-01500-6",
    "arxiv": "2405.07105",
    "url": "https://doi.org/10.1038/s41524-024-01500-6",
    "kind": "journal",
    "failure_modes": [
      "systematic PES curvature softening",
      "vibrational mode underprediction from near-equilibrium training bias"
    ],
    "claim": "Universal MLIPs pretrained primarily on near-equilibrium configurations systematically underpredict potential energy surface curvature, softening vibrational modes and barriers.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Vibrational power spectra as a tool to benchmark universal machine-learning interatomic potentials for molecular systems: the OMOL-1k-MD data set",
    "authors": [
      "Maximilian Bechtel",
      "Julien Steffen"
    ],
    "year": 2026,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-026-02286-5",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-026-02286-5",
    "kind": "journal",
    "failure_modes": [
      "off-equilibrium vibrational frequency errors",
      "integrated vibrational free energy errors"
    ],
    "claim": "Across 300 K AIMD vibrational power spectra and integrated vibrational free energies of 1,000 OMol25 molecules, the semiempirical GFN2-xTB method outperforms all tested universal MLIPs due to insufficient off-equilibrium curvature data in uMLIP training.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation",
    "authors": [
      "Elias L. Mann",
      "Corin C. Wagen",
      "Jonathon E. Vandezande",
      "Ari M. Wagen",
      "Spencer C. Schneider"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2504.20955",
    "arxiv": "2504.20955",
    "url": "https://arxiv.org/abs/2504.20955",
    "kind": "preprint",
    "failure_modes": [
      "vibrational frequency degradation from equilibrium-heavy training data",
      "harmonic frequency errors in foundation NNPs"
    ],
    "claim": "Adding 784,874 equilibrium-only molecular structures in Egret-1e improves energy thermochemistry but degrades nuclear gradients and vibrational frequencies, while AIMNet2, Orb-v3, and MACE-MP-0b2-L trail Egret-1 on the VIBFREQ1295 benchmark.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Does Hessian Data Improve the Performance of Machine Learning Potentials?",
    "authors": [
      "Austin Rodriguez",
      "Justin S. Smith",
      "Jose L. Mendoza-Cortes"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00402",
    "arxiv": "2503.07839",
    "url": "https://doi.org/10.1021/acs.jctc.5c00402",
    "kind": "journal",
    "failure_modes": [
      "untrained second-derivative curvature errors",
      "poor non-equilibrium vibrational and reaction extrapolation"
    ],
    "claim": "ANI-type potentials trained only on energies and forces at stationary points extrapolate poorly to non-equilibrium PES curvature, vibrational spectra, and transition states compared to Hessian-trained models.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Projected Hessian Learning: Fast Curvature Supervision for Accurate Machine-Learning Interatomic Potentials",
    "authors": [
      "Austin Rodriguez",
      "Justin S. Smith",
      "Sakib Matin",
      "Nicholas Lubbers",
      "Kipton Barros",
      "Jose L. Mendoza-Cortes"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/aeac9b",
    "arxiv": "2603.04523",
    "url": "https://doi.org/10.1088/2632-2153/aeac9b",
    "kind": "journal",
    "failure_modes": [
      "untrained second-derivative curvature errors",
      "quadratic memory bottleneck of full Hessian supervision"
    ],
    "claim": "Energy-force training under-constrains reactive and off-equilibrium molecular Hessians, whereas stochastic Hutchinson Hessian-vector product supervision matches full Hessian training accuracy with over 24x training speedups.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Hessian-informed machine learning interatomic potential towards bridging theory and experiments",
    "authors": [
      "Bangchen Yin",
      "Jian Ouyang",
      "Zhen Fan",
      "Kailai Lin",
      "Hanshi Hu",
      "Dingshun Lv",
      "Weiluo Ren",
      "Hai Xiao",
      "Ji Chen",
      "Changsu Cao"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2603.25373",
    "arxiv": "2603.25373",
    "url": "https://arxiv.org/abs/2603.25373",
    "kind": "preprint",
    "failure_modes": [
      "untrained PES curvature errors",
      "Gibbs free energy and transition-state search errors"
    ],
    "claim": "Standard energy-and-force MLIPs struggle to capture local PES curvature for transition-state searches and Gibbs free energies in data-scarce regimes without multi-fidelity and stochastic-projection Hessian supervision.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Machine learning potentials accurately reproduce vibrational dynamics in complex environments",
    "authors": [
      "Chloe B. Starkey",
      "Saptarsi Mondal",
      "Carlos R. Baiz"
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0306072",
    "arxiv": null,
    "url": "https://doi.org/10.1063/5.0306072",
    "kind": "journal",
    "failure_modes": [
      "solvated vibrational frequency fluctuations"
    ],
    "claim": "Finite-difference Hessians from Meta's UMA foundation potential accurately reproduce experimental IR absorption lineshapes and picosecond ester carbonyl frequency fluctuations across diverse solvents.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Accurate and Rapid Vibrational Spectra of Molecular Crystals from Machine-Learned Interatomic Potentials",
    "authors": [
      "Maria Petrov",
      "Johanna Kölbel",
      "William B. Stoll",
      "Michael T. Ruggiero"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15011775/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15011775/v1",
    "kind": "preprint",
    "failure_modes": [
      "molecular crystal low-frequency phonon errors in gas-phase models",
      "missing IR and Raman intensities in PES models"
    ],
    "claim": "Among eleven ANI, MACE, and UMA potentials tested on dispersion- and hydrogen-bonded organic crystals including ethosuximide drug polymorphs, crystal-trained MACE-MH omat, UMA omat, and UMA omc match DFT phonon accuracy when paired with DFT intensities while gas-phase-trained variants lag.",
    "evidence": "mixed",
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
    "doi": "10.48550/arXiv.2610.00585",
    "arxiv": "2610.00585",
    "url": "https://arxiv.org/abs/2610.00585",
    "kind": "preprint",
    "failure_modes": [
      "broken Hessian rotational and translational null space",
      "spurious soft and imaginary frequencies at minima",
      "asymmetric force Jacobians"
    ],
    "claim": "None of 64 pretrained MLIPs reproduce the exact translational/rotational Hessian null space at their own relaxed minima, with top conservative models scoring 0.84–0.86 against the 0.999 analytic floor and direct-force ORB-v2, EquiformerV2, and eSEN variants collapsing to 0.01–0.05.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Hessian QM9: A quantum chemistry database of molecular Hessians in implicit solvents",
    "authors": [
      "Nicholas J. Williams",
      "Lara Kabalan",
      "Ljiljana Stojanovic",
      "Viktor Zólyomi",
      "Edward O. Pyzer-Knapp"
    ],
    "year": 2025,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-024-04361-2",
    "arxiv": "2408.08006",
    "url": "https://doi.org/10.1038/s41597-024-04361-2",
    "kind": "journal",
    "failure_modes": [
      "untrained Hessian frequency errors",
      "small-eigenvalue instability in low-frequency bending and torsional modes"
    ],
    "claim": "Fine-tuning an E(3)-equivariant NequIP model on molecular Hessians cuts vibrational MAE above 400 cm-1 from 42.44 to 9.49 cm-1, but fails to substantially improve low-frequency bending and torsional modes due to inherent perturbation instability of small Hessian eigenvalues.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Large Scale Molecular Hessian Database for Optimizing Reactive Machine Learning Interatomic Potentials",
    "authors": [
      "Taoyong Cui",
      "Yonghong Han",
      "Haojun Jia",
      "Chenru Duan",
      "Qiyuan Zhao"
    ],
    "year": 2025,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-025-06350-5",
    "arxiv": "2505.12447",
    "url": "https://doi.org/10.1038/s41597-025-06350-5",
    "kind": "journal",
    "failure_modes": [
      "reactive Hessian inaccuracies",
      "transition-state optimization failure without Hessian supervision"
    ],
    "claim": "Reactive MLIPs trained only on energies and forces estimate saddle-point Hessians poorly, whereas stochastic row-sampled supervision on the 1.84M-matrix HORM database reduces Hessian MAE by up to 63% and improves transition-state search efficiency by up to 200x.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "HIP: Hessian Interatomic Potentials without derivatives",
    "authors": [
      "Andreas Burger",
      "Luca Thiede",
      "Nikolaj Rønne",
      "Varinia Bernales",
      "Nandita Vijaykumar",
      "Tejs Vegge",
      "Arghya Bhowmik",
      "Alan Aspuru-Guzik"
    ],
    "year": 2026,
    "venue": "Nature Computational Science",
    "doi": "10.1038/s43588-026-01066-x",
    "arxiv": "2509.21624",
    "url": "https://doi.org/10.1038/s43588-026-01066-x",
    "kind": "journal",
    "failure_modes": [
      "autograd and finite-difference Hessian inaccuracy and scaling cost",
      "ZPVE and transition-state curvature errors"
    ],
    "claim": "Directly predicting SE(3)-equivariant symmetric Hessians from GNN features outperforms expensive autograd and finite-difference MLIP Hessians in accuracy and by 10–70x in speed across transition-state search, ZPVE, and vibrational benchmarks.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Analytical ab initio hessian from a deep learning potential for transition state optimization",
    "authors": [
      "Eric C.-Y. Yuan",
      "Anup Kumar",
      "Xingyi Guan",
      "Eric D. Hermes",
      "Andrew S. Rosen",
      "Judit Zádor",
      "Teresa Head-Gordon",
      "Samuel M. Blau"
    ],
    "year": 2024,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-024-52481-5",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41467-024-52481-5",
    "kind": "journal",
    "failure_modes": [
      "quasi-Newton transition-state convergence inefficiency",
      "occasional imaginary mode mismatch at saddle points"
    ],
    "claim": "Analytical Hessians from reaction-trained NewtonNet reduce saddle-point optimization steps by 2–3x compared to quasi-Newton methods and yield accurate imaginary frequencies for ~96% of 240 unseen organic reactions, failing on ~4% (10 reactions).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Machine-Learned Leftmost Hessian Eigenvectors for Robust Transition State Finding",
    "authors": [
      "Guanchen Wu",
      "Eric C.-Y. Yuan",
      "Kareem Hegazy",
      "Samuel M. Blau",
      "Teresa Head-Gordon"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2603.21323",
    "arxiv": "2603.21323",
    "url": "https://arxiv.org/abs/2603.21323",
    "kind": "preprint",
    "failure_modes": [
      "wrong negative-curvature eigenvector prediction in TS search"
    ],
    "claim": "Single-model ML predictors of the leftmost (imaginary) Hessian eigenvector suffer occasional direction failures during transition-state optimization that require ensemble uncertainty checks and fallback to full MLIP Hessians.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "ANI neural network potentials for small molecule pKa prediction",
    "authors": [
      "Ross James Urquhart",
      "Alexander van Teijlingen",
      "Tell Tuttle"
    ],
    "year": 2024,
    "venue": "Physical Chemistry Chemical Physics",
    "doi": "10.1039/D4CP01982B",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D4CP01982B",
    "kind": "journal",
    "failure_modes": [
      "Gibbs free energy and harmonic vibrational failure in pKa cycles"
    ],
    "claim": "Attempts to compute small-molecule Gibbs free energies for pKa prediction using ANI-2x with ASE's harmonic vibrations module proved unsuccessful and contributed to large pKa errors.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Accessing Numerical Energy Hessians with Graph Neural Network Potentials and Their Application in Heterogeneous Catalysis",
    "authors": [
      "Brook Wander",
      "Joseph Musielewicz",
      "Raffaele Cheula",
      "John R. Kitchin"
    ],
    "year": 2025,
    "venue": "The Journal of Physical Chemistry C",
    "doi": "10.1021/acs.jpcc.4c07477",
    "arxiv": "2410.01650",
    "url": "https://doi.org/10.1021/acs.jpcc.4c07477",
    "kind": "journal",
    "failure_modes": [
      "spurious finite-difference imaginary eigenvalues",
      "vibrational entropy offset bias and harmonic RRHO breakdown"
    ],
    "claim": "Pretrained GNN potentials achieve 58 cm-1 frequency MAE and improve Sella TS convergence from 80.2% to 93.0%, but produce spurious small imaginary modes, require an empirical offset to reach 0.042 eV vibrational entropy MAE, and miss >0.1 eV of non-harmonic entropy in 94% of systems.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Eliminating Imaginary Frequencies",
    "authors": [
      "Corin Wagen"
    ],
    "year": 2025,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/imaginary-frequencies",
    "kind": "blog",
    "failure_modes": [
      "spurious residual imaginary frequencies from NNP gradient noise"
    ],
    "claim": "Noisy gradients in older neural network potentials and flat conformational coordinates frequently leave persistent residual imaginary frequencies after geometry optimization that corrupt RRHO thermochemistry unless displaced and re-optimized.",
    "evidence": "failure",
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
    "venue": "Forty-second International Conference on Machine Learning (ICML 2025)",
    "doi": "10.48550/arXiv.2412.11569",
    "arxiv": "2412.11569",
    "url": "https://arxiv.org/abs/2412.11569",
    "kind": "conference",
    "failure_modes": [
      "asymmetric force Jacobians in direct-force models",
      "geometry optimization and MD failures from non-conservative forces"
    ],
    "claim": "Direct-force architectures (including ORB and Equiformer) yield asymmetric force Jacobians on water structures (lambda = 0.015–0.032), violating Hessian symmetry, destabilizing geometry optimization, and corrupting molecular dynamics.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "ANI-1ccx-gelu Universal Interatomic Potential and Its Fine-Tuning: Toward Accurate and Efficient Anharmonic Vibrational Frequencies",
    "authors": [
      "Seyedeh Fatemeh Alavi",
      "Yuxinxin Chen",
      "Yi-Fan Hou",
      "Fuchun Ge",
      "Peikun Zheng",
      "Pavlo O. Dral"
    ],
    "year": 2025,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.4c03031",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpclett.4c03031",
    "kind": "journal",
    "failure_modes": [
      "catastrophic VPT2 anharmonic frequency blow-up from CELU activations",
      "spurious negative anharmonic frequencies"
    ],
    "claim": "Standard ANI-1ccx suffers catastrophic VPT2 anharmonic frequency errors (MAE ~1500 cm-1 with many negative frequencies) due to non-smooth higher derivatives of its CELU activation function, which replacing CELU with GELU resolves.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Beyond Numerical Hessians: Higher-Order Derivatives for Machine Learning Interatomic Potentials via Automatic Differentiation",
    "authors": [
      "Nils Gönnheimer",
      "Karsten Reuter",
      "Johannes T. Margraf"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01790",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.4c01790",
    "kind": "journal",
    "failure_modes": [
      "finite-difference Hessian precision loss and step-size imaginary frequencies"
    ],
    "claim": "Numerical finite-difference Hessians of MLIPs suffer high computational cost and step-size-dependent precision errors in soft/imaginary modes that analytical autograd second derivatives in MACE eliminate.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "VPT2 Meets MLPs: IR and Raman Spectroscopy of Eight Molecules, Including 74-Atom Cholesterol, Using MACE-OFF and MACE-MDP",
    "authors": [
      "Saikiran Kotaru",
      "Chen Qu",
      "Paul L. Houston",
      "Joel M. Bowman"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry A",
    "doi": "10.1021/acs.jpca.6c05583",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpca.6c05583",
    "kind": "journal",
    "failure_modes": [
      "double-harmonic X-H stretch frequency errors",
      "VPT2 anharmonicity limits in strongly H-bonded dimers"
    ],
    "claim": "Smooth MACE-OFF potentials yield stable cubic and quartic force constants for VPT2 IR and Raman spectra up to 74-atom cholesterol, correcting large X-H stretch errors seen in double-harmonic MACE-OFF/MACE-MDP calculations.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials",
    "authors": [
      "Harveen Kaur",
      "Edgar Olehnovics",
      "Venkat Kapil",
      "Matteo Salvalaglio"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2612.05888",
    "arxiv": "2612.05888",
    "url": "https://arxiv.org/abs/2612.05888",
    "kind": "preprint",
    "failure_modes": [
      "harmonic lattice entropy errors in organic molecular crystals"
    ],
    "claim": "Even on fine-tuned MACE-MP0-b3 surfaces, harmonic lattice free energies across the X23 organic crystal set miss anharmonic entropic corrections averaging 0.85 kJ/mol and exceeding 1 kJ/mol in ~40% of crystals.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Machine learning molecular dynamics for the simulation of infrared spectra",
    "authors": [
      "Michael Gastegger",
      "Jörg Behler",
      "Philipp Marquetand"
    ],
    "year": 2017,
    "venue": "Chemical Science",
    "doi": "10.1039/C7SC02267K",
    "arxiv": "1705.05907",
    "url": "https://doi.org/10.1039/C7SC02267K",
    "kind": "journal",
    "failure_modes": [
      "missing molecular dipole and charge-flux derivatives in PES models",
      "discontinuous partitioned partial charges along MD trajectories"
    ],
    "claim": "Pure PES NNPs lack dipole derivatives for IR intensities and fitting NN charges to partitioned QM charges (such as CHELPG) suffers trajectory discontinuities, requiring dipole-supervised environment-dependent latent charges.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Spectroscopy from Machine Learning by Accurately Representing the Atomic Polar Tensor",
    "authors": [
      "Philipp Schienbein"
    ],
    "year": 2023,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.2c00788",
    "arxiv": "2207.08661",
    "url": "https://doi.org/10.1021/acs.jctc.2c00788",
    "kind": "journal",
    "failure_modes": [
      "breakdown of molecular dipole and point-charge IR models in periodic or reactive systems"
    ],
    "claim": "Point-charge and molecular-dipole ML spectroscopy models fail under periodic boundary conditions and reactive bond breaking, necessitating direct equivariant prediction of the Atomic Polar Tensor (dipole Jacobian).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Simultaneous learning of static and dynamic charges",
    "authors": [
      "Philipp Stärk",
      "Henrik Stooß",
      "Marcel F. Langer",
      "Egor Rumiantsev",
      "Alexander Schlaich",
      "Michele Ceriotti",
      "Philip Loche"
    ],
    "year": 2026,
    "venue": "Physical Chemistry Chemical Physics",
    "doi": "10.1039/D6CP00911E",
    "arxiv": "2601.03656",
    "url": "https://doi.org/10.1039/D6CP00911E",
    "kind": "journal",
    "failure_modes": [
      "mismatch between static Coulomb charges and dynamic Born effective charges for IR spectra"
    ],
    "claim": "Static partial charges learned for long-range electrostatics in MLIPs fail to accurately capture dynamic Born effective charges (charge flux and screening) required for condensed-phase IR intensities unless separately or locally coupled.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Efficient Composite Infrared Spectroscopy: Combining the Double-Harmonic Approximation with Machine Learning Potentials",
    "authors": [
      "Philipp Pracht",
      "Yuthika Pillai",
      "Venkat Kapil",
      "Gábor Csányi",
      "Nils Gönnheimer",
      "Martin Vondrák",
      "Johannes T. Margraf",
      "David J. Wales"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01157",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.4c01157",
    "kind": "journal",
    "failure_modes": [
      "missing dipole derivatives in MACE-OFF",
      "shifted harmonic IR band positions on small molecules"
    ],
    "claim": "Because MACE-OFF23 lacks dipole predictions, IR spectroscopy requires pairing MACE autograd Hessians with external dipole derivatives, and SPICE-trained models exhibit shifted bands on small molecules such as CO2.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking machine-learned interatomic potentials for molecular infrared spectroscopy",
    "authors": [
      "Nitik Bhatia",
      "Ondřej Krejčí",
      "Patrick Rinke"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2605.22367",
    "arxiv": "2605.22367",
    "url": "https://arxiv.org/abs/2605.22367",
    "kind": "preprint",
    "failure_modes": [
      "poor out-of-distribution IR transferability of invariant MPNNs"
    ],
    "claim": "Invariant architectures (SchNet, FieldSchNet) show limited transferability when predicting harmonic and MD-based IR spectra of unseen organic molecules compared to equivariant PaiNN, SO3Net, and MACE models.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "PineIR: 3D molecular structures from an infrared spectrum alone",
    "authors": [
      "Giulio Benedini",
      "Pierre-Paul De Breuck",
      "Miguel A. L. Marques",
      "Silvana Botti"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2611.34334",
    "arxiv": "2611.34334",
    "url": "https://arxiv.org/abs/2611.34334",
    "kind": "preprint",
    "failure_modes": [
      "high-throughput IR relaxation and Hessian convergence failure in AIMNet2",
      "unscaled MLIP-to-experimental IR transfer errors"
    ],
    "claim": "In high-throughput harmonic IR benchmarks, AIMNet2 failed to converge on 16 VIBFREQ1295 molecules and succeeded on only 2,033 of 6,517 NIST molecules (whereas SO3LR and MACE4IRmol converged on all 6,517), and unscaled SO3LR spectra failed on B3LYP/measured spectra without fine-tuning.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Paired-Isotopologue Hessian Benchmarking for Second-Order Validation of Machine-Learned Water Potentials",
    "authors": [
      "Yihao Wen",
      "Xue Wen",
      "Baoxin Ni",
      "Wenxin Zhao",
      "Sida Li",
      "Wanglin Qu",
      "Zi Wang",
      "Yuqiang Li",
      "Hao Wei"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01692",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01692",
    "kind": "journal",
    "failure_modes": [
      "disconnect between force MAE and Hessian/isotopologue frequency accuracy",
      "normal-mode overlap scrambling along H/D isotope substitution paths"
    ],
    "claim": "Across nine universal, molecular, and water-specific MLIPs tested on 5,100 H2O/HOD/D2O water clusters, model rankings on force MAE disagree with Hessian and isotope-shift rankings and near-degenerate modes lose individual mode overlap along H/D paths.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEM2_4z77rFDQ04JUfyC0Mm02KHW2EqLU2vNkOGl6jJLW_JF6JedU2n8xLriuLdX8BMdrS38ZAeIddqTsFtrfM1sa0UrpMGLup_Qi-EDMKbKLL9K0y-K2Egmd8VzE2Y)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEHujZbqE-YUV_mKDHVizsvqNSqemX3CMx6O5xK3LQ0upZyAHe79PynaYPdFVbQqeDff0qkOuXOnF838jG9YgKWpe_24xZBy0uGEuRdDCWbQNqMUZvoUPj-ZW9qZ9EMyOkMkWW1pGz21AKUgb5-nGAAPWgDfRa6txAFnRu825H4xvhGwQOtN6y_fDNGStyKtTHazqcf8u2D3lUuTw-gKOXO4hfyOGMaymIWklxIjzbaP4bQorXXgfMoa8biEe6oLkWoVWNxBotwKCh9sR5ya6PSORct3lKUa0xTR_Ibv_QdbbpnyJe045ckjZGkxuaZ-pB7yjX83KtJOhO)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHakGMxUEUuBej7mZrL57Fj0VEXA2MfMAw0DJP9PGAY6kdtxurWfKA8KGJWr607W2Ohr_G6zFqGHVo7oKdQCzKSP01BMjuWpEDEcgECtawRS5xIqfe0)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGliCuG4wPB74i8IME6bavZhN0ataILQsISBYT2s3dZ3nJnZyh3XFgGx3KnZcmom2a_OsoYpmVG-kFRQ7CkyA_wDffTyJFPwuG2z08kQ05_IeSv8XUiJNTVMfER4UIo9MXu-FVww4uq2daZGls8losiiKkUhcTg98BsODLJcE-BWQgwAISYW4-F2j1pbiVpIvqhks4taNF7vVuL)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHpS6_Zu0UJl0S1FnoK7D-E3HevwGfAUeaILysGlQG9fmimHfyKzWBpFzdFxyQiM2PoZ3sZs7YH6T8dsIF6CfHLHrrOjQ9iDSvu4VZzG0h3GQlt_fwIUoCW)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYv8eQS5tz_eZZ4pU9uZ6o1-9Jwt9KET2CnpKjMgQFYyOU6h20hUinJ6G64VgT1cnzBEoiEe4b84Z5J9ZlhXVw6zFgg-kombh39sBWS7y1V5v9InMNHjqb3x-OxwtTT5-Oz420HSO5rexJaE9UHQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXw4ovS9Ar0qqiftFZauDNFoPD1h8SLTLi3em6T_ZMwL46bjuEKkO1Vz2fl-tzO8RHMg0vLmKVeDUUSvVFXuT_qxjKM0gCjZEzl_YA6-f0UD8Ew8gZ69sw4rW-CDCFjztSeBQtmkhKATriGhhfwg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnvfMo8N3KJTuoP6T3nQ1sRCMUudMW-Wi5NjGKsltXgbW62P6q-UVG8vfFdJ7d9XoqMm2AUhryTYajoDjD0-W-FVvi7RWw8SgJTB03wP9oJiMX1gSjKQ==)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3Lo05HgtspGVXzlMNMVs6DDfexcNwDJap-0nmCH1YRGjflPg-8TX-b6Fpql_GLIRwX4zF8_nXh5UatJArtn5hg-w0bmEN1avY0oOd3IJK-laaSLyGsG_Vpw==)
- [sci-hub.box](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEkoPDUEAFVQVa7YylhZJA_oAyTmJFKeyIkaDKjEFBaaCPSYhQ-D8ssQefFdwyi9bCVDQVtoQQJC2bwGkWi1lk5HRVmDg7xGdHw8yBhGyEpS8sA5JxkQ5tp92ft8Dz3VnTcuZ6_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBTvpAD1KQzXR3_5DUL4OOWUQolMAFcJYef6wfBCeESNm8ibcuOLtKPN2K1eoHav3bZ89Th1a4wmtIcRCyTEIuloSS6UDOuGW4wuLOvNfO0E4COtOBDg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFDdGzy9aFEgpD62-Cf4lBVXiqm4V4aNTUiryuC6ewTjeNdT22MjY_Mjrjq8MhsmK5W6czoc6ol7GT3IwO_uzL_a6wP5RUGmTDHSUh96HDfMz-p0_ur8ixy6MzrBzuZy66-U3Smi6i15JjR1ZmZAozWGA1BAUwnaWW9hJFHyhdPPXbwTHMHbzrcjMaf_0j2a0rpZ3-Y4-cQdMyxNiOcBk618vyRxUolyoHHTjtJGSF0q1JEuX55unFea9RFQsQJaM-0Tl3eNWeX7qzaGyBA2icl4o8fA9PcTkOZxc_Edze0N0=)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-jCyhhIrZdkXAbtzAN38-PoKiireMbVZuNL_NluU6j0luyiOcEPJUZsP9bjmahpmog2iTWyxbgEKqocdg7NzucoPFW9z6LNICMJQSQmG8pNwOZOZvdKcNHcRxIqS9gwC9umhSOeNNiNYoGlV3JEL8wa1XEORRu5dErHQfdeKkN98cVoXvWZDf2YW1OdXAkLrcUZxXNdxiQKdV22hODdE0nW-azHfXzKmShNLL2jyy_3N41YpFju7fslxvEJgVcj73W6xf)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZVdW7PdJGkIC2K5R1H-BbH1zOCDlbBDmzTVGTvx3wtpfgqWiAMCfA_efS2fjqfhof1-Crhi5yT9YxMOgrAFLgcIL4JuvldFh0KcV_hZgbTB1oTjg_9RYnhuLJpzgIZQFEsCGmrgZvoYPVqT49moqX5OlQOviLma9VgJ4vToy-qrBaBymNlK1I0B7rCHqF_klg27pvFe2SiFzF8FaKdh-TdMzki1wzhGa3mSQZSfEEAu3rABDLKvN_ypC9GCzRIBtwGzAg47-eg1AQF7WgCMcEwKngQ1fi1j4hEXiDu9-2xZQKk4pmQjeBajUEYMBMCtDV1V_qntORvJ3P)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE29GLlhKyIeTiBY8ruijDK9a-qpSvFsZQS8ul6mxQo30rWvAMomZQBS4usUSAiZJT_er7smamZT_4-vCao7chVgALVc6yQUcmE2gJs1aB46iZMp1aqbuIZKjr-ddzupuDaTOXps_WqYaKULA7tqICqIJcaCIGG6Tl_AHXNX0qwYzG7g6xZ-W1qqp9Klaj0VCAvjsBkROpHqWz5B0-JvziedUasP_44Lt_Tcfqe9vQnOcpS9GluCmGofkJPzq-JdhkKkN6wq4rH1pszjrpfC3ACxgVJB6hzGIDUvlSLnObitp4v7kHSqA_x9hzaGuHho_mnLTo-J45LYaG0)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjd2Jg-_4KhaCcSu2yD1y8x5olDoOMGta6f2cHMrvb8YdX18hcmk-M-IZZhtRkZf6T1N-h0fs32N2Qoa28VvflFkzQROsIfZMIoBaEwYXJCsJg_9r4QDdFjUznWmy_tyRLPceVJpGMxCo=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFoOf6H4EVzAQ1sTiCs451sh2WrQpxBxOT8eIqEMCyXKvGcKlHyX-RbifbUVJdGdGHH_gZdGazPsLJlytr53n4V4DwdrVwBa595Qy-BfTjqCjfK7RPP1g==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEZraKhPAIcDM9o6KCEOr1-oEhaZOU12ktGiF-jfAanuVpoJUy4UnsQ6cpQ1Q-G_4qfLZFws2q4ZnKvvtKXaB-LOI3R9ZU3PbRD0ADQEeAycizwh4ANpY24niB0BcNe99NVtAzd8dVyjw==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkl31fgyeTu_ARhLML26Dlmx8EYWvZjQlreSP0SauRRWwculYFGV-0qTF8xvRSTsk0u7nxvCRfRnVUB6VDrXVo_Z_E487s6eFDBKfwwuHpMEuCH_oV-3JyxI6nKi-O9Tn3_GoikUNigCEA-ghNOFDBUIGagAt8R6UpNyhd_TCTArL_4qltk2w9)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHv--X0vZ2PkdDMyYBhA7d9St0Nn7kcsdtqCltpPy3DhUo7UtXcq-DuPmTuZJfr10fPVkIBP-uEedVt2eZlQ7tWmwSIVIe_9LZrPT7Lhbc0gTuIevpIbc1PnKd0AkrGw_7CzjdKFiD1)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQf6oiiDAhBWsUC_-1P5iEU542uI_GC7uJPlxDlDBLPEl5hdlubjhtXpjHdz-jG8cuqCoZt--58uI0D6exz_f1Qb0NcNiFwe_biVhGxX-JS6qBBW1ume1VPiRRmtcxOZZDPoZ0vfb9gt5bg0cA0b9LXQ1pu_FQxRacbtLAiMfbIbkkIjvHArIj)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVDfExY-x1CRuFY1QedY7wiQhG9EixCz7e7F-ABpXg-RKpRPtrp0Zl-mEyhNmhvlfkzC24v73nhq79vYCixOgFVdpt3IytA83IGHIEPNI2UVs-ZplgZGvALg==)
- [wikipedia.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF7Kx_8ObkD6o0dsuQ00psuK65bh0cZBAN7kOLW8GF7hYdD5rey2DiPi48LUy9YS_2V15SLcjOU2W7hJ-D-tz57wXFGIADqnQ4p6qSdWpxOWQm8BLBeM0Ld3TUVVXhq8t9S8lXZE5N7qdFkrOKXimGWve-tGUiivUjBciQJjvBG5dQO)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE06BjZdaXbJvzjcPtsgQ2w-ZjLmaxV7rpIYkPUrcOpNY3cMNzaLuXJIyCkjDS9Oh-G8alzlS2OsvU1BXTpWoQXm0mFelGXzfDnZ3SUlUnShG7uaAFszBt7OhO1YmqZurDg52IErSpm1NRM7kh3ADexPbMa_WHeZynCpcIGQTOX6X-GZRm5bnhSR2A7qiWFwD65g78FnsTlN2g=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHfnixcGB04Y7qX2i_vihQaVyIdgoZ0eDB9u5YPdnnTRHGLYxiPQrY_3vFhYJ9ZJwM5JA6OuVpZP9Ba59ETK64wwyaEAQLRKEXJ-_dLeQrQjyEV9whG)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEZ3vBoHv7xr749WR8AUDQojJZ51ve5TkRi0FVLFEcZ076T51HUW8UcL7VyUs-x9uyXRK0bZ3M3ixjDPa798LW7h0B3NOdFVP5Y9vQvpU9wfUJmFDZgd_8xyZBdVu52-Lrmbjex7ojftxVNyCtJv3pyNWEciKXwVc4oYWQk3i51TPB6_M3JE69A_F2eu6MKfYKpFu9iORgeU2n3Dz1bVbR0paNTJdgDsk0V6X62_RiZvEPcGW3ttUkWjMXG31GU3ANMJo4qO48y)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCjT1TH2NF-9jRbF8S5V8oGJYjyk4LSHkD7Biv83oLC0Nm6QY_G0O7PgoNx0qCgUtq8MhftfnQH4eAWdl1I9wNOBWQKVKZtSZr5wZzNLWEkYE6CE3E)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-GKkuwAEQQUIouNJJifrCFnv6iDu2BPU2ZP9OoYHhtQTwhDDGKZsOTLjZHNmEvd7-G5um-q_UVcMcHeu4K12GPWMUmXnb3MyGzAS16S9JHNZV8vGQfd7zbQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGEoDr8_WNgUi8ydfocsLy4wy4WvvAMzhqBBAftHyY38nCPkznUKsXJzjkcK9zvZ_uoNZhR3lnngz4wDCs0_e8rNVUd80mc78O1t9Bhfz53hPVZR9Csw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGJ7OK6QNXIup0_qNJ_CXiz36MVvGKEmJXDaRtibb6i96qo--Csvt2VHoctvPNuEkX18eCplvIxXvhnEOlg39HDYimxGXXSF-6iWkwgpvHMWR0JJXr1xUn-g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBMPy_JavvFlYu7fnvT3tGZQIMaiSmR6YBhkioNrvFL10O0wPHYqsjknY0qldOlR3TnMy3iyFi2ulcOa0OhlQ0dVo0Af5s2IJs4aDOx0uEBaplePD4KNGkXg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAtadJUn5CObG2klWVBsQ0QvolEJXcDFlG8YHZPpe4CW6GedrNae3qdWYPhWV_36Z05rg0KdjdXwsdqrk4sAGeHmNcKi0-Uw67LNYvkeQW9NVTjgp9E03npjra3WnCHw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFy0gl7zjEDCDuUQ7ruuz_wfSrot0odTLT2FxnoE02h4yKU48MUZgr5lxhs5oK7VuCn4LN6yOoNJiQ7fcVkELvw9ImXEjnnvKC3gZbhDLh22F31hGGA6UTjJhSrkAaKx3RBT4QTbodhaWT9fQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6Ecl1a13AJIfW8iwvDUY-WM5yT4mnAMIEkaZdVEBjhmh4XSsofZaUPWnjuVd0aUpzaIOdHWbjxk9635mVMk0iW69nxS42R766A2xLw2Rrw6elhxzSGeWZHz5ITDsrnyAwS6fgQjZgXA==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrcUhalUKoU7buqqLSofK1oX0Xm2Xoj5FLbV_sZekjvOvCYlD_CVUn25q106How4iLMVXrckkqZdpIqNGi_Qk61JGc17NcQeHgnqZau15u68bKOBVViK8j_tL27xcvqo5RUJR2Wa0Y4dUmXfgOAsOiAEt1RIKpwLuc9h-JwWT-JPqU4-5RY2B3YHv0FpOInVbXk43fbHRwAQaJgNB4zBoSXQ==)
- [saptarsi-mondal.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHkf4C-GxZmGGl_VAIMHKNLhjOQfW1zrt6NjnsBT-PH-xeGRyLfi5dsDz-6jGlChbld7KU5y0fa4rrzOR-zEwLyojsZEV5mT8DNQVGco_Eroul2Ooj4P21SGEJ0KmQz)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEESglUTR8DVRch4v9k1Wp_WUgFXnEaaR67pGGB87oK9fo_JcsCNbWgFjmVp_sFrS_UWtDgc-KsGFIv_PFf4hl-Xr3wyMG3iU5Y3HdctTE1gxrRtw5f-Eqvx1g4gqBgXGnm1iuc3skwTw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH9DfWGWXcPgPgJEHOjppx5KVynj2GqOHtXuLAPuowv2fCmc02Vz2D276DQWDYhX6CtO6AjhG5ggtfPtXF4TbmEbfFOVcRmBUZv1pOpQhAJ5Ib3S3sMG2IpXbW3XBM_0O2cxxSkTUxELzM=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEeCAPGNumf6f-2sILL3u1LXq69_lFdPkF2MpchIft9h6pWgb3N1KZCagduj141f_oGUSxdO-OFFn_q5pjBujE7lchUSd1VnumejNFXR9JC0zR5qvOPI4qaLw=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiNgbLtAQDjHSeMbhzOGxDxw2zwTgqaJYjkJaUq6TAfL2H9Bxo0nsor-oBW0DOI8a9q8B-QZ0Wcp2ECUT14Q9F3uAJGOOK60j-W57_eXpzvaaFZFh3VtmVicCLkyM07C634ZqK0pQVL53O-mBHVfuV8v2T-nhBa0sW-nc064vATSCR774AYPXLRdmxCq9q4K7O9mjL1g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHw0kJOFzCRMD7plbuD84M9Iyab-Y6eb-6KGBSugEZCtjlgv41Psc7g-sZT4wt84Eq4XmsjT6gojjxtyL-hoSx7-vAR4ai53i0pt9cDEGavZ-MlACPD)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG38merUJSUg4WS8YwopvOpz49AGxN2ZlX6E6eGolJgAjRkSY4QKMx_c1o5l_aIdXA6Bgsy-SttSyboIh75XMl17vIvP3cceHsq7e5fmTvoAC8PsAcizM-fRs7DgkVdvA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYQWbPoFIeon9JINca6nzvRPBaupFp_TErzMOkaEKBFKkU3aLTmMoFquZRO_P27nQ5wqFZ5SWRsKkAXWcQ1nck7KqObJTqCVigXc8lbjMwAbHwKyxoo91qxcX82XsXz9q03Zp5OBC4AA8vP8RTHqNNL_FmsGOGJmd_a7LR081Cql2xx0V5lzKzx_LVnc5vpoc9urax6hap3szJVPoiiansSXZatAr6EthuFPORGD2OrPTEocnSGcNOv8XYM1E=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEDWRJ8yi1xC--R6A7ki9cgQGrwgn5bUglqN4T_sA_RNFQw8NwyLHclSDZpZAAO7U0tyHf9bV-l2yLrbgmihqB165kL53osC3H3BrQ6amJ6ktP5Cc5G60HDAGt_KnxkJ5AsjaClNnPzMKEOIX1b_wPff1s9OQ28bXoTgi0Q3ohjHb2H6g1nAsDhvxuTrny-fnpM1_MWGSE1uAYexmKZimvoSltc9BwSh7ggYhc7p_xPNso-y1wOHjoPFR5TErQ=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEV_Kl1KMHmzoNxp4c8B0vQr8EI60CD5TEKYNXYWbnepAJZLwagDrsAdraAAPzueuY4Yyn96XsXbTyF5Jk8t78ZPlCBTWLpU0n2BXQRxPTyZ2qowIfpXB3hcI6sWZVJTwlthC5gvtPzkA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEHZtgr9bBytk98GCjNYP_9hySMveDT_WwD2n7JnW7NLokVkaivU1sCPXtosg79ZJQLDvVrDRfYWVz2pJYsZnyXxCmN_RFjn4sturlcimlgYGb6D2XpxhCVPEVczBw=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBD4uM7sAxAUmNd0MDZ8P2n-D7lf6cXKcMv-hcW694Ta7B_0mue-utEE6vh4KnL8ERuevPmgXX_wKBAuIJ86uZoUyezlUSZRmDJWQrDiMNnw6x8nDE)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpgFn-Jp6-GwMsZj3WHiJBwPYc1hiwgPM5Os35jHp4dNHuTMKiN1eWnIuZXxgr4IPnKzsELXbUcGeOOQKxh36n7aKzxdhG3byQKSP7xBeHfpzJBHqQj7tm)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGfItTardZMpPoJqcPprhkRpPV6MfCCLTlED6G6xN9a06eh2cOZRtCaQwMk32JSwOcDpDeeQJn1hhCtgfQhFRew3SUvcJxYrTuBTDPoatll_-RHmWjfyTeHgaeeock=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEDAMYoxC0j5Avay6CfYxLFtnSkhWXYraAjK1dbzv9465tte1b58Zptx-DCSzAG7Ni7f-TKeXhV_LCYuAMtWrg8NhEINAmhuselkqrnL0QScG2Ylmlpen0D7cMKVKfaDWGEWzAMTA7SaQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEeFspjJXlkOk_0IZhQsS79VMkq8uBJbpCLzLtWolLFMwkxNH4fd12aoLTLvZ2H9Y7ubNq21gfzT5olNDSR5N6gCpLc_lNdlCEK2TBQSAmNkj_CrHRcBh_CeIJc7CEw0_NozMshqDCCDfZqzlKOWfwGQIFPFLzP7YAWGNVRYT7-HbojPrB_FZJpByTmucuFLTGniZN9EvT4n5y6Xfz4IQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEQMrLQbdc-Tx5k6a8DSy5KaEygI5f2PPwpfLWrBI45HfiIkOTCv-yeSd0ksGk5o3sbpqss-e7AQOQrqAW0d7v7hpQFT0C9iPC8lIkyAg8dJX07qxFlounfw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnHmaxr8EOEwFR8AcAq39UH0LbgoDvZok50p0ugzAb8Tva5TFVEIeGOiSWdKx8mK6mEHQhnC_Mz1Z5sDM4ssl18JwxsLmXcsGu2zP9IRyyAXlofFAe)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHrrqKyuZjH8_IlJqIkOQm9-CcQ8c52P270dCaGRzRDWLIyq1ps-uKzpvt7VLkEdyUS79SFT7yp4k9SzMLuNethxRG0iebbTnkQBnke0FD5OtjLAyGhFvzGyHOFliI3N8TNeUTl14MBlMmLQ-6fVAwFt3wKoiL2rmw6DWfULLM631MflmFxK7VP5Qi7GgAG-pv1Suw2lv0sEuTbXZh74j-OmNOLYQZJs2yPdIqMMYMpeg==)
- [princeton.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFErryWdjbfPcV8mnPhO32N8TZv1s04Msg_-wHMu37EBWI0F2bw36oOGCX14VoZBJ36CVkYED56F7x8616v9tTtnhRVHVyJxca_WnISv9oKGhnuHkrYhfddOmqSksHQy-CXG7AuegcmpHZ3JwKIvv8Jcrm75tn1F32x22bLGXYpfFXDrGGpXahEbbJHvkTejJ5EDp5AQh_0TZhso0c5eftO5sJMep0Li2_wlw==)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZaCw5e2W1SSj_02WafdXUfivjJY5McZhnHIUAJ_ErM45feqVGjNUDIJCeLP4qFdd5bGeD-QqyL9JO1sU4py_ckBMbdFZ5TUtJwnXNkEl5gGnY_YyH0rpNV9I-5X2Sdw==)
- [d-nb.info](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHd8rrVgtqhW27jf1BKSZbz1N_wTs-9oR1b1Ujw-8Qx8PmRUtQ_M9pzWjFFSeMUvAXNunZKvcLKmZ98KlYUHaC2_CW1doz3RjvO_QI9cSad2EUIP12t)
- [escholarship.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdJgevs6GEVFq2NV8Z0muIKUJUgQGVgwRh9zfSlcWwhOIlbNzdNV523PjSoXv3QGRdb9oE48GbyKXQc0Fv4PkRLEI2gmu1yNqDGq37b9RshATbcHXDdlCNSzaz71p1Fg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNXbVxPy56Ru77NhYQpFV4LVWPMrRjhsZ5l54Q5XAXKiagZhBfAmbBRnO0wyMWKinYC7NV_pysZ-KzsJIOm8-4u-6d2RQJj6G9YFoYZUhKSL6eCl34Fg==)
- [escholarship.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE28QNBPt26jSL2SEpa5ShhfgQd5hjNxB10pJySxiW-yWdGHgJ3v-8dmtx1D5kv_XsQrGppqobCIL1soFe20JS-eB8SETrS80XwvR3YlOOZinxbd_NVlHj-Dhyfr94tEs49scf_iqB7O8mMWTJb35k_C83vB9c=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzNaYrb0xIfUmAF-3bqKJqHiVuAHEcmP2l_CDS94j8ezg9p_x0Sey6JJ9PVwEl6qbOAzbgUmlL8382QfiT8cUCJm_IHjEOSC_dtMZ0RWLSc6_S7eCCli1htuy1sQ8mrzjq6uNJFLMWV8JYS9nUSqs6jUY2iIkJpAylPupYVgv0dySq)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOcWgJ8pB0c206Z6LpGPUfTtbUXIvmZBukQlKxWnWeySZEWuucVUOM4OtYReGLrCy0ZXV6rtdx0nPb3gf9rtx8r6p3iFTZefrHxCuAtH-lhaqZsElMJG-X1aw=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECBY8uJxWuB0ON0TkaaL65EOKlZGWmw5OCWZzS1UPbsX3ADLMbBJFg50Rf9ujSAOMZEpd6SnLQc2eCKAww_TMNkRoDM9u440J_UyHKNbt5m1HAxqg__1sv5w==)
- [strath.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpkv-f0FHEcL0iY90d2pp1Ry7789D_ZZyw8XadlnMor7FTSFaydy2hi5Po_snqVij7McbUcaNYkSsYvLZLEFCblEFHJ6uz0HOQCM4OQXwdCo3XoWwmY5JIqxa6BGGZ9VQFHPpYm5NSFAZQPDthZf3-ktLguIOO8MOsnr3lJXai6I0q2GDo9DWi7Z8LPk9Oeo_nmFz2YJF0Er-jQtU_RiAapD_3WA==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGN7G4B2oiiJ36QKgmyJSe6osANrKL6TYlXR9IGjRLDX9i4ulqdvPD4dnNnCyYnJp7GaWCPTQIO8RYJGknY52dhMYPfSc9NRV24I04NLFLwLgzokIcxlL1VoLG0)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtXFoAwOkNg0fyoABsT0vl_lfCumSlCCEyBpoBh57zxTVCO8V5kT_AgFqOG4Xy0EM5_mxcVpkP0bwwfeF3HpcaepPF4T15f4uu4DlaiSD3-Su_KAZLG7qt-7tZfLhCctfTkm-w6DjWEQ==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwB8yRalReuti-9XYrVdmLknZGBXNQPzxV1zmYWFAZQA2WGEQjDSvymuZ0KzrK_GpOOgqpSsg9YF42oiybzu9tQk1D-yaH7RoaKzoWACkYH0ruHLWfI23ph2AKmT_9VNdcyk6hyifjpbUEORqY0MBHrEDzRJ52-z_oyrpEpUmCt6i6AcspHQjYOUVyCdrxu40TI0pqxKQzes4=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQP1tcvRqsUs_lddweLOY7vZsksZm4UhFlM3EvfzF6SLzwmGKifTJtwoIs1v7-8SZAD146I55hlxsPjz1oYZ0c9otKkb6NGRYXk3VuwxczP9G1lMlirlt5HbJIgl7BgwsdiEwjvZdytXO7Nlmm5T_WlEFn05BlK7KGIFF_78Ja7353azjhZk8y6ntVJB353jWbEcWAiaFchek=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFu8Wp3iOpiRl4E8cSm9pNUWmsnaSd_hCKWLGWXWMNn3TzyMUidPf-cIt8016HKtbrnqQIeHXFsbp-xa6w3MGhUZBocqeyJ2nDH6dWVuckRQ3Oa-_iJMtqiwqtJLdBJfM2jvQM608g5jhnS3x8F4aXV5mepx8pUENmiqmUdQE34VZJsfoSzeS3RfloTwsgSI98mSf89LGqiCoQ=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPPfkrDkNtb1qNJtQI_EKj8HquQD35zZZCKJXmlpg1H4BtmYFumc7QokfY2asQxgkU5t4o5Ob2hSI1KDxLsgD-NZjDARtOpTjWSKLLP4OoQ6VUUINd5UF_kr-s0ZGZ1A==)
- [cmu.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG07qK2mYJfT6DhZc1aPh_IYvRjAuTJL9TqbkjSawirm44UcUtT8HNRaZjlfPN2qg9ltIaYG15u9gYmYR4Gayf3njy1LEx2lfl0JmFyTcNrpQCa7g8jW3szj5dmwohzPRlXQZOjauW5SSowUQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEd2E1HQzI7VgWWLLtZhjePWCaUQjo29My-UQ-BsaX93K966pXCQBGnGuOsTEGbdpCxSUBs55-xlvSo95QdU_B9G2VEqnk5vyYQAL8zRHqirXsIgGcsGWx1oQ==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFuLQ9HgeOS7RvGK0J2rmt12GtF3zc2x8YXAJFy1628YYhMx6H_SiqqhE5DDOBC2ABXMuPzV7SVbYhOV8WsM4sJGj1aoatbwjzkws3-eBQd1VR2bJ_1tmJOA3dQHUDz5hW00JP1kYiABcApFmFvxozrgVEesEY=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTpZ-UKM8Io6asvG3taKAzyfZ0etBCcuMFi34VJxPFj-ZQnk9olcu4-_t6GjXaN04IqcSqW2PETMK6pjnWGmAJg8eRPUyH7Zk2j_cuujvhLlLRoHUUSP20ElEFdOMckig-GOcPoWaWVm9ikljb0P5eAd-Lkg==)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEFnE9HpDL6qR3cxehuesKCa6M3yH_hoZoQ5SFWGIivAjJoJ4KpLIdeSTPQFuWxBYPyapf_B9GNcPK5vAfwkpfam7PRh9IeoTUH5I1thvZyOQN6zuOteaTS1z0LVYSbRJQy5ftmR_KebHs-TLCS0hUxWR_W7Rud)
- [marcel.science](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHgnRuicefhpT7qc2qXCdGDvddDXP2d6bjgm3crT3gzjsfBZOpeFW5KauyWb7Woy7r028ouzHwfxPydu9nRyTnvAgOh98d-QELdPjnAQQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQQoQhyjIAK5wRzm-BamJifWNE3cyvPoRFPz6aZHeQU0naa-t1JJHPL-eawfpcCObwQrL540bUwv7FE__Vnh-t2dbmoS_4A6QCt7iNAGUj9M6UJpfjs-mm1j2BNGpjD16y8HYW0BII67FlwGBn2X8hxiGWx0Ft7xwNfi-diBw_Cl5CqfMZ0XsBIvGTMfITl7XMiY-DfmlApV2k0Ks3QetlpMkRaeMB_pEAl3SP4ruW-KHcgXrUWsrnpq2_kUXV4vqUneW0-MNJpXeue5M=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHx9ino8f_21SrjMU0HIr_7EZ8GUVmMrz_UeqkVg6llGqWhg3r6MdUbWoVROLc7JRQCgiuu8GCJeRVXnmzOLHWAZUFJWn-UFniZOtrMqF_qAT_5gK-A9WfaXA==)
- [hunterheidenreich.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhoF0zQb25yyaUUZ0wxnqGAyWZqSPPNFKS_hlbNoIzlM07I4hE6QE3ZoGfLm3SZ2WHF7klWl44bZZ8u-YgYa2d6IBO3GkBpHfFex7jau5oAXEQMzaUyKTajs1ohrMBaP2HOjgtqRFV7jpm0Dx5GArbp2bARPcgZlyujaddYkRMBjHwLjbXaUiJF1A5DRfI8tf2tIkfeRol6UAt7w==)
- [githubusercontent.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEH44d9S5539Z08RPAqJ8QNMqExcICAkt7qlGcFn_9Ps30EK50zE2Z3CZa9W2KCcHiZI6yQuPx-CUhzaWbYFDHcpjlbyUXRiMSYh8bWGipxTF7gfDw6eZ3HZS26skj-ensD6-FfInRyxtG2w02HNSXAp1WfYdgh0qfZzlkT_U_tbu094E3XT7s=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGfttoMeINtoz06ls9EVkBo8OniwSeaOhtnZCSFTwkPenl30VMU3OgQW2EKSbO_UeYGj0NLwtxPW9kGWLSw3xZiVk6OkXi1mJnL77ahiGpnJwT3Bx3PhQ9p6w==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVf-q03zmtP0PSU8FyC3u1L1uqKyYxD0Vdhn9TiUFzEeyGyuHrfCj5XnczE95BCM4Y5TeCMygRiCiW2xDw1M_PoOO4yWl62abgv4r1yj9i0LNLDvD0QLeohNu3OLb8zg==)
- [dr-dral.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6QGlXM5_YbaE2wJEZ2b_b-s9fjR09_Nf2ma-VRz4TKExEiHkX1c7DvC-CMW8bIb3Qn8FFjEJlFmGVE5qeJFZWcWJmdUc73r1bD-n-jl_UOpZhMLW8hQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOH_F1xPkj6q194svqilnXJXPwd6FA2esERB_i5zabdKMkLRYyIbwJXtpiElCvQiUHm1wpy4ImrrqDW1o16rvQEEQwAma3-BUVxDKPz8X0Tb6F65A4cy2_O-tXtUKzKHl7Z8yDZHAT8KfBQP2X5qWarVPtBl9t5O5K8zTNvqXtzsUT)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHvxNsgnUQAJlRVx5ztzhk0SgKF1DZ0HjMUks7sGuPk3xulU37ryYGj4ATU0yFWAN6bXwym6_b0OkLsRqwSP7YECd10Kyj8MfyZ3eUt9PWyyIXhJwOXkwW54SZayUKeWGumipIs4KndP8as6pvfJ3ci7XaVDNbP5PYRZ4D2YfxqrfwFNh4TwT3u5wrIffYgcXiU07_RPhl0t7EEbq3)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOhv6u8CriOL7-T875lCOt6CA72-ijsULM709CSgcRAf8kGGXsNm5RdaGckmd0VbitnE4qi6Jpadc9Z8Va_WyJKM1eQUXN1COQ9QIQhMgKMLYTZbyq67WQy9x1xdyg6JnyntoPwwBJkCxYKi3l8F7pkN9zBmp_TmAUIhuwe4cR)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmmcslowVSY89QYSTR7s-uK0hBPkz4F7Ye8EfHkkLuK0K-waiHp8tNfcpyB-jz7rFCW2BK3ou-4J0v-QJtJJ0omTQc6l-Ek0_xyI1Ztfz3rPTVi2f2exVyZZ9D_xvZPOOTbfo_A12z8Yf_82nNFWIBkXGjqt2uXNKCmSqmCFxbSK19LXycdF6UHpfCYVwv8LmFkTHYpooPXFyJgf-n)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF0XoWO3FBSF0vyzS5GgPFbcnBl_z8dQcaIlUdrgm7ze0JOfFCs03NuflU2lFGxMqoXJAYYclq1lTKkouGojLZsK8LfLkuF3H5XC-eucH3I4tAFjl9iljjHzSbF4o2PZinnO7y53A7BbTV-4wB6NFIUgeZb9AqKp07nkYZ28YX-A57kaxbOyrs=)
- [marcel.science](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7D2bGNe16kd1rcPuAxdrr4j7WRiGNiaQ0zvOPd82811caf-dPbtSIc2YB3wptnL2ViczNgI-9v38RMq4bck0WzXsKNQe5_ovosrMKW-Yw22CM1JFnIw==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHWcsFIEf9qHRaBE26c66Lmj_j9drWWDCIiKPIVpPauUCq2GVVgXXm0qcdvHnXA1oxrzL6V1VeU8LxZjk__Yaqz0XH3X5Q0yjJAjae9X1spyTmaZ6iecp368B585TeSyJxwCw3W2hG2k03YREb1Re0_YsopvtnHpEFXlVE5kyReIg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEuyP2IhRJdJmg7c867OHc2wwdZ7eacL5A-ya54rah9RgNn67_QSGaiz3CiUT22KGPDeJNfdzSxEzAZ5PlYMXIlKn8CxYtUtNUltLnxBUD2gRfppmNu)
- [citedrive.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHkc4i7jJYGHsOtmgrGguokgd3-1x_aJlg0n4vxrWnegQHlGBTrTCqmKs9r4rUuwuRVbr1sg5FOPQ0SDUl4s5RtFaYYRbtleMlRvlnD8EmtrlD-BpR9ojhxQCsCnb0Vjh0AvQimpdXnIZhlv-QoPOcHVNU6NP-CdEcgkBSbNbHTAmu51DE0Jod_58Cj3kdo6kWtQ2d_yBarwXqwUZpOfvv7dY3g7AZCUY8moEriHL9YYo0K0ZYV_VdDhxxiEzDBJY4a9X2KggdfrAJBLu_OGURBR7gkAA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYwA1xxtDlUjv2c4YVJ-zb4b24QBPEO3-0F0HKLhqAExnm10Pk3XyaLQHU6IHFOqh8qsLZsWKeqMc3HHMjf3evks6xqlv1Q-Vp_L3VJACMVk1VXq1Bti40NKXjWTFrT6pqDNwVKCk5qw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFazbiRagLlR4h_WGW13v2lOIj1-Onro3HBRFpU5As0kHOYdytlQnxOpNSYQdbudb5bBfi-S_vvrbfO1rjXwPgt0irnk8Qx5A61nrG1kQ8Bk-GCSAex31qbhKNGmnY7QxIJjY6qQkzCA2mgkoQ_NvrVfCiHBdMQyEdL6klskCNmMXbYMRwQ8kmv3whCfCZuVDUYjO9S73TSFPez5-QKptY=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxDvKIJ42gd4SXy5WdFdvvntJ5PbhHkIaBjrcNDyljrfyRMcpAMgFRCU8hcUR0oUUfkySllVxVZTfd6Ko54-2XHm0io04eM-w0_pUtmZC9UsouSvZEIw2lcZ4lm5I1Evzqhth_2bLLxW-z8Ls=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGYQAiOfH0f03sHg8zaDMRjispu2yOV4A2pXb3Us9a_o0qi9UyJSUskvh4J4TrWY9EHDqOAvUHPaOomTPxVT8n4QdXcECokNvW_hP_-QBGwYgNKKuXw2aESwtaWm_4)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERiMh-L0c74sOM1rBh3aV_s_O_iEn6dzjpuQeB7JxLVWvqMTe66o9cbNb8oUgkMdm5b4xtdavqjtmqDQC4eApOibRMyFvbfTcl8Mo3mqYHsvLJLJjm0Tay)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUQ56MmtDr0fc4esI1umz43_V346gZJ3Lw7OBlz_ragpjX6hQKbZnQBpez7A4swcGcQwsY8wHQZ1GAFz1oz2yI7mvEpTmZhJv9yGRLj89rekXY3q0EGGjt1A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE79QYTZDLEGUa0LcblZ-TR9MWnM2oWGB3wcPlS5nOi8VIoieZjRdqOZle3QcpyS_yq3aMrownHPb9wAjZSp_UUV82ZtQUyDOGry0O-5S-bCuPwc6ERK7jroVidzXAZYDVP)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOBJlYnWvrK1uABHyNll0aq0MoLk1USgHHAw2YUds0jOAsGu9AvURhHKa4L7F0OG4IEpXAFvrPQYNK1aSeTq999MK--mIKAKG4AfXUq6lMB9Od9HwGOxbb0s2dcTy7Pxb9RixVwSgau39FT4M7Nn5dDdiqBPvOqGOmE3o3JeX35Oe9uJgAoXXlnfMgg_hrYgi2gdh8I1lxmFe-GRMXxRMJnoLhaola41W_3prLH3F3gnDf)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfHoGkhG4kRfDkFnkAkBG18o9y7zUBk_vq1ApfEuEa8qLxXumQGGelfd4OzccfO45ndpPffX_ilUMrDNbeDr9Rw64fWfZHrB71mNANznIH9EjBOiAAbrxWXawfDh8Y0XXefm_LXxrBqTjSoi_uVF672uc8NOTn4_baPxaMqpzpUhyHNiMY3xZGXtAMcVtmJLgrAhoZ0vgVAuzOT7BmdFR9vG5qUKrMpJikci9kqQQDsqwXpoizdlT5BsgBlPe9Op6GnVQI)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwyvj7LqjTZgf209Gg_etc4H7gflUlw8UexcCqXgzAJigZqc7Hy2HMo-funSS7h7xJEygIv9LhusYwUq-dARC32OIX28XLz0OWXpMwyzkmlftFDuCk)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHMwCuiCBIhV7CqzanjcYUH8-rMc2oqI8PSpWPZ8G4M-WwYkjjJYg_UuTtOvOfFKSks2dBfGS9_NshZw93wdO1ZgiNIta-g7LWZ7EatxL7AakdIRicd3jLNJAj7B5IBSt852eLSJLG7nStHW5v2Kd227pTWGllhrG5KT0Vdf3gSI5vlKXBOMqROftScDTw16hX8lg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFPp08CXx5asxbYNDxWImeyxruNLf6d_fsMEeOMjhbuFYS21MENDMLxccnmEeuXzfY19bclSwwOhmYowrorV7YHIoOH8dLdoTDyXttB3sPEmhJIaxmOMTP5X_Szt8B3xG_tj6p-_QppUpO8t3aHAnq32vdwMZQSlZ9Uvw1GfG8_cemEF8uFf-mKDv8h1bQTcwGP6XGpRQNoxmyv_3ZN_G7tD9Som9hOF1gEOj4y-wt9V1sP3g==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOCXV721XKhpf0HP86Nj6jc2xA5FBFFlA2_QG5PzoR99fYU3AJyPPeI2wAVs1A5wZmoWHUM2mwPUvIv5d9zyQAZ39TrQsN3hE05HIBjDe_nTU5Y0yIRKuhmPFAcLxenkvIz-gz67Ix_JIKGg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjBVL9tjqxbJrd7MrBJpQsYa2JlO03h5uXG6MUkYwuIpCTxUWEXXr7blo-hzNljz2dPCyorowuEIqVDhrpsmKzRZC86MmpCVZ2hbrhGftWlF9jqkklSQ==)
- [tuhh.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxhl-w4CwfkUSXD2m8Y3tE94EiZnZSq6eseZKWhVXHu_545dSTY4RVYjpCSaFjb2NEus9znLAVH8_1b9Pe3EQY1GIZDHKmopoB8OgZCWuDAMmYxx6G1y4eqeudqSH35nT2HdEwi7P2cqugPDgx4J9pKQHI8_xQWRsDdwPLzV1Nl3Cf8A==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTnZGrUZks047lRcJqntJ2INckFzcQndW78DHZsNvYvd_qRnHYtdEhN_UFpX6lWzQ4rSeu40kaQ-Dz86QpuaJjw_KyhzRYl34WIAjGvnRYB6z9HIeXdBWMCuomZYN3l528j1xhuR5a)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwNSVBoaA9y3D5ANCl9QWgmVKS3pSBbb8-NRKv7IUhvZM0MUiKnRItfByYQt8YQaaNahVqAOhUtSoiskEXoXWwWN0aHPX_yFPW89YqVi_zJbPzq-1gQMwNgpWEYNrNz9ac7KarYyA=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEeeAwDmTvaKCFx4AG7JhIgWIIuODPJ-w0XP1n76qfhBtmJzliiPisfN69uObBVC-Z8mtek6LBG1cweGr-gxtABijgRgG0Z2tz_Wb6xVMwnmhNVH-4ycRVXVPaz70YO7gxlKpL3WfF6oj9_fuZL6s5lqslAOczLJngQroDW2lsm36wB34y3arnsU0a084wVfhM7ltdXvQ==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHsM75RRkITNfBBTUu3MaD41oop1pPhgedaqYdFXhRGB5XeEaHX5c63cC82GjyfFkLMOxfaWPEN0OZdDg_iuSXP0zd2pRWaztspJbLpHwRge0IS_sljT6wXNSt2)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5qVwUD86rDh3tewMVeNa75qvHKGrw-BebSmawZScfS0FIJLjhE1VcpSxie8SbU6xFSxGN0BVFA_XQYdu1mT4dmEL4BdPeC1htmujcCmYCgg3I_XKtBg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQED6gBnB6_DLv4OLKrqTFICBsA2hKyTr7i_lsAH4E6KoPwHH8_qAYCZOsa3a7CEFZNbfvKG1-8BdHWBFNYSfCe2zJAIkF4tqHbyDaRxFM6GLA90McsyUWayjg==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6cwrnesBE4w6L-YD3IHIptzR-87xqa34KwFyg1p_YdnGpotXN0JpytyximvsWf1jBB06axwuLWT-QbNz5hzWcDGeitBptlZQU7LzvdddJRfIxUSc9TnIp04JJbhjgXtSNT5V9rSjf)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWRQbkCtwReGNoDP_T8CFJPQeks0jiQNmfOUGldIYnLvmctjSrpJHi9Dy8_lNAFj573hroVM-8URZTWYkd5UpY-77Ao8DQe1C6oxtF8y876YDBDTThgInyPEiuIRUF3R2y5GfNULjhmajBs5POXMDpQbtJydAylbVWhstmWgzRzma7IkATL6SxK42G30ZuQrypWVUGHqcCocQ4g3o=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgeWCQcSyhddbw52bmbzSezqnonjtmzgsq_K_jJCHUFpsrZzLWzD10lXFXxZ0bz9Rjdh96nxwMhtEDR4459JEAz1T5kd_fetB_hT1EXP8VU87UfJ0-eJDq02WF9DxCt7sw8FjTyNso0LL8avpxLXVZ71xZWjZRTOaneM43hwQM89MRC-q6GsUk13VKjPpQMe5KR-ekyS4=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHO-3nqop4DomWYV-Otop5KrHBWl_ZioM8mSMPZ_ldNa8uuVU_9SAtwiH4bve-dgHG3T6sbunha6hT5vyo3KdHoZjOV25PWsDHgZw-ZLKcDWtL3fQlI2W8wgye_UV6oqQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxx7NYZGwIrNDoVZorcwjb4SY7dwzH7Vfe9JhNF639B-5jnj9MS_O3aolViLqflbfWrX_A_ccyIz7BoLNYuBfAHkcHrahMOBvPzYI9uD5qpT-uzn_0-Sxd4jbZozdp8VshvwaxLYxchHcxRqJowH8bhA5lCYSmb53i2sO3FRjLsulxFR2MwpHRenIgkTIt-EMbmiF1afQ=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFaXEOCKr6UBC3_gwtwtRnMG9c4M5FPZOjjdziUAFJ7FTOup4bDfmdBVxLnCurulS2mPaucot0ykL1N5Ivj5E89QzP7ZdLhrr4dRHoR7SWB75fTkl_b)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQkU05ruRgZSL5syXLlWQoReOvU_EChgwyKrEvq4eSLaf2v5CSgqEzC9vostSfDdZXNtXXMkDTeUqOIOKl7CN6YKiGeyKERHuRtKiFTJDzUw_T-aFMZ1d2)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3m-Dj5plKWLqLsFke_9I0LzmGOzgYM5q6kTj_wYfcyKC2C52g2jCkAmgEnCwZOxkREsUdBBW_f3x6xBr182I9CLUrBo_eW9GE7daOF_4m-8PfbxMZGrKXGgALSwJetFRd6eWsLW_6Z_YRM3va-6FGtnAWeAkkYYc9B3cPdZSznpGUVrIQCHYU15fb7UVJULY43X5UJzWdmaA5hwlk0z_w6prs7X-YBdiKasBkDm-OivERDpQZQs6T-kvrpZgHXdc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmA64vdQZCPCq4xhbb25V1E5wo4sX4euQWaLni4R2cHG_agg0EAb7V32OPdBHhgCK7Og5HdufZKqM9jM6DiuZo_rJy886c81Q8GG1NPZfp2AvrcHT3)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEumzlpzX9mIrSwEqrpMw_VSkzFkUgszuePb_q6j_lJ3u48hl9ZIRCxjncAUMj__MXPtxHmQQtOivyMelpcBMkrO-1OXiJErubp5WekSNTjTsOBf18DOR0mX4_oRyn6)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHU_KGiCNsqyUTJ35f6-ah-TyM4n1gOeLgPsyCylC1HSSIL-KEsNFF9K7DLIdmPqNNHBR_42f-sfjXYPAZcpsAi_nSnCrgIU4a4TYASnqej8Zz3R6REw==)
- [bsky.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdpXAolF2ea34YZ2_VrBPRymxcEEb3vrb13nbXwcQXo1D-1S32R6BBBUNX8RhVD0QF9vWqTPXixQ9UU-ZG-HJso_PJsy-DTi5Foyyc3H0LlvS6stN7zTGtznYAZG0x69B_l35251ZFKB9pudQR3eB7fHPh8SmTblSputZZJpM3)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFCUFVreg-gfqF7_aOL8hGlTcvt6VaZfrzP8tYlm2czayvcrb-BPX3oNstTUeXgH_7Dl_xVwMaoDhW0ZSFDzEz0SSte6fdRAWNk-YdPxwdamTTwOOo2xkiEA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZsgqFxdLZ6lr-brGmrjBpr3NnL9hQ6xwUsQKDgPh_jwuHzZib9jP3X4iMvkif3SkX31iweNhrsmET4ZAWsbLEeljX-RzYsZLBDK7cIIR87VvvEqBzu8Qw)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQENrDcHS9MSYbcs1Qzmqq4zaY-JUxKkGDPSpYSqAniZzEVdt5D_6Jd2N1YUOmpEzqGtLug2fwVhKc8PDLBV1kdVqJs69hpIIjSEtbzJw_Vx0AS0uvloAVMlUkqT)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGD58paZ8z4sgKt7qCpYmGtW8_iGUCRgnfLUROdRJVBWLGTcQNVfaL_FI6evXKGsmwshg0kYCEprcRfpL2qYJ-3tGKtHym5lsknPkS_b-qQpTGQIw_wU6BDyq8S4Q_juhVkFgUx-WqqYbVqoYNXH04YyXdL00AgwIlZ0UUyRJcYMYFM)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFbJy-qosLhY79LvhM29o0mzNEpKmmCb22K_ynDZSEz4kilXo_bWPFzlq5D5LBsDwUOUAJkEMvZsPC62q5Zc5uxiOIjjmM0w62pBZemFilw3SoBMTCX26kMEwNjByp2d3wwavXVoOJLHqW9SMmi7arTaKtGu6BJ4yiTtztu36oCC6G3goc_-ir1K2VIFsg-fwsd9RrMrDek_W84)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAjxgchXretTHHbGww_XMQhCQ_V_oiTyzqWUrm4k4Qb1ZoX4GyjXQtlTyiwVj5D-opaXB29aYcsQqu3TW9lZfQf3Sr3oWEqjbBrkJPHMf6GcpGrOsOXYY5--BHKCg_jfFaMqMRrab-9H2IEA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGC_XwafWHFWgaVtMF2rtZM9Inw9i3Zwq-MNJ7wW_dShnlRh_ARj7z3vAJAzmO8vH9fL6fIOyqULnlN7lmyHUofhbBbEt5SDWVxkpUSj9pi3ahIp3PXCufHSyBgZFdJaqpB8kLGx-thyUUNCUuXSt6aCiV1UXVfGg==)
- [zenodo.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFxeo9aoD2lx7kLZPUSnTjOEJu3Px-NrlhYdMySC3tug9vHsPZACm-ys6-qVkqPQCi8aHz8nAdb0KZaihQNjB0GI7JuG8n5uerGkagbYWn1ZVIRxCExcu2yPg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4cVd3q3bPIRoNOODWLX9mINW1BE2k7paUzEX2e-1Zr9OYn9f3qbVZ8kMPz8rD4iUH6QxvIdP5MnXBT28kwChxcaXRDcVeS6zI3k0foTvajvv20uzqxyXDEfrEDWjM-Nj7jWcHZFNH)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECh4DqFNz9BvFykA6E8aGoQaewLNFg7tPkqiQd9X4HOHWgWWKBllLp2x4lItED8vzHN9OA7-Grt96SCybgRtgU60ZkcVGXwr6sV4wK-PZYNaeT98IFIPCSfIKFohlA)
- [https://www.osti.gov/servlets/purl/2528028](https://www.osti.gov/servlets/purl/2528028)
- [https://bytez.com/docs/arxiv/2408.08006/paper](https://bytez.com/docs/arxiv/2408.08006/paper)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC12808639/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12808639/)
