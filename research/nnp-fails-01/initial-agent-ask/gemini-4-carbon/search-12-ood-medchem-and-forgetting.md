# Gemini (gemini-4-carbon): search 12, Out-of-Distribution Medicinal Chemistry and Catastrophic Forgetting

*Gemini (gemini-4-carbon)'s literature search for area 12 of 13 of [its brainstorm](brainstorm.md), "Out-of-Distribution Medicinal Chemistry and Catastrophic Forgetting" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 10 min 57 s (15292 input and 27050 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched journal articles, arXiv and ChemRxiv preprints, machine-learning conference proceedings (ICML and NeurIPS), model/dataset limitations sections, and technical benchmark reports from 2020 through late 2026 across four themes: medicinal-chemistry element and functional-group coverage gaps, structural and scaffold out-of-distribution (OOD) shifts in drug-like chemical space, catastrophic forgetting during bespoke or domain-specific fine-tuning, and ensemble uncertainty quantification (UQ) miscalibration on unseen chemistry. Catastrophic forgetting in foundation potentials, overconfident or non-monotonic UQ on OOD structures, element-exclusion bottlenecks in earlier organic potentials, and broader distribution shifts (graph connectivity, molecular size, high-strain conformers, and macrocyclic peptides) are well documented with quantitative 2022–2026 benchmarks. By contrast, stratified zero-shot failure analyses on specific modern medicinal-chemistry bioisosteres (anionic tetrahedral boronates, $-\text{SF}_5$, sulfoximines, bicyclopentanes), $\text{Pt/Ru/Au}$ metallodrug adducts, and PROTAC or molecular-glue ternary-complex interfaces are virtually absent from the literature.

## Underrepresented Medicinal Chemistry Elements, Valence States, and Coverage Gaps

- **Extending the Applicability of the ANI Deep Learning Molecular Potential to Sulfur and Halogens** — Christian Devereux, Justin S. Smith, Kate K. Huddleston, et al. (2020), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.0c00121`; ChemRxiv: `chemrxiv-11819268` (posted Feb 7, 2020); URL: https://doi.org/10.1021/acs.jctc.0c00121
  - **Claim:** Earlier organic NNPs (`ANI-1x`/`ANI-1ccx`) failed outright on any molecule outside $\{\text{H, C, N, O}\}$, and while `ANI-2x` expands coverage to seven elements ($\text{H, C, N, O, F, S, Cl}$, covering ~90% of neutral drug-like molecules), it still cannot evaluate compounds containing $\text{B, Si, P, Br, I}$, metals, or non-zero net charges.
  - **What was tested:** `ANI-2x` trained on 4.6 million conformers of 13k isomers drawn from GDB-11, ChEMBL, and S66x8 against $\omega\text{B97X/6-31G(d)}$ DFT reference calculations and drug-molecule MD trajectories.
  - **Relevance to us:** Gas-phase and hybrid ML/MM simulations of organic and drug-like ChEMBL molecules; explains why ~10% of neutral drug space and all brominated, iodinated, phosphorylated, boron-containing, or ionized ligands fail immediately at model input.
  - **Proposed fix:** Active-learning dataset expansion to add $\text{F, Cl, S}$ and torsion refinement (`ANI-2x`), partially mitigating the 4-element bottleneck.
  - **Citation certainty:** checked.

- **Enhancing Protein–Ligand Binding Affinity Predictions Using Neural Network Potentials** — Francesc Sabanés Zariquiey, Raimondas Galvelis, Emilio Gallicchio, et al. (2024), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.3c02031`; arXiv: `2401.16062`; URL: https://doi.org/10.1021/acs.jcim.3c02031
  - **Claim:** Deploying `ANI-2x` in hybrid NNP/MM alchemical relative binding free energy (RBFE) workflows improves accuracy over `GAFF2` on supported neutral series, but `ANI-2x`'s lack of support for elements such as $\text{Br, I, P, B}$ and charged ligand states restricts chemical-space coverage and forces exclusion of unsupported pharmaceutical series (such as phosphorus-containing `CDK2` or brominated ligands in community benchmarks).
  - **What was tested:** `ANI-2x`/MM with the Alchemical Transfer Method against `GAFF2` and experimental binding affinities across benchmark protein–ligand targets.
  - **Relevance to us:** Solution-phase and protein-pocket biomolecular/drug-discovery binding free energy calculations.
  - **Proposed fix:** None within `ANI-2x`; points to broader-element charge-aware potentials as necessary for full pharmaceutical RBFE coverage.
  - **Citation certainty:** checked.

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099`; arXiv: `2312.15211`; URL: https://doi.org/10.1021/jacs.4c07099
  - **Claim:** Mixed evidence (partial fix with explicit scope boundary): `MACE-OFF23` resolves `ANI-2x`'s heavy-halogen and phosphorus blind spots by parameterizing 10 organic elements ($\text{H, C, N, O, F, P, S, Cl, Br, I}$) with torsion barrier errors around $0.25\text{ kcal/mol}$ for medium/large models, *"capable of accurately describing intra- and intermolecular interactions of neutral, closed-shell systems"*. However, `MACE-OFF23` omits medicinal-chemistry metalloids ($\text{B, Si}$), all metals, and all charged/open-shell states because `SPICE` v1 excluded $\text{B}$ and $\text{Si}$ due to their scarcity (<2,000 molecules each) in PubChem.
  - **What was tested:** `MACE-OFF23(S/M/L)` and `MACE-OFF24(M)` against `ANI-2x`, `AIMNet2`, `GFN2-xTB`, and $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$ DFT and experiment across drug-like torsions, organic liquids, molecular crystals, peptides, and a solvated protein.
  - **Relevance to us:** Gas, liquid, and solid phases of organic, drug-like, and biomolecular systems.
  - **Proposed fix:** `MACE-OFF24(M)` incorporates `SPICE` v2 updates (which added $\text{B}$ and $\text{Si}$ plus 194,000 amino-acid–ligand dimers and solvated PubChem molecules), while `Egret-1e` (Mann et al., `arXiv:2504.20955`) adds `VectorQM24` to cover silicon.
  - **Citation certainty:** checked.

- **Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data** — Sawyer VanZanten and Corin C. Wagen (2025), *ChemRxiv* (and accompanying Rowan Scientific benchmark report).
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-3stpx`; URL: https://doi.org/10.26434/chemrxiv-2025-3stpx
  - **Claim:** Even when elements and variable charge/spin inputs are nominally supported by `OMol25`-trained foundation models, OOD redox and valence states trigger severe outliers: *"However, these models do not explicitly consider charge- or spin-based physics, potentially impacting the accuracy of their predictions"*. In testing, `UMA-M` and `eSEN-S` suffered extreme outliers yielding RMSEs above $1\text{ V}$ ($>23\text{ kcal/mol}$) on main-group reduction potentials, performing noticeably worse than low-cost `B97-3c` DFT across main-group and organometallic redox sets.
  - **What was tested:** `UMA-S`, `UMA-M`, and `eSEN-S` (trained on `OMol25`) against `GFN2-xTB`, `B97-3c`, and experimental reduction-potential (`OROP`, `OMROP`) and electron-affinity datasets.
  - **Relevance to us:** Solution- and gas-phase redox-active main-group organic molecules and organometallic complexes relevant to covalent/redox drugs and photoredox medicinal chemistry.
  - **Proposed fix:** None inside the pretrained NNPs; recommends validating optimized structures for fragmentation/outlier potentials or refining with hybrid/composite DFT.
  - **Citation certainty:** checked.

- **AIMNet2: a neural network potential to meet your neutral, charged, organic, and elemental-organic needs** — Dylan M. Anstine, Roman Zubatyuk, and Olexandr Isayev (2025), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d4sc08572h`; ChemRxiv: `chemrxiv-2023-296ch`; URL: https://doi.org/10.1039/d4sc08572h
  - **Claim:** Counter-evidence for main-group medicinal-chemistry element gaps: `AIMNet2` covers 14 non-metallic elements ($\text{H, B, C, N, O, F, Si, P, S, Cl, As, Se, Br, I}$) across neutral and charged states using 20 million hybrid DFT calculations, achieving *"generalizability that reaches from simple organics to diverse molecules with 'exotic' element-organic bonding"* (including fringe geometries like selenium-doped boron clusters and 6-coordinate $\text{Cl}^-$) and 3–5× lower torsion errors than `ANI-2x`. Its remaining scope failures are transition metals, open-shell radicals (addressed separately in `AIMNet2-NSE`), and explicit condensed-phase solvation.
  - **What was tested:** `AIMNet2` ($\omega\text{B97M-D3}$ and $\text{B97-3c}$ variants) against `ANI-2x`, `GFN2-xTB`, `OrbNet Denali`, and reference DFT on `TorsionNet500`, `GMTKN55`, conformer searches, and crystal/macromolecular optimizations.
  - **Relevance to us:** Gas-phase organic and drug-like chemistry spanning boron, silicon, selenium, phosphorus, sulfur, and all four halogens.
  - **Proposed fix:** Combines message-passing short-range neural descriptors with explicit Coulomb and dispersion terms trained across 20M neutral and charged elemental-organic structures.
  - **Citation certainty:** checked.

- **The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models** — Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2505.08762`; arXiv: `2505.08762`; URL: https://arxiv.org/abs/2505.08762
  - **Claim:** Mixed evidence (major coverage expansion with documented OOD blind spots): `OMol25` expands molecular DFT training data ($\omega\text{B97M-V/def2-TZVPD}$) to >100 million calculations (~83M unique systems up to 350 atoms) across 83 elements including $\text{B, Si, Se}$, heavy halogens, and $d$-block metals. However, its limitations analysis explicitly warns that *"the coverage of certain classes of materials such as lanthanides complexes, multimetallic structures, and solvated protonated organic molecules and metal complexes are relatively limited,"* and omits elements past bismuth, intermediate-spin metal complexes, and polymer structures.
  - **What was tested:** Baseline `eSEN` (and downstream `UMA`) models evaluated on `OOD-Comp` (staged OOD core and OOD functional-group combinations) and `OOD PDB-TM` (protein-databank transition-metal pockets), ligand strain, and pocket–ligand interaction benchmarks.
  - **Relevance to us:** Gas-phase and microsolvated clusters of drug-like molecules, metalloproteins, electrolytes, and biomolecular fragments.
  - **Proposed fix:** Massive multi-domain active and combinatorial sampling across 83 elements, variable charges, and spin multiplicities.
  - **Citation certainty:** checked.

- **SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table** — Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.06237`; arXiv: `2611.06237`; URL: https://arxiv.org/abs/2611.06237
  - **Claim:** Mixed evidence (periodic-table coverage with explicit chemical-space caveat): `SO3LR Tauri` trains across 148 million structures spanning 85 elements (`OMol25`, `ANI-1xBB`, `ANI-2x`, `OrbNet-Denali`, `GEOM-ORCA6`, and water clusters) to simulate neutral and charged protein–ligand complexes, metal-containing biomolecules, and organic solvents without system-specific fitting. Nevertheless, the authors state plainly in the abstract: *"Much work remains to be done: achieving predictive accuracy for static and dynamic liquid properties, reaction barriers, coverage of chemical and conformational space, and the sampling and inference speed needed to describe biomolecular processes"*.
  - **What was tested:** `SO3LR Tauri` (three model sizes) against coupled-cluster (`JSCH-2005`, charged protein–ligand interactions) and experimental liquid densities, amino-acid $\text{p}K_a$s, and biomolecular MD.
  - **Relevance to us:** Gas- and liquid-phase organic solvents, drug–protein complexes, glycoproteins, and metallobiomolecules.
  - **Proposed fix:** Couples `SO3krates` equivariant message passing with pair-specific short-range repulsion, environment-dependent dispersion, and explicit charge-equilibration electrostatics over 85 elements.
  - **Citation certainty:** checked.

## Distribution Shifts in Drug-Like Scaffolds, Macrocycles, and Strained Conformers

- **Understanding and mitigating distribution shifts for universal machine learning interatomic potentials** — Tobias Kreiman and Aditi S. Krishnapriyan (2026), *Digital Discovery* (preprint titled *Understanding and Mitigating Distribution Shifts For Machine Learning Force Fields*).
  - **Identifiers:** DOI: `10.1039/D5DD00260E`; arXiv: `2503.08674`; URL: https://doi.org/10.1039/D5DD00260E
  - **Claim:** Foundation MLIPs overfit to training-set graph connectivity, molecular size, elemental ratios (such as carbon-atom fraction), and force-norm distributions, suffering 2–10× larger force MAEs under distribution shifts. Specifically, on unseen drug-like molecules, *"Despite its scale, MACE-OFF performs worse by an order of magnitude on out-of-distribution systems"*, while `JMP` and `OMol25`-trained `eSEN` also degrade predictably under force-norm, connectivity, atomic-feature, and high-charge/spin shifts.
  - **What was tested:** `MACE-OFF` on 10,000 unseen organic/drug-like molecules from `SPICEv2`, `JMP` on `ANI-1x`, `eSEN` on `OMol25`, `GemNet-T` on `MD17`/`MD22`, and `MACE`/`EquiformerV2` on `OMat24`/`OC20` against reference DFT.
  - **Relevance to us:** Gas-phase drug-like molecules and biomolecules (`SPICEv2`, `OMol25`, `MD17`/`MD22`); identifies a structural OOD failure mode beyond missing elements—unusual ring/cage connectivity, molecular size, or heteroatom-to-carbon ratio degrades forces by up to 10×.
  - **Proposed fix:** Two label-free test-time refinement methods: spectral-graph test-time radius refinement (adjusting test-graph cutoff edges to match training connectivity spectra) and test-time training (TTT) using gradient steps on a cheap physical prior.
  - **Citation certainty:** checked.

- **Enerzyme: An Efficient Reactive Neural Network Potential Training Framework for Enzyme Cluster Models with Application to Methyltransferases** — Weiliang Luo and Heather J. Kulik (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01330`; URL: https://doi.org/10.1021/acs.jctc.6c01330
  - **Claim:** Reactive NNPs trained across enzyme–substrate cluster complexes specialize to the specific medicinal-chemistry functional groups present in their training ligands—such as a boronic acid (`4XUD`), pyridone (`4XUE`), and chloro/nitro/oxadiazole motifs (`7XJB`)—and fail to generalize zero-shot to a structurally distinct OOD pyranone-like substrate scaffold (`2ZVJ`) with a lower barrier and more exergonic reaction energy.
  - **What was tested:** Reactive NNPs within the `Enerzyme` framework across five methyltransferase enzyme–ligand cluster models (`4XUD`, `4XUE`, `7XJB`, `2ZVJ`, etc.) against reference QM cluster DFT barriers and reaction energies.
  - **Relevance to us:** Active-site biomolecular/enzymatic reactions of drug-like small-molecule substrates containing medicinal-chemistry motifs (boronic acids, oxadiazoles, pyridones).
  - **Proposed fix:** Targeted active-learning data curation and framework design (`Enerzyme`) covering the specific scaffold and energetic regime of interest.
  - **Citation certainty:** checked.

