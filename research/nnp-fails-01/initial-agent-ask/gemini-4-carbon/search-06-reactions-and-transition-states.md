# Gemini (gemini-4-carbon): search 6, Chemical Reactions, Transition States, and Covalent Warhead Reactivity

*Gemini (gemini-4-carbon)'s literature search for area 6 of 13 of [its brainstorm](brainstorm.md), "Chemical Reactions, Transition States, and Covalent Warhead Reactivity" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 9 min 54 s (62482 input and 29752 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched Google Scholar, PubMed, arXiv, ChemRxiv, OpenReview (NeurIPS/ICLR workshops), publisher pages (ACS, RSC, Wiley, Springer Nature, IOP), model documentation, and technical benchmark blogs (notably Rowan Scientific) using over sixty query combinations covering transition-state (TS) barrier benchmarks, nudged elastic band (NEB) and intrinsic reaction coordinate (IRC) searches, homolytic/heterolytic bond dissociation, Coulson–Fischer spin-symmetry breaking, enzymatic and explicit-solvent reactivity, covalent warheads, asymmetric catalysis ($\Delta\Delta G^\ddagger$), and photochemical isomerization seams. Overall, the 2024–2026 literature covers gas-phase organic barrier heights, automated TS localization, bond dissociation curves, and enzymatic ML/MM reactions thoroughly—including major 2025–2026 evaluations of OMol25-trained models (`UMA`, `eSEN`, `MACE-OMol25`), `AIMNet2`/`AIMNet2-rxn`/`AIMNet2-NSE`, and `MACE-OFF`. Coverage is much sparser for medicinal covalent warhead classes beyond generic Michael additions and $\beta$-lactam acyl-enzymes, and for ground-state NNP failures directly on photochemical conical intersections. Our search also uncovered concrete failure modes not explicitly named in the Step 1 brainstorm, including **"electron alchemy"** (spurious covalent bond formation between like-charged anions in global-charge models), **"hallucinated" stationary points** that vanish upon DFT refinement, **high-energy extrapolation bias** (rather than flattening) in equilibrium-trained `ANI-1x` NEB paths, **silent undefined predictions** on unsupported heteroatoms (`F, P, S`) in reactive CHNO calculators, and a **DFT accuracy ceiling** on barrier rankings relative to coupled-cluster theory.

## Transition-State Barrier Errors, Equilibrium-Training Bias, and the DFT Accuracy Ceiling

- **NeuralNEB—neural networks can find reaction paths fast** — Mathias Schreiner, Arghya Bhowmik, Tejs Vegge, et al. (2022), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/aca23e` | arXiv: `2207.09971` | URL: https://doi.org/10.1088/2632-2153/aca23e
  - **Claim:** Equivariant GNNs (`PaiNN`) trained on equilibrium/near-equilibrium datasets (`QM9` and `ANI1x`) fail to locate accurate NEB reaction barriers—and rather than flattening barriers, `ANI1x`-trained models are systematically biased toward artificially *high* energies in transition regions because they have never sampled low-energy valleys connecting minima. As counter-evidence, training the same architecture on reactive pathways (`Transition1x`) achieves a barrier MAE of $0.13 \pm 0.03\text{ eV}$ ($\sim 3.0\text{ kcal/mol}$) on unseen organic reactions: *"In this paper we train state of the art equivariant Graph Neural Network (GNN)-based models on around 10.000 elementary reactions from the Transition1x dataset... and achieve a Mean Average Error (MAE) of 0.13+/-0.03 eV on barrier energies on unseen reactions."*
  - **What was tested:** `PaiNN` models trained separately on `Transition1x`, `ANI1x`, and `QM9`, plus semiempirical `DFTB`, evaluated via climbing-image NEB across unseen neutral `C, H, N, O` elementary organic reactions against $\omega\text{B97X/6-31G(d)}$ DFT.
  - **Relevance to us:** Gas-phase small organic isomerizations and cyclizations (`C, H, N, O`).
  - **Proposed fix:** Include dense reactive configurations along minimum-energy paths (`Transition1x`) in training rather than relying on normal-mode or thermal MD equilibrium sampling.
  - **Citation status:** checked

- **Transition1x - a dataset for building generalizable reactive machine learning potentials** — Mathias Schreiner, Arghya Bhowmik, Tejs Vegge, et al. (2022), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-022-01870-w` | arXiv: `2207.12858` | URL: https://doi.org/10.1038/s41597-022-01870-w
  - **Claim:** Cross-validation across equilibrium and reactive datasets proves that NNPs trained on standard molecular benchmarks (`ANI1x`, `QM9`) cannot extrapolate into bond-breaking transition-state regions. Quote: *"We show that ML models cannot learn features in transition state regions solely by training on hitherto popular benchmark datasets."*
  - **What was tested:** Equivariant message-passing GNNs (`PaiNN`) cross-evaluated across `Transition1x` (9.6 million configurations across 10,073 organic reactions), `ANI1x`, and `QM9` against $\omega\text{B97X/6-31G(d)}$ DFT.
  - **Relevance to us:** Gas-phase neutral organic reactions (`C, H, N, O` up to 7 heavy atoms).
  - **Proposed fix:** Releases the `Transition1x` dataset of NEB reaction trajectories to supervise intermediate bond-breaking forces and energies.
  - **Citation status:** checked

- **Application of neural network potentials to modelling transition states** — Ross James Urquhart, Alexander van Teijlingen, and Tell Tuttle (2025), *Chemical Communications*.
  - **Identifiers:** DOI: `10.1039/D5CC02090E` | URL: https://doi.org/10.1039/D5CC02090E
  - **Claim:** General-purpose equilibrium-trained `ANI-2x` accurately drives rapid umbrella sampling of conformational space near reaction coordinates but fails quantitatively on high-energy transition-state structures and activation barriers. Quote: *"It was found that ANI-2x performs poorly at the prediction of high energy structures yet provides rapid, thorough sampling of reaction pathways making it useful for informing further calculations at higher levels of theory."*
  - **What was tested:** `ANI-2x` with umbrella sampling on two bio-relevant heteroatom reactions—amide bond formation via a thioester intermediate and disulfide bridge formation—against DFT reference calculations.
  - **Relevance to us:** Directly relevant to biomolecular and peptide/medicinal sulfur chemistry (thioester aminolysis and disulfide formation) in the gas/condensed-sampling regime.
  - **Proposed fix:** Use `ANI-2x` strictly as a conformational/pathway sampler around TS guesses, followed by DFT refinement of high-energy frames.
  - **Citation status:** checked

- **ANI-1xBB: An ANI-Based Reactive Potential for Small Organic Molecules** — Shuhao Zhang, Roman Zubatyuk, Yinuo Yang, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00347` | URL: https://doi.org/10.1021/acs.jctc.5c00347
  - **Claim:** Conventional `ANI` potentials (`ANI-1x`, `ANI-2x`) exhibit large errors on barrier heights, bond dissociation energies, pericyclic reactions, and radical-driven pathways due to missing stretched-bond configurations in training. Quote: *"ANI-1xBB significantly enhances the prediction of reaction energetics, barrier heights, and bond dissociation energies, surpassing those of conventional ANI models."*
  - **What was tested:** `ANI-1xBB` vs conventional `ANI` models across reaction barrier heights, BDEs, pericyclic reactions, and radical processes against DFT (`B97-3c` / hybrid DFT) references.
  - **Relevance to us:** Gas-phase small organic molecules (`C, H, N, O`) undergoing covalent bond scission and pericyclic rearrangements.
  - **Proposed fix:** Automated off-equilibrium bond-breaking conformer sampling workflow to train `ANI-1xBB`.
  - **Citation status:** checked

- **AIMNet2: a neural network potential to meet your neutral, charged, organic, and elemental-organic needs** — Dylan M. Anstine, Roman Zubatyuk, and Olexandr Isayev (2025), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/D4SC08572H` | ChemRxiv: `10.26434/chemrxiv-2023-296ch` | URL: https://doi.org/10.1039/D4SC08572H
  - **Claim:** While `AIMNet2` achieves near-DFT accuracy on conformers, non-covalent complexes, and torsional barriers (`BHROT27` MAE $< 1\text{ kcal/mol}$), evaluating it across the seven reaction-barrier-height subsets of `GMTKN55` (including `BHPERI`, `BHDIV10`, `INV24`, and `PX13`) shows multi-kcal/mol barrier errors (reaching $\sim 3\text{–}7\text{ kcal/mol}$ on pericyclic, diverse, and proton-exchange barriers), motivating separate reactive training (`AIMNet2-rxn`).
  - **What was tested:** `AIMNet2` (vs `GFN2-xTB` and `ANI-2x`) across 14 elements (`H, B, C, N, O, F, Si, P, S, Cl, As, Se, Br, I`) on `GMTKN55` (including 7 barrier-height datasets), `NCI Atlas`, and `TorsionNet500` against $\omega\text{B97M-D3/def2-TZVPP}$ and coupled-cluster `GMTKN55` references.
  - **Relevance to us:** Gas-phase neutral and charged drug-like organic and heteroatom molecules.
  - **Proposed fix:** Introduces iterative neural charge equilibration and explicit Coulomb/D3 tails for charged species, while deferring broad covalent barrier accuracy to dedicated reactive datasets (`AIMNet2-rxn` / `AIMNet2-NSE`).
  - **Citation status:** checked

- **MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials** — Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. (2025), *arXiv* (and *NeurIPS 2025 AI4Mat Workshop*).
  - **Identifiers:** DOI: `10.48550/arXiv.2511.20487` | arXiv: `2511.20487` | URL: https://arxiv.org/abs/2511.20487
  - **Claim:** Non-reactive organic foundation models trained on `SPICE1`/`SPICE2`—specifically `MACE-OFF`, `MACE-SPICE2`, `ViSNet-SPICE2`, and `NequIP-SPICE2`—exhibit severe activation-energy errors on Grambow organic reactions (`MACE-OFF` reactivity score 0.12 vs 0.86 for `UMA-Small`). Crucially, the authors point out that `UMA-Small`'s high reactivity score is inflated by train–test leakage because `Transition1x` (derived from Grambow) is included in full in `UMA`'s training set, while models trained *exclusively* on `Transition1x` collapse on liquid/biomolecular benchmarks (overall score 0.10, completing only 4/14 tasks).
  - **What was tested:** External foundation models (`UMA-Small`, `MACE-OFF`, `MACE-MP`) and internal `MACE`, `ViSNet`, and `NequIP` models trained on `SPICE2` and/or `Transition1x`, tested on Grambow organic reaction energy profiles alongside liquid water, small-molecule torsions, and biomolecules.
  - **Relevance to us:** Gas-phase organic reactions alongside condensed-phase liquids and biomolecules; highlights both equilibrium-model barrier failure and benchmark leakage in `OMol25`/`UMA`.
  - **Proposed fix:** Co-training on combined equilibrium (`SPICE2`) and reactive (`Transition1x`) datasets (`ViSNet-SPICE2-t1x`), plus strict train–test overlap auditing.
  - **Citation status:** checked

- **AIMNet2-rxn: A machine-learned potential for generalized reaction modeling on a millions-of-pathways scale** — Dylan M. Anstine, Qiyuan Zhao, Roman Zubatyuk, et al. (2026), *Science Advances*.
  - **Identifiers:** DOI: `10.1126/sciadv.aea1557` | ChemRxiv: `10.26434/chemrxiv-2025-hpdmg` | URL: https://doi.org/10.1126/sciadv.aea1557
  - **Claim:** Existing general-purpose MLIPs lack accuracy across diverse reaction mechanisms; quotes abstract: *"Despite progress in machine-learned interatomic potentials (MLIPs), we demonstrate that available models lack the accuracy for diverse reaction modeling."* As counter-evidence for `C, H, N, O` organics, `AIMNet2-rxn` reaches $\sim 1\text{ kcal/mol}$ accuracy along IRCs, $\sim 2\text{ kcal/mol}$ RMSD on diverse barriers, and $\sim 3\text{ kcal/mol}$ RMSD on Grambow reactions—**but** its official model release documents a sharp medicinal-chemistry limitation and software edge-case failure: it covers *only* closed-shell `H, C, N, O`, and unsupported elements (`F, P, S, Cl, ...`) are not validated by the calculator and *"will silently produce undefined predictions"*.
  - **What was tested:** `AIMNet2-rxn` (trained on $\sim 4.7 \times 10^6$ $\omega\text{B97M-V/def2-TZVPP}$ structures) vs existing MLIPs and 2D graph models across Grambow reactions, IRC profiles, and multi-step organic mechanisms.
  - **Relevance to us:** Gas-phase closed-shell `C, H, N, O` organic synthesis; directly exposes the heteroatom (`S, F, Cl, P, B`) blind spot and silent-failure hazard for drug-like molecules.
  - **Proposed fix:** Trains `AIMNet2-rxn` on 4.7M range-separated hybrid DFT reaction-pathway geometries with batched GPU NEB; users must manually filter out non-CHNO elements before inference.
  - **Citation status:** checked

- **Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy** — Xinyi Wu, Xiao Liu, Martin Head-Gordon, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2612.05372` | arXiv: `2612.05372` | URL: https://arxiv.org/abs/2612.05372
  - **Claim:** Even state-of-the-art DFT-pretrained foundation models (`UMA`) hit an inherited "density-functional accuracy ceiling" on transition-state barriers (~1.9+ kcal/mol forward-barrier MAE on `rRDB7`, >2.6$\times$ higher than coupled-cluster-tuned `PARC`) that can invert competing pathway rankings and skew rate constants by orders of magnitude, especially for electronically difficult transition states. Quote: *"PARC reduces the forward-barrier error by more than 2.6-fold and eightfold, respectively [relative to pretrained UMA and Uni-Mol2]... PARC thus breaks the density-functional accuracy ceiling of foundation interatomic potentials."*
  - **What was tested:** Pretrained `UMA`, `Uni-Mol2`, four DFT functionals (including $\omega\text{B97M-V/def2-TZVPD}$ and `B3LYP`), and `PARC` (`UMA` fine-tuned on `CCSD(T)-F12a` total energies of 9,534 `rRDB7` reactions) across 11,916 `rRDB7` reactions, 224 external barriers (TSs up to 63 atoms), and experimental solution-phase activation free energies.
  - **Relevance to us:** Gas- and solution-phase organic reaction kinetics and pathway selectivity (including Diels–Alder *endo*/*exo* selectivity) on systems up to 63 atoms.
  - **Proposed fix:** Total-energy fine-tuning of `UMA` on `CCSD(T)-F12a` reactant/TS/product energies (`PARC`, achieving 0.72 kcal/mol forward-barrier MAE and 1.92 kcal/mol MAE on experimental solution $\Delta G^\ddagger$), plus using the signed `UMA`-vs-`PARC` barrier gap as a reference-free diagnostic for multi-reference/difficult TS electronic structure.
  - **Citation status:** checked

- **Efficient Machine Learning Barrier Height and Reaction Enthalpy Corrections for Low- and Midlevel Quantum Mechanical Calculations** — Omar Rodríguez-López, Emilio Martínez-Núñez, Saulo A. Vázquez, and Berta Fernández (2026), *Small Structures*.
  - **Identifiers:** DOI: `10.1002/sstr.70504` | URL: https://doi.org/10.1002/sstr.70504
  - **Claim:** Direct barrier-height predictions from DFT-trained `UMA` and fine-tuned `MACE-OFF23*` retain systematic DFT-to-coupled-cluster errors on `RDB7` reactions, whereas applying a `MACE` $\Delta$-ML correction atop `r2SCAN-3c` or `PM6` trained against `CCSD(T)-F12a` achieves superior coupled-cluster barrier accuracy in automated reaction network discovery (`AutoMeKin`).
  - **What was tested:** `UMA`, fine-tuned `MACE-OFF23*`, `PM6`, `HF/3-21G`, `r2SCAN-3c`, and `MACE`-based $\Delta$-ML models evaluated on `RDB7` forward/reverse barrier heights and reaction enthalpies against `CCSD(T)-F12a/cc-pVDZ-F12` and $\omega\text{B97X-D3/def2-TZVP}$ references.
  - **Relevance to us:** Gas-phase organic reaction networks and isomerization barriers.
  - **Proposed fix:** Stationary-point $\Delta$-ML `MACE` corrections elevating `r2SCAN-3c` or semiempirical `PM6` barriers to coupled-cluster accuracy without needing coupled-cluster gradients.
  - **Citation status:** checked

- **A Systematic Benchmark of Multifidelity Training Strategies for Reactive Machine Learning Potentials** — Bowen Li, Shuwen Zhang, Sixuan Mi, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01789` | URL: https://doi.org/10.1021/acs.jctc.6c01789
  - **Claim:** Pretraining reactive MLIPs on semiempirical `GFN2-xTB` data before DFT fine-tuning or $\Delta$-learning does not consistently improve—and on specific reactions actively worsens—force RMSE across seeds (e.g., rising from 1.349 to $2.086\text{ kcal mol}^{-1}\text{ Å}^{-1}$), and configuration-level energy/force accuracy rankings do not reliably predict forward-barrier accuracy because stationary-point errors fail to cancel uniformly.
  - **What was tested:** 52 trained models across `MACE`, `DPA-2`, `DPA-3`, and `DPA4-Neo` under four protocols (scratch, `GFN2-xTB`-pretrained fine-tuning, $\Delta$-learning, and pretrained $\Delta$-learning) on 10,012 `RGD1` reactions, 5,000 IRC path frames, `GDB-10-rxn`, `GDB-17-rxn`, and `MDCD-NN` against $\omega\text{B97X-D/def2-TZVP}$.
  - **Relevance to us:** Gas-phase neutral closed-shell `C, H, N, O` organic reaction pathways and IRC profiles.
  - **Proposed fix:** Releases `RXN-MFBench` to audit stationary-point barrier cancellation and TS search performance separately from configuration-averaged force RMSE.
  - **Citation status:** checked

## Homolytic Bond Cleavage, Coulson–Fischer Cusps, and "Electron Alchemy" in Bond Dissociation

- **Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves** — Ericka Roy Miller, Vignesh Sathyaseelan, Dylan M. Gilley, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00719` | URL: https://doi.org/10.1021/acs.jctc.6c00719
  - **Claim:** Benchmarking modern foundation MLIPs on bond dissociation curves isolates four severe failure modes: (1) **"electron alchemy"**, where models relying only on global charge inputs without local atomic charge equilibration predict spurious stable covalent bonds between like-charged halide anions, transmuting two $\text{Cl}^-$ ions into neutral $\text{Cl}_2$; (2) a systematic **bias toward closed-shell solutions in homolytic bond cleavage**, with inconsistent tracking of restricted vs. unrestricted DFT asymptotes; (3) artificial stabilization at ultracompressed core distances; and (4) PES roughness near the interaction cutoff radius. Quote: *"These benchmarks reveal that models without explicit atomic charge resolution predict spurious stable bonds between like-charged halide anions, effectively transmuting two Cl− ions into neutral Cl2... the issue of spurious bond formation is intrinsic to the inability of global charge specification to disambiguate similar local geometries at different charge and spin states."*
  - **What was tested:** `UMA`, `ORB`, `MACE` (`MACE-OMol`, `MACE-POLAR`), `AIMNet2`, and `AIMNet2-NSE` evaluated across homolytic, heterolytic, and di-anion bond dissociation curves against restricted and unrestricted DFT references.
  - **Relevance to us:** Directly impacts gas- and solution-phase organic/halide ion chemistry, leaving-group dissociation ($\text{Cl}^-$), and radical homolysis in drug-like simulations.
  - **Proposed fix:** Local atomic charge and spin-charge equilibration (`AIMNet2` / `AIMNet2-NSE` neural spin-charge equilibration) to disambiguate local oxidation/spin states, combined with short-range core repulsion priors.
  - **Citation status:** checked

- **Reactive Chemistry at the Unrestricted Coupled Cluster Level: High-Throughput Calculations for Training Machine Learning Potentials** — Alice E. A. Allen, Rui Li, Sakib Matin, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00247` | arXiv: `2509.10872` | URL: https://doi.org/10.1021/acs.jctc.6c00247
  - **Claim:** Standard DFT training labels fail significantly on open-shell bond-breaking transition states ($>0.1\text{ eV}$ activation-energy error and $>0.1\text{ eV/Å}$ force error relative to unrestricted `UCCSD(T)`), while unrestricted single-reference electronic-structure methods exhibit discontinuous/singular force behavior near the **Coulson–Fischer spin-symmetry-breaking point** along bond-stretching coordinates, corrupting smooth NNP training unless explicitly filtered out. Quote: *"To remove these complications, we use a filtering procedure to detect when the geometry is too close to the Coulson-Fischer point and to remove such structures."*
  - **What was tested:** `HIP-NN-TS` ensembles trained on DFT vs automated `UCCSD(T)` energies and analytical gradients across 3,119 reactive organic configurations and `QM9` H-atom bond dissociation curves.
  - **Relevance to us:** Gas-phase organic bond cleavage, radical abstractions, and BDE curves.
  - **Proposed fix:** Automated `UCCSD(T)` force generation paired with an orbital-stability / Coulson–Fischer proximity filter that excises cusp-contaminated geometries from the MLIP training set.
  - **Citation status:** checked