- **Extending AIMNet2 to Macrocyclic Peptides through Data-Efficient Continual Training** — Runtian Gao, Roman Zubatyuk, and Olexandr Isayev (2026), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.6c06253`; ChemRxiv: `chemrxiv.15002334`; URL: https://doi.org/10.1021/acs.jpca.6c06253
  - **Claim:** Mixed evidence (documents beyond-Rule-of-5 OOD gap and resolves it without forgetting): macrocyclic peptides were completely absent from `AIMNet2`'s ~20M training corpus, leaving baseline `AIMNet2` less accurate than `MACE-OFF23(M)` and `MACE-OFF23(L)` on macrocyclic conformer energetics despite outperforming `MACE-OFF23(S)` at 3–63× lower GPU memory. Continual co-training on just 24,709 `CREMP` macrocyclic conformers ($<0.13\%$ of the combined ~21M training corpus) yields `AIMNet2-macro`, which *"reduces conformational energy RMSE by 25 to 27% and DFT force RMSE by 20% (25% on backbone atoms)"* on unseen `CREMP` sequences while fully retaining non-macrocyclic drug-like accuracy on `CONFORGE`.
  - **What was tested:** `AIMNet2`, `AIMNet2-macro`, `MACE-OFF23(S/M/L)`, `ANI-2x`, and 15 DFT functionals on `MPCONF196` (natural-product-like macrocycles vs. CCSD(T)/CBS and DLPNO-CCSD(T)), `CREMP` sequence-disjoint holdouts, cyclosporine A MD, and `CONFORGE` drug-like conformers.
  - **Relevance to us:** Gas- and solution-relevant conformational landscapes of drug-like small molecules and beyond-Rule-of-5 macrocyclic peptide therapeutics.
  - **Proposed fix:** Data-efficient continual co-training mixing $<0.13\%$ new domain conformers (`CREMP`) plus `SPICE` noncovalent clusters uniformly with the original ~20M `AIMNet2` dataset.
  - **Citation certainty:** checked.

- **Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers** — Rebecca R. Brew, Ian A. Nelson, Meruyert Binayeva, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00015`; URL: https://doi.org/10.1021/acs.jctc.5c00015
  - **Claim:** Mixed evidence: equilibrium conformer benchmarks hide severe OOD degradation when drug molecules visit high-energy distorted bond lengths, angles, and dihedrals (average relative energy $103\text{ kcal/mol}$). On `Wiggle150`, older organic potentials such as `ANI-2x` degrade substantially (performing worse than semiempirical methods), whereas *"the results highlight multiple methods along the speed-accuracy Pareto frontier and identify AIMNet2 as particularly robust among the NNPs surveyed"* (later matched or surpassed by `Egret-1`, `OrbMol`, and `UMA`).
  - **What was tested:** `ANI-2x`, `AIMNet2`, classical force fields, semiempirical `GFN2-xTB`, and DFT functionals on 150 metadynamics-sampled strained conformers of three drugs (adenosine, benzylpenicillin, and efavirenz) against `DLPNO-CCSD(T)/CBS` references.
  - **Relevance to us:** Gas-phase non-equilibrium conformers of marketed pharmaceuticals (nucleoside, $\beta$-lactam, and fluorinated cyclopropylalkynyl drugs) encountered during high-temperature MD or reaction exploration.
  - **Proposed fix:** Introduces the `Wiggle150` non-equilibrium stress benchmark to validate off-equilibrium robustness before MD deployment.
  - **Citation certainty:** checked.

- **AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules** — Stephen E. Farr, Stefan Doerr, Alireza Moradzadeh, et al. (2026), *arXiv* (and accompanying Acellera `AceFF-2-OMOL` technical benchmark report).
  - **Identifiers:** DOI: `10.48550/arXiv.2601.00581`; arXiv: `2601.00581`; URL: https://arxiv.org/abs/2601.00581
  - **Claim:** Mixed evidence: `AceFF` explicitly supports essential medicinal-chemistry elements (including $\text{B}$ and halogens) and generalizes from $\le 30$-atom training molecules to larger Schrödinger RBFE drug ligands. However, on `PLA15` (15 protein–ligand active-site complexes of 283–584 atoms, larger than `OMol25` training structures), size-OOD extrapolation causes `OMol25` foundation models (`UMA`, `OrbMol`, and `eSEN`) to systematically overbind protein–ligand interaction energies by median errors of $-6\%$ to $-10\%$, compared to $+0.5\%$ for `AceFF-2-OMOL` with explicit Coulomb electrostatics.
  - **What was tested:** `AceFF` / `AceFF-2-OMOL` (`TensorNet2` architecture), `UMA`, `OrbMol`, `eSEN`, `AIMNet2`, and `ANI-2x` on Schrödinger drug-like ligands, `Wiggle150`, `SPICE`, and `PLA15` protein–ligand complexes.
  - **Relevance to us:** Gas-phase conformers and hybrid MLIP/MM protein–ligand active-site energetics in small-molecule drug discovery.
  - **Proposed fix:** Domain-focused training on drug-like chemical space combined with an explicit Coulomb term in `TensorNet2` (`AceFF-2-OMOL`) to prevent size-extrapolation overbinding.
  - **Citation certainty:** checked.

## Catastrophic Forgetting and Pretraining-Bias Traps During Fine-Tuning

- **Lifelong Machine Learning Potentials** — Marco Eckhoff and Markus Reiher (2023), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.3c00279`; arXiv: `2303.05911`; URL: https://doi.org/10.1021/acs.jctc.3c00279
  - **Claim:** Early foundational formulation of catastrophic forgetting and fixed-element-descriptor limits in molecular potentials: *"In recent years, a vast number of MLPs have been trained from scratch because learning additional data typically requires retraining on all data to not forget previously acquired knowledge. Additionally, most common structural descriptors of MLPs cannot represent efficiently a large number of different chemical elements"*.
  - **What was tested:** High-dimensional neural network potentials (`lMLP`) trained sequentially on streaming quantum-chemical molecular structures vs. full retraining from scratch.
  - **Relevance to us:** Gas-phase and QM/MM molecular and reactive systems across diverse periodic-table elements.
  - **Proposed fix:** Element-embracing atom-centered symmetry functions (`eeACSFs`) for arbitrary element extensibility, paired with the Continual Resilient (`CoRe`) optimizer, data rehearsal, and parameter regularization.
  - **Citation certainty:** checked.

- **Lifelong Machine Learning Potentials for Chemical Reaction Network Explorations** — Marco Eckhoff and Markus Reiher (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01127`; arXiv: `2504.11933`; URL: https://doi.org/10.1021/acs.jctc.5c01127
  - **Claim:** Demonstrates on autonomous chemical reaction network explorations that continuing NNP optimization solely on newly encountered reaction intermediates and transition states wipes out accuracy on earlier reaction channels: *"If the training of the previous model was continued only on the added data, so-called catastrophic forgetting would occur, i.e., the previous knowledge vanishes due to the optimization of the model parameters only on new data"*.
  - **What was tested:** Lifelong machine learning potentials (`lMLP` v2.0) under continual learning vs. iterative from-scratch retraining across multi-step chemical reaction networks against DFT reference data.
  - **Relevance to us:** Gas-phase organic chemical reaction network exploration and automated mechanism discovery.
  - **Proposed fix:** Continual learning with lifelong adaptive data selection, rehearsal of essential prior configurations, and `CoRe` weight regularization.
  - **Citation certainty:** checked.