- **Improving Bond Dissociations of Reactive Machine Learning Potentials through Physics-Constrained Data Augmentation** — Luan G. F. dos Santos, Benjamin T. Nebgen, Alice E. A. Allen, et al. (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.4c01847` | URL: https://doi.org/10.1021/acs.jcim.4c01847
  - **Claim:** Spin-blind MLIPs cannot simultaneously represent homolytic (radical) and heterolytic (ionic) bond cleavage for the same bond, and even condensed-phase-trained reactive `ANI-1xnr` produces **unphysical artificial energy barriers along bond dissociation curves** and $>30\text{ kcal/mol}$ BDE errors (e.g., in $\text{O}_2$ dissociation) due to sparse stretched-bond sampling and spin-restricted DFT reference errors. Quote: *"an MLIP that cannot distinguish between a radical and an ionic state is not capable of modeling both types of bond dissociations simultaneously."*
  - **What was tested:** `ANI-1xnr` and `ANI-1ccx` vs augmented `ANI-1xnr-M` and `ANI-1xnr-Mcc` on diatomic and organic bond dissociation curves and reaction rates against coupled-cluster and experimental BDE data.
  - **Relevance to us:** Gas- and condensed-phase `C, H, N, O` bond scission and radical initiation kinetics.
  - **Proposed fix:** Morse-potential physics-constrained data augmentation (`Morse-PCDA`) anchored to equilibrium curvature ($r_{\text{eq}}, k_{\text{eq}}$) and coupled-cluster BDE asymptotes.
  - **Citation status:** checked

- **Including Physics-Informed Atomization Constraints in Neural Networks for Reactive Chemistry** — Shuhao Zhang, Michael Chigaev, Olexandr Isayev, et al. (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c00341` | URL: https://doi.org/10.1021/acs.jcim.5c00341
  - **Claim:** Standard MLIPs learn arbitrary per-element energy offsets that do not match true isolated-atom energies, causing systematic asymptotic drift and unphysical behavior when covalent bonds dissociate completely into isolated atoms or fragments.
  - **What was tested:** Unconstrained vs atomization-energy-constrained neural network potentials evaluated on BDEs, full bond-dissociation pathways, and size-extensivity benchmarks against DFT reference data.
  - **Relevance to us:** Gas-phase organic bond-breaking and atomization/fragmentation asymptotes.
  - **Proposed fix:** Enforce exact isolated-atom energy constraints in the neural network readout so interaction energies vanish cleanly as all neighbors exit the cutoff sphere.
  - **Citation status:** checked

- **AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry** — Bhupalee Kalita, Roman Zubatyuk, Dylan M. Anstine, et al. (2026), *Angewandte Chemie International Edition*.
  - **Identifiers:** DOI: `10.1002/anie.202516763` | ChemRxiv: `10.26434/chemrxiv-2025-kdg6n` | URL: https://doi.org/10.1002/anie.202516763
  - **Claim:** Spin-blind MLIPs fail on open-shell radical reactions and spin-state crossings; as **counter-evidence** that NNPs can handle radical reactivity when spin is modeled explicitly, `AIMNet2-NSE` decomposes total charge and multiplicity into $\alpha$- and $\beta$-spin channels and reproduces radical reaction barriers and intermediates at near-DFT accuracy. Quote: *"Most of the current machine learning interatomic potentials do not distinguish between different spin states, making them unsuitable for open-shell reactive chemistry."*
  - **What was tested:** `AIMNet2-NSE` (covering 14 elements: `H, B, C, N, O, F, Si, P, S, Cl, As, Se, Br, I`, trained on 20M closed-shell + 13M open-shell radical structures + 200K radical reaction profiles) evaluated on `BASChem19`, radical test sets, and radical polymerization pathways against hybrid DFT.
  - **Relevance to us:** Gas- and condensed-phase radical reactions across medicinal-chemistry heteroatoms (`B, S, P, Halogens`), relevant to photoredox late-stage functionalization and oxidative drug metabolism.
  - **Proposed fix:** Neural Spin-Charge Equilibration (`NSE`) layer predicting atom-resolved partial charges and spin densities.
  - **Citation status:** checked

- **Transferable Machine Learning Interatomic Potential for Bond Dissociation Energy Prediction of Drug-like Molecules** — Elena Gelžinytė, Mario Öeren, Matthew D. Segall, and Gábor Csányi (2024), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.3c00710` | URL: https://doi.org/10.1021/acs.jctc.3c00710
  - **Claim:** General closed-shell `ANI-2x` fails on open-shell radical products and $sp^3\text{ C–H}$ homolytic bond elongation curves needed for cytochrome P450 metabolism prediction; as **counter-evidence**, a `MACE` model trained on unrestricted singlet/doublet DFT data predicts smooth $\text{C–H}$ elongation profiles and achieves a $1.37\text{ kcal/mol}$ BDE RMSE on the `CYP 3A4` drug-metabolism benchmark, outperforming `GFN2-xTB`, `AM1`, and 2D graph `ALFABET`.
  - **What was tested:** Custom open/closed-shell `MACE` vs `ANI-2x`, `GFN2-xTB`, `AM1`, and `ALFABET` on `COMP6`, two CYP drug-metabolism datasets (`CYP 3A4`), and methoxy-radical $\text{C–H}$ hydrogen-abstraction MEPs (`C, H, O` drug-like molecules) against unrestricted DFT.
  - **Relevance to us:** Directly targets drug discovery: gas-phase aliphatic $\text{C–H}$ BDE ranking and H-atom abstraction for cytochrome P450 site-of-metabolism prediction.
  - **Proposed fix:** Train equivariant `MACE` on combined closed-shell singlet and open-shell radical unrestricted DFT configurations, augmented with minimal reactive H-abstraction geometries.
  - **Citation status:** checked

- **ExpBDE54: A Slim Experimental Benchmark for Exploring the Pareto Frontier of Bond-Dissociation-Enthalpy-Prediction Methods** — Jonathon E. Vandezande and Corin C. Wagen (2025), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-4s082` | URL: https://doi.org/10.26434/chemrxiv-2025-4s082
  - **Claim:** Provides **counter-evidence** that spin-conditioned `OMol25` foundation models can predict homolytic BDEs competitively with low-cost quantum chemistry: with linear enthalpic regression corrections, `OMol25`'s `eSEN Conserving Small` achieves an RMSE of $3.6\text{ kcal/mol}$ against 54 experimental homolytic BDEs, beating `g-xTB//GFN2-xTB` ($4.7\text{ kcal/mol}$). Quote: *"g-xTB//GFN2-xTB and OMol25's eSEN Conserving Small define the Pareto frontier, yielding root-mean-square errors of 4.7 and 3.6 kcal⋅mol−1."*
  - **What was tested:** `OMol25` NNPs (`eSEN Conserving Small`), semiempirical methods (`GFN2-xTB`, `g-xTB`), and composite DFT (`r2SCAN-3c`) on 54 small-molecule experimental gas-phase homolytic BDEs (`ExpBDE54`).
  - **Relevance to us:** Gas-phase homolytic bond strengths of organic and main-group small molecules relevant to radical C–H functionalization.
  - **Proposed fix:** Spin-multiplicity conditioning (`OMol25`) plus linear regression zero-point/thermal enthalpy corrections.
  - **Citation status:** checked

## Transition-State Search Failures, "Hallucinated" Stationary Points, and Untrained Saddle Curvature

- **Harnessing Machine Learning to Enhance Transition State Search with Interatomic Potentials and Generative Models** — Qiyuan Zhao, Yunhong Han, Duo Zhang, et al. (2025), *Advanced Science*.
  - **Identifiers:** DOI: `10.1002/advs.202506240` | URL: https://doi.org/10.1002/advs.202506240
  - **Claim:** In an end-to-end automated TS search benchmark (`ReactBench`: growing-string path search + MLIP Hessian-guided saddle optimization + IRC endpoint verification), off-the-shelf pretrained foundation MLIPs frequently fail to converge to valid, intended transition states, and low test energy/force MAE does not translate into TS-localization reliability. Quote: *"These results demonstrate that pre-trained foundation MLIPs frequently fall short in reliably localizing TSs without task-specific fine-tuning. Furthermore, traditional energy and force metrics alone do not reliably predict TS search success."*
  - **What was tested:** Seven MLIPs (including `MACE`, `MatterSim`, `Orb`, `LEFTNet`, and `EquiformerV2`), `GFN2-xTB`, and generative `React-OT` across `Transition1x` organic reactions and reaction networks against $\omega\text{B97X/6-31G(d)}$ DFT.
  - **Relevance to us:** Gas-phase automated organic reaction mechanism discovery (`C, H, N, O`).
  - **Proposed fix:** Hybrid workflow pairing generative TS guessers (`React-OT`) or task-fine-tuned MLIPs with a confidence-scoring UQ filter that routes the ~14% hardest reactions to DFT optimization (reaching $2.6\text{ kcal/mol}$ overall barrier accuracy).
  - **Citation status:** checked

- **Benchmarking the UMA Foundation Interatomic Potential for Gas-Phase Chemical Kinetics** — Daniel T. Kendall and Judit Zádor (2026), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.6c01748` | ChemRxiv: `10.26434/chemrxiv.15000993/v1` | URL: https://doi.org/10.1021/acs.jpca.6c01748
  - **Claim:** Automated `KinBot` exploration of 1,659 stationary points (wells, first-order saddle points, van der Waals complexes, and bimolecular products) shows that while `UMA` reliably discovers most reaction channels with sub-kcal/mol singlet accuracy, it exhibits two concrete failure modes: (1) **stationary-point "hallucinations"**, where `UMA` predicts stable intermediate wells or barriers that fail to exist or lose IRC connectivity at the parent DFT level, or closed-shell bimolecular TSs that collapse back to reactants; and (2) roughly doubled energetic MAE on open-shell triplet surfaces vs singlets (e.g., $0.684\text{ vs. }0.322\text{ kcal/mol}$). Quote: *"Single-point DFT corrections at UMA geometries are an efficient way to improve energies. Overall, we suggest a practical hybrid workflow in which UMA performs inexpensive exploration and sampling, while DFT refinement is reserved for the important regions of the PES."*
  - **What was tested:** `UMA` vs its parent $\omega\text{B97M-V/def2-TZVPD}$ DFT level across 12 closed- and open-shell gas-phase organic/radical reaction networks (peroxy radicals, cyclic hydrocarbons, unimolecular/bimolecular channels) in `KinBot`.
  - **Relevance to us:** Gas-phase organic radical and closed-shell rearrangement, elimination, and H-transfer pathways (directly analogous to autoxidation/drug degradation kinetics).
  - **Proposed fix:** Two-level `DFT//UMA` screening and DFT re-verification of kinetically important saddle points to eliminate hallucinated wells/TSs and triplet energy offsets.
  - **Citation status:** checked

- **A Large Scale Molecular Hessian Database for Optimizing Reactive Machine Learning Interatomic Potentials** — Taoyong Cui, Yunhong Han, Haojun Jia, et al. (2025), *Scientific Data*.
  - **Identifiers:** DOI: `10.1038/s41597-025-06350-5` | arXiv: `2505.12447` | URL: https://doi.org/10.1038/s41597-025-06350-5
  - **Claim:** Reactive MLIPs trained solely on energies and forces produce noisy second derivatives and inaccurate negative-curvature modes near transition states, severely limiting saddle-point convergence and intended-TS recovery in eigenvector-following searches. Quote: *"Machine-learning interatomic potentials (MLIPs) promise quantum-level accuracy at lower cost, yet, lacking large-scale Hessian data, most are pretrained only on energies and forces, limiting TS optimization."*
  - **What was tested:** `EquiformerV2`, `AlphaNet`, `LEFTNet`, and direct-force `LEFTNet-df` trained with vs without `HORM` (1.84 million reactive $\omega\text{B97X/6-31G(d)}$ Hessians from `Transition1x` and `RGD1`) on ID/OOD TS searches and barrier predictions.
  - **Relevance to us:** Gas-phase organic reactions (`Transition1x` and `RGD1`, including keto–enol tautomerizations and dehydrations).
  - **Proposed fix:** Releases the `HORM` reactive Hessian database and stochastic row-sampled Hessian loss training, cutting Hessian MAE by up to 63% and accelerating TS search efficiency up to $200\times$.
  - **Citation status:** checked

- **Analytical ab initio hessian from a deep learning potential for transition state optimization** — Eric C.-Y. Yuan, Anup Kumar, Xingyi Guan, et al. (2024), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-024-52481-5` | URL: https://doi.org/10.1038/s41467-024-52481-5
  - **Claim:** Provides **counter-evidence** that exact autograd Hessians from a smooth, reactive-trained equivariant NNP (`NewtonNet`) overcome quasi-Newton saddle-optimization stalls even from degraded initial TS guesses, converging 240 unseen organic reactions in 2–3$\times$ fewer steps than quasi-Newton DFT or quasi-Newton ML.
  - **What was tested:** Differentiable equivariant `NewtonNet` analytical Hessians vs quasi-Newton DFT/ML saddle-point optimization across 240 unseen organic reactions.
  - **Relevance to us:** Gas-phase organic reaction TS optimization.
  - **Proposed fix:** Compute exact analytical NNP Hessians via automatic differentiation at every saddle-point optimization step instead of relying on BFGS/Bofill Hessian updates.
  - **Citation status:** checked

- **Reliable and Efficient Automated Transition-State Searches with Machine-Learned Interatomic Potentials** — Jonah Marks, Jonathon Vandezande, and Joseph Gomes (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2604.00405` | arXiv: `2604.00405` | URL: https://arxiv.org/abs/2604.00405
  - **Claim:** Provides strong **counter-evidence** for `OMol25`-era foundation models while exposing weaker TS-search reliability in pre-`OMol25` `AIMNet2` and `GFN2-xTB`: across 58 diverse reactions, `OMol25`-trained models achieve 86–97% success on organic TS searches (`MACE-OMol25` reaches 96.6% success while cutting DFT gradient calls by 94–96% to fewer than four per reaction), and `UMA-Medium` transfers well to organometallic C–H activation. Quote: *"We find that models trained on the Open Molecules 2025 dataset exhibit markedly superior performance, with MACE-OMol25 achieving a 96.6% success rate while requiring fewer than four DFT-gradient evaluations per reaction on organic systems."*
  - **What was tested:** `MACE-OMol25`, `UMA-Small`, `UMA-Medium`, `eSEN-S`, `AIMNet2`, and `GFN2-xTB` paired with the freezing-string method (FSM) and CI-NEB across 58 small-organic, polymerization, and transition-metal catalysis reactions against DFT.
  - **Relevance to us:** Gas-phase organic synthesis and organometallic cross-coupling/C–H activation catalysis.
  - **Proposed fix:** Pre-converge FSM/CI-NEB paths and local saddle-point refinements on `MACE-OMol25` or `UMA-Medium` before a final 3–4 step DFT TS polish.
  - **Citation status:** checked

- **Locating Ab Initio Transition States via Approximate Geodesics on Machine Learned Potential Energy Surfaces** — Diptarka Hait, Jan D. Estrada Pabón, Martin Stöhr, and Todd J. Martínez (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** arXiv: `2507.17968` | URL: https://arxiv.org/abs/2507.17968
  - **Claim:** Provides **counter-evidence** that smooth `OMol25`-trained equivariant potentials (`eSEN-sm-cons`) avoid the chain-of-states collapse to wrong stationary points when used to construct energy-weighted approximate geodesics, yielding TS guesses that require 30% fewer ab initio quasi-Newton steps than ab initio freezing-string guesses.
  - **What was tested:** Geodesic path optimization on `eSEN-sm-cons` vs ab initio freezing-string method across organic reactions followed by ab initio quasi-Newton TS optimization.
  - **Relevance to us:** Gas-phase organic reaction mechanism discovery.
  - **Proposed fix:** Energy-metric geodesic interpolation on `eSEN-sm-cons` to generate zero-DFT-cost TS guesses prior to ab initio eigenvector following.
  - **Citation status:** checked

## Condensed-Phase Ionic, Proton-Transfer, Enzymatic, and Covalent-Warhead Reactivity Gaps

- **Using Implicit Solvent With Neural Network Potentials** — Corin Wagen (2025), *Rowan Scientific Blog* (blog).
  - **Identifiers:** URL: https://www.rowansci.com/blog/using-implicit-solvent-with-nnps
  - **Claim:** Because standard molecular NNPs reproduce gas-phase DFT potential energy surfaces, they fail qualitatively on ionic condensed-phase reactions central to **covalent drug warheads**: scanning the thia-Michael conjugate addition of methanethiolate to methyl vinyl ketone yields a confused, nearly barrierless PES because unsolvated thiolate anions are unphysically reactive in vacuo, while the $\text{Cl}^- + \text{CH}_3\text{Cl}$ $\text{S}_\text{N}2$ barrier is severely underpredicted (~14 kcal/mol in gas phase vs ~23 kcal/mol in water). Quote: *"These sorts of thia-Michael additions are fairly common in covalent inhibitors... Unfortunately, running a scan for this process in the gas phase shows a confused potential-energy surface without a particularly obvious barrier to thiolate addition... Without the ability to add solvent corrections, even the best NNP will be incapable of usefully modeling this chemistry."*
  - **What was tested:** Gas-phase NNPs (and gas-phase DFT) vs NNPs augmented with `GFN2-xTB/ALPB` implicit-water solvation on methanethiolate + methyl vinyl ketone (thia-Michael covalent warhead model) and $\text{Cl}^- + \text{CH}_3\text{Cl}$ ($\text{S}_\text{N}2$).
  - **Relevance to us:** Directly addresses cysteine-targeted Michael-acceptor covalent warheads and nucleophilic substitutions in aqueous solution.
  - **Proposed fix:** Add on-the-fly analytical linearized Poisson–Boltzmann (`ALPB`) solvation energies and gradients computed via `GFN2-xTB` to any gas-phase NNP (`NNP + ALPB(GFN2-xTB)`).
  - **Citation status:** checked

- **Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions** — Guilherme M. Arantes and Jan Řezáč (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00690` | URL: https://doi.org/10.1021/acs.jctc.5c00690
  - **Claim:** Standalone general-purpose and reactive NNPs fail broadly on proton-transfer barriers and energetics across titratable amino-acid side chains, quinones, and water wires—with all `ANI` models failing severely on the zwitterionic `WaterWire` proton shuttle, and even `PM6-ML` worsening the `WaterWire` barrier because its ML correction was not trained on reactive proton-transfer TSs. Quote: *"Conversely, standalone ML potentials perform poorly for most reactions... All ANI potentials were particularly inaccurate for the WaterWire reaction, likely due to the zwitterionic nature of this system."*
  - **What was tested:** Standalone NNPs (`ANI-1ccx`, `ANI-1x-D4`, `ANI-2x-D4`, reactive `ANI-1xnr`, `MACE-OFF23-L`, `MACE-OFF24-M`, `ORB-v2`, `ORB-v3`), $\Delta$-ML potentials (`AIQM1`, `UAIQM`, `PM6-ML`), and semiempirical QM (`PM6`, `DFTB2-NH`, `DFTB3`, `GFN2-xTB`) in gas phase and microsolvated QM/MM against high-level `MP2` references.
  - **Relevance to us:** Directly relevant to acid–base catalysis, oxyanion/histidine proton shuttles, and water-wire proton transfers in enzymes and covalent-warhead protonation steps (gas and microsolvated liquid/QM/MM phases).
  - **Proposed fix:** Semiempirical QM baseline with $\Delta$-ML corrections (`PM6-ML`, `AIQM1`) transfers far better to microsolvated QM/MM proton transfers than standalone NNPs, provided reactive TS structures are included in the $\Delta$-ML training set.
  - **Citation status:** checked

- **Exploring the frontiers of condensed-phase chemistry with a general reactive machine learning potential** — Shuhao Zhang, Małgorzata Z. Makoś, Ryan B. Jadrich, et al. (2024), *Nature Chemistry*.
  - **Identifiers:** DOI: `10.1038/s41557-023-01427-3` | URL: https://doi.org/10.1038/s41557-023-01427-3
  - **Claim:** Demonstrates that equilibrium `ANI-1x` cannot simulate condensed-phase reactive chemistry and introduces `ANI-1xnr` via high-temperature condensed-phase nanoreactor active learning as **mixed counter-evidence**: `ANI-1xnr` successfully models condensed-phase `C, H, N, O` reactivity (e.g., prebiotic glycine synthesis and methane combustion), yet remains restricted to `C, H, N, O` without total charge/spin inputs (trained on periodic spin-unpolarized PBE-D3), leaving heteroatom warheads (`S, Cl, P, B`), explicit spin states, and zwitterionic biochemical proton wires out of reach.
  - **What was tested:** `ANI-1xnr` across five condensed-phase reactive benchmarks (carbon nucleation, graphene ring formation, biofuel additives, methane combustion, and aqueous prebiotic glycine formation) against DFT, ReaxFF, DFTB, and experiment.
  - **Relevance to us:** Condensed-phase `C, H, N, O` organic reactivity; illustrates both the power of nanoreactor active learning and the elemental/electronic scope limits of first-generation condensed-phase reactive NNPs.
  - **Proposed fix:** Automated high-$T$/high-density nanoreactor MD active learning in periodic boxes.
  - **Citation status:** checked

- **Efficient Training of Neural Network Potentials for Chemical and Enzymatic Reactions by Continual Learning** — Yao-Kun Lei, Kiyoshi Yagi, and Yuji Sugita (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01393` | URL: https://doi.org/10.1021/acs.jctc.4c01393
  - **Claim:** In condensed-phase ML/MM free-energy simulations of **Michael addition in explicit water** (and enzymatic reactions), NNPs trained on standard reaction-pathway samples suffer catastrophic trajectory instability when thermal fluctuations push the solute into under-sampled off-pathway regions, causing unphysical $\text{C–H}$ bond elongation and force spikes. Quote: *"In the simulation of Michael addition in water solution using the ML/MM model, the carbon–hydrogen bond exhibited a significant elongation... When thermal fluctuations drive the system into a region with a high prediction error, large forces can induce unphysical conformations."*
  - **What was tested:** System-specific reactive NNPs in explicit-solvent and enzymatic ML/MM umbrella-sampling MD on aqueous Michael addition and enzymatic proton/group transfers against DFT QM/MM.
  - **Relevance to us:** Liquid-phase aqueous Michael addition (archetypal covalent-inhibitor reaction) and enzymatic catalysis.
  - **Proposed fix:** Continual-learning active training protocol monitored by a trajectory stability measure (`SM`) to retain prior basin accuracy while patching off-pathway reactive instabilities.
  - **Citation status:** checked

- **Evaluating Mechanical-Embedding ML/MM for Predicting Mutation Effects in Chorismate Mutase Catalysis** — Zichen Sun, Yifan Li, Wenqiang Cui, and Wen Jun Xie (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00761` | URL: https://doi.org/10.1021/acs.jctc.6c00761
  - **Claim:** Mechanical-embedding ML/MM umbrella sampling—even when using instantaneous geometry-dependent partial charges for classical QM–MM electrostatics—accurately captures $<1\text{ kcal/mol}$ $\Delta\Delta G^\ddagger$ shifts for nonpolar active-site mutations in chorismate mutase, **but systematically fails on polar active-site mutations**, substantially underestimating activation free energies because the NNP's internal reactive PES cannot polarize electronically in response to pocket electric fields. Quote: *"However, it substantially underestimates the activation free energy for polar mutations. The results highlight both the promise and limitations of mechanical-embedding ML/MM approaches for predicting mutation effects on enzyme catalysis."*
  - **What was tested:** Actively learned reactive NNP in mechanical-embedding ML/MM with umbrella sampling across nonpolar and polar active-site variants of chorismate mutase against experimental catalytic rates ($k_{\text{cat}}$ / $\Delta G^\ddagger$).
  - **Relevance to us:** Condensed-phase biomolecular enzyme catalysis and mutational resistance profiling around polar active-site residues.
  - **Proposed fix:** Highlights the need to move beyond mechanical embedding to electrostatic-embedding ML/MM architectures for polar active-site environments.
  - **Citation status:** checked

- **Enerzyme: An Efficient Reactive Neural Network Potential Training Framework for Enzyme Cluster Models with Application to Methyltransferases** — Weiliang Luo and Heather J. Kulik (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01330` | URL: https://doi.org/10.1021/acs.jctc.6c01330
  - **Claim:** Enzymatic $\text{S}_\text{N}2$ methyl-transfer flexible scans and NEB calculations on large 284–545 atom QM-cluster active sites expose errors hidden by static test-set MAE: on the 545-atom `HcgC` cluster, short-range `Enerzyme-MACE` incurs a $5.9\text{ kcal/mol}$ reaction-energy error due to long-range charge-transfer/electrostatic demands, whereas electrostatics-aware `Enerzyme-SpookyNet` trained on $<1{,}000$ system-specific frames reproduces barriers within $0.5\text{–}2.5\text{ kcal/mol}$. Quote: *"We show that iterative flexible scans and nudged elastic band calculations impose stricter requirements on NNPs than conventionally employed dataset metrics."*
  - **What was tested:** Electrostatics-aware `Enerzyme-SpookyNet` and `Enerzyme-MACE` (with `GFN1-xTB/ALPB` and `UMA-s-1.1` compared in sampling) on 284-atom `PfPMT` and 545-atom `HcgC` SAM-dependent methyltransferase cluster models against hybrid DFT.
  - **Relevance to us:** Biomolecular $\text{S}_\text{N}2$ alkylation/methylation catalysis in large polar/charged enzyme pockets.
  - **Proposed fix:** `Enerzyme` active-site cluster training workflow using non-local charge/electrostatics-aware NNP architectures (`SpookyNet` backbone) on $<1{,}000$ targeted scan/NEB configurations.
  - **Citation status:** checked

- **Chemical Accuracy for Carbapenem Breakdown by Class A beta-Lactamases Using a Transferable Embedded Machine-Learned Potential** — Elliot W. Chan, Michael Beer, Kirill Zinovjev, et al. (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15008538/v1` | URL: https://doi.org/10.26434/chemrxiv.15008538/v1
  - **Claim:** Provides **counter-evidence** for covalent acyl-enzyme reactivity in protein pockets: using electrostatic machine-learning embedding (`EMLE`) in ML/MM MD, a reactive potential trained on active-site structures from just *one* enzyme transfers without retraining across four class A $\beta$-lactamases (`KPC-2`, `NMC-A`, `CTX-M-16`, `TEM-1`), predicting meropenem ($\beta$-lactam covalent drug) deacylation free-energy barriers within $1\text{ kcal/mol}$ of experiment and capturing oxyanion-hole electric-field stabilization where semiempirical QM/MM fails.
  - **What was tested:** Transferable `EMLE` electrostatically embedded ML/MM vs semiempirical QM/MM and experimental kinetics on covalent meropenem acyl-enzyme hydrolysis across four class A serine $\beta$-lactamases in explicit water.
  - **Relevance to us:** Directly models covalent $\beta$-lactam antibiotic Ser70 acyl-enzyme breakdown and drug resistance in explicit solvated enzymes.
  - **Proposed fix:** Electrostatic Machine Learning Embedding (`EMLE`) coupling in-situ electronic polarization of the reactive covalent adduct to the MM protein electric field.
  - **Citation status:** checked

- **Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential** — Meng Gao, Armin Shayesteh Zadeh, Aniruddha Seal, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2609.09293` | arXiv: `2609.09293` | URL: https://arxiv.org/abs/2609.09293
  - **Claim:** Provides landmark **counter-evidence** that an `OMol25`-trained conservative equivariant potential (`eSEN-omol`) can bypass QM/MM link-atom and mechanical-embedding artifacts altogether by simulating *entire* solvated enzymes (up to 54,000 atoms, $1\,\mu\text{s}$ cumulative enhanced sampling) zero-shot without system-specific tuning—reproducing experimental barrier trends in chorismate mutase, resolving Ser160 acylation/deacylation intermediates in PETase, and distinguishing $\text{Mg}^{2+}$-activated phosphoryl-transfer mechanisms in nucleoside diphosphate kinase.
  - **What was tested:** Zero-shot all-atom `eSEN-omol` with REUS, WTMetaD, and OPES flooding on full explicit-water chorismate mutase, wild-type/mutant PETase, and $\text{Mg}^{2+}$-dependent nucleoside diphosphate kinase against QM/MM, ML/MM, and experimental kinetics.
  - **Relevance to us:** Liquid-phase all-atom biomolecular enzyme catalysis, serine hydrolase acylation/deacylation, and $\text{Mg}^{2+}$ phosphoryl transfer (eliminating covalent ML/MM boundary cuts entirely, albeit requiring multi-GPU distributed inference).
  - **Proposed fix:** Treat the entire solvated protein–substrate–ion complex with distributed-inference conservative `eSEN-omol` rather than partitioning into ML/MM regions.
  - **Citation status:** checked

## Selectivity ($\Delta\Delta G^\ddagger$) in Asymmetric Catalysis and Multi-Reference / Photochemical Seams

- **Universal Model for Atoms (UMA) in Computational Asymmetric Catalysis: Comparing Enantioselectivity Predictions** — Soumik Das, Cyndi Qixin He, and Yu-hong Lam (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15009465/v1` | URL: https://doi.org/10.26434/chemrxiv.15009465/v1
  - **Claim:** Directly evaluates whether `UMA` washes out diastereomeric TS differences ($\Delta\Delta G^\ddagger$) in asymmetric pharmaceutical synthesis: across two organocatalytic and two transition-metal-catalyzed reactions via Boltzmann conformational ensemble averaging of competing diastereomeric TSs, `UMA` reproduces qualitative experimental enantioselectivity trends and stereoinduction interactions **within $1\text{–}2\text{ kcal/mol}$**—demonstrating utility for rapid screening while confirming that $1\text{–}2\text{ kcal/mol}$ residual errors remain significant relative to the $<1\text{ kcal/mol}$ $\Delta\Delta G^\ddagger$ differences that separate moderate from high enantiomeric excess. Quote: *"Across two organocatalytic and two metal-catalyzed transformations, UMA produced experimental selectivity trend with accuracy within 1-2 kcal/mol identifying key structural features governing stereoinduction... while also revealing current scope and limitations."*
  - **What was tested:** `UMA` on diastereomeric transition-state conformational ensembles of two asymmetric organocatalytic and two transition-metal-catalyzed reactions against DFT and experimental enantioselectivities.
  - **Relevance to us:** Directly conducted by pharmaceutical process/medicinal chemists (Merck & UCLA) on asymmetric organocatalysis and metal catalysis relevant to chiral drug synthesis.
  - **Proposed fix:** Full conformational ensemble averaging over diastereomeric TSs with `UMA` for rapid qualitative trend discovery prior to high-level QM verification when sub-kcal/mol ee precision is needed.
  - **Citation status:** checked

- **Density Functional Theory Surrogate Enables Fast and Broad Computational Evaluation of Homogeneous Transition Metal Catalytic Energy Landscapes** — Kevin P. Quirion, Wang-Yeuk Kong, Britton Stanley, et al. (2026), *ACS Catalysis*.
  - **Identifiers:** DOI: `10.1021/acscatal.5c09093` | URL: https://doi.org/10.1021/acscatal.5c09093
  - **Claim:** Evaluates `UMA-S` and `UMA-M` across seven homogeneous organometallic catalytic cycles (cross-coupling, olefin metathesis, alkane dehydrogenation, hydroformylation, and asymmetric catalysis); while providing broad **counter-evidence** that `UMA` + `GFN2-xTB/ALPB` solvation closely tracks $\omega\text{B97M-V}$ intermediate and TS profiles, it also documents concrete failure cases including unstable/omitted olefin-metathesis structures, quantitative barrier/intermediate energy discrepancies in cross-coupling steps, gas-vs.-solvated profile shifts, and extraneous small imaginary frequencies at reoptimized stationary points.
  - **What was tested:** `UMA-S-1.1` and `UMA-M-1.1` (with and without `GFN2-xTB/ALPB` solvation) vs `GFN2-xTB` and $\omega\text{B97M-V}$ DFT across seven transition-metal catalytic cycles.
  - **Relevance to us:** Homogeneous Pd/Ru/Rh/Ir cross-coupling, metathesis, and asymmetric catalysis widely used in medicinal chemistry synthesis (gas and implicit-solvent solution phases).
  - **Proposed fix:** Pair `UMA` geometry optimizations and frequencies with `GFN2-xTB/ALPB` solvation corrections and inspect/spot-check rate-determining TSs with $\omega\text{B97M-V}$ single points.
  - **Citation status:** checked

- **Anticipating the Selectivity of Intramolecular Cyclization Reaction Pathways with Neural Network Potentials** — Nicholas Casetti, Dylan Anstine, Olexandr Isayev, and Connor W. Coley (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01161` | arXiv: `2507.10400` | URL: https://doi.org/10.1021/acs.jctc.5c01161
  - **Claim:** Provides **counter-evidence** for regio- and stereoselectivity in neutral `C, H, N, O` cyclizations: `AIMNet2-rxn` successfully localizes concerted/pericyclic transition states (including an $8\pi$ electrocyclization where `GFN2-xTB` completely fails to localize a TS) and anticipates experimental regio- and stereoselective outcomes in complex natural-product cyclization cascades.
  - **What was tested:** `AIMNet2-rxn` vs `GFN2-xTB` within `pysisyphus` across candidate intramolecular cyclization and electrocyclization pathways in natural product synthesis against DFT and experimental product outcomes.
  - **Relevance to us:** Gas-phase complex polycyclic/natural-product scaffold synthesis (`C, H, N, O`).
  - **Proposed fix:** Graph-based elementary-step enumeration filtered by reactive `AIMNet2-rxn` TS searches instead of semiempirical `GFN2-xTB`.
  - **Citation status:** checked

- **Challenges and opportunities for machine learning potentials in transition path sampling: alanine dipeptide and azobenzene studies** — Nikita Fedik, Wei Li, Nicholas Lubbers, et al. (2025), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/D4DD00265B` | ChemRxiv: `10.26434/chemrxiv-2024-8w526` | URL: https://doi.org/10.1039/D4DD00265B
  - **Claim:** While `ANI-1x` and `HIP-NN-TS` reconstruct conformational transition paths of alanine dipeptide within $<1\text{ kcal/mol}$, both ground-state NNPs fail in the section *"Azobenzene: a cautionary tale"* to describe the dominant rotational *cis*–*trans* isomerization pathway of azobenzene, because single-reference spin-restricted DFT training data breaks down near the twisted $\text{N=N}$ multi-reference / singlet–triplet crossing seam. Quote: *"Inability of HIP-NN-TS to correctly describe the energetics of major rotational pathway in azobenzene isomerization highlights deficiencies of the reference method in describing the electronic degrees of freedom."*
  - **What was tested:** `HIP-NN-TS` and `ANI-1x` (plus `OpenFF Sage2` and `Amber14`) in transition path sampling (TPS) of alanine dipeptide conformers and azobenzene *cis*–*trans* isomerization against DFT and multi-state literature benchmarks.
  - **Relevance to us:** Gas-phase conformational vs $\text{N=N}$ isomerization of azobenzene—the most widely used photoswitchable pharmacophore in photopharmacology.
  - **Proposed fix:** Warns that active learning on single-reference DFT cannot cure failures near multi-reference/spin-crossover torsional seams; multi-reference or spin-aware reference theories are required.
  - **Citation status:** checked

- **OMNI-P3x universal neural network potential for large-scale computational photochemistry workflows** — Mikołaj Martyka, Joanna Jankowska, and Pavlo O. Dral (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.32133` | arXiv: `2611.32133` | URL: https://arxiv.org/abs/2611.32133
  - **Claim:** Addresses the fundamental inability of single-surface ground-state foundation NNPs (`ANI`, `MACE-OFF`, `AIMNet2`, `UMA`) to model photochemical reactions, excited-state relaxations, and multi-state seams by introducing `OMNI-P3x`, a universal multi-state extension of `AIMNet2` that simultaneously predicts ground and excited electronic state surfaces across neutral and charged organic molecules (demonstrated on azobenzene, pyrazine, and charge-transfer DMABN).
  - **What was tested:** `OMNI-P3x` (multi-state, multifidelity `AIMNet2` extension) on excited-state geometry optimizations, charge transfer, and UV/vis ensembles (azobenzene, pyrazine, DMABN) against TD-DFT (`TDA-ωB97X-D/def2-SVP`) and higher-level excited-state references.
  - **Relevance to us:** Gas-phase neutral and charged organic chromophores and photoswitchable drugs (azobenzene).
  - **Proposed fix:** Multi-state, multifidelity neural readout atop `AIMNet2` predicting coupled electronic ground- and excited-state potential energy surfaces simultaneously.
  - **Citation status:** checked

## Not found

- **Dedicated NNP barrier benchmarks on non-Michael medicinal covalent warheads (boronic acids/oxaboroles, chloroacetamides, reversible nitriles, and SuFEx warheads):** Although Wagen (2025) demonstrated gas-phase NNP breakdown on anionic thia-Michael addition (relevant to acrylamides), Lei et al. (2025) examined ML/MM stability on aqueous Michael addition, and Chan et al. (2026) modeled meropenem $\beta$-lactam acyl-enzyme deacylation with `EMLE`, we found **no published paper systematically benchmarking modern general-purpose foundation NNPs (`UMA`, `eSEN`, `AIMNet2`, `MACE-OFF`, `SO3LR`) on covalent bond-formation barriers across diverse drug-discovery warheads**—specifically tetrahedral anionic boronate ($\text{R–B(OH)}_3^- / \text{Ser–O–B}^-$) adduct formation, Cys–nitrile thioimidate formation (e.g., nirmatrelvir in SARS-CoV-2 $\text{M}^{\text{pro}}$), $\alpha$-haloacetamide $\text{S}_\text{N}2$ alkylation, or sulfonyl fluoride ($\text{SuFEx}$) substitution.
- **Quantitative audits of ground-state `OMol25`-era foundation models (`UMA`, `eSEN`, `MACE-OMol25`, `SO3LR`) driven directly onto $S_1/S_0$ conical intersections:** While Fedik et al. (2025) documented `ANI-1x`/`HIP-NN-TS` failure on thermal/rotational azobenzene isomerization near its multi-reference/intersystem-crossing seam and Martyka et al. (2026) built multi-state `OMNI-P3x`, we found no study specifically measuring the force/cusp behavior of 2025–2026 ground-state foundation models along true photochemical $S_1/S_0$ conical-intersection seams of alkene or azobenzene photoswitches.
- **Systematic statistics on concerted-to-stepwise fake intermediate wells along organic IRCs in modern equivariant foundation models:** While Kendall & Zádor (2026) documented "hallucinated" wells and disconnected TSs in `UMA` reaction-network searches and dos Santos et al. (2025) showed artificial barriers along `ANI-1xnr` bond-dissociation curves, we found no systematic benchmark quantifying how often `UMA`, `eSEN`, or `MACE-OFF` split concerted organic cycloadditions into spurious stepwise diradical/zwitterionic minima along intrinsic reaction coordinates.

```json
[
  {
    "title": "NeuralNEB—neural networks can find reaction paths fast",
    "authors": [
      "Mathias Schreiner",
      "Arghya Bhowmik",
      "Tejs Vegge",
      "Peter Bjørn Jørgensen",
      "Ole Winther"
    ],
    "year": 2022,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/aca23e",
    "arxiv": "2207.09971",
    "url": "https://doi.org/10.1088/2632-2153/aca23e",
    "kind": "journal",
    "failure_modes": [
      "equilibrium-trained high-energy barrier bias",
      "NEB transition-state barrier error"
    ],
    "claim": "Equivariant PaiNN potentials trained on equilibrium datasets (ANI1x, QM9) systematically overestimate energies in transition regions during NEB searches, whereas training on Transition1x reduces unseen organic barrier MAE to 0.13 eV.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Transition1x - a dataset for building generalizable reactive machine learning potentials",
    "authors": [
      "Mathias Schreiner",
      "Arghya Bhowmik",
      "Tejs Vegge",
      "Jonas Busk",
      "Ole Winther"
    ],
    "year": 2022,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-022-01870-w",
    "arxiv": "2207.12858",
    "url": "https://doi.org/10.1038/s41597-022-01870-w",
    "kind": "journal",
    "failure_modes": [
      "equilibrium-trained transition-state extrapolation failure"
    ],
    "claim": "Cross-validation across Transition1x, ANI1x, and QM9 demonstrates that machine-learned potentials cannot learn transition-state features solely from equilibrium or near-equilibrium benchmark datasets.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Application of neural network potentials to modelling transition states",
    "authors": [
      "Ross James Urquhart",
      "Alexander van Teijlingen",
      "Tell Tuttle"
    ],
    "year": 2025,
    "venue": "Chemical Communications",
    "doi": "10.1039/D5CC02090E",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D5CC02090E",
    "kind": "journal",
    "failure_modes": [
      "transition-state high-energy prediction failure",
      "heteroatom reaction barrier error"
    ],
    "claim": "ANI-2x performs poorly at predicting energies of high-energy transition-state structures in thioester-mediated amide formation and disulfide bridge formation, though it can rapidly sample conformational pathways for subsequent DFT refinement.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "ANI-1xBB: An ANI-Based Reactive Potential for Small Organic Molecules",
    "authors": [
      "Shuhao Zhang",
      "Roman Zubatyuk",
      "Yinuo Yang",
      "Adrian Roitberg",
      "Olexandr Isayev"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00347",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00347",
    "kind": "journal",
    "failure_modes": [
      "transition-state barrier errors",
      "bond dissociation energy errors in equilibrium NNPs"
    ],
    "claim": "Conventional ANI potentials fail to accurately predict reaction energetics, barrier heights, and bond dissociation energies on pericyclic and radical pathways unless retrained on off-equilibrium bond-breaking conformers (ANI-1xBB).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "AIMNet2: a neural network potential to meet your neutral, charged, organic, and elemental-organic needs",
    "authors": [
      "Dylan M. Anstine",
      "Roman Zubatyuk",
      "Olexandr Isayev"
    ],
    "year": 2025,
    "venue": "Chemical Science",
    "doi": "10.1039/D4SC08572H",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D4SC08572H",
    "kind": "journal",
    "failure_modes": [
      "GMTKN55 covalent reaction barrier errors"
    ],
    "claim": "Although AIMNet2 excels on charged/neutral conformers and non-covalent interactions across 14 elements, its errors on GMTKN55 covalent reaction-barrier subsets (such as PX13, BHPERI, and BHDIV10) remain in the multi-kcal/mol range.",
    "evidence": "mixed",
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
    "venue": "arXiv (and NeurIPS 2025 AI4Mat Workshop)",
    "doi": "10.48550/arXiv.2511.20487",
    "arxiv": "2511.20487",
    "url": "https://arxiv.org/abs/2511.20487",
    "kind": "preprint",
    "failure_modes": [
      "activation energy failure in SPICE/MACE-OFF models",
      "train-test data leakage in reactivity benchmarks"
    ],
    "claim": "SPICE-trained models including MACE-OFF fail severely on Grambow organic activation energies (score 0.12 vs 0.86 for UMA-Small), while UMA-Small's high score reflects full inclusion of Transition1x/Grambow in its training corpus.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "AIMNet2-rxn: A machine-learned potential for generalized reaction modeling on a millions-of-pathways scale",
    "authors": [
      "Dylan M. Anstine",
      "Qiyuan Zhao",
      "Roman Zubatyuk",
      "Shuhao Zhang",
      "Veerupaksh Singla",
      "Filipp Nikitin",
      "Brett M. Savoie",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "Science Advances",
    "doi": "10.1126/sciadv.aea1557",
    "arxiv": null,
    "url": "https://doi.org/10.1126/sciadv.aea1557",
    "kind": "journal",
    "failure_modes": [
      "inaccuracy of general-purpose MLIPs on diverse reactions",
      "CHNO-only element restriction and silent undefined heteroatom outputs"
    ],
    "claim": "Existing general-purpose MLIPs lack accuracy for diverse reaction mechanisms, and while AIMNet2-rxn reaches ~2 kcal/mol barrier RMSD across closed-shell C, H, N, O reactions, it excludes medicinal heteroatoms (F, P, S, Cl) and silently returns undefined predictions if given unsupported elements.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy",
    "authors": [
      "Xinyi Wu",
      "Xiao Liu",
      "Martin Head-Gordon",
      "Lixue Cheng",
      "Zhilong Song"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2612.05372",
    "arxiv": "2612.05372",
    "url": "https://arxiv.org/abs/2612.05372",
    "kind": "preprint",
    "failure_modes": [
      "inherited DFT accuracy ceiling on reaction barriers",
      "pathway ranking inversion on electronically difficult transition states"
    ],
    "claim": "DFT-pretrained UMA suffers from an inherited DFT accuracy ceiling on barrier heights and pathway rankings that coupled-cluster total-energy fine-tuning (PARC) cuts by more than 2.6-fold to 0.72 kcal/mol MAE across 11,916 reactions.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Efficient Machine Learning Barrier Height and Reaction Enthalpy Corrections for Low- and Midlevel Quantum Mechanical Calculations",
    "authors": [
      "Omar Rodríguez-López",
      "Emilio Martínez-Núñez",
      "Saulo A. Vázquez",
      "Berta Fernández"
    ],
    "year": 2026,
    "venue": "Small Structures",
    "doi": "10.1002/sstr.70504",
    "arxiv": null,
    "url": "https://doi.org/10.1002/sstr.70504",
    "kind": "journal",
    "failure_modes": [
      "direct barrier height errors relative to coupled-cluster"
    ],
    "claim": "Direct barrier-height predictions from DFT-trained UMA and fine-tuned MACE-OFF23 retain systematic errors against CCSD(T)-F12a on RDB7 reactions that are outperformed by MACE delta-learning corrections atop r2SCAN-3c or PM6.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Systematic Benchmark of Multifidelity Training Strategies for Reactive Machine Learning Potentials",
    "authors": [
      "Bowen Li",
      "Shuwen Zhang",
      "Sixuan Mi",
      "Jin Xiao",
      "Jiabin Yin",
      "Duo Zhang",
      "John Z. H. Zhang",
      "Han Wang",
      "Tong Zhu"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01789",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01789",
    "kind": "journal",
    "failure_modes": [
      "multifidelity pretraining degradation on reactive forces",
      "disconnect between configuration force RMSE and barrier accuracy"
    ],
    "claim": "Benchmarking 52 MACE and DPA models on RGD1 and IRC paths shows that GFN2-xTB pretraining combined with delta-learning can degrade reactive force accuracy and that configuration-level force metrics do not reliably predict forward-barrier accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves",
    "authors": [
      "Ericka Roy Miller",
      "Vignesh Sathyaseelan",
      "Dylan M. Gilley",
      "Olexandr Isayev",
      "Brett M. Savoie"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00719",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00719",
    "kind": "journal",
    "failure_modes": [
      "electron alchemy spurious bonding of like-charged anions",
      "closed-shell bias in homolytic bond cleavage",
      "ultracompressed core stabilization and cutoff roughness"
    ],
    "claim": "Foundation models without local atomic charge equilibration (such as UMA, ORB, and MACE-OMol) spuriously form stable covalent Cl2-like bonds between two Cl- anions and exhibit a systematic bias toward closed-shell solutions during homolytic bond cleavage.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Reactive Chemistry at the Unrestricted Coupled Cluster Level: High-Throughput Calculations for Training Machine Learning Potentials",
    "authors": [
      "Alice E. A. Allen",
      "Rui Li",
      "Sakib Matin",
      "Xing Zhang",
      "Benjamin Nebgen",
      "Nicholas Lubbers",
      "Justin S. Smith",
      "Richard Messerly",
      "Sergei Tretiak",
      "Garnet Kin-Lic Chan",
      "Kipton Barros"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00247",
    "arxiv": "2509.10872",
    "url": "https://doi.org/10.1021/acs.jctc.6c00247",
    "kind": "journal",
    "failure_modes": [
      "Coulson-Fischer cusp breakdown in homolytic bond cleavage",
      "DFT error on open-shell bond-breaking barriers and forces"
    ],
    "claim": "DFT-trained reactive potentials incur >0.1 eV barrier and >0.1 eV/Å force errors relative to unrestricted CCSD(T), while geometries near the Coulson–Fischer spin-symmetry-breaking cusp must be explicitly filtered out to train smooth reactive MLIPs.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Improving Bond Dissociations of Reactive Machine Learning Potentials through Physics-Constrained Data Augmentation",
    "authors": [
      "Luan G. F. dos Santos",
      "Benjamin T. Nebgen",
      "Alice E. A. Allen",
      "Brenden W. Hamilton",
      "Sakib Matin",
      "Justin S. Smith",
      "Richard A. Messerly"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.4c01847",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.4c01847",
    "kind": "journal",
    "failure_modes": [
      "artificial barriers on bond dissociation curves",
      "inability to model both homolytic and heterolytic cleavage without spin/charge",
      "large BDE asymptotic errors"
    ],
    "claim": "Spin-blind MLIPs cannot simultaneously describe homolytic and heterolytic bond cleavage, and even reactive ANI-1xnr exhibits artificial dissociation barriers and >30 kcal/mol BDE errors unless corrected via Morse-potential physics-constrained data augmentation.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Including Physics-Informed Atomization Constraints in Neural Networks for Reactive Chemistry",
    "authors": [
      "Shuhao Zhang",
      "Michael Chigaev",
      "Olexandr Isayev",
      "Richard A. Messerly",
      "Nicholas Lubbers"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c00341",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c00341",
    "kind": "journal",
    "failure_modes": [
      "isolated-atom asymptotic energy drift in bond dissociation"
    ],
    "claim": "Neural network potentials trained without explicit isolated-atom energy constraints mispredict complete bond-dissociation asymptotes and atomization energies, which is resolved by enforcing physics-informed atomization constraints.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry",
    "authors": [
      "Bhupalee Kalita",
      "Roman Zubatyuk",
      "Dylan M. Anstine",
      "Maike Bergeler",
      "Volker Settels",
      "Conrad Stork",
      "Sebastian Spicher",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "Angewandte Chemie International Edition",
    "doi": "10.1002/anie.202516763",
    "arxiv": null,
    "url": "https://doi.org/10.1002/anie.202516763",
    "kind": "journal",
    "failure_modes": [
      "spin-state blindness in open-shell radical reactions"
    ],
    "claim": "While spin-blind MLIPs fail on open-shell radical reactions, AIMNet2-NSE uses neural spin-charge equilibration across 14 elements to achieve near-DFT accuracy on radical reaction profiles and open-shell intermediates.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Transferable Machine Learning Interatomic Potential for Bond Dissociation Energy Prediction of Drug-like Molecules",
    "authors": [
      "Elena Gelžinytė",
      "Mario Öeren",
      "Matthew D. Segall",
      "Gábor Csányi"
    ],
    "year": 2024,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.3c00710",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.3c00710",
    "kind": "journal",
    "failure_modes": [
      "homolytic C-H bond dissociation failure in closed-shell NNPs"
    ],
    "claim": "Unlike closed-shell ANI-2x, a MACE potential trained on unrestricted closed- and open-shell DFT configurations predicts smooth C–H bond elongation profiles and reaches 1.37 kcal/mol BDE RMSE on CYP 3A4 drug-like substrates.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "ExpBDE54: A Slim Experimental Benchmark for Exploring the Pareto Frontier of Bond-Dissociation-Enthalpy-Prediction Methods",
    "authors": [
      "Jonathon E. Vandezande",
      "Corin C. Wagen"
    ],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-4s082",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-4s082",
    "kind": "preprint",
    "failure_modes": [
      "homolytic bond dissociation enthalpy accuracy"
    ],
    "claim": "OMol25's spin-conditioned eSEN Conserving Small model achieves a 3.6 kcal/mol RMSE across 54 experimental homolytic bond dissociation enthalpies with linear enthalpic correction, outperforming g-xTB//GFN2-xTB (4.7 kcal/mol).",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Harnessing Machine Learning to Enhance Transition State Search with Interatomic Potentials and Generative Models",
    "authors": [
      "Qiyuan Zhao",
      "Yunhong Han",
      "Duo Zhang",
      "Jia Wang",
      "Peichen Zhong",
      "Taoyong Cui",
      "Bangchen Yin",
      "Yirui Cao",
      "Haojun Jia",
      "Chenru Duan"
    ],
    "year": 2025,
    "venue": "Advanced Science",
    "doi": "10.1002/advs.202506240",
    "arxiv": null,
    "url": "https://doi.org/10.1002/advs.202506240",
    "kind": "journal",
    "failure_modes": [
      "automated transition-state localization failure in foundation MLIPs",
      "disconnect between force MAE and TS search success"
    ],
    "claim": "In end-to-end growing-string, Hessian-guided TS optimization, and IRC verification benchmarks (ReactBench), pretrained foundation MLIPs frequently fail to localize valid transition states without task-specific fine-tuning, and force/energy MAEs poorly predict TS search success.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking the UMA Foundation Interatomic Potential for Gas-Phase Chemical Kinetics",
    "authors": [
      "Daniel T. Kendall",
      "Judit Zádor"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry A",
    "doi": "10.1021/acs.jpca.6c01748",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpca.6c01748",
    "kind": "journal",
    "failure_modes": [
      "hallucinated wells and barriers on NNP PES",
      "loss of IRC connectivity upon DFT refinement",
      "elevated triplet vs singlet barrier errors"
    ],
    "claim": "Automated KinBot exploration across 1,659 stationary points shows that while UMA achieves sub-kcal/mol MAE on valid singlet channels, it also produces hallucinated wells and barriers that vanish or lose IRC connectivity at the DFT level and exhibits roughly twice the error on triplets.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Large Scale Molecular Hessian Database for Optimizing Reactive Machine Learning Interatomic Potentials",
    "authors": [
      "Taoyong Cui",
      "Yunhong Han",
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
      "untrained saddle-point Hessian errors degrading TS search"
    ],
    "claim": "Reactive MLIPs trained only on energies and forces suffer high second-derivative errors near transition states that degrade intended-TS recovery, whereas training on 1.84 million reactive Hessians (HORM) cuts Hessian MAE by up to 63%.",
    "evidence": "mixed",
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
      "quasi-Newton TS optimization failure from poor guesses"
    ],
    "claim": "Analytical autograd Hessians from a reactive-trained equivariant NewtonNet potential robustly converge transition states across 240 unseen organic reactions in 2–3 times fewer steps than quasi-Newton methods even from degraded initial guesses.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Reliable and Efficient Automated Transition-State Searches with Machine-Learned Interatomic Potentials",
    "authors": [
      "Jonah Marks",
      "Jonathon Vandezande",
      "Joseph Gomes"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2604.00405",
    "arxiv": "2604.00405",
    "url": "https://arxiv.org/abs/2604.00405",
    "kind": "preprint",
    "failure_modes": [
      "automated TS search reliability of pre-OMol25 vs OMol25 models"
    ],
    "claim": "While pre-OMol25 AIMNet2 and GFN2-xTB lag in automated freezing-string and CI-NEB searches, OMol25-trained models achieve 86–97% organic TS search success, with MACE-OMol25 hitting 96.6% using fewer than four final DFT gradient steps per reaction.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Locating Ab Initio Transition States via Approximate Geodesics on Machine Learned Potential Energy Surfaces",
    "authors": [
      "Diptarka Hait",
      "Jan D. Estrada Pabón",
      "Martin Stöhr",
      "Todd J. Martínez"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": null,
    "arxiv": "2507.17968",
    "url": "https://arxiv.org/abs/2507.17968",
    "kind": "journal",
    "failure_modes": [
      "transition-state guess generation accuracy"
    ],
    "claim": "Approximate geodesics computed on the OMol25-trained eSEN-sm-cons surface generate organic transition-state guesses that converge to ab initio saddle points in 30% fewer quasi-Newton steps than ab initio freezing-string guesses.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Using Implicit Solvent With Neural Network Potentials",
    "authors": [
      "Corin Wagen"
    ],
    "year": 2025,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/using-implicit-solvent-with-nnps",
    "kind": "blog",
    "failure_modes": [
      "gas-phase NNP breakdown on anionic covalent-warhead thia-Michael addition",
      "S_N2 barrier underestimation without solvation"
    ],
    "claim": "Gas-phase-trained NNPs produce a confused, nearly barrierless potential energy surface for methanethiolate conjugate addition to methyl vinyl ketone (a model thia-Michael covalent warhead reaction) and severely underestimate aqueous S_N2 barriers unless paired with an implicit-solvent correction such as GFN2-xTB/ALPB.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions",
    "authors": [
      "Guilherme M. Arantes",
      "Jan Řezáč"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00690",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00690",
    "kind": "journal",
    "failure_modes": [
      "biochemical proton-transfer barrier failure in standalone NNPs",
      "zwitterionic water-wire failure"
    ],
    "claim": "Standalone ML potentials (including ANI-1ccx, ANI-2x-D4, reactive ANI-1xnr, MACE-OFF23/24, and ORB-v2/v3) perform poorly across biochemical amino-acid, quinone, and zwitterionic water-wire proton-transfer reactions in gas phase and microsolvated QM/MM.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Exploring the frontiers of condensed-phase chemistry with a general reactive machine learning potential",
    "authors": [
      "Shuhao Zhang",
      "Małgorzata Z. Makoś",
      "Ryan B. Jadrich",
      "Elfi Kraka",
      "Kipton Barros",
      "Benjamin T. Nebgen",
      "Sergei Tretiak",
      "Olexandr Isayev",
      "Nicholas Lubbers",
      "Richard A. Messerly",
      "Justin S. Smith"
    ],
    "year": 2024,
    "venue": "Nature Chemistry",
    "doi": "10.1038/s41557-023-01427-3",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41557-023-01427-3",
    "kind": "journal",
    "failure_modes": [
      "condensed-phase reactivity failure of equilibrium ANI-1x",
      "CHNO-only and spin/charge-unconditioned scope limits"
    ],
    "claim": "Condensed-phase nanoreactor active learning enables ANI-1xnr to simulate periodic C, H, N, O reactions where ANI-1x fails, though its spin-unpolarized PBE-D3 CHNO training omits heteroatoms and explicit charge/spin states.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Efficient Training of Neural Network Potentials for Chemical and Enzymatic Reactions by Continual Learning",
    "authors": [
      "Yao-Kun Lei",
      "Kiyoshi Yagi",
      "Yuji Sugita"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01393",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.4c01393",
    "kind": "journal",
    "failure_modes": [
      "off-pathway C-H bond elongation and MD instability in aqueous Michael addition"
    ],
    "claim": "During ML/MM free-energy simulations of aqueous Michael addition, thermal fluctuations drive standard reaction-path-trained NNPs into high-error off-pathway regions that cause unphysical C–H bond elongation unless patched via continual learning.",
    "evidence": "mixed",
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
      "mechanical-embedding ML/MM barrier underestimation for polar active-site mutations"
    ],
    "claim": "Mechanical-embedding ML/MM umbrella sampling accurately predicts catalytic barrier shifts for nonpolar chorismate mutase mutations within 1 kcal/mol but substantially underestimates activation free energies for polar mutations due to missing electronic polarization.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Enerzyme: An Efficient Reactive Neural Network Potential Training Framework for Enzyme Cluster Models with Application to Methyltransferases",
    "authors": [
      "Weiliang Luo",
      "Heather J. Kulik"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01330",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01330",
    "kind": "journal",
    "failure_modes": [
      "short-range NNP reaction-energy error on large charged enzyme clusters",
      "stricter NEB/scan requirements than static dataset MAE"
    ],
    "claim": "Flexible scans and NEB paths on 284–545 atom methyltransferase clusters expose a 5.9 kcal/mol reaction-energy error in short-range Enerzyme-MACE on the 545-atom HcgC cluster, whereas electrostatics-aware Enerzyme-SpookyNet achieves 0.5–2.5 kcal/mol barrier accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Chemical Accuracy for Carbapenem Breakdown by Class A beta-Lactamases Using a Transferable Embedded Machine-Learned Potential",
    "authors": [
      "Elliot W. Chan",
      "Michael Beer",
      "Kirill Zinovjev",
      "James Spencer",
      "Marc W. van der Kamp",
      "Adrian J. Mulholland"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15008538/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15008538/v1",
    "kind": "preprint",
    "failure_modes": [
      "covalent beta-lactam acyl-enzyme deacylation in ML/MM"
    ],
    "claim": "Using electrostatic machine-learning embedding (EMLE) in ML/MM, a reactive potential trained on one beta-lactamase transfers across four class A beta-lactamases to predict covalent meropenem deacylation barriers within 1 kcal/mol of experiment.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential",
    "authors": [
      "Meng Gao",
      "Armin Shayesteh Zadeh",
      "Aniruddha Seal",
      "Siva Dasetty",
      "Sidharth Achar",
      "Michael Dzamba",
      "Benjamin Kurt Miller",
      "Matthew P. Jacobson",
      "C. Lawrence Zitnick",
      "Brandon M. Wood",
      "Zachary W. Ulissi",
      "Daniel S. Levine",
      "Andrew L. Ferguson"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2609.09293",
    "arxiv": "2609.09293",
    "url": "https://arxiv.org/abs/2609.09293",
    "kind": "preprint",
    "failure_modes": [
      "condensed-phase enzyme catalysis and QM/MM boundary elimination"
    ],
    "claim": "Running OMol25-trained eSEN-omol zero-shot across entire solvated enzymes up to 54,000 atoms reproduces experimental catalytic barrier trends, resolves serine acylation/deacylation intermediates in PETase, and distinguishes Mg2+-dependent phosphoryl-transfer mechanisms without any QM/MM boundary.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Universal Model for Atoms (UMA) in Computational Asymmetric Catalysis: Comparing Enantioselectivity Predictions",
    "authors": [
      "Soumik Das",
      "Cyndi Qixin He",
      "Yu-hong Lam"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15009465/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15009465/v1",
    "kind": "preprint",
    "failure_modes": [
      "1-2 kcal/mol resolution limit on diastereomeric TS enantioselectivity"
    ],
    "claim": "Across two organocatalytic and two transition-metal-catalyzed asymmetric reactions, UMA conformational TS ensemble averaging reproduces qualitative enantioselectivity trends within 1–2 kcal/mol while leaving residual error relative to sub-kcal/mol high-ee thresholds.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Density Functional Theory Surrogate Enables Fast and Broad Computational Evaluation of Homogeneous Transition Metal Catalytic Energy Landscapes",
    "authors": [
      "Kevin P. Quirion",
      "Wang-Yeuk Kong",
      "Britton Stanley",
      "Jyothish Joy",
      "Daniel H. Ess"
    ],
    "year": 2026,
    "venue": "ACS Catalysis",
    "doi": "10.1021/acscatal.5c09093",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acscatal.5c09093",
    "kind": "journal",
    "failure_modes": [
      "isolated organometallic intermediate instability and cross-coupling step discrepancies",
      "extraneous small imaginary frequencies"
    ],
    "claim": "UMA paired with GFN2-xTB/ALPB solvation closely tracks wB97M-V catalytic energy landscapes across seven homogeneous transition-metal cycles, though specific olefin-metathesis instabilities, cross-coupling step energy discrepancies, and extraneous small imaginary frequencies still occur.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Anticipating the Selectivity of Intramolecular Cyclization Reaction Pathways with Neural Network Potentials",
    "authors": [
      "Nicholas Casetti",
      "Dylan Anstine",
      "Olexandr Isayev",
      "Connor W. Coley"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01161",
    "arxiv": "2507.10400",
    "url": "https://doi.org/10.1021/acs.jctc.5c01161",
    "kind": "journal",
    "failure_modes": [
      "intramolecular cyclization regio- and stereoselectivity"
    ],
    "claim": "AIMNet2-rxn localizes concerted electrocyclization transition states where GFN2-xTB fails and accurately anticipates regio- and stereoselectivity across intramolecular cyclization pathways in natural product synthesis.",
    "evidence": "counter-evidence",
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
    "doi": "10.1039/D4DD00265B",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D4DD00265B",
    "kind": "journal",
    "failure_modes": [
      "azobenzene rotational isomerization failure near multi-reference/spin-crossing seam"
    ],
    "claim": "Although ANI-1x and HIP-NN-TS accurately sample alanine dipeptide conformational transitions within 1 kcal/mol, both fail to describe the major rotational cis–trans isomerization pathway of azobenzene due to single-reference electronic-structure breakdown at the twisted N=N seam.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "OMNI-P3x universal neural network potential for large-scale computational photochemistry workflows",
    "authors": [
      "Mikołaj Martyka",
      "Joanna Jankowska",
      "Pavlo O. Dral"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2611.32133",
    "arxiv": "2611.32133",
    "url": "https://arxiv.org/abs/2611.32133",
    "kind": "preprint",
    "failure_modes": [
      "inability of single-state ground-state NNPs to model excited-state photochemistry"
    ],
    "claim": "To overcome the inability of ground-state-only NNPs to model photochemical isomerization and excited-state surfaces, OMNI-P3x extends AIMNet2 via multi-state, multifidelity learning across electronic ground and excited states of neutral and charged chromophores such as azobenzene.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [dtu.dk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH9qckIjqPMORsZ3orD-L7GeK3Rt2nBWQt2HdkagjuHGO5dm3VvKTgmK1KjjYUzPsAliIL4rtpD4gTqVvkUHPE99oNQ1mj7M_p1oQtr88rYl5f60FHtqCfa2Jo_cCwTxxxfyMM-zU22K-0pMaCKTVC8GjsOTzZKnST6WGe8mhvJxa7KsZc0xFptWe2y2J-nGhBF)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1zx60xmfPjmCXI_PFtbRH7NM9jbJZyMziyZnjFF9UuU0jKpBWJ6MSXpKewehq5alsHqzdiTjJYNO4B2VAkgBdszFINYma-4NJkKt4WuN-QDt5SzuOfw==)
- [dtu.dk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvBHP2Tr3eu5xrx9lwj-gZJ-WEfBu1K6DSBgGHwe1p4ekmh2Oqe6JNeW3UKZitxI9bdeR2ewO7i02oGCE2GIXjHLF1AEI9mCUfyETAZqs0_cJYTJIgPJQ0J4s6GoxYc7KReWHgkdmzpKEsd_oWqgTT1lSHIXiaxBY12GHqUC93F275m2_P2-8FM_Mc7l0kQvO2)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsaT_j7QDvsYWxVe1OdLvZbHweRTT33FYA755T3fBiuv-w6ZIaCNME_bK-pezY8SSwsvPtpauSn2uP6QfYpfgomayAycstrC8zorqAnFkk_IYH6_eHpP-jbNCUoLW6j5OdlU08JcxI7_5HRF9_57uXuqYCdZQxl-oyMN3rihLfAXEE8TkA2i47E0rGCB9D8rMi9R3CKdTL_IfARsTF6bUrGa1ul3hquLyNXDLMWCq6w-GLg9eVc-ZFETZa-TOnWG1P4QE=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwihp_Sl5_fF9f9tVDt_duze42j5QkibTbnsaO2DyGY5vPZ7lD0XlNiwVfqzyQxodPvr3kKftzL5HswFRtFGlLNzt3qs9P6JZjhhrOwxpaH8JkZA1fsdtK2ocJARkDwXyjy4C5xnbZxaP2jkePzdSTZTAMo2CSj1UlL40Wu8L6bjSQ64flc1043o6VgbFNpp_jMW5H43Qf64oX4K3g5IX0ba4Sr-NbdefpJERUoCNrqQ-9CwkmX5Ura3XiRz1pOn6EUsOx-Q1mkUM7ERfYprAA)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEubf_ZeJy6Vfefi4Q9weXNk42UCRGMgp_PfM4gc9h2qyWJyeBQ7IiQ5TdI5jbsuBexxiaCg0Bn8ePYT6qgKXp9xRn-6GyyV3y_YU-ra4fR75v8_LL1YfJ_8o0CxkN3XA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG46587oaLung3ZI8h3YqJ2XweU77-VV5ol4quihnyObgzz2RTR-CXliTYT5G31-i7V6_4Th3Z21baMwS-X36AZcUDrTV7NIbbNmFi2gpfWSUNriTjNMC8dy-nRaHff)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRdUt-cEhGiQm5rNWjzY4M0xwMP34f4a_OEFrINLB37RTmC6jASSRQ2jf1gRTWpaIKWNVKIA_-VmEdTl0Y0Usarxhp4RtCNZ3K59APWeVsIion0k1pruFZC9WhEzjautpen1uNL-EHe2ALab6Uw94BMQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFuGVl6cYGluxQ1CW35pwstXs9jpv_oFNE6LRAf5dGW3KJqGb_6R-y6xumJxrEo2sQEkQh14ufXIDmyfuz-hAbfoIh55onR1d1rbaX8mcWRIXUeh6bJUFlfuZF0kAd5LA==)
- [olexandrisayev.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdKfiQuUz9IkHxgw6hK1MmpK8gt1_VYGOqXTJ--dy23DulB7rqXD6lGij4_-Ag3AcZyamsBeZwQP1evIYSoTOWc5bQSX_k9eAgPFXTu92SCytzMpK3Sttu4NPFSabjjLIyJg8TCZmSWw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqDc449ukY5b-ssNn3FzD5sCfO6yFvnXQ6BGGc3A78NF0ecHiO2XzntCI_TjzCN6UC3udbBIG6o7GFKTbjMJiw9-Sykv4wlqZuXrfW3kfu0T163lYNrcoOjyynMn-SltTNVd9QllkX_g==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVabqUA9eu5IcbCYFcSA5Tn-XK039AISDz7GUyexBVNU0VDK4O0fRt_e3xZ-29GMKYbQpmFePZh2UajAMo02n8lmJVNrb8LjBsNApdE-0pQO1aphbx2vUA5bREpFcK3Q==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG28PeddMu6L70403idQ4GcR5C9Fmhc5fWEZzgpSncnqG6NBc5tzUgUNDBIaX_qtqR6srk25Vv1s4-QivgMkxkOaFnADN5bS50bR7EkCrfqYH3EAUdyJGqipEy0HdK0Yzpq5smJRCVnCBL0odjb4nLsvU2hjQIQA2J0ssCBZxk=)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmiKH9iGQsOX8Q7tm6PRQoyla8zbfc6guI4Y2WHYa8G-AYAW5bp3ktBmr5yRG6sd9HsK0hT-_JYlPl7km8RKHZiB4Zl4jKHWYVvNbsd4s2i1AsR_74DINSUQ3c8nKsl3r7bSL3aPWds85-qLvcQvUsoIUwVD0x-pbNpfXnyw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGf-PgADK5P2KXNR0DQavnrNnyZZd9KgbaP7logBlxhlhz-Bs9FxTpm35x5CFFDg_-suMAYmzmCWlQG2sbFD7fVQgaS6s2z7QckH__x3diiXmbt5icrGQ==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy2cAR2mnKCvufihX_H2rECMTZWnMgL4DlUKPqRgGIh0s1VEfLx53vUNcOUxwzV1U7_FfdXsw0rLEDgYRuff1FaBSgieKHVTOcoulbGOL3CpdTIaYyM6D0FlIPQuB-KpdncVhQG7scVP_6YoS0qNX1_dOsbebINoq3McSJng==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQET0RSX-Qdj-8gmNVPR4lkHEhCiu71IfHjEqcPmmhwRYgydOWb5Z0MYdpGDEodIEAI1qJ2zDkZJI1JbDV93cTHjjwnWW9LmUOHxkORUwKoRIvySCSzC3cW8HdnTYYEO2nMwLbup-fyQVKUIBiNHM3BxxgTU_6O_AGOXJs8Lvx7BX4yIME7G1Y1y1GCh_OkvfMw=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFAvTDH_5DxjQF-wHQwzdA9oNmoyPyJXTJWNN-EnbmFSUYzH3pr6DCC9K_rGD7hq3MNF6AWN-mHsXJbfDXVZAy8NsQkfEjQbtD01Os7RMbCLXknoEi0z5o6JMPiDetDVoBQFfsYKpxbtnTY5W6C0OXMyOyuk7m3i3lxhZd1UtJuuYJhaUumJiuljEGNxKX4yBbzz05cVKGrGSeg1FO_lM1hItcH0QY1J9R_7AY1QeRJ8600h6Qo-A9RCLueexNbaZtpVDrvCWJVr9bIOUvtHczTdxE=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVq7NHtIY63jK9UUnGuRX4_E2Nq3DFCnWtduIUtYubr-J0XQoWqOEu0Kl0kN6k4pkVgjXzRtmSxduyYZDlNsAeoAaTLxckBDvsOl_oFR8P76Oag84OlmiT2StLeH-fgt4D)
- [pofolia.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6LNXUVsnUot-Soyy8U5og8dB7YxcJMeTGqoY2GLFPwLhYHig6Fld_uQPjdMA5GF3-TIV_WX8AXew0XWMydphSP6c5h5HGETZVwCG0C_lYCgldRGhAx7mGMk1T4P3rTA==)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHI5vEVe3JfG0QGTjQ363QOGYdeobZN3hY2N9_SlPgYK3XrTI1xWWMxtDjigqYXh5TE4zMLEdu6l_F6lXrMNCji9BsMWjvm0BGKYOsoPVvD_xBTNZ7m9c2XPQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjS3c1NyoYRaPmW8QqDKNyQcjtKH1y-Skzg45mdr_YLdOugTrGue_eNEvxhs3opKMC76EbsHjSbF3fuIFpb0ZrqLV1rAlnFh6a50aWt45BED49sVo6fJ0ksCpW-eiMSH8M_mtT)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4B8I15_j7zDHBj-OFJjJrvFBLv8iyhB8CJ9uik6B-JImyXj6pfkV7ic8Xg0ncE0p7wwXW47aEButSe8qvyfsPys_3fj0zFV4Qd91w4uLt30ztHLBetg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTEKxYgcb10XffaD0Ei1-ovHrhK7Ow7KE4Jcdm-gYYhkao5scYjmMMIz8b4K8zEeQwWdzRsXhl2qyprftyRt39Q-Smi9eJCNXAc6aGJ0nQ2FtdBXhTiEsIbWNorinBttoZM6QmVra02jRz0v1pKv26Qi3hu0oSrsqfyf_qZQ2qfafF7-w0Yg_FbBhGwk08F300AGWQ56AQWE_rNyhFIdcKtz9Vru2uZ1dDDl4umC6ahZXr5qvWa4jSNHjp4JFUngEncvikPHaiiNjD-nECs7MYX9kz-1Ftug93oGyFCSM1ceW7zy58K1DoJRY=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3Ji-xKZEx54vqnJnjiZZODv9wFe8r4Zzw8JL-oqOzKAEDZRzXM5TrW3qNuD0bnWRkXHsfiYe30Ew7s4uT95NGPAO0GDiwnUPIO9tu1b6rbSq1zcS4IX2pLc5-5KJSdhnAepPmHJ7M_DU29WyZNkivYeNrLozdy2_v0acUHr59UnvlKPHXZafSPksNmBF3hz-ytlTmsTPeastsWI02RFUwmWn8TTSdRbiA4GaFhfLZmDeSGIHO4PvubuxZfhdvw3NWwzyQtVJIpbb4t0cQwvUTaHv1GfVxTdOI-ATm6srGK--W12Ll0zTImpUA)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5HIH6DziqaeYRi5zVMqlP3P-vybm2ARQKGwoiwuN7cJ9-4kprRoRWndfsZ7ZM3sSrH3Tzi_Qmaj11VVGtrd8OePzx2FbwMGboJiqD2JBMwUdr8Mou4zqPnHEoHRGE9sXVqG6LD4qZQkmwMczEuH3mKqAd5g==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHbNO7oKtDPUsyIsNmKSXGHyCc02u5MhyW8eg3Hg8XBtvh2NsmNjR2k6VmW_lyxfcxIJP5O-q3kil0yd_pCWE8FNV-tErG7BkTSFPR0Y8DfEh0TLD3axDAiuRGtgr6zcOLtttwI-6CCpwGMYtAqPSu_AXswxsKfhKWfYVSbDJAVLJCHmNpdMGa4KM4Dm08Nx29mGTiUeh5blesaLm19bq6lFePUEvs-vdk-1eHGL7I)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKwoCZ946YaLm_PBfnlOafSBn5WZuXHlyKpkYn5TCc1d2RmtO2Lm4neqTavy3PGLNZKGsTU1Fi4DJlp9J2A82tyt5fcgy_A7_z5DbG-CR7DZ03Q4rv67A-6gMTXz9Xqg9dr50C9oo0h-uwfEBxW_cZ5ATPqSeodQNE5VONFn0ehGaEUYrfIMf8A-d1B0wlu0snJJ6TCOVWF0ytdJFpfsZDKBcYe6MBK-aLPTOJhcbG)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH72Bp14gHF0rFF9r828e0Wad-6w9CmACmbEhclo2Y-is8SeIqgJuHwLZL9jaExh0uIazYK_d6hG9fj-3BLQcMLQZJ6QA2j16p_qYORnrIZhhzDk-V8ZdQpPuKVu9rRsg==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE7ku0HZR_XFBdesByKAsqg4Bts0giGqyCe097KkoaSXyaHzn_6yKICEAsQmZJA7M6RsVfyXQ1TiK1c0xMISOilwIKM6wMmCFijHhp1CSixSFLoa_rqVYtGMVaKQZbCAjIIy50vo5k5j5vkFg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcP9xBgmlot-Ni2-uWWG8JSjIfkkGSCU1lR3jrG70nXDWg-VlaR0DyLPhrs2sqK2l8uG1ZYSxDvgg_Jn3l7WvouvAeAI2L8kE71uisUvRmdNYNiViq8pZm0lm1378kZcNhccsBrWDB2Xl4ugjaOuIViLXvN4mihQY1-EzpZG8ZQuftbcXnfU_pw14d_Mvlg31BRev0zg8rtLnVSD027g==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFKRb6RBoNLnU6r3k2kLbH9hpvqwUXUq3XJjKn1jx63aeLj3EgcdjtAeoaiNzGJvazmcbWZLM8mNEKs0h4_F1qIl9OJYLEvYwWvvW_9_S5zrYxabSbOUZs8g2NzyjZEqg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFBfn2iB360MlpdvryZ7DrPVgMe58Du_4mtQI1hWF832mAUl1hOxX98HWju5orx3kgAvzOVoiz7_S4Nvq_E3q5fvS3vGUn_nkcw1cZCW-5Ix3Io8nayVlRwva0W95ZIVS2JG-wHqEQgveVYZA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuBZO83FAf6bZ3Yk1a_UgVF3M54Qx3fl4SQ0yP7Ye_PnVGboR89K0hmBPs0VT4CMN5JZEk7ikPHd3du0Tqfs_I2B4AyhU-A8T-Crid2ZjcCow9GhomtH0Mjg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-y5fV8Pb58D3Tt5e03jcmQmNmwRe-QbBHPMaOw4-2kIwVbXXavn866UBR8SMFj3bgUdLJB7p7ISkrpHID2yE6zLi7ONzQf0wEp7EQxfM3bALhfdOgw1AYkRqYGn05EQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGs6LMjFuT9iB-_DmGW2xIDaCTLJVk4cmSIMmFjfVmvBsMKVSkbcZCcaSE9apn5ewt-Dg7BQ4yR0d362J1QqZGjsxuDuHkwCiAkkFwtbObu-Sy2A6ELOQ==)
- [arxivdaily.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFw2NFtOxU03VSAImGYuTHVjPwY_rWJjtRE8zlUiS0cX57F0AmdDwl47gd91gtFY1w9zoKR8vcpyQ-fHEPZTV50ybQJc_G4CeEfNjFUONFazmMWHGCYd0SqSCJCFL79gJD3AQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH4i9Z-FssM8Mdoyn8rgNNWKq6GptODUEwjIyJuhIRCwBX07kcOVQz6ek97pPu0BX-j5VCpH4VpV0VqGHpfFsAWcKejt78fl4L3WqKORBypkFxZmrWGck-cReRxolSWsSwjpZu7SNGl)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnac2KBFdy67DsioC9GMKwT7vWQdNGB9TNBSK0yRPHTEbhpWqAlPpOTFQnlCb1mGhbizg1_l4yqhGiAOgFjUPbqOUtvq5xqxh2oYp5dvYxTkl2FLu5NM3THaRDZ1rVFw==)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsc4zXVCh_AVt0VL4eDAS3xsQaGHAlGLxB8ixXvMdUBzIsTcPkZjvEN8H2-EVJQDmF6pNbqIKv2X_0M2kHujX50CLuVLCYmdRVlC0DOq7i5xyJnd343jA1fecR9gjoZJ4=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKPCD7Gdri1t1PpU-_VjJUK9DIy7JYyCw9YIrwpS0GbEJutYBApcYwPB-1KQ6GL7_xp63n8a0oVIxA_Z5mATUAeOZ4ut_n_LWJM4b9TdTlKWpPgX0Cj3X5_p2kw6_QNTtI_LCnkTgWcQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGeYNbMpZ1G61H8WylH2vwJ_NE6eRJ3hnsqBz6iQiK4N9BJVvIPO7G6HZQtFk-WLrWGj0796wCZ_k-kROeh2hPiG0Htiox6aMMx74kxsaDn32_937GFDRRG5Qn99nIkKw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEk_JFsTsi0AcMXO7Lmy-oc-a8KC-3icM9gSTRV43zVZMfyA2SN69llz0FyAshVO3TwRlhYD_fMunpPd8WsrChl9cWlOODt3D0MscfA_tZhEq8W9ZsSCyYnDDwiyWWq)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVBnPo5euMvteKkmh3ziZ7S0OauPTee7dztumNWYPr7eG-rej8jyWYtWVSVyW3qttZmdUUTH-Ap1T5Ou1s_TeMC6ixPaxTpDTMtQHfwVxyD8Gq578faxzwriy8AEGjsg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJOW0ao8GCW1F08KY8SuPhAw18ScWqn43iNg0YzdEJYWteeAnR8I8-XGlk9XKcvV6aIO460Va5lCnURynBMTFIKOmguNAbjtuKpt3P0jdKhiUoKl34Lh4NzwXRmemVc7eC6R-Nl87yMQ0q7flL7DVtk3gVxn4nrjnKS8yYSApli2KH5zYp0VsNhy_XfZxv518DLRBNVzkdBOE1b8OccWQ5_5LtO7iwQvxqdFeWpuuPmq7VEWq81WAdD9VcanLLpwBie7WgvJrSNR3mz-qTG1T22iqdrmBy6Yd6J0o=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnmz534TyxHGYAOFdr1BBQ7cz2eBfz7TY9hMosXUB_tSKt5UsGuwpWAPtS7iKrKi6Wtq2qmQq-F6ADQrpLogiyVYs-anF3ilp_vZPGqoNLjJVFt2bkkzKfQUTC71iA05fhLawBmMiptJ_LgOfsFjSqmgSrf-PfqK6Pi_fXWRJS1ND3iQl6XF_ELthTSe81LWLNpMfP)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5ui7SQpJzB2NYq-VOHx1k3zQYu5fmJS06f86oRTLGtgw1SMp9O-1-4fmGx2WcNyLKdcINfenrK6hzHVFSCF1CL263GofiaH3sRAJc0jOvA1MxqEmGdL0BfO2kudsx-IMC86NiV94MnVqa8M-68Y_AA_tFKJCxD7-QI9iyJgyPwCGaID7jmA0RM7RQXZvmQWNiMOZJ)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRjo4z9udKF8FM7DS4SiN57J2wgsPSXoeuuOZIHa5gogFiVfBWRourmr8gwRSrfZH7jTu8wCesjRii-Wu3bgqGO_wacsgc9JH4O_4vr23rCywjPRPGsJToekT6GSUL3xox9pY=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKFHq0bQoN1Wwuo92u7aaPqn_vm23WbHbXPq5uT5S1yZEPlgw4eKzb5oFfGUvU0L0kuWl3ugGfl_U_MmZRXA3UhmebzGKSqbqU4JCTsgmWg6GFx5Gz7-77xAMAaJy_BhsG2Mj7JJ6oZg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZqh9u3qalk9A267v_AA1uLIrPOxN4JHnRF-903TVmaEaXm3rBqY88_QvUi6EF6vgn-2BKt0RBRXhzOiIvYQb9H0XSQSLEJS-RdkHQXeLwyqwDBYdDg7M4BRSjqbTOjHRuvB6xyJswSudNZXZipvg=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGv1PnxKn3Xicl10I1FN6q4q-ea_F6u_S6XwOht3db8U-zQ7mGH9PIjJo7w_wL9-0ma20uK_9zcAkV3RN-2D1spgoAnO2vDvz71OgRKQdX9BqB3urssQCq1nSawB3QaFus9UYOdtzywS8GQzK2ceeNfKooCtpAMUhQmD34-W6nXxWnS5mvjegs6wYmddK-FWRqfJdF7PevPwXDoFTV1d-VtOy7Jbbaf9Bul8FGEUr2KcHX-jUZgToxI6RvnDUunvJqFRpOS6J3WEJKbwXnY58TXwAlyGsYEwHSnFw==)
- [sciprofiles.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvpqKEnDQP_7XYheeJBJy3avPXROwI6jShIA04dNL5LmxhoT8E26m9wlmsxrRP44XOjAiJUKg3igxYI183Et4kiiafQpU6a-s5xdH8R0CQJ5aTAKQxX4kgHx7t3HCfOpHa9413Z_7jXVr3GmTtadUasXhQ6pDIjFBRjMZEMFCGC1w8pWbiBlEZKgUeh1Wtu--ka4bTN2lmSNw=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxVl333AW36mI891dYYPqfiOXw1HjEVHKzErG9YDBgd3TTGgyQ82DDNwAs4BwtrpjA1Izd7DdhkOyeaidcfunECjKjXtDJA70n3oRWCrbXqiN-e4FImQMCYlZaU4Nu)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFxdyHUgk77h8WL015-u-Uu0ZrA0Cb1UXXeXYzH7uG_8hENPGTNx78EVcMMHCWNrLAcvtE9FVKAJGD3miCVqotvEtwbR4N0qZVaiGxWRKiiMPJ9PLYFD-U5j3HS2nEP5PoBSfa5_pEIVw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmHnu8QScCRgCX1J8YEWMmVpRDdNegHPti75l2zMRZxrqlEuFWiOG7WqL0ScNmJPLqdAmAzEHR2Rhg6TGDZoz765vcUNPa9f1zjuamfKmvqsiVlapQ_JMnhdfhaQUM)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHSwttnAfbuw2F3KV4Q0SReapmkEPTYBZ_zzUU-2Ivy_NSuhOwKmKZi5KFSw1HGrcpq1QyUZP4r2prrce8Yx3k33Sv8obWqTA7b732Kp3zo6GTlU1vPjsCyFsZy1EGeN5NO6DBHepuV1P5JPPC-zBlE7gBK85dYhNjemUXPhYoT52E=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1_VsTU3TrKXvwEq_Aag6XslvNR9IzwiwdFRuImuk2kqLwktgOwOEr1gx2XoB4d2NXL4WNOfr28E2DqdXMy2AukDuEpwDeo-z_0rpwZcLj6Gy8wcFGALPpaGOOmyF9bSXTz6LiheASMpSAxH4u_LFsFIkeKoV9BMeQ59gUPashVMmJW9rtgBgU713Xe_MMm3nOovS8iQdL5MU=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHXViI5MwyGQdwPq5ZwJJc4BWxYUFl06n0aK7ZpDtbbQsDZX49MHOmsaGphysBiYtYYv2Fw2SqearL54ort5vkaWs2KieSTtVFJqWVDtk2YB_S-i35M5YvxE5qEYAlfXGRPb6IyLHpgkuh9fzAvL8qSwLMIxfQrzDTE9TeA70He5cSQ)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHlTWP1j1nwr6eVOXAih15OeaMaGfuDUBBkIHDYuM2XEDckSqlgR2l2QG0vHsmgN_W5OYoxBFdyM0Q1F4t_6JCNXmKqR81PRLA_Ks-P0TYSffHd9cKo82lnY_ouwHDEeeE5DzxSkYHdsCK2VO7GeE3ORKFeVzsIVlb1rsXyB-4iWdmdNcUtgXmXxeSHYczcuKXt05S8iVuU6Hv1aQGKbX_wuMdoufBQ6WSs4fPHLeV09-He4cpd7HW6RQLxHsaBRIXt98rfSitZbRfTxA2TPY46Q8c=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG_FV0Pl6Nhpal-5t5cwU8DD_RL_-YpZAIlC7rvc8tOnbaPa77AC-Jc8Y4snWuVeluW8K-cw3iTL8joGE3JluGfVvqtIxmBLzNbbqXz83roBIlNPN105BqTGWTB40bHaxz85wVpkpaKbA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTy6lZCgt14OtjQmnHYJcfFx6A-iIsIvUJUFsJFt06xTjiAgkBIvJ7fm3Oso-tEsy7-sCkKZFARV2E7T_ayfHHc-tAupx9y14Ov0ZgngSlkQnRO1Lby7aOs5YuCCD4_A==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFrGlz6M5JSetLYSY--hQD5H75Sqe3duzthS3oHv0MOH_KCHjstSqYGE8Px8UUyz42M2x5qWQd1J3O3zb7AHlHVHl5OvmqO66NEM5FR6xA2oKFxK8HcHsku1Huex_LyqQ==)
- [princeton.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRtOfCQguAr3HMwBpa2aZoHjBxsNwVXcuXZNgi2d8dAdfKe9Req5O_AGow98Pea8mLBj1LFMvTlq-nxKKj2zNnbnTqmOCWQOt8U5pmPmWvwNMXmrVi1N16Nj4mOuCGJCpZFrCfh68_ekcSlI_aIxm3OxVr69bWRYPcsGEsdg1nnSqrlfA7828P4PGqWHuWKKPBhFtplbioo-9I7MnbA9y3aWqjoKoFD73FMA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYHvwn7nqSJFUvdsKzGaDZvyrs07sGYCerVaeYokMUAZbZsOf54baYR73HmjbL7xGKO3JN2Y5ZrfDXgKjgDal4kqksus_skqjXwbCyJyLfehU-yWlbOw==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-MfTLlJyiXbZEmPC6w1CypON2JnL9rB3buBbMd2s4ZOO9fq_dcD2fPYM1c14JZHVSfW8iyVEZ3ZPM2OaEPCcXgb-K-eQlVONobr9w_g_rXK8T9Le_tKsSLWx1wOfep2mxQz49Gxcp7pZIPrfxssqq8f_q90wArfAIx2x4Rg==)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGT3wIrZJH0_alSopVrrFq8gMEpbZiRaeym1uNJK4EDULKXr3A12syR-6TZLstP1eN3EisTaAHxjKuIFKaVLe9TfkENvxnp-VRCFIXTYWa0B6w4mcBSkr3RVQ==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJ1dDwPHW2lewMFqla5Hy9U3HGUOSgvABXmZYXUt-3c8bilp5TZVmyO4BTly-wdVQFJr-acGPkip_TWqGRAx8-FeIfpG4ZxdK-j-DhTYhT_tlefGyU)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF984R0hUaX6Q_-aKz_J-3mum7jBFOjJgNRy7l70TJAM4-D744AZ5_MBTB6W9RJO_UYuJVF-PttLflwNUB8eqB_o7R6d22qu6KYEz5J6aHaEhOH1Bau39_5_wnhbgR2WLyYn1ZDWqLe7Vcfa8a-tcm6rW9P)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHMwtzaBFSUCraItrAVOcrMWiVPUGjijNKtLSILfw4UOvGpAgqwI2aRIVUO0gw7B9jveRcEiJk0dIoWAV__bRjId1cImVVd1K2cYMB6yyXK88KEKlVxidNWAWigJeFADkGBt59sBEFafX0YYTUXzgo1AE-Lvw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGBkE7je4q_uxGCcVpSU-w3FIUKTXKQyFq6Rjpq_68Wc9Rm7LYWT98TWSBQxRG7S6KIWUb6SFlIflnaM0CQT7iQa0qvjOchSX1JkFy5yOuIIACeDmJjFMAl_TaM8UrSUGPOPbiEKLjKexZOvA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFifUKnyU_8BiHg27g-enoKxhUSoNccms7heBrXMyTiVXv3T6vHk_gqHcIwoJ-msF5tDmRhz5pOiJluckP8wK1T7JLAVwLB08gvWD-N06CWxOemuCcLZRVyAycvsJQ5TUtfCXe3JDGAKGO8AUAtKVQ=)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH0x_nUMWJG-pWHiMgKDFSaVqJXsaAVkzFWpD6xM2reyaKGEnJJNNF-q4QfYpxNr1axUL80Bj1bY_N3MoZKV1O1ls479sS9PZ4wLCbbKSWFTYM6u97N8iHC8o9bNDLzAdmlXGrHmA9rtI18c3IbYco5OXGN66dcqfczB6NPzK00JxaK_LYMmp0YGsIBzpBZIFYAti_Y88AawugaLsaymBXAlBSi96Geimf7xLX5hAnsl9sRR-lvokV1rXkAWBlnSkO2rmRY8Xdhl8In1surd-QofCtXA1T7XV3f0FZJ2tmwaj0OttMC-6o733CWO8acwduY4q9XmrOpsLE5qbNXgpcllhVMUHqZINAFHfBKbyroi4L3D2uEfrPTS2k=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFyC2_sq7jbRvtn1GyjdBWo-Iv2A1VoOKxDJ0mBwMWlWxAcwhpzwKJxnFZiWbIyXthJlcCOD-OWlAjr0dylMosKOYBXOdE311EME26VOsmtO-2q3FLDVG7aLdQR0fW1A==)
- [openkim.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF2aaAUCi0SLL7mbBLc3tcC129K9Q3BFBw-H38Ns7VaqaIfZMa9amQen5-YOXbZHAhrxE5M6_py_Zdu9GkFoJIU6nKXUxNs569kJJ9n5D9zwBVu-hWWztlzhpI1ascg9ITyRbSnYXOezK1vMIqYAc4Qgx7YH-2XqHg=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy4rPzMN5KzcMpFoxVVUfU1FzxLZOH5TB4FBWaGdFvm8M3VfJi1L3xzcr10VNgZatliAKm7ZKTXQTmEslRsslmDUEPhfFw4PePSydcC8xzJBgDrPeSG2AKOedJwKaQMFxEKG3eMb7g_w==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIrGZ4Qrm6BSnHul_cXo5O_5jyKnZZJ5gSTsOBDkgznWwB-JOue4opsE7ShcE0RcH1iksBNrkSt3_e7fCUIrGcKOjdFTFmW7WXYkLg3L3jBZumjQY_8IFK5KVM7UU0Eg==)
- [elsevierpure.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHymAifezZpMdeQklspzh8dRetMlWlFhQN2KOLFFQs7mzn___gzBMxzhi2kNp0gxUhjFsflFsuqoWMOnDyhEeFOl_MuTy-5EeeD60HJi_zxw8MiEjUS8bLs7efdGa2-qW4qZOGHe1sqWhlaobwGWE2ZKQpZYLZ2No_iDE3wYv9KnzC1fdrshmEJOp2VBwARd4ur_ISTTFtqMyifDNy0v8ieSPwhEOCuC3Ev4XWHww==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFjC9WspGI4I_WUnuLEqvnoWeRVWXuFUaqEcrHZskdr7U3LrIBl2yqFwPhJ4vGjhJS1Lpy2lYmAKIPW3TLef-Y0CYlYqnQYoXOMjJw7tNti_UoJ1KUjQ0paNdblNwmZMaycUvAQ0BGZWA5r)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEOThaWHxb6rCuwGfQnmsrJ-FP9WYZcCWUU715tYSBSGkBykZ-DOMBiIqobKmITPD1Ta99REo4urP-5WP195mweFSmJm95ZOWpF3Ar1uAD0O49zxyeAJ17mRKgfynQG0Ml2vDtl9pnK7cW)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlLwVTPAf2e77pydm1N2Dbs-EYWTqwqZoJuwj8n8uGA6UZNEcjXY3KT71jgtnh_UanxKQ4Lzfz-HewI7qvqglS7gO6U9DYvm9J6JZODCWo-nHAFIluc5jwdBX-_HNK)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhJRJKNSYu8SFQVT-Wb0o8-38L_oD48ABTpZ8SY-TlXejDoUZWtoLAIU4W4UC5Bc3AvrXxSf0eDSs4MQcMc6Rhf1d0h0Gv2ppR9tj6SKby6eTFZEncwHT9Iefgv1BechXvlddsa5rQdJoUegbNW9_PzhU16418r3efwUoF5HKhCJNZMfwaZ02t5U5fu1u0hJLIbe8FwXfIJt_aQRouu96N8RoOpIApnfpgnmRg_nliPsR6hxgCY_HrQuEL5eSHRuhdWt5XEWKnTdpaZI-knaX9Zd2_XjNOzd1yCo0=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErwXRf9WVtqg1nBTJjJVmvxr4s-80-XgDxgemjGitb_AyLzYrq-TaA6GtyOxkRKo4j8ZQDAi3pcYaVPvgN1BLCiReE-WyNoL1ARViaWCdwXs1bwxnTSMuMcLQbmNpYYDOohHZL-fPyPLZ9iY74V99NTZ5gjFmYp7tFTvHNSKMwjxnqLDpa3KDsidAE1aOBrTe8kF0yhU4=)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMzDOoGDHQHvKmQwqMcQJbPMJ1HfU5chKYxpGawv3pbFXvfpIfsk4ttfJYH_HK6xvIpdd1iDX2b5TzBpdqUDQCLc4TSiMNuTM0zLxYjdsFJc5kUk-_95sEq0UAzQ4dag5lY871zy7D3098tzfc0iHvc9NeEnoy)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBObiHV2N7F5GFMqNtGe23x73pDL0DFtiHMJI36TPQY5lD2dnPj7c-raHP0X8jsiMojfSLGkTqytaOfiHEHtMCGB_BvAl98m2a2rgFz5JwIzUNWNVEPDMYD3Z7bRh_WLtU5mr6a2QS)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHN_aBTu5HyrShotSGOCFwkG0lz4kayKHl1f7E4kzYz1EMJmGIfkC9z2IVu0E3-vvZwVWuvT_bsk4XEM2rlaMU9C4ObhxPa7Nvg0Ge9QdQQob_akCQO7T20vji7FUzj3UgCAEW_YhxQxzglqvumkpKGpRO3ZazYnqWofTrYPm0cYNREjfYTtS5Ic47PQoTxg5Maayr5glcR_Fl9)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjSo6Q_b6tbBb7vR2w62f6tmjxLnTn5PMdjOVV__uJl2avLdUCZ1xhxIYOkkuwZVT9hm9lxPaw_MWsrtE1be0GMv2i0kFPLgPjjjGxi4hbAEsNIe12BJ3NB7TOwoVS)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE93pukqJ-OwZBQPGNwUYXRM6DsEJn5Dx4E7EUUPK64_gsT8f6QIns4R9hBpOtEob_qOBFs7x3UWAOKGHYdPpms6BEnBcpNr-Z2UC22LkGqPn6EzvEdXiwZLNrLdpnHu-5GeHsaiNAWOAPkSEo=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXd9WTJxINiqXlvyMsOq0nCaFliAPUJ1u-GIx4ITbb7cmOXKvLuZvKPhEQBE-gV2lL3r0KPQ78ou7ELhhf8w6AlB0U9Btc-g3CYYp2cltsRZFVpzE1BKFKQBtjLZWN_hnSCzCX0PqJk2M=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS9IFZNnDaBRkfYQMP6bUV0vs8XJXxzdSb7NZzJxC8heRxRFyW_6P-JOHn7lupnnr-fRGbfVz3hLvDrXWS6VUvWiTXi3YOrSiI5LrtNRAgLHsd_aWrLdrEk8ncrENFD0ToozNXCydSuIz5udEB)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFfPWCOnUehCLPgvOPn_KkMaq9v-kz6_3OkLyyhxGklMGlHw7CbuqNvPwA_z1vIVWQI2vULWyUNfpZ4V6hBTaPiH67JccX8J-x8k4mreDSnLN_LUmqgXcPtDTTT)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQETSBmxgH9qik29gFtmYQkJY66kKwFdJNTinT3bmhnOJIr_uVSHxFEvGHU5DE4xKzjyDakRC7QZYuBq3H1TmdX7_rIQ5i3TagyI8vosN9fX3MrgOs-6VPVK)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEaOowjMea__3xaHzQZF5KWd-bL8dEScWtbu7KY-oWaaiUhkMnWMcwNMer0G5fDYHPeaRuWCsk7k-2dhyVEpT1gDmUDUBEEsFe9O8eGmrzEhB2V876w)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEd1t0U2bme-r7dKjI0yXUy_1do6IxAVxyeL8vOGyLXl2eqxfAGyEc09SGI3xHX-ZjYY2B7h1MdFQyPoAoDPSn6WotUh8YlYi2AZrAy4TkoYDtcsJpKHo9J)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFw3mIRBgqX4NIa1KYXyb4JzaLBFqv_ZEjHKI5sxKu9u2TkrIjV70RymNABJ-jDsPItDweSTn47S1ebleK9SvqpY3MahLIxdXZhXvz6nJlwZfvzweTw5FU1DklaFCPOvZaq_ZE1vlGQgFxe9i7CcpLdnObmX7nN-SyIauNzQzUe4kvrRdR4oqH1g_g_r404zm22EQmK786IYq0D_4sc08vgbdZzrR0sitOBVzcXHyBVpycE3rWfQ-sj8EmurLbvuf9WFA4PupmsAQYzxK0ITlITs3PDZORxM9hep1XPj7YvFd4ipBViYeYLsQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnz3jjpeHflYNGkP-nj5_axXMEYCcyxtdfqD_ioQ4BgqDZbUYIYyQXq4c7Qx8YpPsqTNvrx8pJfQyFnBCwhv-6nYBmmpBHmsi26JceyLCoPbNSqUQHQJAq_Qvcqipq5V3dGqF8HNbqLQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWkNRbOHcvf9zpVq3xlga1yjb_cy7ux1WmH4XmtXsbr319sHkLSPOFS4oARrgLS8kuyR5B2T9_mu-4TXl5mrNceqMqYBWRMOFqb-d9t5noAec7m8tJBav-Qf4rS48M1mQ7YUWgnD3knne8Lyg=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4wN02e7uLYMlg8IiPUt91FWwDILXdOvvZqqAt0iDGG5Lq7DLOyWD0Dzu1pOWAxdQzXy61CDGQ9uEn2Av7qnG8NMvDJmSngj-ySnmRl8fukumW4EtJkzym1DpxGwX_LLYrhXpUrmakXg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFP5FShOhnYfI1wQvVxmp-y7qyV00yHq_4rW0ocdrBF6HTkeKKtSldYzFiDOHu8dTJ7bQFOE5vlqpzLQTFfo3M4vT5VlZl7rHQNjOFa0H0WRx6vbo7SPSOm4Crcztn75LaX1xUnkPolFTS_Wula)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiInOWzlppKtdsB_KPSDbXzNL3sFLhQCDBBpOHPBwxreYch-Mq3l25g0QJG4eW8WaQukA-FKRL0Nns-m6bGgYt3ORgPGVvvAClqxT8UJ0ldFBMySliO_PL6ZpocIOobzrgI99qXC4nylEz8KWbPQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG2iYKC0a5zP2YTji3mlUMTNyhSGHsTeUWkOcOkEfNhhxs5PwYy10bZtRRpkJ8XHqW5XHhsz2PwvKWOydCLZJVpYxMq963YHzz0XKh4MB8d34SlHrvEy7R9RL26e6WYzHN1TeycNESY-lCtgsQwabBIMrv5wdYvRP-1MJpHogIe0st8jdKTKw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjyldRKvyxX0m6zqEnHDDKOmBcaV0EvOV2bce8oz4QkTcPF-jShDhhkPLq6gLvizkA2koe46jB_CiO_BB9eG3AOGI1BTRPA7FxMP3arIwCbfclsEqxn9UWcJ9zM-S_Nnw9Gqoe3KRQJ-riOg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5M3HNMhSdWGTEdhFbMoqe6kcm9bThphM292UcozAnN3fHkoElYFB7avZYIIdF4uHz3GQ4xqrdF5oyWXaQTLGv2OYTrDDRe_aKwgZHLyNoadjkf_so)
- [olexandrisayev.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHg2KxOWcUcml8sZeVVXBHU7-438iQyiheAeg0HCj0zHtwJEQg4Ubinu2v6z6fNjSjI5lyVMBBz5wbCA33Hd5jDBhvHV4tg50zcNkvE2VjMidbUwVQQgFCXkJLNQ09wefRiRdhGHWhpDtk=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBStAMvMm7D63kfudr4t4GibltxBYez9dLUndl4sR7On1WFwn-RXfo3op6AE0gumZ9EX4ytyA3yBWvoLgdHqpW-FRBVcO7c8zcCqvyDlpNsRd1KeRslu72GE0w_nRqExD1T9Q6PBgz7fAf6BLhnoRC8MzuCCXkS3HQZbBWDjTw5EsSlqn_RfRtRJZwWDIUGt7MzVI8M8PT)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHbqXB6BF-H8ITFiuiZ-i17cB8fAXO235jJGkXndk4jF8-CnISAJyaq2eiEQyLzYyV4ZYd5qWPAoNtu_-0nc3PySLlGsIHqhzXabf6GoVSO7_27F5x55YvVzx7oJ_dghVAGmZ4GIUFmBQXrKWZp285qO5zzdyuZuvS1POwVEgqqoggOU03dFL3w7noRd1mf2yGz8DlEPqj6)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcuChLrqhTk0pWC-ybCVAkmfpDb7owI2YhrfTSykPpHeuv5j4kLQlKR9fyLO8PPcjEEKUwZeTU7Cc3pmcx0jLZ6xmeb3mK6pxdKzPh-0aqcE-kpDrEOsgtcmnD2jDFjpNoNSS74yIKfoNUgRP5DAs-GQuKYgykbkZEbdkohEyY1jAg6xXmwRu9zw3n_TZsPdCf7DIgBPDh)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVoRJGwYYoyPkIBkaPwvb37jhL1naRsJ0EwronRyhlZE7sjux_Adf1pf-aBr6yBt7COGmPMYFsjqaISrqCHhoxd6CYfT8zPGKJLg1LglShv-Rxpi5vdzHJxrWn)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFzprn0oXxBX48n5xQPxiChf6pRRu4irIdqAGREvavtv9r_BqtFDI075c9fsSa3Zc0e32EducW1gz_xVvb2AP1GwvtDVUTUr4RNER42G58LxRitDwbumJ5iVd_6KOkaha2dlEJgfJXGYZqAQWgk15XfNRC4PhOFvCogPxH_af0p1eHTaGhIkuENxNSHl-A5KInJmxBysYgfl3iNVjTytg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFqc_5MmfdeNlIrnhZ1n49FIjtAaMeK7ZgiNCeppOt1zjHMEU1pYEdOQn1iXBOfXf1HbSqHZabx-mss5p9SKvlATGMm7n2MJx7xu14kD56y2NlrhwMoMpI9)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGzqDbfrywtW9K-JeYdVtUpcO4x-cqo3DfL1qnvcMqX-9Y2dyRJyqwnnji5dVUgUjghVqyyA6BdTLlcg0tLVPlN6QaGsI-XFtWtcpx7_tNjeA0nTp6RtiLpXQ==)
- [lovingscience.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFD3d6d9MCq6grXRLaMaUlIO0JsE0qvXnp-o62KQvO4J4h9p7CjQgQcZ3sTyVqhyGyYQwlasyNvtaaahTrj3wL2Ds4P-YFFjlmKS4yk1O2CZXE6y2q10l4ALz6Xvqs8DZaL53dn_k8rkWu504TUig_A8ka3tPkm4cza8TUa94YwTX-CVQ==)
- [aitomistic.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzAlHP49Gl-UMabv2MIqiKOFNhPwqv9ctIJrWsSvQqHesbjA2MHVe2vOlDeuiRgw46MBiEVvJIH-W3TKQT0bODfG44SLzy5-FQSlYS84NLuv_nLh2GIgsAqhDgj19Zzm9ZTnZ-1ivtQjs=)
- [https://pureportal.strath.ac.uk/en/publications/application-of-neural-network-potentials-to-modelling-transition-](https://pureportal.strath.ac.uk/en/publications/application-of-neural-network-potentials-to-modelling-transition-)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC12442704/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12442704/)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC12808639/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12808639/)
- [https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2024-8w526](https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2024-8w526)