- **Efficient Training of Neural Network Potentials for Chemical and Enzymatic Reactions by Continual Learning** — Yao-Kun Lei, Kiyoshi Yagi, and Yuji Sugita (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01393`; URL: https://doi.org/10.1021/acs.jctc.4c01393
  - **Claim:** During active-learning enhanced sampling of chemical and enzymatic reactions, new configurations arrive sequentially from shifting basins; naive sequential updates induce catastrophic forgetting—*"new knowledge acquisition leads to a significant decline in performance on previously learned tasks"*—forcing prohibitively expensive retraining from scratch at every active-learning cycle.
  - **What was tested:** Equivariant/multiscale NNPs across sequential active-learning trajectories of solution-phase chemical and QM/MM enzymatic reactions against QM/DFT reference calculations.
  - **Relevance to us:** Condensed-phase solution and biomolecular enzymatic reaction free-energy simulations directly relevant to covalent drug and enzyme catalysis modeling.
  - **Proposed fix:** Continual/incremental learning protocol that updates the NNP across dynamically arriving reaction states without full historical retraining.
  - **Citation certainty:** checked.

- **An efficient forgetting-aware fine-tuning framework for pretrained universal machine-learning interatomic potentials** — Jisu Kim, Jiho Lee, Sangmin Oh, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2506.15223`; arXiv: `2506.15223`; URL: https://arxiv.org/abs/2506.15223
  - **Claim:** Naive ("vanilla") gradient-descent fine-tuning of a pretrained universal equivariant MLIP (`SevenNet-0`) on a specific target chemistry *"often induces catastrophic forgetting, undermining the generalizability that is a key advantage of pretrained MLIPs"*, while Experience Replay or Elastic Weight Consolidation (EWC) applied individually exhibit trade-offs between retention and computational cost.
  - **What was tested:** `SevenNet-0` (based on `NequIP`) fine-tuned via vanilla SGD, Experience Replay, EWC, and `reEWC` on $\text{Li}_6\text{PS}_5\text{Cl}$ against AIMD DFT, then tested for forgetting and transfer across 45 argyrodite and 9 non-argyrodite sulfide, oxide, nitride, and halide systems.
  - **Relevance to us:** Solid-state inorganic electrolyte testbed, included because the failure mechanism—shared equivariant message-passing weights overwriting broad chemical representations during small-dataset fine-tuning—applies identically when fine-tuning organic/biomolecular MPNNs on bespoke ligand series.
  - **Proposed fix:** `reEWC`, combining Experience Replay with Fisher-information Elastic Weight Consolidation.
  - **Citation certainty:** checked.

- **ELoRA: Low-Rank Adaptation for Equivariant GNNs** — Chen Wang, Siyu Hu, Guangming Tan, and Weile Jia (2025), *Proceedings of the 42nd International Conference on Machine Learning (ICML)*.
  - **Identifiers:** URL: https://proceedings.mlr.press/v267/wang25al.html
  - **Claim:** Full-parameter fine-tuning of pretrained equivariant potentials on small downstream datasets risks overfitting and catastrophic forgetting of pretrained representations, while applying standard NLP/vision LoRA adapters to $\text{SO}(3)$ tensor products *"will inevitably break equivariance—a critical property"* for interatomic forces.
  - **What was tested:** Full fine-tuning, from-scratch training, and `ELoRA` across `MACE` (including `MACE-OFF23` medium for organics and `MACE-MP`), `NequIP`, `Allegro`, and `DPA-2` on organic and 10 inorganic DFT datasets.
  - **Relevance to us:** Directly includes `MACE-OFF23` organic fine-tuning as well as general $\text{SO}(3)$-equivariant force-field architectures used throughout drug discovery.
  - **Proposed fix:** `ELoRA`, a path-dependent low-rank adaptation of $\text{SO}(3)$ Clebsch–Gordan tensor-product weights that freezes base weights and preserves exact rotational equivariance.
  - **Citation certainty:** checked.

- **Adapting UMA to spin-polarized AQCat25 without catastrophic forgetting with task-gated LoRA** — Dejan Azul Ultamar (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15010987/v1`; URL: https://doi.org/10.26434/chemrxiv.15010987/v1
  - **Claim:** Quantifies catastrophic forgetting on the multi-domain `UMA` foundation model (`UMA-S-1.2`): naive full-parameter fine-tuning on a new higher-fidelity spin-polarized dataset (`AQCat25`) *"raised the OC20 error tenfold"*, destroying prior domain performance.
  - **What was tested:** `UMA-S-1.2` under full fine-tuning vs. task-gated LoRA (`0.065%` of parameters) evaluated on `AQCat25` DFT labels and regression-tested across all seven original `UMA` validation suites, explicitly including `OMol25` (molecules) and `OMC25` (organic molecular crystals).
  - **Relevance to us:** Directly tests `UMA`, one of our core `OMol25`/`OMC25` molecular and organic-crystal foundation models, proving that naive full-model fine-tuning catastrophically corrupts prior tasks unless adapters are isolated.
  - **Proposed fix:** Task-gated LoRA adapters (`0.065%` parameter overhead), which cut unseen target force MAE from $0.091$ to $0.031\text{ eV/Å}$ while keeping `OMol25`, `OMC25`, and all five other original `UMA` tasks numerically unchanged.
  - **Citation certainty:** checked.

- **Fine-tuning MLIP foundation models: strategies for accuracy and transferability** — Tamás Lajos Tompa, Eszter Varga-Umbrich, Ilyes Batatia, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2606.12704`; arXiv: `2606.12704`; URL: https://arxiv.org/abs/2606.12704
  - **Claim:** Crucial mixed/counter-evidence benchmark: *"We find that foundation model quality, correct E0 initialisation, and well-chosen hyperparameters are prerequisites whose impact routinely exceeds that of the fine-tuning strategy itself"*. Once isolated-atom reference energies ($E_0$) are properly reestimated, naive full-parameter fine-tuning actually converges best for narrow single-system tasks without collapsing; **however**, naive fine-tuning, layer freezing, and standalone LoRA still lose out-of-distribution robustness and develop short-range PES holes, whereas *"multihead replay -- with either original or pseudolabelled data -- is the only approach tested that consistently preserves out-of-distribution robustness, maintaining both pretraining-distribution accuracy for broader deployment and many-body short-range repulsion"*.
  - **What was tested:** Seven fine-tuning protocols (naive, two layer-freezing schemes, equivariant LoRA, multihead replay, pseudolabeled replay, and replay+LoRA) across three generations of `MACE` foundation models (including `MACE-MP`, `MACE-OFF`, and `MACE-MH-1`) on five benchmarks: `SPICE` biomolecules, $\text{S}_\text{N}2$ organic reactions, aqueous $\text{NaCl}$, ice polymorphs, and lithium electrolytes.
  - **Relevance to us:** Directly tests gas-, liquid-, and solid-phase biomolecular (`SPICE`), reactive organic ($\text{S}_\text{N}2$), and aqueous electrolyte ($\text{NaCl}$) fine-tuning.
  - **Proposed fix:** Model-aware $E_0$ reestimation combined with multihead replay or pseudolabeled replay (which removes the need to download massive original pretraining corpora) implemented in `MACE` v0.3.15+.
  - **Citation certainty:** checked.

- **Bias in Universal Machine-Learned Interatomic Potentials and Its Effects on Fine-Tuning** — Nicolas H. Wong and Julia H. Yang (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00425`; arXiv: `2603.10159`; URL: https://doi.org/10.1021/acs.jctc.6c00425
  - **Claim:** Identifies a distinct fine-tuning failure mechanism—**pretraining sampling bias**: when practitioners generate fine-tuning configurations by running parallel MD trajectories with the zero-shot foundation model ("naive fine-tuning"), systematic biases in the pretrained PES trap trajectories in an artificially narrow subspace: *"Our results find that naive fine-tuning generates constrained data sets that fail to represent MD simulations, and thus downstream fine-tuned models fail during extrapolation"*.
  - **What was tested:** Universal MLIPs fine-tuned on DFT-relabeled frames from parallel zero-shot MD vs. single-trajectory periodic/iterative MD fine-tuning, analyzed via principal component space and Q-residual epistemic extrapolation metrics.
  - **Relevance to us:** General MD fine-tuning workflow failure applicable to any condensed-phase liquid, Designer Liquid / deep eutectic solvent, or bespoke ligand MD protocol where a pretrained NNP drives initial conformational sampling.
  - **Proposed fix:** Iterative/periodic multi-step fine-tuning along progressing MD trajectories combined with PCA Q-residual monitoring to detect OOD extrapolation.
  - **Citation certainty:** checked.

## Overconfident and Miscalibrated Uncertainty Quantification on OOD Chemistry

- **Quality of uncertainty estimates from neural network potential ensembles** — Leonid Kahle and Federico Zipoli (2022), *Physical Review E*.
  - **Identifiers:** DOI: `10.1103/PhysRevE.105.015311`; arXiv: `2108.05748`; URL: https://doi.org/10.1103/PhysRevE.105.015311
  - **Claim:** Foundational demonstration that committee disagreement in NNP ensembles fails as a calibrated OOD detector: *"Our results indicate that NNP ensembles are often overconfident, underestimating the uncertainty of the model, and require to be calibrated for each system and architecture"*.
  - **What was tested:** Standard NNP ensembles vs. Monte Carlo Bayesian NNPs across four case studies—an atomic dimer, $\text{Al(100)}$ surface, liquid water, and gas-phase benzene—evaluated on OOD validation sets against DFT.
  - **Relevance to us:** Explicitly tests gas-phase organic (benzene) and liquid water systems, establishing why uncalibrated committee variance misses OOD errors in active learning.
  - **Proposed fix:** Per-system/per-architecture scaling calibration or Hamiltonian/Monte Carlo Bayesian posterior sampling.
  - **Citation certainty:** checked.

- **Uncertainty quantification for predictions of atomistic neural networks** — Luis Itza Vazquez-Salazar, Eric D. Boittier, and Markus Meuwly (2022), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d2sc04056e`; URL: https://doi.org/10.1039/d2sc04056e
  - **Claim:** Across organic chemical space, predicted NNP uncertainties (both ensemble variance and Deep Evidential Regression) fail to track true QM energy errors linearly on OOD molecules: *"Training on the QM9 database and evaluating data in the test set within and outside the distribution indicate that error and uncertainty are not linearly related,"* with specific functional groups (such as $-\text{NO}_2$) showing inverted variance-to-error behavior and DER requiring multi-model $\lambda$-recalibration.
  - **What was tested:** `PhysNet` ensembles, `PhysNet-DER` (Deep Evidential Regression), and `ANI-1` comparisons trained on `QM9` and tested on in-distribution and larger OOD organic molecules.
  - **Relevance to us:** Gas-phase drug-like organic functional groups and heterocycles.
  - **Proposed fix:** Post-hoc recalibration curves, though OOD functional-group non-linearity remains a fundamental limitation.
  - **Citation certainty:** checked.

- **Single-model uncertainty quantification in neural network potentials does not consistently outperform model ensembles** — Aik Rui Tan, Shingo Urata, Samuel Goldman, et al. (2023), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-023-01180-8`; arXiv: `2305.01754`; URL: https://doi.org/10.1038/s41524-023-01180-8
  - **Claim:** *"Neural networks (NNs) often assign high confidence to their predictions, even for points far out-of-distribution, making uncertainty quantification (UQ) a challenge"*. Benchmarking inexpensive single-model UQ replacements shows that Mean-Variance Estimation (MVE) fails outside in-domain interpolation and Deep Evidential Regression (DER) underperforms across all regimes, leaving no single-model deterministic UQ method able to consistently match ensembles for OOD generalization and active-learning robustness.
  - **What was tested:** Ensembles vs. MVE, DER, and latent Gaussian Mixture Models (GMM) on `NequIP`/`PaiNN`-style NNPs across `rMD17` organic molecules, ammonia inversion, and bulk silica glass.
  - **Relevance to us:** Gas-phase organic molecular dynamics (`rMD17`) and reactive barrier inversion (`NH3`).
  - **Proposed fix:** Recommends retaining model ensembles or latent-space GMMs for OOD regimes rather than relying on evidential or MVE heads.
  - **Citation certainty:** checked.

- **Outlier-detection for reactive machine learned potential energy surfaces** — Luis Itza Vazquez-Salazar, Silvan Käser, and Markus Meuwly (2025), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-024-01473-6`; arXiv: `2402.17686`; URL: https://doi.org/10.1038/s41524-024-01473-6
  - **Claim:** Mixed evidence: when screening reactive organic PESs for high-error OOD outlier structures, Deep Evidential Regression (DER) fails severely because *"the limitations of the statistical assumptions of DER greatly impact its prediction capabilities"*, whereas NNP ensembles detect ~90% of the top 25 worst outliers (dropping to ~50% when 1,000 outliers are sought).
  - **What was tested:** Ensembles, DER, and GMM on `PhysNet` reactive PESs for organic H-transfer between *syn*-Criegee intermediates and vinyl hydroperoxide against ab initio reference energies.
  - **Relevance to us:** Gas-phase organic reaction pathways and transition-state active learning.
  - **Proposed fix:** Use ensembles or GMMs paired with a rapid geometric structure-based distortion indicator to flag high-error reactive structures.
  - **Citation certainty:** checked.

- **Comparative study of ensemble-based uncertainty quantification methods for neural network interatomic potentials** — Yonatan Kurniawan, Mingjian Wen, Ellad B. Tadmor, and Mark K. Transtrum (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ae9fb4`; arXiv: `2508.06456`; URL: https://doi.org/10.1088/2632-2153/ae9fb4
  - **Claim:** Across all standard ensemble constructions—bootstrap, Monte Carlo dropout, random weight initialization, and training-snapshot ensembles—*"uncertainty estimates can behave counterintuitively in OOD settings, often plateauing or even decreasing as predictive errors grow"*. Consequently, high ensemble agreement (predictive precision) can actively mislead practitioners into trusting severely wrong extrapolative predictions.
  - **What was tested:** Four ensemble UQ methods on symmetry-function NNPs evaluated in-distribution and far OOD (volumetric cold curves and dispersions across carbon allotropes: graphene, graphite, diamond) against DFT.
  - **Relevance to us:** Carbon-allotrope testbed demonstrating a general mathematical pathology of neural-network ensembles—feature-space saturation causing committee variance to collapse or plateau far outside training support, which directly affects OOD conformer/pose screening in organic chemistry.
  - **Proposed fix:** Cautions against using inverse ensemble variance as a stand-alone accuracy proxy in extrapolative simulations; analyzes feature-space distance behavior.
  - **Citation certainty:** checked.

- **Benchmarking the performance of uncertainty quantification methods for neural network-based interatomic potentials** — Nicholas T. Wimer, Juliane Mueller, Sebastien Hamel, and Vincenzo Lordi (2026), *Journal of Cheminformatics*.
  - **Identifiers:** DOI: `10.1186/s13321-026-01193-7`; URL: https://doi.org/10.1186/s13321-026-01193-7
  - **Claim:** Controlled hyperparameter-matched benchmarking of epistemic vs. aleatoric NNP architectures shows that while single-shot aleatoric models match ensembles in dense in-distribution regions, *"in regions where the representative data is sparse, aleatoric uncertainty models tend to overpredict and epistemic methods tend to underpredict"* the true error—confirming systematic ensemble overconfidence in sparse/OOD regions.
  - **What was tested:** Deep ensembles, MVE, and epistemic/aleatoric NNP architectures across multiple standard MLIP benchmark datasets (`MLEARN` and multi-element structural splits) evaluated on RMSE and root-mean-square calibration error (RMSCE).
  - **Relevance to us:** General NNP UQ calibration pathology published in *Journal of Cheminformatics*, directly governing active-learning query thresholds in sparse chemical space.
  - **Proposed fix:** Hyperparameter-tuned calibration benchmarking framework separating aleatoric and epistemic error regimes.
  - **Citation certainty:** checked.

- **Model accuracy and data heterogeneity shape uncertainty quantification in machine learning interatomic potentials** — Fei Shuang, Zixiong Wei, Kai Liu, et al. (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ae3d80`; arXiv: `2508.03405`; URL: https://doi.org/10.1088/2632-2153/ae3d80
  - **Claim:** Explains why UQ degrades specifically on diverse, foundation-style multi-chemistry training sets: *"Both methods [ensemble learning and D-optimality] deliver well calibrated uncertainties on homogeneous training sets, yet they underpredict errors and exhibit reduced novelty sensitivity on heterogeneous datasets"*. Low baseline model fidelity also degrades error–uncertainty correlation.
  - **What was tested:** Ensemble learning and feature-space D-optimality within atomic cluster expansion (`ACE`/`GRACE`) potentials across homogeneous vs. heterogeneous multi-component datasets.
  - **Relevance to us:** General statistical mechanism explaining why UQ calibrated on single-molecule trajectories breaks down on heterogeneous drug-like datasets (`SPICE`, `OMol25`) spanning many chemotypes and environments.
  - **Proposed fix:** Clustering-enhanced local D-optimality, which partitions configuration space into latent clusters and evaluates novelty locally within each cluster.
  - **Citation certainty:** checked.

- **Knowing when to trust machine-learned interatomic potentials** — Shams Mehdi, Ilkwon Cho, and Olexandr Isayev (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2605.00640`; arXiv: `2605.00640`; URL: https://arxiv.org/abs/2605.00640
  - **Claim:** Directly demonstrates homogeneous committee failure on organic/drug-like MLIPs: *"Prevailing machine-learned interatomic potential (MLIP) uncertainty-quantification methods rely on ensembles of independently trained backbones. These methods scale unfavorably with foundation-scale MLIPs, and their member-disagreement signals correlate weakly with per-molecule prediction error"*.
  - **What was tested:** 4-member `AIMNet2` ensembles and `MACE` models vs. `PROBE` across large held-out organic molecular evaluation sets and retrospective active-learning campaigns against DFT reference errors.
  - **Relevance to us:** Gas-phase organic and drug-like molecules (`AIMNet2` and `MACE`), directly addressing virtual screening reliability and chemical-space boundary detection in medicinal chemistry.
  - **Proposed fix:** `PROBE` (Post-hoc Reliability frOm Backbone Embeddings), a lightweight multi-head self-attention binary classifier attached to frozen per-atom MLIP representations (`<1%` inference overhead) that outputs calibrated per-molecule reliability probabilities and per-atom unreliability maps.
  - **Citation certainty:** checked.

- **Heterogeneous ensemble enables a universal uncertainty metric for atomistic foundation models** — Kai Liu, Zixiong Wei, Wei Gao, et al. (2026), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-025-01905-x`; arXiv: `2507.21297`; URL: https://doi.org/10.1038/s41524-025-01905-x
  - **Claim:** Counter-evidence / architectural fix for shared committee blind spots: whereas homogeneous committees share identical architectural cutoffs and training biases, combining *architecturally distinct* existing pretrained foundation MLIPs into a **heterogeneous** ensemble yields a universal metric $U$ that strongly correlates with true DFT error across OOD chemistries and enables 25× data reduction (matching full DFT with 4% of labels) during distillation.
  - **What was tested:** Heterogeneous combinations of pretrained foundation MLIPs across `OMat24` and diverse multi-element validation datasets against DFT.
  - **Relevance to us:** Provides a practical, zero-training way for medicinal chemists to flag OOD structures—cross-checking predictions across distinct molecular foundation families (e.g., `AIMNet2` vs. `MACE-OFF` vs. `UMA`) rather than trusting a single-architecture 4-model committee.
  - **Proposed fix:** Heterogeneous cross-architecture foundation-model ensembling and uncertainty-aware dataset distillation.
  - **Citation certainty:** checked.

- **Multi-head committees enable direct uncertainty prediction for atomistic foundation models** — Hubert Beck, Pavol Simko, Lars L. Schaaf, et al. (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0302097`; arXiv: `2508.09907`; URL: https://doi.org/10.1063/5.0302097
  - **Claim:** Counter-evidence for inexpensive foundation-model UQ on interpolative/near-OOD molecular tasks: attaching multiple lightweight readout heads to a frozen `MACE` backbone (trained on subsampled data via Query-by-Committee) yields force uncertainty estimates that correlate well with true DFT errors on drug-like rotor (`3BPA`), organic (`rMD17`), and liquid water benchmarks while condensing foundation training sets to 5% of their original size.
  - **What was tested:** Multi-head `MACE` committees on `3BPA` (flexible drug-like fragment), `rMD17` (including hold-out molecule tests), bulk liquid water, and `MACE-MP-0` against reference DFT.
  - **Relevance to us:** Gas-phase drug-like fragments (`3BPA`), small organics (`rMD17`), and bulk liquid water.
  - **Proposed fix:** Multi-head readout ensembling on a shared frozen equivariant foundation backbone with uncertainty scaling.
  - **Citation certainty:** checked.

- **Towards Out-of-Distribution Uncertainty Quantification for Machine-Learned Interatomic Potentials via Pre-Training** — Stefan P. Schmid, Tobias Setzer, and Maximilian Scheurer (2026), *Advances in Neural Information Processing Systems (NeurIPS 2026)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2610.41801`; arXiv: `2610.41801`; URL: https://arxiv.org/abs/2610.41801
  - **Claim:** Mixed/counter-evidence: uncalibrated single-model UQ heads (such as MVE and from-scratch shallow ensembles) produce overconfident prediction intervals that must be widened via conformal prediction. However, pre-training UQ estimators on large diverse datasets and applying conformal recalibration or lightweight fine-tuning restores positive rank correlations between predicted uncertainty and true error on OOD organic-molecule surface adsorption tasks.
  - **What was tested:** Pre-trained MVE and shallow-ensemble UQ quantifiers with conformal prediction (`CP`) evaluated in-distribution and OOD on organic functional-group surface adsorption datasets (`FG`, `GameNetOx`) against DFT.
  - **Relevance to us:** Interfacial adsorption of functionalized organic molecules and general pre-trained UQ calibration for exploratory drug/materials workflows.
  - **Proposed fix:** Large-scale pre-training of auxiliary UQ heads combined with conformal prediction recalibration.
  - **Citation certainty:** checked.

## Not found

- **Stratified zero-shot benchmarks on modern medicinal-chemistry bioisosteres and covalent boronate warhead adducts:** Despite targeted searches for `bortezomib`, `oxaborole`, anionic tetrahedral boronates ($\text{R–B(OH)}_3^-$), pentafluorosulfanyl ($-\text{SF}_5$), `sulfoximine`, sulfondiimines, cubanes, and bicyclopentanes (`BCP`), we found **no** study that stratifies NNP force, conformer, or torsion errors across these specific modern medicinal-chemistry chemotypes or evaluates reversible covalent serine/threonine–boronate adduct formation. Only isolated data points appear in broader papers (e.g., one boronic-acid ligand in `4XUD` in Luo & Kulik 2026 and a selenium-doped boron cluster in Anstine et al. 2025).
- **Metallodrug reactivity and biomolecular adducts ($\text{Pt, Ru, Au}$ therapeutics):** Although 2025–2026 periodic-table models (`UMA`, `eSEN`, `SO3LR Tauri`) include $\text{Pt, Ru, Au}$ in their element tables, we found **no** benchmark testing general-purpose NNPs on cisplatin, oxaliplatin, Ru-arene, or auranofin ligand-exchange barriers or DNA/protein coordination geometries (the only cisplatin MD simulation found used a bespoke potential custom-fit to a supramolecular $\text{Pd}$ cage).
- **PROTAC and molecular-glue ternary-complex interface biases:** While Gao et al. (2026) cite PROTAC linker conformation as motivation for continual training on beyond-Rule-of-5 molecules, we found **no** published evaluation of all-atom NNPs (`MACE-OFF`, `AIMNet2`, `SO3LR`, `UMA`, `eSEN`) on full PROTAC or molecular-glue E3–degrader–target ternary interfaces, cooperativity ($\alpha$), or trapped interfacial water networks.
- **Condensed-phase solvent/protein degradation measured directly after bespoke drug-series fine-tuning:** While catastrophic forgetting is rigorously quantified on `UMA` (`AQCat25` vs. `OC20`/`OMol25`), `MACE` (`Tompa et al. 2026` across `SPICE`, $\text{S}_\text{N}2$, $\text{NaCl}$, and ice), and `AIMNet2` (`CREMP` vs. `CONFORGE`), we found no study that fine-tunes a biomolecular NNP naively on 500–2,000 DFT frames of a single pharmaceutical lead series and directly measures the resulting drift in bulk explicit-water density or protein–ligand radial distribution functions during condensed-phase MD.

```json
[
  {
    "title": "Extending the Applicability of the ANI Deep Learning Molecular Potential to Sulfur and Halogens",
    "authors": [
      "Christian Devereux",
      "Justin S. Smith",
      "Kate K. Huddleston",
      "Kipton Barros",
      "Roman Zubatyuk",
      "Olexandr Isayev",
      "Adrian E. Roitberg"
    ],
    "year": 2020,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.0c00121",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.0c00121",
    "kind": "journal",
    "failure_modes": [
      "missing medicinal chemistry elements",
      "neutral closed-shell restriction"
    ],
    "claim": "ANI-2x extends ANI-1x from four to seven elements (H, C, N, O, F, S, Cl), but still omits B, Si, P, Br, I, metals, and all charged species, leaving ~10% of neutral drug-like molecules and all ionized drugs unsupported.",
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
    "arxiv": "2401.16062",
    "url": "https://doi.org/10.1021/acs.jcim.3c02031",
    "kind": "journal",
    "failure_modes": [
      "missing medicinal chemistry elements",
      "unsupported ligand charge states in RBFE"
    ],
    "claim": "Hybrid ANI-2x/MM relative binding free energy calculations outperform GAFF2 on supported neutral series, but ANI-2x's restricted 7-element and neutral-only scope prevents evaluation of pharmaceutical series containing Br, I, P, B, or net charges.",
    "evidence": "mixed",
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
      "missing boron, silicon, and metal elements in MACE-OFF23",
      "neutral closed-shell restriction"
    ],
    "claim": "MACE-OFF23 accurately models neutral closed-shell organics across 10 elements (adding P, Br, and I over ANI-2x), but omits B, Si, metals, and all charged species prior to SPICE 2 additions in MACE-OFF24.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data",
    "authors": [
      "Sawyer VanZanten",
      "Corin C. Wagen"
    ],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-3stpx",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-3stpx",
    "kind": "preprint",
    "failure_modes": [
      "out-of-distribution redox and valence state outliers"
    ],
    "claim": "OMol25-trained foundation models UMA-M and eSEN-S suffer severe outliers yielding RMSEs above 1 V on experimental main-group reduction potentials and underperform B97-3c DFT.",
    "evidence": "failure",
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
    "doi": "10.1039/d4sc08572h",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d4sc08572h",
    "kind": "journal",
    "failure_modes": [
      "missing medicinal chemistry elements",
      "missing transition metals and open-shell species"
    ],
    "claim": "AIMNet2 generalizes across 14 main-group elements (including B, Si, P, S, As, Se, F, Cl, Br, and I) in both neutral and charged states, resolving non-metallic medchem element gaps while still excluding transition metals and open-shell radicals.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models",
    "authors": [
      "Daniel S. Levine",
      "Muhammed Shuaibi",
      "Evan Walter Clark Spotte-Smith",
      "Michael G. Taylor",
      "Muhammad R. Hasyim",
      "Kyle Michel",
      "Ilyes Batatia",
      "Gábor Csányi",
      "Misko Dzamba",
      "Peter Eastman",
      "Nathan C. Frey",
      "Xiang Fu",
      "Vahe Gharakhanyan",
      "Aditi S. Krishnapriyan",
      "Joshua A. Rackers",
      "Sanjeev Raja",
      "Ammar Rizvi",
      "Andrew S. Rosen",
      "Zachary Ulissi",
      "Santiago Vargas",
      "C. Lawrence Zitnick",
      "Samuel M. Blau",
      "Brandon M. Wood"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2505.08762",
    "arxiv": "2505.08762",
    "url": "https://arxiv.org/abs/2505.08762",
    "kind": "preprint",
    "failure_modes": [
      "underrepresented solvated protonated complexes and multimetallics",
      "out-of-distribution scaffold and composition shifts"
    ],
    "claim": "OMol25 expands molecular DFT training data to over 100 million calculations across 83 elements, while explicitly noting remaining coverage limitations for intermediate-spin metal complexes, multimetallics, lanthanides, and solvated protonated organic and metal complexes.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table",
    "authors": [
      "Adil Kabylda",
      "Florian N. Brünig",
      "Miguel Gallegos",
      "J. Thorben Frank",
      "Evgeny Moerman",
      "Oliver T. Unke",
      "Stefan Chmiela",
      "Klaus-Robert Müller",
      "Alexandre Tkatchenko"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2611.06237",
    "arxiv": "2611.06237",
    "url": "https://arxiv.org/abs/2611.06237",
    "kind": "preprint",
    "failure_modes": [
      "incomplete chemical and conformational space coverage"
    ],
    "claim": "SO3LR Tauri extends reactive biomolecular force fields to 85 elements over 148 million structures, while noting that predictive accuracy across broader chemical/conformational space and reaction barriers remains an open challenge.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Understanding and mitigating distribution shifts for universal machine learning interatomic potentials",
    "authors": [
      "Tobias Kreiman",
      "Aditi S. Krishnapriyan"
    ],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/D5DD00260E",
    "arxiv": "2503.08674",
    "url": "https://doi.org/10.1039/D5DD00260E",
    "kind": "journal",
    "failure_modes": [
      "connectivity, size, carbon-fraction, and force-norm distribution shifts"
    ],
    "claim": "Universal MLIPs including MACE-OFF (tested on 10k unseen SPICEv2 molecules) and OMol25-trained eSEN suffer 2–10x larger force errors when encountering out-of-distribution molecular connectivities, system sizes, elemental ratios, force norms, or high charge/spin states.",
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
      "functional-group specialization and out-of-distribution ligand scaffold failure"
    ],
    "claim": "Reactive enzyme-cluster NNPs specialize to training-set ligand motifs such as boronic acid, pyridone, and oxadiazole groups and fail to generalize zero-shot to a distinct pyranone-like substrate scaffold.",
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
      "out-of-distribution macrocyclic peptide conformers",
      "catastrophic forgetting prevention via continual co-training"
    ],
    "claim": "Macrocyclic peptides are absent from AIMNet2's 20M training set, leaving an accuracy gap relative to MACE-OFF23(M/L) that is closed (25–27% lower conformer energy RMSE) without forgetting small-molecule drug accuracy by continual co-training with <0.13% new macrocyclic conformers.",
    "evidence": "mixed",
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
      "out-of-distribution highly strained drug conformers"
    ],
    "claim": "Benchmarking 150 highly strained conformers of adenosine, benzylpenicillin, and efavirenz against DLPNO-CCSD(T)/CBS shows severe OOD accuracy loss in ANI-2x while AIMNet2 remains robust.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules",
    "authors": [
      "Stephen E. Farr",
      "Stefan Doerr",
      "Alireza Moradzadeh",
      "Antonio Mirarchi",
      "Francesc Sabanés Zariquiey",
      "Saee Paliwal",
      "Gianni De Fabritiis"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2601.00581",
    "arxiv": "2601.00581",
    "url": "https://arxiv.org/abs/2601.00581",
    "kind": "preprint",
    "failure_modes": [
      "missing medicinal chemistry elements",
      "size-extrapolation overbinding in protein-ligand complexes"
    ],
    "claim": "AceFF supports essential medicinal-chemistry elements including boron and generalizes to >30-atom drug ligands, while accompanying PLA15 evaluations show OMol25 models (UMA, OrbMol, eSEN) overbind 283–584 atom protein–ligand complexes by 6–10%.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Lifelong Machine Learning Potentials",
    "authors": [
      "Marco Eckhoff",
      "Markus Reiher"
    ],
    "year": 2023,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.3c00279",
    "arxiv": "2303.05911",
    "url": "https://doi.org/10.1021/acs.jctc.3c00279",
    "kind": "journal",
    "failure_modes": [
      "catastrophic forgetting in sequential training",
      "element-count scaling limits of local descriptors"
    ],
    "claim": "Updating conventional NNPs on new molecular structures without full retraining causes catastrophic forgetting, which can be mitigated using element-embracing symmetry functions, the CoRe optimizer, data rehearsal, and weight regularization.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Lifelong Machine Learning Potentials for Chemical Reaction Network Explorations",
    "authors": [
      "Marco Eckhoff",
      "Markus Reiher"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01127",
    "arxiv": "2504.11933",
    "url": "https://doi.org/10.1021/acs.jctc.5c01127",
    "kind": "journal",
    "failure_modes": [
      "catastrophic forgetting during reaction network exploration"
    ],
    "claim": "Sequentially training an NNP solely on newly discovered reaction-network structures causes catastrophic forgetting of earlier chemical environments unless continual rehearsal and adaptive data selection are applied.",
    "evidence": "failure",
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
      "catastrophic forgetting in enzymatic and chemical reaction active learning"
    ],
    "claim": "Sequential active-learning updates of NNPs along solution and enzymatic reaction pathways induce catastrophic forgetting of earlier states unless continual learning strategies replace naive sequential training.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "An efficient forgetting-aware fine-tuning framework for pretrained universal machine-learning interatomic potentials",
    "authors": [
      "Jisu Kim",
      "Jiho Lee",
      "Sangmin Oh",
      "Yutack Park",
      "Seungwoo Hwang",
      "Seungwu Han",
      "Sungwoo Kang",
      "Youngho Kang"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2506.15223",
    "arxiv": "2506.15223",
    "url": "https://arxiv.org/abs/2506.15223",
    "kind": "preprint",
    "failure_modes": [
      "catastrophic forgetting during foundation MLIP fine-tuning"
    ],
    "claim": "Naive fine-tuning of universal equivariant MLIPs induces catastrophic forgetting of out-of-target chemistries, whereas combining Experience Replay with Elastic Weight Consolidation (reEWC) preserves broad generalizability.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "ELoRA: Low-Rank Adaptation for Equivariant GNNs",
    "authors": [
      "Chen Wang",
      "Siyu Hu",
      "Guangming Tan",
      "Weile Jia"
    ],
    "year": 2025,
    "venue": "Proceedings of the 42nd International Conference on Machine Learning (ICML)",
    "doi": null,
    "arxiv": null,
    "url": "https://proceedings.mlr.press/v267/wang25al.html",
    "kind": "conference",
    "failure_modes": [
      "catastrophic forgetting and overfitting in full fine-tuning",
      "broken SO(3) equivariance under standard LoRA"
    ],
    "claim": "Full-parameter fine-tuning of equivariant potentials (including MACE-OFF23, NequIP, Allegro, and DPA-2) risks catastrophic forgetting on small datasets while standard LoRA breaks rotational equivariance, motivating path-dependent ELoRA.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Adapting UMA to spin-polarized AQCat25 without catastrophic forgetting with task-gated LoRA",
    "authors": [
      "Dejan Azul Ultamar"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15010987/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15010987/v1",
    "kind": "preprint",
    "failure_modes": [
      "catastrophic forgetting during UMA foundation model fine-tuning"
    ],
    "claim": "Full-parameter fine-tuning of UMA-S-1.2 on a new domain raises error on prior tasks tenfold, whereas task-gated LoRA (0.065% of parameters) improves target force MAE by 66% while leaving OMol25, OMC25, and five other original tasks unchanged.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Fine-tuning MLIP foundation models: strategies for accuracy and transferability",
    "authors": [
      "Tamás Lajos Tompa",
      "Eszter Varga-Umbrich",
      "Ilyes Batatia",
      "Alin M. Elena",
      "Noam Bernstein",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2606.12704",
    "arxiv": "2606.12704",
    "url": "https://arxiv.org/abs/2606.12704",
    "kind": "preprint",
    "failure_modes": [
      "atomic reference energy (E0) mis-initialization during fine-tuning",
      "loss of out-of-distribution robustness and short-range repulsion under naive fine-tuning"
    ],
    "claim": "Once atomic reference energies (E0) and hyperparameters are properly set, naive fine-tuning converges best for narrow single-system tasks across SPICE biomolecules, SN2 reactions, aqueous NaCl, and ice, but only multihead or pseudolabeled replay preserves OOD robustness and short-range repulsion.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Bias in Universal Machine-Learned Interatomic Potentials and Its Effects on Fine-Tuning",
    "authors": [
      "Nicolas H. Wong",
      "Julia H. Yang"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00425",
    "arxiv": "2603.10159",
    "url": "https://doi.org/10.1021/acs.jctc.6c00425",
    "kind": "journal",
    "failure_modes": [
      "pretraining sampling bias in fine-tuning dataset generation"
    ],
    "claim": "Generating fine-tuning datasets from parallel MD trajectories driven by a biased pretrained uMLIP produces overly constrained configurations that fail during downstream OOD MD extrapolation unless periodic multi-step fine-tuning is used.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Quality of uncertainty estimates from neural network potential ensembles",
    "authors": [
      "Leonid Kahle",
      "Federico Zipoli"
    ],
    "year": 2022,
    "venue": "Physical Review E",
    "doi": "10.1103/PhysRevE.105.015311",
    "arxiv": "2108.05748",
    "url": "https://doi.org/10.1103/PhysRevE.105.015311",
    "kind": "journal",
    "failure_modes": [
      "overconfident ensemble uncertainty quantification on OOD structures"
    ],
    "claim": "NNP ensembles tested on out-of-distribution validation sets including liquid water and benzene systematically underestimate model error and require system- and architecture-specific calibration.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Uncertainty quantification for predictions of atomistic neural networks",
    "authors": [
      "Luis Itza Vazquez-Salazar",
      "Eric D. Boittier",
      "Markus Meuwly"
    ],
    "year": 2022,
    "venue": "Chemical Science",
    "doi": "10.1039/d2sc04056e",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d2sc04056e",
    "kind": "journal",
    "failure_modes": [
      "non-linear and functional-group-biased uncertainty calibration OOD"
    ],
    "claim": "Predicted uncertainties from QM9-trained PhysNet ensembles and evidential models do not correlate linearly with true prediction error on out-of-distribution organic molecules and functional groups.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Single-model uncertainty quantification in neural network potentials does not consistently outperform model ensembles",
    "authors": [
      "Aik Rui Tan",
      "Shingo Urata",
      "Samuel Goldman",
      "Johannes C. B. Dietschreit",
      "Rafael Gómez-Bombarelli"
    ],
    "year": 2023,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-023-01180-8",
    "arxiv": "2305.01754",
    "url": "https://doi.org/10.1038/s41524-023-01180-8",
    "kind": "journal",
    "failure_modes": [
      "high-confidence OOD predictions",
      "single-model deterministic UQ breakdown OOD"
    ],
    "claim": "NNPs assign high confidence far out of distribution, and single-model deterministic UQ schemes (mean-variance estimation and deep evidential regression) fail to match ensembles on OOD organic and reactive benchmarks.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Outlier-detection for reactive machine learned potential energy surfaces",
    "authors": [
      "Luis Itza Vazquez-Salazar",
      "Silvan Käser",
      "Markus Meuwly"
    ],
    "year": 2025,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-024-01473-6",
    "arxiv": "2402.17686",
    "url": "https://doi.org/10.1038/s41524-024-01473-6",
    "kind": "journal",
    "failure_modes": [
      "evidential deep learning UQ failure on reactive outliers"
    ],
    "claim": "On reactive organic H-transfer potential energy surfaces, statistical assumption violations cripple Deep Evidential Regression outlier detection, whereas ensembles recover ~90% of the top 25 outliers but only ~50% of the top 1,000.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Comparative study of ensemble-based uncertainty quantification methods for neural network interatomic potentials",
    "authors": [
      "Yonatan Kurniawan",
      "Mingjian Wen",
      "Ellad B. Tadmor",
      "Mark K. Transtrum"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ae9fb4",
    "arxiv": "2508.06456",
    "url": "https://doi.org/10.1088/2632-2153/ae9fb4",
    "kind": "journal",
    "failure_modes": [
      "plateauing or decreasing ensemble uncertainty as OOD error grows"
    ],
    "claim": "Across bootstrap, dropout, random-initialization, and snapshot NNP ensembles, predicted uncertainty often plateaus or decreases as out-of-distribution errors grow.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking the performance of uncertainty quantification methods for neural network-based interatomic potentials",
    "authors": [
      "Nicholas T. Wimer",
      "Juliane Mueller",
      "Sebastien Hamel",
      "Vincenzo Lordi"
    ],
    "year": 2026,
    "venue": "Journal of Cheminformatics",
    "doi": "10.1186/s13321-026-01193-7",
    "arxiv": null,
    "url": "https://doi.org/10.1186/s13321-026-01193-7",
    "kind": "journal",
    "failure_modes": [
      "epistemic ensemble underprediction of error in sparse OOD regions"
    ],
    "claim": "Systematic calibration benchmarking shows that epistemic ensemble methods underpredict true errors in data-sparse regions, whereas single-shot aleatoric models overpredict them.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Model accuracy and data heterogeneity shape uncertainty quantification in machine learning interatomic potentials",
    "authors": [
      "Fei Shuang",
      "Zixiong Wei",
      "Kai Liu",
      "Wei Gao",
      "Poulumi Dey"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ae3d80",
    "arxiv": "2508.03405",
    "url": "https://doi.org/10.1088/2632-2153/ae3d80",
    "kind": "journal",
    "failure_modes": [
      "loss of UQ calibration and novelty sensitivity on heterogeneous datasets"
    ],
    "claim": "Both ensemble UQ and global D-optimality underpredict errors and lose novelty sensitivity when trained on heterogeneous multi-chemistry datasets unless local configuration-space clustering is applied.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Knowing when to trust machine-learned interatomic potentials",
    "authors": [
      "Shams Mehdi",
      "Ilkwon Cho",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2605.00640",
    "arxiv": "2605.00640",
    "url": "https://arxiv.org/abs/2605.00640",
    "kind": "preprint",
    "failure_modes": [
      "weak correlation between ensemble disagreement and per-molecule error"
    ],
    "claim": "Member disagreement in homogeneous AIMNet2 and MACE ensembles correlates weakly with per-molecule error on held-out organic molecules and is outperformed by post-hoc selective classification on frozen per-atom embeddings (PROBE).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Heterogeneous ensemble enables a universal uncertainty metric for atomistic foundation models",
    "authors": [
      "Kai Liu",
      "Zixiong Wei",
      "Wei Gao",
      "Poulumi Dey",
      "Marcel H. F. Sluiter",
      "Fei Shuang"
    ],
    "year": 2026,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-025-01905-x",
    "arxiv": "2507.21297",
    "url": "https://doi.org/10.1038/s41524-025-01905-x",
    "kind": "journal",
    "failure_modes": [
      "shared architectural blind spots in homogeneous ensembles"
    ],
    "claim": "Ensembling architecturally distinct pretrained foundation MLIPs provides a universal risk metric that tracks true prediction error across diverse chemistries and guides 25x more label-efficient dataset distillation.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Multi-head committees enable direct uncertainty prediction for atomistic foundation models",
    "authors": [
      "Hubert Beck",
      "Pavol Simko",
      "Lars L. Schaaf",
      "Ondrej Marsalek",
      "Christoph Schran"
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0302097",
    "arxiv": "2508.09907",
    "url": "https://doi.org/10.1063/5.0302097",
    "kind": "journal",
    "failure_modes": [
      "computational cost and calibration of foundation model UQ"
    ],
    "claim": "Attaching multiple readout heads to a frozen MACE backbone provides inexpensive force uncertainties that correlate well with true errors across 3BPA, rMD17, liquid water, and condensed MACE-MP-0 sets.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Towards Out-of-Distribution Uncertainty Quantification for Machine-Learned Interatomic Potentials via Pre-Training",
    "authors": [
      "Stefan P. Schmid",
      "Tobias Setzer",
      "Maximilian Scheurer"
    ],
    "year": 2026,
    "venue": "Advances in Neural Information Processing Systems (NeurIPS)",
    "doi": "10.48550/arXiv.2610.41801",
    "arxiv": "2610.41801",
    "url": "https://arxiv.org/abs/2610.41801",
    "kind": "conference",
    "failure_modes": [
      "overconfident uncalibrated UQ intervals on OOD organic adsorption"
    ],
    "claim": "Although uncalibrated single-model UQ intervals are overconfident, pre-training uncertainty quantifiers on diverse datasets combined with conformal prediction or fine-tuning yields informative OOD uncertainty estimates for organic surface adsorption.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELi7xEOHairWXJiZmL27vdd_gGpCQIrPTedjGdM2nOCV3-rnhlKNG3wosHTmFBP3_TZtfpV0BBp6d56-EAH2DVIqDYv58u7gT92sxW_C-APwSUaW0nhg9B3-8AxA1KwKIdzfPBVmqwDkxAhYYtr8yyzFbXudpQSK3iPWfqnFLi5jkj10Op)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnPhzTCOZgKWPJzrOjyjG7CTe3Xvarv0yA-97Ooqc7YDxdHUUZjQx0j8CEwEwHg7il8ofIbY7Ef9-cGO50-KEckIqLwnyH1L4qBZw1YxMMrhMy02Mq)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOKK30MnLvk8B0E_9ZP-AdOjNYLP4GjJAC2nRz5nXvjiYuUpGE3XbfEARv0QqKfgSwOT3QTozF2gR5phDMsYrDK0DymhkEXWTd2qzA_A-5MgPF9UUo)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGp-fKY9pgE0bGw5A_JZvH7NA5QQCZTb32QNeV3d_YtumX0IH8BwPPvGeAli2yc6Pp6VX1wAs81w2JGQtoiwfXbxevyhzh_2D9V8wmca6QwERtE0qiFLgaS7lymrsOFX3gBMsgNA6FiySSsHdLx780O9LjkSRnl_YbAuE4Vk7lWzogGreYlye4FZIv2SMkzqPiuQxEFhg==)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG_1PH9U-FFOEMf3eCcOpz-oWsMpsk5LYBePdovr1pHQQtgcaVAmmMo8gnzqkJ3aG4g8rc1Gvn_uAbwnqjOJ0lGrQR1k2u1I9WKyGfm7SyQ3-9eKF3f8rdW4RycwJx-3cuwc-N3HltrU2lbk5EVSKkgeEYF2db6n_xjmNMJBbEG65GFJfQANQzfi6ER9JrPew4CMZuVqMiljzXmTg1WoBGeEGyyHQV9DrLbiv1Cao2txICZiVrJYaIombr3GxL3UTlnKUJHOwZs)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpoe5FMRCne6n6CxzOkim00tjFh3gwboPWZSJxxzuHhfFJpMCMYbPAckQPoun3fnTma6_iLiJ0B5EIdvhCMk1Ee9YVUQLeiZ-nn3Mb98YMBy20IUbLmA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxbHtTiF69p7jx_3xZaTN9q3YiC8VODz-fsa9z6GC5hjGYbmvMrct3ik4Y_RlOlEBuUSv3w5m8GQ029_y-k50NrkVpfs7iCcRr22kX8Mszilvsi91LgfZPDQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGBlx4V_ISIqTYuXyfoVkAWfqhR2KiAARKd1gI57uVVnRuWXZdx_iGVCWBubXEvvD8MF4VSmIXG9h1Yb21kH9y_Om5BCIFpYLHP7YkFOnYNBEut_s3QqA4v99EbgCKnwBRqfwcx_0cQLC08nxdO5R4JT4wqCVPMrhXtg8O70pA_CFj1DSzpKPHPzRCyWu4ENXQCRmy9REI=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFoNDJhL_tXPSglIfCR8jY7t1xcIYHWRzDIkcYoXXdlhzgrMMhHHttwpBafSxA1xoHMwQglBMmEe84Ry2nVq__INjlHHIr5hGeEm0dkZucU9HMO2juaG2sHCc8pO4gFxoDNEs_M8Lq1Fsg=)
- [berkeley.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFshDMXn4xy-4J8xgP_PdXWG8w9Kj6HbUJFummsRYjD0BPPYV63ohgnBkKyf8kC9i8EMj0iDbKwV9t-m5aDd84G38DTqlRb1kly1VHa4nQm58XDFvQbqxI2yTALpubCB9706CWQL2jKoAvVsv2mWiTDt9_oac4=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNZ1ibLlSO9QyS0DcMzLWDP0JUCnyO5pn4mr3je3rrkGAbcxmKE2udP_lgDRfz73MtoBZXOY94u48xCsbXG5DqSt-G_-3N_X3S9SKch8dZOlLbukGgFXWUZTt0eud_vCVxhJtXH4cwRQ==)
- [openqdc.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEm-rotO5T-ibfnT-shli1p_0gVk1N2fLBimxb4Q6f8ZIxhTwGJ-2ebht5W-guR5qDnElyUwZzg4ZEqpjjny6M2Y4lmH6uFl0hKbAQPqZrw9jAGTHVg)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFz7THUntgXS_PiRitoovudNjuEJCEH8op_QgMhVSge6AIElrtMQrOK1H65Q8JincYj3JhKEAKmsOC_leZBsu5j8AroXK9zdV_MbJcMgBf4lCuPed6xl57-lII4SIPjss-HQfu0pzkuuJUWATSILekxTFWqXT34gu11Cu6UOYF4Da-T3lqXdzzJcHZj7t6SXghhK_D6DjQjfSjqC2H_rck=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG8Kwa0HEQDaQup2G1Scp3pWd9oNYlfSzb0JNeaOHiyHLsnbmrAc_oNAOhHqdiF3ETqhFLrVYfHf7HavfNNMeF0hsejPFXuozJFqvYxwunQB6W5pVufLp24OqfYnbuHpw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFhoJxS0a2c8CUJm9-uspmNGjSORwY4nL96mW_Yu33Rcy0rysm-uVeBUN6WywPjJNAbVXkxCnnvimf_W5h6WZtFINgQzXkvAZUS7IrGRZYU2fz6_uT3yQ==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAdNz0tpYiKRjoAFp7tnSJqswwDv0fKVsgBHE-EEtTLoFgI_CHy3Xg72sdqlrn1kLEyXcJaThziUcVCTyAKOE9ZTYn1suaVhyTwuSXPrqqpIr2IB0N-K5XcbYSlzZXlnl-1PccJKfXCSUNZfbuQovaeluauqpfXRnteX8aPTmV4XdtsTR-ja5Sz9QKfRDsjSMVbFInQx4=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFCliQODrBuzimEkOoiCY0Dth9OgTGmCdGBqH1U4dCTIGeKHC9RWuVOBaN3AMByLWHlAUTs53lg8Dwz81c-U6BAXfqP1KRD5IHWbwkfDyNS_nYALWmMJAQ8GnLlglMk6qZC_uaWOZIXuPfF9-2GmtI=)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFPlNB6tZkng5aYQDl9ECLU2swiC47UfezT7Vlz2ihsdT1EXjJsAZpknG6Mj6uF93Xfdc6gcrnEu2X6Xrfu9GC4Rt-ohi6FldR0tlg9UktA2rjnbiFS7F0gmXn1_bbqv8BruHrXT_dWNLcr2XQQVbmbrE-Wpkgb2e5H54rNPP1sbUfzjxncM_yxcHg7XdN1u8D53rGPoDJKBcfm-Q1kcHgD1VWnrhlkP8vXVN7TnrGuljKGJbGLwD-byMksexlVfaGxJ-svJVv2w==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnVa1TiSk54K4KbaJbOKB59XW4uUx3Cec0TSwHYyn6pfeisXplSeMmYRFeusRjQr3UAQ3QJ3A4MZwgmy5ZD2wNsyfAkTZt5xk3xc5QuXamUozJb8UNR99sygR7eRkq)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEEt8AFNr_Ji9Cn2dfSz4cvTEFF1KoaiD_HRmTSEkxmWXXA9T4hIdwLrnv-v0GLeJ008igV41d6CkLHjaB4qpvlhrupczstElXPX1mCWutAO1QAJZ-Rm2PFoMrXVRBezVlHc1iiIG3W3ck2ULsIs2O8jHQnGdv7EMMShD3mxIOf7nbrsnOyOm6l7MGB_jbv2RWd-7syXQWQfHwDl268a6edrliLiDBRaeGHHHxnhHEqUrcM_1nnHa--YvuoyKEN2qBrUxj_yA7QMfZI)
- [camml.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYaSPydalRXDTmDnH4WP-Ld_ZvKD1luM6-iIn60rN3MdJprRNJ1Nry_HSlTBHorlC1BX_kQqUpP15vt59BgtuEi6bIGF4Li15D6xEcOdg-Pp4ZisAyxK1U7J80vnSfxCNBEP-G99xSzRsCQRBk2zThYLSBXjhV1Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrb4RCPUDRcb3LSdNpR93wmVQvCNzEsy-xn6b8rIxPcoHg2FDeYOK47ZaQO3YvLYhExf5FvaEQ0y7DudUG1XETzOVW7OD_91vx-L6LuTriHFsPeXY-DUFdbElLWl-dr6FFUiIRu4d3jA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEqFHVeb1HtpRsLYH0aFeUgWOPISVuNCT0fPrfxX7hXhI9UVvjK3VdhU5F1BJW-uLNT4DXQR7rzBUaPOpUN0W5-w7XfZQfIvTGe3FIqQsthPbJ0CgsbGctQ5TmQ-sJ7ZA8pVEX6giithQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-XvoRzjovb8Ig8V4hzY_RYB9TMEjG9NUq8UWYPO9dkCrR3eF9APswnvbQOXcgexxijlasAMyRqXN4oZuSxyn5DVQ2bgx_JB7BtVP3ysRDkvp-mV0ab0PNsJDn95vBb7HxfVG7hEv5)
- [iucr.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxGB5OdJZCHJsmht3R5COy9DMEL2Op0B14YyKH75uCDbYd6cI6x2aWTRv1gR5d5Umult5Mx-eETZKv75GyI15zVZXIwPJ5TPcMFQIR6_oBFZ8Mn6oOjmFQLtVqKQkWKlVntEdAytnzduh5LA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1s3SqvkkZqt6yu5dUcmtLgoui8b0OKaq-lKfF-DcGdJujlrYPjtJyYoD7-ktJhGGwRWa9K9bn8FBIYqaILup-zHZLq4ubs0tkT0UeoDhzYMAOXzFZmbbrP--fyW16qq1ucvo5YZWQhA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_zLMjTgBc8-z9X5e0C2rJkmD6hhXZ89IZm8CdCtaMMguTu9MqADFkX74XMgYe7y02BY5_bNrWai5Tn4UxWUnegWW6npBSqy_vm6C9f3E1GHNsFqd9y6hjQj4es9HBlzCyXhztvptfRVQSYX_ZT7Y0kFyzbbkDXdfE8ebkL5-TT_HRpAuElzL-_gRBWGILOOXzm7HZAFYGxTFSE7pEIEb8BOiOkw2D1Qr5EAbhSL-Ar3ssf76oYzSJ2TRFRgC0ag==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKNBgLjIqzasuSPxTxupTrD9yuTnZccpPHb942BycRzP3hpy0B3iP5kCfwiuuuEQuAbHrFFz3m6mZkPOZSPpTqhWH5GWhTsHbaoDFdmhLTx7BjXkBKmU1s12mfq-VSc0V_zYLwe91Or8vByREU-_g05XgAQqnzTISRM8woxZRPm5B3xH9EgTQ=)
- [openaire.eu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsbu7756N4FNNWPLnwH55RhwLuHLPlSFWD3RfVwQhC3Bdhw3RtCXlLmIlHipGhtJRjizaDNxUvLbX2Ql0nihXWAHNfA-zvOi6fu1NlOVj4fdbAPWqiMdzgBcLa4AxxM5Zq0PIpn-eaYi8Veto14uoWKhXLuuCf2nHSrsc=)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqTjJAl4f4jDQThF_6OeDP4-aClMP7zn91jKL3S70R4ovU4h2KAvAAvocyfEfz0h3XGNVM5Ff1dEECzoEyBbEN1YqqTb8RUFw1yN8H3rcMY5VkX66u-X904brGj5F-etHPV3rM9GmKEq248oLWJxq6bXqXYCAs1TxFx7-iVQ5uEA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcq_nKxxltK0tDKLGlAJZ9ZbaCvRiY--KdCyx3yQwtCblKFZsF8oARts_DLYgJU1hLx_fk6ynv3cDEEYNJSNRQT7Q4O4HM0oXAH20ADt_Llpj-942KY-PKReXAeTS-tjcnFp-LMVSx)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnS_xv4lNlC9M6Cpnvyqny4L9tvZ3Jb2DvtDxsRX5PXgpnOfTHSB7cBbuGFaoiM7oUkrs67hrnuwFrGut-2xx_5DZFDxQNKRsnq5TNEkE1aS7ExjQPYKc1tXOsuIFHngzz55_svFr0hnP9Jw==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmHU9L5p0YCYMJx9qrDYRGRdaw83so0r3EMHeRri4nX5XRj3uw2eh--brIqD1e_JJhZMDe8uKeYGyefzLyCokSgFAZxR1XO3AtK5eBuFjwN6Mhehg5td3pFuOoVMFhMZQ=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRUgGOXeqEaIsIg-tEDd26rRLrBaWyiFSvuWgiwubTnVRZpFzaCp5t4P8UN6MLVsWnXCehN5ITXX_cp0O_ez4z1zgHP8Z_2JjxyCzi38XJLHK2CUarrcfsJsCSjzU1pYi6_R4qJEIE9Eh6og==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE5XSSsg8RilsjXfW-bVH5t9QGu3q10VORhCeXZHfF6QkUgaQeVtu0D5SZ-r9e5zI56hIbcC4ydV_B93Jhh0AiUnP5dlboJnSa2Z6SoaTzmTWab6SyzMdnOh5Z37EFSFA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEEv0eiR_VZ-Ur9-9n57Ydain9ZvX5iQKQHMzTFH-VBnEDZRvDrswkwrE-X2tabU61jq7eWg-gjJLZD8znGaYkm4OmkIFMce6xgROTWZ3LRMS00gwkJjc0ZtAyDizz0ewa0PPp8eUIhOT3p)
- [scholarscouncil.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNnS5Jc-cDQtxKeJ6RhRgZpuFc8-hW_asnBWDQcp2F6p8xhNNgmgNsBqXfVsA9ngvmX7mwHvgJdv0g3Q8-ymf_Hikc_mGfpOd2hZIxf82iDpBG9fnSHH3u0P4gmAqWKLQjLzP65yxXB74ht-nvALWoeTSC7u5R-kbkvcR-dw==)
- [berkeley.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEieW2cSKTqLlK7rs_5uI9HnnZa3QgmpMPv1hR_yJ78zGcxZglXLEcKb_3c1mN3GESq9Gp8XicSH7FrMCrsbb63LhgI-S3n_OKhC-V-1eDlUVCUJ6ztdAeQMuEdjU0Hx2klAeNTzZi3CpAJbNYKEYHdopdwGw==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3o6z2ATDn7DQdFbgLvK5NZvtpwSaSPSbkh-drSm9VlP_5i7p90gN9K8X_k_HAEi8NHCh9w1Dmmaxwz22D_t5YJ1XcS7Ew0I3ntHJwpi-xWuVC9zBh2OTswczzK8hY3H8UFzPpvSmxcqDE-RQAPAyq2LEMCpmxhfbDEfK7kq611HwFuBLSmZp17wG2NqcZqtP8brFN64ee)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFa_JU4hH-4uc7e-xYE6rNLXyX7V_FFyLJNcb_vTOTUEmRRFg4oXXX7bgUxgOMMIpIxjgQujFxTBlMTQstb5cuzMP_5tBCyXHo4YJY-XtDX9mC3aaa0Y2ocJvk3e3yS)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTT3OAO110NR8ejg8fe9_O-0zPa6vKgjHBlDiwFOPu0fwfjzu0KnZ5vZCml_cqC-ErKm2D6eWrraH0intihTEMlF9nrH-DtyScL3QzHfesZR-yb1zN02_f53X67evtqipExObt9wiaXFtNA7rtBBPn3n1x)
- [frontiersin.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERTpwY-7HzHLCe34ltReFwct8kxvK6iEu7LRRqnQRnU1hNBA9XXz6bsM_v8RhsAo9PdNu63FCHw9RTXPg8RP9FzwZXvHNDEhf5LYwZV1r_RDp6qB4MrVxQcnzinR5Xc7fDYuFI73mjWoLYRrOnvNy33KcvEKT2yf6P7I2jKvV5oMItOriK1sFfTsP-XUCX)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5D8bnT5YHC6jpz5lOAP_bWfy4a0TJppqGTd1EAYwV9g2WiGqye6IOGNq4QzrsicrcBAw_P54x2FNBAimn5YL-4LCGWE_uEl8dTFp7BdVOvORm8ghrDg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTC4evy6mWmvw29HO_WEJE_5bgrQ6zteB3wsTTdqm-RqARXzFzjcWpjkcFEhn5L5BDgEx2_5RB_C2J4RXeOXG3SXjudi_9EwJS5CO2D5QkxOMc51umvlEm9zle_VhBTXa91tZ8PadAP60SLIF6NLQ=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERRBWjVWuLFoq7aDtarI9LrDopIVcZnzqhFw4RNKRRbwayiEtRXAlLWO1_Y1hFeLlDIS5BiZmyhg8HAr5CsdEtFWYEUZgoFSTGr-mE0nftJg6N9zPPtOIkn2k4tkU=)
- [ewcss.info](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmSm-J0PV6ycxHYbwn2sQjdZ0gCXqS43J_JUyZfbv_lAmBm0L8bMu-cchL4OoL6Y2d-ncjur7E5B-dpoYZeDOjAKULRcauOv_nvqlVkboUQRHPZPCFHuNh6LYKll5IIBu_OhpMi9PR0JjNAXfqTGL1zApN)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFXjJkaQuMdv0xsIk_QKZfGC4YjDftc5f62KxJKArwJMzqKKK7-OJ7xXIWbr95hHwnZfMseGjwSmfWA3SMrdg-zO0bb8-dTewxvYNKAcvutTbbXDP_3_T5SLvxuRau7r1ctm4QsNoBx-XY9TpvbEnzCd-sRxETgcpoARbRMHIgN8Jle-3iNhQFyEsdD2_IrL0A5fKRQgPnE8y8kmDVbBnwDaPSb_SkC)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiy1J8nTHTIAZeY59q3dBwuH-PASwp3jHqdUMFh6CIrLdJX2o4iWhAFDym4uo-PfzoytlsU1USv-mV3RllS8h5XmIagQGH2OMznBo7wTDb80mICALheQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFDjAJyGeewSL6cmWAYUIJ9po34-st_kgjbFHk6J-d45dpUDe8YPI6dIKEPlJBlfNAVdAu8ysYdQ4BZ9uVh4kmlPySFWPYygqt5Lx7ozS4sct1UVCq4FW4dx2WD-V9VjnthTPasciiJzcTqdI1Gfuz6g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOQWTKq52EVd6M38VYjNNApZBq1J1iFxOU-b9BScPPuDWQwUX-_dtGUOZJ1vUJTBkYrSBsE6EvLcuxwnJHjr1upUi4zIQJOxgsoA60AyJawQX-bSvCWHis)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGPVJUuwybYdinN6vebubdfXpPm1dP-xsZckB5cZWYeCYYQzIvDJiAAfLlfobGzRXn6Zel0Nzk5S14R3H0cYpIrZ51Kce_5gxp1kodt9gzaoE5CFyIXhTLbIQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtVpevbv7fiBdnAW8ygkXRk-rrzrgfAZXQtRELOYWzYb5trOsFrk-ee2AWfqLHxl1FqW48R-mmIlNN5_VshcN3HJMNmKIQn5oFDLovoJ3hbSWJUL23vMJZ85q0QhIb8256QrotOohubDDoJ4uwrA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFhnaf4A3p5wZ34KntgwKB8KLuU-1Fo6ERF03Dykvi2EeZMNVkgiLrX92jGKbbr4obpHevGwqRZeATTC0m2Rolor3geKn4kWmFb97VhezsNtr4K9nX1hA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1SlfPvBtGIUikCLZCd1xfzYpNIyRwyFZX0iu6jF5PXbcOUs61GK40wQEUKI_1IPgCuHms5uTxJzUoZv-1W7G48Jjxr-D76nvGDkPS7jTGLbsxLwdY1EyBHw==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1T-2REQUHhWwGFhJwYFTgRHpfnihwLh-ESKKg-HOS8RKH4Y_6HqOSfKFQ8yfxqQqlfRay9YpV1zb_FjY_ede3EU5Suxfowm86nviKF57JX561ltX-UzQF8Awsqq-AITjAd1ei03Qy0-g_d5JfSmYP4ax4Gv8dTyvZnin8peJYtck-1QOlMkJFkaFZu2ZtzhvLpeB8jQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFKN1dupBaUTzuloVc9iN986v-MCKoFxW2HJ_lS91LkDZcl2CmjO-K9BOePEuR3l_ymxgUKCxH3bs3v6xWqGyrtU6jTTfEaIg5EcUe4HVJ9aN8y1rkvoeXZAXm0-xjfQA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFL4nBRTn-yiR-ctnznPDsauyd8APsTUCYIeBU_N2W3sCZp2aAvLd_lEIoFO7zer0TKxvz3kHahW1dnEy5irWRC908MhiGfvBYir7R_LNavm29lhoBMoqCD8jKleTba_jJzQAJj-8pWgv6tOX9_l4UsllE5PrxR49W6MDXxXQfIZ4Prl-BEIhJsTaqtuQ6s8M_TypxYxMJD7k6Oew==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHvLolX4WHnQF38bxz6NMRxVXniRab7iaKOkHTj-c6IgLq5n1IkZF-gqy98uPMNJJFMzsIqlBmxRHKeqtTxLg4uB3bB3eM44OoN7pmdiFh-iS2vXKWWkeV_T6p8_mjrVPtD8tNqCo7MSz8=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNikUZ3Xvxm7NtGkLWWM57_Kk6xYfjStuE57IVGXoqedKVhKSF75IhLnKJduV9frw0NPkvG8ke8BBxkMFyYWaxH_ge2sfPOXq71f_u_sr7_q01lZ8_YpvfdlDXXQuG)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnnSk0tne27Epub9nfZF7ea0a0J2r3jKbVYCYSZFIV9odpgomAs4nl0-IN3PqdvvHkBYiTvf0haL2TMF2plHOkJCX3Zq8kH2X6CA0i-NHmErMtQpEazKtpzUnE)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGK1nhaBWk2gp2wBy8lW0_f03F78IEJ0lFBPFMTaTq_KV_KKwLcr24DQC-ioo77R3NVerpfuFnkZCcoXoUGSdYJwT-N8lx9B7-FNPQWBLIl_al_-z5ckvpsppmQ7M5wrEM-NQGon8gPmLI=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVQ6jhe0Hb8NEKYot1yzDSf3HWSMI9shCal9njbrMXABUvWkW8sv2EmdWWnnlAq3It6nM3cs2noK0JWz7vP89kaUyNO67a3K0mUDFkgm2AlTM3yfklb4576xFHvZTQRzGG_MOI4QqwsrQ235mNYTFBKEbH9QGD4bDJY2Bh-WHwyfm5I9FM8rNtfjPMhERFsgHdUI0hDnPixqC97OQX9mk=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEiEuLQmvTlGrILadO9Hzppzmu8crJgW0RvUR6Z2LpdTI6owfsE991NjS_K37xc4jkZ7LM1O3FtjnKYWOEHiZS08gUALuK132mmUTtA6m8HUvNUbzk7_HKCSwJZzgfHONswxJ36TX7t2BcZVy3UPX92HkwNptNgjvDHqQ6vflz4tTtT88HhPWcFbPl_rcTtM-sekJ1w_Jbs471KqAQgTg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH8o_N8UOozc3kLBeiUIh-L0jqgfO-GpRIJ6pRQ8iLiS__qRo22_gYGBD9y1ES9xx7VtRCWgRyPvw6nmz8KUZvXB_cezrla9FKW57BvaQK-w_8Fu0szxY2c8wA6tsP4E-HXYI51qcNKCfu3MVN3W9zmsZgPDSYWozP2K_soDm99zbFrbQLKi24rftKaCr6ifwsE8QqcM50Vs19LtqDAEhk=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHeh9bDk9N1S7MXf6ePEJY2y96tosh8QpTvK5ubb1cRx9H_QJg4IrM3JjoxdYpJqwbqnJZbz7wQ1mN8RxLKPsRmqnILCuNzFteXvRFLYRazF5BxDTbEXU5Oofw8IF8ZhnYY-RemBCq2nb9wVEjduhXcM6Al8zdGdAxi0jPhhyWOAViC6x7RWBLDbJXFYYggrKmCXeiYjLTTUxRJCK8Iil0=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGuLdBxjnY3hD_rbsjgxJVttMN6Wyr5F3Q4djiYCR8m6xdAwByPL4bmTOr3la0mHmDNZvCHSQpDTwPkwj5wFS4Q3MkRnmpVQ30HgUJnuPY7xfrPeRE5_MV_nU1gbJ5a7A==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkrG06SQqWHK7QPpub8CYoMEdJAa7O8X9B7a0xNu0jlmm3dRWD3Qid-rqL6jXlaxFJkFn6ufwEb2inLUvfpHKcGWFAz1iycFHbm0_QNb7hzXxlm6gZu4iF9Ce7ignZXsXM8LPYXUlbofXBrUzc1m-vytNf3Nq-F6cCVgPRDWEFGEX5N1yZd5Fo)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEsLiClGUmSgfVY5vuZIa8tVUBP98dvzdqKcMOtuW_IvJEzoyyGIUyPXcTrcMMIGcL8TS720LrDZh-NhjmxLb9dncJN_klkd5UJVLl2NrhhOaKj9wrX_BOo-g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHUMj2eRGWhPFom_Z0U7EZLA9ZKirIi37k-Ke5c7wixUYkv1fOIUOxn69Uh4OmhPCxrAfGQTkHuHjvCtiVVmoVZNumhCndi4pfq8xsFVFQnpfEflLZ-Fw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8W1U8fs14NI7AvWqHBmlGemULN4XZ371UmPe3lYvxrOkYjhJZW-w5XEeYOm0wxiqzl6Fxq1KoICqxnlJJ3Gg3LybUKO7PkTw-nt4FwjHvfq71psQQGSWHHw==)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUX-a7q3-kCLLdMHiKcdewCSVsrPP37c8aOOwbBvXphT-sWdPFym-MtahPsBbvbAowFpGLurRZ04qY7CY_vgMHrxyHtoIeSKU6vAndvhcxOc7U4ZxxWgDA1o7RGLyBju3U)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNHbFezPiCiuXXrhdTZACFQ5yiReVgb5mME2C84ige0vow9uX99UjoKJ4krtnna7rKN4FudL3426GBojMPV3VxjfLDy3I1Y_ZRmvaTXKgZHFxmSurcbJfhyJX-PER4dnnxlIndHJsXmugmuQAUUkX8-9VMsixLhwZ1DR2cJZw5bvWQTn6mr2uLHfqxTiDmNZQY5oDieYrYCwG2yDSCS1L3ISSz--0wljx_Tqi4Tt6dzA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE18yZbktIMZJAI6kmg9DmUHzV62zvz8XAaRgiNl_tlCl_Y6xxBkyaAwVCPfCJmYKjccA38oLGvkWWXlgzGZfNQgYxitZbrshk2vPOvK-n22EFPeUQD5A1CWg==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQER9lsTr0WxBa_-FXm8fv7W09cBqpfzvAxEfLks69_hGnvvZs2Ym-5_FeAsRS7fUUrWC7ZqBQwjE95oDfqWZx5oD1BrnU1v4d6LtMwojATICeAWSs18HhboDyThpyOP)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEIknePeIZrre9oD7Gibix8z9iL6iKLN3acb4vvieEWNqquRa7IJW56XhvCuuVXkRjWfDA16F7k__v4lc3lXIeze3CEVP-T0LOag8-h0JSliCcqiYUHkqOJfEnZ8-TWYlIR3I7FShdmM4SmYya-pxyVGuHaTvq0ASXbKlnmoPggikAxoeVejiqWRsTyxNDFV0s=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG9LVVILCzQYiN5c-0q0P5PiTYUW0CDM2zvTEUrcpUyvsJRB08CehaLYX_WiccNrPzISiHRWRrarszggndhPeNm1PLMHbHAdR5IitoPsnfZjYIXUoBLe4xtt2gbLsKPIw==)
- [zenodo.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFePYFHUVxNBJ_2VpsGKbHusOPstPrRejrx1B-3xucpzfvAQhl77e0f4uCfipFxmx7qhOQa-ZJUEtrgm2wtf1QYsBB1CaZgjowz5OF1EvkkbgvxR89qtydp)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6oy12tO6f7Qx8sGFsKIU1ntlBSfr9uPGMKv5vHV7aRObHAQGBs37OgtxeVaBOgzm9065yAJJw_QfwOPf7w3QYMyKlZwyQPAIkD4fXzqR5WUBNPuBEm-iHAY70fGQT9e_a4stHJEiBJ2HM3hoJ9sGV8-dzQGqUSE8la3EXQsboWCbmZ6Hk-niuJYkbji8-hGoVMdaJTq21PSwyZ7ARUQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFld5IU3rq5_YyBkBhC1hfOCOqmkpS-3eqlmqjrHT51z2OAEinzveOj-A6PbVO9SYDrKpi5JxgsaFK3d2pAD7gui26Scwgx4TEyWO3S4koArP9-DV5ZokKNxQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEZHENcbzNKMCQadYCd4psQN30LVdePGfVakRR7FyZ0Kll_CC5eLK4KEeavHCk9QH5bUtYxP6Y8wtZBYdS9e74elYJYUqOyOOKgFPigiipu-Ndli7CDTKszsA==)
- [zenodo.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzQayHWwlBDvoYl9hDbGGK7jO4EjNe1Wzn8HIkCPc5HT4Zf0_nQYQbbO0SRPBsK9IlXLljbF9fixOu8AbnVyHIf_lNc_Yq90a9o4FuGFPdj8mj34XAyCiXDw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGF3EYTlNN_ie85RctxD_o_xC5DtC6E7YRUX1NbTdakyLUhmBcsi8DaHAGMFKTeSRaK8Gk58kP_y7DB40USjArnbP-oS45bVJ5nSL1O8bTaED04cRlcRWU3kG1xnrWPV30dHOO5IXrp9yvqKg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwkqdLTQCNwGktKSMyXiWi2WtVCs9llCRt4uvf7ANmE9vXc8YiXaDcGnknLVwKgYpGyLloIjyyXUMcKW32rZ4yYDuNNMkz22gX2DW6VZPMj30FSL3zOE6SWOEPvrVoqg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8zgAuvifNN-RqJMw8asnXK_vogzIc_msb65t4FWsoHBjnXJx5KiNYz2vTshE0h7wwPwELSGHeFVkyloVOxy7BLzX_yo4k9v8_eN88n2_fTovdtgY8cLvBd8qWZ-X7FYaXJIv4U3AqNQ==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKLoo_bbHtB_aztIzdUTmBhtngJfez4fskEO3INNwt7cum8SmhlyRgNs6cCUxTBmU3lbEBMDyENuyyrBWz1ZmKHnSbxqGhHEAA7clkzCeBMYduH-kwAJEjrjm97chsbOMJ-QAnCYV3HLlVjhcJVxDM6__yBpo=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwx8TbvNPz94Acs1aXRcbNOcV8vl_bD30UZMa83p9tC9zMoIQqyZ5X6sU9S3iPmtFZsDizm_A3D7wM1thL9mg2v7Qkwd6xzPbGnHonDbJU8pRLHk-iFw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjZBHTBK_IttLZcchjwjl-tAbHhax1R0m5e4QfoaPvBMSZwORZsopafJB06qXltfmRx9ILKsdoeMWKycUt0tzzRPiWt2i3BBQvVk792NwKltiVL-2wLrOHCeRXrjvV9YKSn_kfagBkeQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH410ApVQIx3ktydFD9OUDaGefy_TjWxYW4o2gIFHrvDMl9DmUNghR1Zg1UC9tGTSRpIXmUqxH1S2BL-4wYhwJFFePfL7LPcEvpxSiX5XTlAc6losqE2hIBG0iJUUDCAe_eAS6awIDe5PsSprSkSkHuZeQCxEjvNuBDwH6OlkrCbewyovh4opGIEONpvqlkUqioXKbCRhMPTuT6UOoVvSVN0-bNKOc8N3_aqgpSdKiQvPRLnC36uAIhqpq4mFE-G3jnwww9cvNFl2Rsq2xqyJse06ZoCYfOI_FmcojZqDY=)
- [tudelft.nl](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1e5TRakx-G6Zo2_CX_IzgN_BgSmuIkYNk7JdT9aMqMLhTu1d6cLqteYOYqjUJcCaymVSKqSvpR6xS5qJ59Fn22FqBmoYt2z93nOfvjBxkNoPHXvVstjoU5NDY63lawBOFF3bv5alb39F9GXIrg0SB7mTo7WHoIGOoYQwJIT4cWaVS_uI=)
- [mlr.press](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFtrOLEizR1928x6UqQEQggpIOtDWZGtcElCF2ntospIDkH311PqHnudRL88AJnctaDIu-7wfjTeEz-cnhFxiWWtxYaz-lNLgTXunQe6T9u-dNOV9QkKGfIj_wUP1oHeOvPHD-MeuQ=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGXfA219Zg5yPca0WaABzbzN2T80OdB0ZLkd2uuUSU6PKT9IPYwgY1E96BX41yj43IMhqPOWDvB_P7NPjcuqmRlheCpJq024py_iHEKquwIDcmptLpE)
- [icml.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFXj0cvfoc9HSVZghu1o3pLj5jFVNfNC6dwFxavmkpa-ZNrzFuvqSjyFboqfx3efrfmcL1TRgo2QIAN0Mk40vPe9IlRYU31-3pOa02SyIGpmn_oSIM4Lx9M8cLwavAWLQ==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH7bUIzhCnwvyi1bdG88kuq5eri5RNdom6jO-zNEfI7o_-sloma1JH2IRoHUgluxkBNXzaufJYb86xWgluNWrAYw0Fc61NpYkw6HmpzdkH_fWBXA7AgRyoJfc0T2VDkLAaBlY-zFl-EMu9jK75_)
- [readthedocs.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_svRE4aXPVKBIzyOyWjupC3OedtjzS5CSYmA3h4Ze5pfVpB0uabSSFSg84Hvhc5YsVFauJjhWmihvKS_7C2Ab0x-mP_P8oowtrLmC0_-AV_YsR6HkQh6kD35SGu3vgNKXAUisJy-OEkF8aRMSboqIkMdzvppCB7-rpA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSpxP5Gc2BTxa3kv76Ch4DYyijdUn7W1DTbHTdo24uNJsPWN0T6V6YR8nzIxbrxP82yGXMBrBWJyPBc-OH74FuZHofPjnpDTapshcsn9wVWK4kxNB58oUUUqL9lKQdJ5XIG1u-6dGxmg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIDD_BIjjeLjonv7lWmeNrzZ_YTq4hAR5tEzYhFR2a_TGaCgO-zltYXb4OQJn3GDWHB1meTXBZe6syrkkm2PbxGuu5CCNQNXIUhEcvIXHYmA2xMCSA6HHe5wSKskHB-FaKEzglIvNG5K7M6rx7c1cC69WxtI09SH0bGaS-oZdDGYeRJSfwU-OVKwDtL2wmZrxOqMGp)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECDnWvpydd8Fsic1oMFFLFyvY5RZw9NUcOka0UrOm3ffTYKOhNYBUsFVXHPBWd6TxU2kPETuyqfasYdHNQkZumzn5B3TRMlrvUmDP2SHGN799NA5ZnLOesUzjMO5Xe04hwfnzBGbOigAE=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUwAN_B6DLgdVnz2vwRth7hFTKu-t_j7HEyenzVpZBxM2GMc2BqTslUyhyqgr3kBuhcaQOznRljLuFeFpRtkbzXbV-Gtpd33N2eyb_aPl0bxpa7YxQOns6mPPfDTvymnfZMzCtRCLeP5Q_z9SA9uF1dkrVqNj4hHRDKduZa0uoHheINYSxWun9rKYq7Cr4-m0jpTIacek3I0-3oOa8NnxO5b7k7wXZTcr_qZesdYtlkTdhZ-j19ctpNL4JwRO8BHDvR4pj)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFg0qNb-L_inPfKRBsINymoZ17xTtrFBESOPw1e7jacsVwZH6VpEgTYVOLqIBQcC9fSNt7WcWR_5Dlr2pX-PRduD5nnBv3GTKCJRKxer0PHMgDmo3URvA==)
- [proquest.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE5QzNx3S6d2m_YXPyuqWet7sGFNTT9dNnre7jCAyTzxS5Zg33TEgtyK4_YN4WI8L9V4ZE7lwRNak_3ZYiACR5qcZfxTRgtmmCLje2a8V6375F7ykW6nwe0MYypSFXCXFTPdlOOMUt04Elm-nNstjKjO52xZoD7dLi-yNGViO7XR9r1NhLyktWeFgWTeOB4RrP6hKjeNu0aww==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEEAtkQFckwy5rmcNYSVOZFgDnqatCa235l4KWHIRRBXzChRwgxLfDGwrSxECqyIMKrJpyp6QkI15qFJwZcbJ8BMthn5_F9wH9qhRFNHlKhKmUPPsG1bhzdUyCj__HWWTWVZCtIAPpd6gjTv4ZZsS1zil5KsFjtV8GJkzdzKPn3niZwIxeseQwINHdbZkxVOWSk1YswC9zgKxqVC2-f1cKAZgXciDoY75CzjV1JYlCa9Q4437I9ipQ_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHcsvX9MBboE9-LC-iKppHKPrXSG310oltP-qfrfnZAlvUYMeyIY_iwJE_EumhzMXd5179ZOytOTN3yrHl5PbjHqjW5US-DHGLMeCly7xZyXbZoI7mzSw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGibslqdgqugdSAyAuqLGiXLH-s3R-Y2EsqLzD7X2cs-RQ0ehd7Audi1YNVSipsvESFc9bj1t0x_1bL2tnJy1dw5vh9rSRgc_3eTMFREKd_vaZf99Ya_r4Ebg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEg2NCVSKdMmLbRNiiVniq5j0XxFnDOpSGglm12z8OQ27AdXzcnWeJcp_kNZ3ouh8J7xgfFIZBhf3Qec9bSDBR0p7eCHezi7sXa1wbOcNnIUmJ7osUusdN3OQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE597bTJUoUEB6mfsLGMyq6fI_ZWQuHI9PiwhrLwhXd14XqWBO6CoXrQCQq8vaRNZrqe-6csNSaTnyJSKe81WEyxNeDO0ZDsrvcxv8m0PTMwjTJnm2XqWWtzQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEg0xHGJHm4a1vepgnGzcErbM9IBp8VOhpEU-P8hOQgrq8LVeYWQUckWTHEIrtq1iSAbgJXws9YWQ5HDFMTVeKh6CGNn8YijV8aC7Zj0n_G3JqlZW92a1FKy0vMMMwPm4ShBsi5z61fFqZWJqu8LgRzPeKOLvS_fMikL5Xlmab5kreLmaxX4eA12dbctZLqZEb4PBVenT5AvDrC)
- [gatech.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHfZdOpHmzPRvXwTrUAOWP61bxzLidMsASlrG8uqaIRRWdmqVz_NRKxaGALY8eMi5USCUxCboahTY4NuhEV_mUItTyVv7LwgxL-OKFGIncsYEymgRGdU4XmwSU85tUuY6M=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFe_VmPKCGvz5zckOhOOcnGYswVpzEuv5XAGZuvPVbmbYkPDLPU5S6yWMviPd8TO2ToVKjCZ2QpemrPnY3tlfptULtm3_l_jw66tBABFxzJFGfNDUS9gQ==)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGoWntpxxUVr7pNmcvS93QUt122BU6rpuZ_nHN7SQJ0H8ZfmVKp05twkvVMMZFvQJkoNXbgDLUVTKYoszzM7a5CYS8rV-cNWxGt72cxblkJOJXGcxqhNeQGkb0esIgXqSTNdcT2LtumAhdAuB2ZrxfZgYLwkjWZZcU-CgLg0ck5o5P8DgIbrKUs0l6FRA38OFdibfDDFeaTHeZFku39BZMTkvWNV5Vq0PnAAwKpH7-SWeJ9obyzDMEFaRIdhBg7BcVwr_V1v3xtqv2I)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG11zk3nn1ULpzAhI35p9F3ozjQcybwkgkrr7owZGLcxwBdP3-Pn4ZYZ-5Z6wpgkG0mZh6Hq77VKE4jFswkZjrvBwD6HudPZizTZADndyvxyoEJSMk4lZEo7Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5cojy8NiKBuVET53u40-ZNTeCyDOgxGb5WCHvGBdx6EO_YGRejY5ob8sdRMtq8NXBBcijfXI-qqygX76CYxvEbNT_OGL8JNwdI9dTavh_coxtF-FKtMVkgdXk5WAdOw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIBgFmPmj8he4JvSLYxn4z8Bns4QGCZtsrbc1C8Cc_bvI0GmuaqIH48Tz6xID38P-f6ISjPb3N5Udh_IcTGIDxPR28SNKRPb8aUoSnC25eGS8I1ZJ37BSuHmwyvTTKSPIhtEx0HP9wiZfeMmLJOAqdyhi9TkMjIcbqetYgirnFXcDs_XbRtE4h8e8XThZG9sjIV6wx3il4xo5tOSejt0_UqOzGVI1EGJJwVY6mLyFOu6M3yJRsqa-wzQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6-SlnYSSV6-v_SufyWZ2bI0Bm1QfvcU82vL0DXZS7vch__VwBHeA1PyZ1NxLHQa6LmSTf7sE-Mq62UlBQVPf0NtGQbiXIRjCWPTR7l5umCpVhAxSRhVdLPQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGODufsXES4KDs8iq1spIVjojlsYnlo0L5hF7NhR2WXLe5QDz2hqFPoUMfqaejLc4c6Dr6C4Jy1haxP946N2fvX0G129XsQT2xYdCw3oQ9CS1aHQaWPGEAKkhagzZb5oA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHlz3RVBIaGlEru6TTbKVopaStAN6phXQ2T5zVIiOp7ALGU5WqNYoX3AdY-bc6e9NTMqy4Ei3VeNafVyWWL_euBqNDcn63-zxyeVwPXLlgChlzypkqo3e1Hs-GrliBN6ZNYzXB9Vnx5)
- [scholar-inbox.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGaOt26v-qGGxd6iMlZJGlyo71CxfJFR244K4o2F3I8ZUJiRfkE_ry888WUPmUf4ZFC14hAC6kwtB9x25kOUu7l4dZHfOFs-6JlyRfa6eb4WCxullOCgHP1NeWO3BbkGfv7JI9plwruM4zbzoxUbidXqEfHs8L1lFmdrDblskVrHFJiIGpDGYeIUmfAeHAap0JtcQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8wIFx1IwacQAOMU0BpDhHIdw2TT-XPHD0EvvmRGCWl_lvLO6-sI5KkjPyRa8NXv2SFg54V3gdcDMjOduwwob8oKDF_EMGulGESVPTb5zKEoijAD84keH8xEQTKtx9DbVUy1-AgaYH)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFRPF-uKHSwvwattNpvSnWpVlCv8WmI2FfTqrjqJ-QvAROXAbimZIrpGBC4PEyjkpSJtkQylSNSqxfl1IsvZzmRAhwQ4ybNadq8w6IPhj_cVw84RKwmjINgonG26XiUFgjYvIJH8d_noCt6tAP-W1eczWHzY7dPggmbK_BWdSpb6g8fb451ahJJ2QN-gQ0AoyjZQXg66tSMOmG-Ur3lkPDWmLxj_xA1RTTPogczD-TXm7uSjVHVEtaW0vMMvZwLe0beFdHC_hhRHx8iSEeh8oHVZz5ArubudVKL_BGIJ-0=)
- [semopenalex.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFrF64nwqmgZqUWWWwGOMMvvGVsfiRpJvpYcvy8amXIM6-3bWC1QNLK-raArB6AIQuTx2jqGcIR5_eLTXivnq2f_IUpZzKo4uLup7O59tc74_rtwKkE0pXq20qsVqU=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEoo0FQhLS0Z_7POCHQoTErlu4dd_paf4BEYIGLlAqLF9wtbuQ9FJPZs_O3QkBgW7YS2sx8QztRW9HhMcB4GQNmTVPvX7qRAG25qEd6x9VbUVl7iC7vWw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGeSHhQdq6GjH4Ni-OKn75RqEe2dU_EDkahCovLuZ7jmfP8sFE3cH4XI0tQ0ihBR3Gy1Su1vJmGDxESV45jvhzsZdp9f6_U9WF9fc8ir_PQxsn56etH)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGavE2ehlTe_Lkf_RdO-Hs1HCEW0IyKYaVXdBVvhQLiG87SaR6MNZ0IOQQ9jZEvY_NV98O4L_YGuA-2jsXIJFYOiCJI7epRfcT8epYmkJeeBHMNezo-FHR29oaWvEX8tnT-Lmgb5-SFXSjpTRrro2ydhNsmA1s=)
- [unibas.ch](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7HyxrzU7t2rT7HNIprta63TtwO02cIoKJA3CTbkF3KlhjJomWtGi-Ck9Ilkj3yCKjcORHsvi8cxeC2LfefYzMjNycGTdc3p9_bw5p3sgWEOPkeQTJbT7kyFv0ThGpHe3bnoWu-i5uLzi6B7ykp0h2JAxXtg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUOl4Ql60XE1d4hR2VBtHFXH7QeZjY0UsDqA5vySupJWsguISFGzU_Q1dCIDrJ-VauZNh8JVLJ89KwA1_oEpz7AHOOrNTMQ07B6vTZVKkjfFW6oB1-LA==)
- [umn.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpxsHDGXKQtWYyr3rfj4OnT2zYW2rlwqAUZv_rGyKo0ltDlYxcSKq18zb3nTGVUWeSjRdXSSby2EF4c76jgKe9JRrOMZkSjXNspIFrp1sGVVuPL4Tu9XL18GzNWOnalFXJ7lfhY9_BUOUKbky0mUtLHsD9ixQDUK-Xm1n0AciazBmvrFCdL5rXJQuCgx0kHJztsZaECs0n_ylqiUCx0PTR)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHbN_8SYw2c9kyh0DsUwtGqt64WKIf1XzYorpFficVaRqONTtY5abqaZEZPPuHahtUvICdXhYB13qUFLRxHdoZQ1QYW4bWuELDy7q68WDJbXEXK70i1sQ==)
- [umn.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_TwMtNbJGzsh-em8X5BGOcZMOXUDsabdx-CmHZFVU0WvQTML9iiuSvFcbJGRhYoeUEhF3qfu-iVK72pFn1b23OQCb2fN2ia11GWnZAggKDZ4xEHJe77tqSSYxd5mVwqb0VVap-vDZNgYp3fvVA-UC-2BzZtBPpUCRr0UvPrEoqw29qFdFGerH8fe2HQyM6uyq89TbUr6oTaXFsmPs2oHc)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF0QmV6wk_gHbvR-zdQUCT2A5beRipGx__WCri7JHjoyQZLtD_0fZXNXhLqCsWjmueQJ4z2tMJocAhMHU6c1EAGQcfCiR-6-t2RYWtn9i6xDTiRPvBICGFwIQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHROAI7-udC1gkvTxpaXxUGhPpGvayN8R1sCLcovGhOj7DLAcefgcnZYEO6JMbcIbT07pg2S8ZViweRYm2wcoa62hyV_a7WxoQbbIkfsYGwf3PnFIQ0JgAoKw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHes8vdcHZ6Ip5k26CIYOUS9CurzLfxfEGtEqx2n7J_ouSpq7b2-tblvHFGCC8YFZ44CnvXHSK7wqUANxpXHkmBO8X6YVd54Jo_I034TcNThRSwOb97R6FuD8C_iFQjKPSEQumdt7RNUA==)
- [nlr.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIyH6QB5kRnhEYweY0orCnWTnOxBejlmBJ9Urfoc5tukud9kTnIChTICts4Smnrx9HzygBAfIPGhVjewf016iL13mLbeSg-YTE_7DnETUjxuxMzxuKMDbSjqV6qU9gVMxfIqbU06YRPqYeMaeEbbhUPv1s_u_D5u8uRKmhrOFWKo9AK2DlxiA-i1ZZ0NbM4b3hj_ptu7mBRlffZAL5jG3zrV5EXxM=)
- [nlr.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUayymrr8o1OQgZuEgJqZDjIU9rRo_N3V6xRF5sjOosVlt8j4fpV-wlp7qihWDores90JW5dgqdKBk-9_Pq0SMBW1YG6JlWuBQhd7tWwgI3eByMy1PQ9u_4QrEJubtYL7D3ovOa0EypL3Sb9m2xwSU9uvQOJvusQifUPne9wpNldN6eFBXESxm1sSjleAF9eD30LSJTI2mnIydqu1UuhETgEP6liw=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPhy8XdJJxJ1V7uycFq5dmAo6nEROEErugdlcOi2OYsFKnpWudi49FySVgCvM8KT9BaHfphtd2fX3b_wwGbBB8G_7Va_y-siVgobiXe5nJ0FIxqNpI4rB8LqcdZItAdoqdTx-4R-AmTw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHF2_u2_Y2SOjezZ8-ddhgSl0eKtCucWr2EJVMKC49aE-Z0BlHg0yBNiJ1AKoaR1YIJlVWgnn5AY1jOeiJs5zUooC72RXfmpVD3_Wfz4D8d43NGpdjMAXXUe_mfCjRspIX4RO5ngnJfg_gMyya_jlx4wygpNCounpypLS7ThTMcxABysyslFg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEIqvhjcKdccOkiXtsr54cAzRDO2siVF8jSRKlPZjGXqnEFbXNSGqOa0fqEGdJrR6mhcKNkkHDCnTYMm95PkniJJl8292DejYZsoV5qiE3MsZ0QK3J6jQ==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE06GJud7f5Jb8ScjluHX_fYpW1PHjLCI4iT54WuPljmd1ZIxyzCv0NvY_S8fw7vCNY8cBD2aa-7FenbuTyu2JStagKjXrd7vK9YqHJvMaoktqcoP7CXL3ktShY)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFemGYQK_TKpWIUZNCkCn9kszuDENVIqn6A5vx6YoM0osJBcMwbM9MjSho3V-gd8c08QMFHYYwulQ3q0657_HDoV-VqR8gxcuPCJ4xy0eiG0vfJi98HwFegJQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSCNFCXA4c97q_bsfY2Wcqeh5aURmqBOD24PsXoMMP5kVDNUXqEx40iLXWQe9-a2VeCB9gs5xP_gA-SKy8YtS92OR0GvZJHeTE4NqMrm76vF_xsz0fyY_-)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNywV4oO318noKwh8Vn1eCth7HukJ2BRhZ-p8uU38sK0--9DQ32Bv5LKTezeNax_ymDEXrCCzRw25kp44hME6o_z9Qw-Tmapf11tQi00lBTpId1MUI7Xs=)
- [tudelft.nl](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHYqDJNXgazd3uCUO9zF8WMqmB5ZEuQSb42XdsGvXiosCvqXsXomMgroAjvNFluxdGqujADYB80uM6uXzHO2ZHXAALm2EmoAKLNGBOZSB-G7PvC_v7Z4adpUd4xoRlnamXSS0YuV7ryDYqefwgkj1-vNdY6lnWxI0M0FOOJv-phi2KYs5_ky_oVaZL_RwvPTYv_VI4oBwGtBtCo-igCVhdPgeGQBQ==)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFBMKXSWB6hdBVGNfV_M1HXJ3G-7kvMmmf0oasJkyl0PcZCeoPA6pznvuRQu_Pc1sm3J-2x8opBN52sacY8VL-0iEeqhcf5YluP4QUQcFuqJn3K9S1nZqU9t2kDvF04Ky6TLDl0t-hYqLMkylboFnN-04F65Hu-)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8XuVOnGvMVzHk0IkLcg8M9hC9Z1LfUNrookECVUN9lU_i8NBIJjN_bTiZxY1JVlvju-aSGTexhHMz_Y8CKnG63MLdCETViWt9oOGA47ylHg3uIe4NCw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZ2qW0EVhHsSLO9AOUv1cS7N4T4LiV4VQzN4-b2UQ2qHdwoylEiF3G7rIGikpwqz7s_VIh7tiXh2y7d-X3jStxRtRbrcvdt8j9Nfkv2qsVvf03r1ofkTX1gGZGinD6MzzPRhq92MUZqcRkGN-LjhdihCGd76OFs6zBqkQGcMWJ7Zvy)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHsLpMcsXXE6D9pk78h7qhoOsxYMhPp0e86YMBBmrRluQHeUT1pL0zDz75tkFAVIPP7CViolVLoCT4FtgdlfzQxal-FVunRtgvhVZZhMOVxzpn7qIb1BK85W5I=)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHP52KfO2E0k8BO8x9l-TCdtpumojOlCVMGloC3yHNLM4lpTAgya7-J5-Qs0segjEjRYlso3Yslv_lYLRNzDGnMD4k6mwhfIBVrx--D5rDVeu3CPdkosbFStdy-TRsSAF_4G0otHRaOsTM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy9uZOVhFISxg8jbZgWW33gW2Qy6sAZ8MvQ2zuUZJ5_8Jvfuze1TTAY4c2cTXW40sM15HpQ1p0p8gfndvHI17nlc0JecLgBHMDoBnUNy197pM46dpiXw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHLHsa5Kdscgk6bvHhSKOlrLOzCMbCasmO4BZFIJkwo-HjVuuz70-n39mAwZ7C1uslWyuLb8gUdEAw5dkNmvyKFWXFV5GfGIKJH9cf1GKlCWMz3mCjYkA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGfQkXjeIXfwe7Cb3eCl1BgNK6vjQeQ6iTNqYowyMDizsCJjU5kNSqSu_dsPcrGP7DTfHrW88SiRHXcDk6Pbuwdp4gf5NK3ehq9KEP5wFe3Im3PzEuUAa288Lj0j0_wkcmW-0o5ocx2IkLLowV)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEshTr_5TH54F5uo4s2CxBsNxc6E4lQDbuqRwmIeKdO3vlrWzlj2nM2XfWl_kC0E-4JoARLVQ9oCPocMhDox832K3iBegrsypv1LXiBx-pHIUsL0HxFDRQ5Bg==)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuaskKc2bZjpfA1xE7tABxsNtmgTiq_OpEqtNmBYv0RH7GOx_aBiR1T4oZLvYEquVcig7zCH_xvyFEQvReHOiPcEwJPmvJQUJb7mlG7mXzhyFnTIgFtifeuvukZg==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvIqZS_PgHISPXv5bEPUSLJR0PaMp6nqIxIC4R5OW1iBHwhm-4xKx1Ma_pxcVS_Sg8ewSkn5wuNahL5kfhmxRp_yVzZufE1ah4Y2PjK0fFkDhIwDOX23kR7JP04FLJiok=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFStQl0acDf6-EKM1MNbtIibKHGNDIDk4gWZnQpZkVijT9p6P0e7n6_KzY4859nK3-CRrx651LvRtkBb8e6c8TS6r38q2CP1GT1LhuC1O_jklCQxKiV2GjIIYMk1k9N0qtTkefU5rOlyDI5z3kCsEx8YBH7T6qADrowZLDneLkSsPjb2HqiLVAWLQhAXAp_Vz9EkCNJsiZUDJgTn4eTx0EIX5n7atPJlSuwBXnJTLCrVzjRO30pP8uqgTwHSJXdUcVkX4vZENAzW8gXHKs_ZOJf3Vg0vCSq_acWlqmr)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELTzRs3iN-SKM3aH3Lr_H-coiOI9JowIG0uHJO8Gb8GGbLTDW6rJG-g66HNwZ2Jm_pFKhk747kLq3XPefLkyyiT5SxpLbfhkRDqvam-T3dSDoqr05doMO94g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFtktGHVQLmJKh_C50vSdVrPr1mDmcfpEPRSTIP4ExvFVBMRbcve4wxbAhem-BWEJy6jkU0u5s9GuITji3eQUtnml_uYfkDZb0TZFo_waUMmHa5VQa5OY1m)
- [eurekalert.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEfC4uiQxTdmZREC49rUQK1DaONuUupLWQKvL_Fp1vH0FHy2ou5r6xMrYe4ucNiT7460vYpg13l6B3q-d82kCAY7rHQHTiiT_GVqxcHMk12PPUvxKmnbgPWgn2aDiTotHK7jYP3EM=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGN1AX1i7EtwczYm-9ftBXhpvOi7EMA1mzjRKiKmv9DMtV3RDU1IM3uiamr91Ve_vCEvrjelm8EkPndj5_GZIbcyXPqLQsEB-o4IOj9_bmDcvOJP1iHlUNvIS_jJ-hO1OP1XUrdFghjGxAa6Gag_bEpTQVcmCDRBPKiMgnqKEPlJpEkSEd5QWHmdimJTQMp0Tj_eAMeBY132Vbolz4LFc0=)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC10308836/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10308836/)
- [https://arxiv.org/html/2504.11933v1](https://arxiv.org/html/2504.11933v1)
- [https://github.com/oasci/brain](https://github.com/oasci/brain)
- [https://note.com/handsomemaskot/n/n2181067b91f6](https://note.com/handsomemaskot/n/n2181067b91f6)
