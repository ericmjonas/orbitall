# Gemini (gemini-4-carbon): search 10, Organic Molecular Crystals, Polymorphs, and Pharmaceutical Salts

*Gemini (gemini-4-carbon)'s literature search for area 10 of 13 of [its brainstorm](brainstorm.md), "Organic Molecular Crystals, Polymorphs, and Pharmaceutical Salts" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 12 min 10 s (59176 input and 32619 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched the peer-reviewed literature, arXiv and ChemRxiv preprints, machine learning conference proceedings, and technical benchmark platforms (such as Rowan's NNP Arena) from 2021 through December 2026 for concrete evaluations of neural network potentials (NNPs) on organic molecular crystals, polymorph stability ranking, crystal structure prediction (CSP), cocrystals, and pharmaceutical salts. Coverage of neutral single-component organic crystals and polymorph ranking has expanded dramatically between 2024 and 2026, driven by evaluations of `MACE-OFF`, `MACE-MP-0`, `AIMNet2`, `SO3LR`, `Orb`, `Egret-1`, `MACE-POLAR-1`, and `UMA`/`eSEN` models trained on the 27-million-structure `OMC25` dataset, across benchmarks such as `X23`/`X23b`, `DMC-ICE13`, `CPOSS209`, `OMC-bench`, ROY, and the CCDC Seventh CSP Blind Test. The literature thoroughly documents failures in sub-kJ/mol polymorph discrimination, intramolecular-versus-intermolecular error cancellation in conformational polymorphs, variable-cell volume drift, pharmaceutical salts and cocrystals, solid-state proton transfer, and collective polymorphic phase transitions, while providing almost no coverage of non-stoichiometric pharmaceutical channel-hydrate dehydration phase boundaries or drug–polymer amorphous solid dispersions ($T_g$ and miscibility).

## Sub-kcal/mol Polymorph Mis-Ranking, Resolution Floors, and Missing Long-Range Interactions

- **One Size Fits All? Development of the CPOSS209 Data Set of Experimental and Hypothetical Polymorphs for Testing Computational Modeling Methods** — Louise S. Price, Matteo Paloni, Matteo Salvalaglio, et al. (2025), *Crystal Growth & Design*.
  - **Identifiers:** DOI: `10.1021/acs.cgd.5c00255`; URL: `https://doi.org/10.1021/acs.cgd.5c00255`.
  - **Claim:** General-purpose foundation models (`MACE-MP-0` and `MACE-OFF23`) misrank experimental and energetically competitive CSP-generated polymorphs across the 209 crystal structures of 20 small drug-like molecules and precursors in `CPOSS209`. As the abstract notes, "The use of this data set for a preliminary test of modeling methods is illustrated for two Machine Learned Foundation Models, MACE-MP-0 and MACE-OFF23. The challenges in modeling the putative and observed polymorphs for a range of molecules, their energies, and the possible level of agreement with experimental data are illustrated".
  - **What was tested:** `MACE-MP-0` and `MACE-OFF23` against periodic dispersion-corrected plane-wave DFT (`PBE+TS`) and anisotropic multipole/exp-6 CSP references across 209 experimental and hypothetical polymorphs of 20 organic molecules (6–17 polymorphs each, including acridine and small drug molecules).
  - **Relevance:** Solid phase; directly tests small drug molecules and organic pharmaceutical precursors.
  - **Proposed fix:** Introduces `CPOSS209` as a diagnostic benchmark to expose ranking failures before deploying models in CSP, without proposing a new NNP architecture.
  - **Citation status:** checked.

- **MolCryst-MLIPs: A Machine-Learned Interatomic Potentials Database for Molecular Crystals** — Adam Lahouari, Shen Ai, Jihye Han, et al. (2026), *Journal of Chemical Theory and Computation* / *arXiv*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00735`; arXiv: `2604.13897`; URL: `https://arxiv.org/abs/2604.13897`.
  - **Claim:** Off-the-shelf foundation models (`MACE-MH-1` with `omol` head, `Orb-d3-v2`, and `UMA-m-1p1` with `omc` head) fail to resolve sub-kJ/mol polymorphic energy landscapes: `MACE-MH-1 (omol)` predicts flat landscapes (coumarin, pyrazinamide), inverts isonicotinamide stability, or places low-energy niacinamide polymorphs $>7\text{ kJ/mol}$ above the minimum; `Orb-d3-v2` yields qualitatively wrong rankings in most systems; and `UMA (omc)` collapses distinct polymorphs within its own MAE floor. The abstract states: "Benchmarked against three state-of-the-art foundation models on the DFT-labelled polymorph set, only the fine-tuned models resolve the polymorphic energy landscape".
  - **What was tested:** Zero-shot `MACE-MH-1 (omol)`, `UMA (omc)`, and `Orb (d3-v2)` versus system-specific fine-tuned MACE models across polymorphic sets of nine organic/pharmaceutical crystals (benzamide, benzoic acid, coumarin, durene, isonicotinamide, nicotinic acid, niacinamide, pyrazinamide, and resorcinol) against periodic `PBE+D4` DFT references.
  - **Relevance:** Solid phase; directly evaluates active pharmaceutical ingredients (vitamins/drugs such as niacinamide, pyrazinamide, and isonicotinamide) and classic pharmaceutical coformers.
  - **Proposed fix:** System-specific active-learning fine-tuning of `MACE-MH-1 (omol)` using an Automated Machine Learning Pipeline (`AMLP`) over multi-temperature AIMD and failed NVT configurations, reaching $0.141\text{ kJ mol}^{-1}\text{ atom}^{-1}$ energy MAE and $0.648\text{ kJ mol}^{-1}\text{ Å}^{-1}$ force MAE.
  - **Citation status:** checked.

- **The Acridine Polymorph Landscape: Characterization and Selective Control by Additives** — Adam Lahouari, Hengyu Zhou, Nikolaos Galanakis, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2610.37597`; arXiv: `2610.37597`; URL: `https://arxiv.org/abs/2610.37597`.
  - **Claim:** Standard foundation MLIPs (including `MACE-MP-0`, `MACE-OFF23`, `MACE-MH-1`, `UMA-m-1.1`, and `Orb-d3-v2`) cannot resolve the shallow relative lattice energy differences across the seven unsolvated polymorphs of acridine. The authors report that "The subtle energy differences between acridine polymorphs cannot be captured with any of the standard MLIP foundation models, making fine-tuning a necessary step to obtain reliable energetics".
  - **What was tested:** Standard foundation models (`UMA-m-1.1`, `Orb-d3-v2`, `MACE-MP-0`, `MACE-OFF23`, `MACE-MH-1`) and a custom fine-tuned `MACE-MH-1` model across seven experimental unsolvated polymorphs and predicted structures of acridine (plus mixed crystals with additives), against periodic DFT and melt-crystallization experiments.
  - **Relevance:** Solid phase; organic heterocyclic crystal with 7+ polymorphs widely used as a pharmaceutical/organic polymorphism benchmark.
  - **Proposed fix:** Fine-tuning `MACE-MH-1 (omol)` on a bespoke acridine dataset via `AMLP` combined with regularized thermodynamic integration for anharmonic free energies.
  - **Citation status:** checked.

- **A foundation model for atomistic materials chemistry** — Ilyes Batatia, Philipp Benner, Yuan Chiang, et al. (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0297006`; arXiv: `2401.00096`; URL: `https://doi.org/10.1063/5.0297006`.
  - **Claim:** While inorganic-crystal-trained `MACE-MP-0` (augmented with D3BJ) runs stable dynamics across broad chemistry, its zero-shot cohesive/lattice energy errors on molecular crystals remain far larger than polymorph energy splittings, giving MAEs of $459\text{ meV}$ ($\sim 10.6\text{ kcal/mol}$) on `X23` and $190\text{ meV}$ ($\sim 4.4\text{ kcal/mol}$) on `DMC-ICE13` absolute lattice energies against `PBE+D3(BJ)`.
  - **What was tested:** `MACE-MP-0` (+D3BJ) evaluated on `S66` dimers, `X23` (23 organic molecular crystals), and `DMC-ICE13` (13 ambient and high-pressure ice polymorphs) against VASP `PBE-D3(BJ)` DFT reference calculations.
  - **Relevance:** Solid and gas phases; evaluates organic molecular crystals (`X23`) and hydrogen-bonded polymorphs (`DMC-ICE13`).
  - **Proposed fix:** Fine-tuning `MACE-MP-0` on small target-domain DFT datasets or training dedicated organic models (`MACE-OFF`).
  - **Citation status:** checked.

- **Data-efficient fine-tuning of foundational models for first-principles quality sublimation enthalpies** — Harveen Kaur, Flaviano Della Pia, Ilyes Batatia, et al. (2025), *Faraday Discussions*.
  - **Identifiers:** DOI: `10.1039/d4fd00107a`; arXiv: `2405.20217`; URL: `https://doi.org/10.1039/d4fd00107a`.
  - **Claim:** Predicting sublimation enthalpies and polymorph stabilities of molecular crystals requires sub-kJ/mol PES accuracy and finite-temperature sampling that unrefined foundation models and conventional system-specific MLPs (which suffer $>1\text{ kJ/mol}$ out-of-sample errors) do not achieve out-of-the-box. As the abstract notes, "predicting these quantities at first-principles accuracy – even with the aid of machine learning potentials – is a challenge that requires sub-kJ/mol accuracy in the potential energy surface and finite-temperature sampling".
  - **What was tested:** Zero-shot versus fine-tuned `MACE-MP-0` on ice polymorphs (`Ih` and `DMC-ICE13` phases) against `revPBE-D3`, Random Phase Approximation (RPA), and experimental sublimation enthalpies and NPT densities.
  - **Relevance:** Solid and gas phases; hydrogen-bonded molecular crystal polymorphs directly analogous to pharmaceutical hydrates and H-bonded organic solids.
  - **Proposed fix:** Fine-tuning `MACE-MP-0` on just a few tens of periodic structures (including RPA-level labels), achieving sub-kJ/mol sublimation enthalpy accuracy and $<1\%$ NPT density error.
  - **Citation status:** checked.

- **Accurate and efficient machine learning interatomic potentials for finite temperature modelling of molecular crystals** — Flaviano Della Pia, Benjamin X. Shi, Venkat Kapil, et al. (2025), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d5sc01325a`; arXiv: `2502.15530`; URL: `https://doi.org/10.1039/d5sc01325a`.
  - **Claim:** Accurate finite-temperature sublimation enthalpies of organic and pharmaceutical crystals remain blocked for standard MLIP workflows by "(i) the need for thousands of *ab initio* quality reference structures to generate training data; and (ii) the sometimes unreliable nature of density functional theory, the main technique for generating such data". Standard GGA functionals and unrefined foundation models fail to reach sub-chemical accuracy relative to Diffusion Monte Carlo (`DMC`) and experiment without careful functional selection and system-specific adaptation.
  - **What was tested:** `MACE-MP-0b3` fine-tuned on `vdW-DF2` / `revPBE-D3` selected against `X23-DMC` quantum Monte Carlo benchmarks, tested across all 23 `X23` organic crystals, ice polymorphs, squaric acid, aspirin, and paracetamol under QHA, anharmonic MD, and path-integral nuclear quantum effects.
  - **Relevance:** Solid and gas phases; directly models organic crystals (`X23`) and marketed pharmaceuticals (aspirin and paracetamol).
  - **Proposed fix:** Benchmarking reference DFT against `DMC` first to eliminate DFT functional bias, then fine-tuning `MACE-MP-0b3` on $\sim 200$ structures per crystal and including anharmonic and nuclear quantum corrections.
  - **Citation status:** checked.

- **Data-efficient machine learning for molecular crystal structure prediction** — Simon Wengert, Gábor Csányi, Karsten Reuter, et al. (2021), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/d0sc05765g`; URL: `https://doi.org/10.1039/d0sc05765g`.
  - **Claim:** Early demonstration that direct short-range ML potentials trained solely on periodic DFT require prohibitive amounts of high-level periodic reference data and miss long-range electrostatics and collective many-body dispersion (MBD) essential for ranking van der Waals- and hydrogen-bonded polymorphs.
  - **What was tested:** Gaussian Approximation Potentials (`GAP`) in a $\Delta$-ML scheme over a density-functional tight-binding (`DFTB`) baseline versus `PBE+MBD` and `SCS-MP2` across `X23` and polymorphic organic CSP landscapes (including coumarin).
  - **Relevance:** Solid phase; organic molecular crystals (`X23`) and pharmaceutical/natural-product polymorphs (coumarin).
  - **Proposed fix:** $\Delta$-ML combining a fast physical long-range baseline (`DFTB+MBD`) with a short-range local ML correction.
  - **Citation status:** checked.

- **MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry** — Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. (2026), *arXiv* *(counter-evidence / mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2602.19411`; arXiv: `2602.19411`; URL: `https://arxiv.org/abs/2602.19411`.
  - **Claim:** Purely local message-passing MLIPs (and speed-optimized biomolecular models such as `SO3LR` and `FENNIX-BIO-2`) lose accuracy on molecular crystal lattice energies (`X23-DMC` and `CPOSS209`) because local descriptors miss long-range electrostatics and polarization. Conversely, as counter-evidence showing this limitation can be architectural rather than fundamental, "inclusion of long-range electrostatics leads to a large improvement in the description of non-covalent interactions and supramolecular complexes over non-electrostatic models, including sub-kcal/mol prediction of molecular crystal formation energy in the X23-DMC dataset".
  - **What was tested:** `MACE-POLAR-1` (trained on 100M `OMol25` hybrid DFT calculations) compared against short-range MACE models, `SO3LR`, and `FENNIX-BIO-2` on `X23-DMC` (Diffusion Monte Carlo references) and `CPOSS209` ($\omega\text{B97M-D3(BJ)}$ with 1-body $\text{CCSD(T)}$ corrections).
  - **Relevance:** Solid and gas phases; `X23` organic crystals and `CPOSS209` drug-like polymorphs.
  - **Proposed fix:** Extending equivariant message passing with self-consistent polarizable charge/spin densities and learnable Fukui-function charge equilibration (`MACE-POLAR-1`).
  - **Citation status:** checked.

- **Toward Routine CSP of Pharmaceuticals: A Fully Automated Protocol Using Neural Network Potentials** — Zachary L. Glick, Derek P. Metcalf, and Scott F. Swarthout (2025), *arXiv* *(mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2507.16218`; arXiv: `2507.16218`; URL: `https://arxiv.org/abs/arXiv:2507.16218`.
  - **Claim:** In large-scale pharmaceutical CSP ranking benchmarks, general-purpose NNPs still fall short of standalone DFT replacement: `Egret-1` scores only 50% on Top-10 experimental polymorph retention, and scaling `UMA` from small to medium ("which is trained on the same data as the smaller UMA model, fares no better at this CSP ranking task while being much more expensive") yields no ranking improvement, pointing to architectural rather than parameter-count bottlenecks. Meanwhile, their bespoke many-body NNP (`Lavo-NN`) paired with final periodic DFT reranking recovers all 110 $Z'=1$ polymorphs across 49 drug-like molecules.
  - **What was tested:** `Lavo-NN`, `UMA` (small and medium 1.1), `AIMNet2`, `Egret-1`, and `GFN2-xTB` against periodic `PBE`/`PBE0` DFT and experimental CSD polymorphs across 49 drug-like molecules (including rotigotine, mebendazole, fenofibrate, progesterone, omaveloxolone, deucravacitinib, and zuranolone).
  - **Relevance:** Solid phase; directly targets marketed small-molecule pharmaceuticals.
  - **Proposed fix:** Many-body-expansion architecture separating cost-effective intramolecular message passing from physically motivated dimer interactions (`Lavo-NN`), followed by DFT reranking of top candidates.
  - **Citation status:** checked.

## Conformational Polymorph "Delusion" and Intramolecular vs. Intermolecular Accuracy Trade-Offs

- **DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials** — Laurence I. Midgley, Chen Lin, J. Harry Moore, et al. (2026), *arXiv* *(mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2605.28905`; arXiv: `2605.28905`; URL: `https://arxiv.org/abs/2605.28905`.
  - **Claim:** Single-head foundation models suffer complementary failures on flexible conformational polymorphs such as ROY: `UMA-OMC` (trained on `PBE+D3` crystal trajectories) misranks ROY polymorphs due to inaccurate GGA intramolecular conformer energies, whereas `MACE-POLAR-1` (trained on hybrid-DFT `OMol25` molecules/clusters) "ranks Form Y within 2.5 kJ/mol of the minimum, outperforming UMA-OMC and B86bPBE-XDM due to superior intramolecular accuracy. However, it performs worse than CSP-MACE-Å and B86bPBE-XDM+$\Delta$SCS-MP2D indicating intermolecular accuracy is limiting".
  - **What was tested:** `CSP-MACE-Å`, `MACE-POLAR-1`, and `UMA-OMC` across ROY, 19 AstraZeneca pharmaceutical CSP compounds (including sulfathiazole, mexiletine HCl, AZD1305, and AZD5462), and 28 CSP Blind Test compounds (including salts and cocrystals), benchmarked against `B86bPBE-XDM`, `PBE-NP`, `B86bPBE-XDM+ΔSCS-MP2D`, and experiment.
  - **Relevance:** Solid phase; directly evaluates industrial AstraZeneca drug candidates, conformational polymorphs (ROY, sulfathiazole), and pharmaceutical salts (mexiletine HCl).
  - **Proposed fix:** Explicitly decomposing crystal energy into a hybrid-DFT (`OMol25`)-trained `MACE-POLAR` intramolecular potential plus an intermolecular model combining `MACE-POLAR`, analytical long-range `XDM` dispersion, and a $\Delta$-model trained on 50,000 `B86bPBE-XDM` crystal intermolecular energies, followed by harmonic free-energy reranking (`CSP-MACE-Å`).
  - **Citation status:** checked.

- **FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms** — Vahe Gharakhanyan, Yi Yang, Luis Barroso-Luque, et al. (2025), *arXiv* *(mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2508.02641`; arXiv: `2508.02641`; URL: `https://arxiv.org/abs/2508.02641`.
  - **Claim:** As counter-evidence on rigid molecules, `UMA-OMC` relaxes and ranks experimental polymorphs of 28 mostly rigid organic crystals within $5\text{ kJ/mol}$ of the global minimum without system-specific tuning. However, on flexible conformational polymorphs exemplified by ROY, `UMA-OMC` inherits `PBE+D3` intramolecular delocalization error and misranks twisted versus planar conformers unless a gas-phase monomer correction from hybrid-DFT-trained `UMA-OMol` ($\Delta\text{UMA} = E_{\text{conformer}}^{\text{UMA-OMol}} - E_{\text{conformer}}^{\text{UMA-OMC}}$) and 300 K quasi-harmonic free energies are applied.
  - **What was tested:** `UMA` (`UMA-OMC` alone and `UMA-OMC + ΔUMA-OMol` with QHA free energies) on 28 mostly rigid organic crystals plus the 10 $Z'=1$ polymorphs of ROY against `PBE-D3` and experimental CSD structures.
  - **Relevance:** Solid phase; organic crystals and ROY (a synthetic precursor to the antipsychotic drug olanzapine and the canonical conformational-polymorph benchmark).
  - **Proposed fix:** Dual-head monomer $\Delta$-correction replacing `UMA-OMC` intramolecular conformer energies with hybrid-DFT `UMA-OMol` conformer energies ($E_{\text{crystal}}^{\text{UMA}+\Delta\text{UMA}}$) plus quasi-harmonic free-energy ranking.
  - **Citation status:** checked.

- **Machine-Learned NMR Shieldings in Molecular Solids with Built-In Hybrid-Functional Molecular Corrections** — Matthias Kellner, Ruben Rodriguez-Madrid, Jacob B. Holmes, et al. (2026), *The Journal of Physical Chemistry Letters* *(mixed)*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.6c02955`; arXiv: `2608.21313`; URL: `https://doi.org/10.1021/acs.jpclett.6c02955`.
  - **Claim:** Crystal geometries generated at the `PBE` GGA level (the training reference used by most periodic crystal MLIPs) retain systematic covalent bond-length biases relative to experiment that propagate into large solid-state NMR chemical-shift errors (e.g., `ShiftML3` $^{13}\text{C}$ RMSE of $2.44\text{ ppm}$ and $^{15}\text{N}$ RMSE of $7.24\text{ ppm}$ on PBE geometries, and $>10\text{ ppm}$ errors on hard sites such as $\beta$-testosterone monohydrate and sucrose). Relaxing crystals instead with `PET-MOLS` (trained on hybrid `PBE0+MBD`) and scoring with `ShiftML4` cuts $^{13}\text{C}$ and $^{15}\text{N}$ errors by $\sim 40\%$ and $\sim 50\%$ to $1.5\text{ ppm}$ and $3.7\text{ ppm}$, respectively.
  - **What was tested:** `PET-MOLS` (`PBE0+MBD`-trained organic crystal MLIP) compared against `PBE-D3`/`PBE-D2` DFT geometries, `MACE-POLAR-1`, and `UMA-OMOL` for solid-state $^{1}\text{H}$, $^{13}\text{C}$, and $^{15}\text{N}$ NMR crystallography against experimental MAS NMR chemical shifts.
  - **Relevance:** Solid phase; organic molecular solids, carbohydrates, and steroid hydrates ($\beta$-testosterone monohydrate, sucrose).
  - **Proposed fix:** Training organic crystal MLIPs on hybrid `PBE0+MBD` reference data (`PET-MOLS`) paired with monomer-corrected hybrid shielding models (`ShiftML4`).
  - **Citation status:** checked.

- **Accessible hybrid DFT-quality NMR crystallography via gas-phase machine learning interatomic potentials** — Shubha S. Gunaga, Robert W. Schurko, Sean T. Holmes, et al. (2026), *Chemical Science* *(counter-evidence / mixed)*.
  - **Identifiers:** DOI: `10.1039/d6sc04941a`; ChemRxiv: `10.26434/chemrxiv.15000992/v2`; URL: `https://doi.org/10.1039/d6sc04941a`.
  - **Claim:** Periodic crystal-trained `UMA-omc` reproduces only `PBE-D3` structural quality (`ShiftML3` $^{13}\text{C}$ RMSE $2.3\text{ ppm}$, $^{15}\text{N}$ RMSE $6.8\text{ ppm}$), whereas gas-phase hybrid-DFT-trained models (`UMA-omol` and `MACE-POLAR-1`, trained on `OMol25` at the $\omega\text{B97M-V}$ level) provide superior intramolecular bond lengths in crystals, lowering `ShiftML3` $^{13}\text{C}$ RMSE to $1.78\text{–}1.84\text{ ppm}$ and cleanly discriminating the monoclinic and orthorhombic zwitterionic polymorphs of L-histidine.
  - **What was tested:** `UMA-omc`, `UMA-omol`, and `MACE-POLAR-1` crystal geometry refinements coupled with `ShiftML3` and `GIPAW` against hybrid periodic/cluster DFT and experimental MAS-DNP $^{1}\text{H}$, $^{13}\text{C}$, and $^{15}\text{N}$ NMR data on organic crystals including L-histidine polymorphs.
  - **Relevance:** Solid phase; organic and biomolecular amino-acid zwitterionic polymorphs (L-histidine).
  - **Proposed fix:** Using hybrid-functional gas-phase-trained polarizable/universal MLIPs (`MACE-POLAR-1` or `UMA-omol`) rather than GGA-trained crystal MLIPs for local bond-geometry refinement in NMR crystallography.
  - **Citation status:** checked.

- **Exploring celecoxib polymorph landscape using AIMNet2 machine learning interatomic potential** — Peikun Zheng, Yuriy A. Abramov, Changquan Calvin Sun, et al. (2026), *Chemical Science* *(mixed)*.
  - **Identifiers:** DOI: `10.1039/d5sc09784c`; URL: `https://doi.org/10.1039/d5sc09784c`.
  - **Claim:** Resolving the polymorphic landscape and mechanical/elastic properties of flexible sulfonamide pharmaceuticals such as celecoxib (Forms I–III, plus $Z' > 1$ candidates) cannot rely on static zero-shot potentials alone, requiring active-learning refinement of `AIMNet2` together with zero-point and quasi-harmonic 300 K thermal-expansion free-energy corrections.
  - **What was tested:** Active-learning-refined `AIMNet2` (with ZPE, harmonic, and quasi-harmonic 300 K free energies) against periodic `PBE+MBD` DFT and experimental polymorphs I–III of celecoxib.
  - **Relevance:** Solid phase; directly studies a blockbuster marketed COX-2 inhibitor drug (celecoxib).
  - **Proposed fix:** System-focused active-learning refinement of `AIMNet2` paired with GPU-accelerated structure generation and quasi-harmonic thermal expansion.
  - **Citation status:** checked.

## Missing Stress Tensors, Unit-Cell Volume Drift, and Excessive Cell Compression

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society* *(mixed)*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099`; arXiv: `2312.15211`; URL: `https://doi.org/10.1021/jacs.4c07099`.
  - **Claim:** Exposes two key limitations for older and neutral-only organic potentials in crystals: first, "for the ANI-2x force field it was not possible to fully relax the crystal geometries, because the model cannot predict stresses," and even on fixed DFT cells `ANI-2x` yields a large $20.5\text{ kJ/mol}$ ($4.9\text{ kcal/mol}$) sublimation enthalpy MAE on `X23`; second, `MACE-OFF` itself is restricted strictly to neutral closed-shell molecules of 10 elements (`H, C, N, O, F, P, S, Cl, Br, I`) with a purely local cutoff ($\le 5\text{ Å}$), excluding ionic salts and metals. As counter-evidence for neutral van der Waals/H-bonded crystals, `MACE-OFF23(M)` can compute virial stresses without periodic training labels and achieves a $7.5\text{ kJ/mol}$ ($1.8\text{ kcal/mol}$) sublimation enthalpy MAE on `X23`.
  - **What was tested:** `MACE-OFF23` (Small, Medium, Large) and `ANI-2x` on unit-cell relaxations, phonons, and finite-temperature sublimation enthalpies of the `X23` organic crystal benchmark against DFT and experiment.
  - **Relevance:** Solid, liquid, and gas phases; neutral organic molecular crystals (`X23`) and drug-like molecules.
  - **Proposed fix:** Higher-order equivariant message passing trained on $\omega\text{B97M-D3(BJ)}$/`def2-TZVPPD` dimers and clusters with differentiable edge-vector virials (`MACE-OFF`), while noting long-range electrostatics and charged species remain outside its scope.
  - **Citation status:** checked.

- **Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation** — Elias L. Mann, Corin C. Wagen, Jonathon E. Vandezande, et al. (2025), *arXiv* *(mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2504.20955`; arXiv: `2504.20955`; URL: `https://arxiv.org/abs/2504.20955`.
  - **Claim:** Benchmarking periodic variable-cell optimizations on `X23b` reveals catastrophic unit-cell volume drift and lattice-energy failure for zero-shot gas-phase `AIMNet2`, which gives an $18.52\%$ cell-volume mean absolute percent error (MAPE) and a $9.44\text{ kcal/mol}$ lattice-energy MAE (worse than semi-empirical `GFN2-xTB` at $7.76\%$ volume MAPE and $5.38\text{ kcal/mol}$ MAE). Gas-phase-trained `Egret-1` (`2.61\text{ kcal/mol}` MAE, `4.38%` volume MAPE) and `MACE-MP-0b2-L` with D3BJ (`3.47\text{ kcal/mol}` MAE, `3.03%` volume MAPE) still lag composite periodic DFT (`r2SCAN-3c`: `0.97\text{ kcal/mol}` MAE, `3.68%` volume MAPE).
  - **What was tested:** `AIMNet2`, `Egret-1`, `MACE-MP-0b2-L` (with and without D3BJ), and `GFN2-xTB` against `r2SCAN-3c`, `PBE-D4`, and back-corrected experimental lattice energies and unit-cell volumes on the 23 organic crystals of `X23b`.
  - **Relevance:** Solid and gas phases; `X23b` organic molecular crystals motivated explicitly by pharmaceutical polymorph risks such as ritonavir.
  - **Proposed fix:** Training higher-capacity equivariant MACE architectures (`Egret-1`) on curated hybrid-DFT bioorganic datasets, while highlighting periodic condensed-phase interactions and long-range electrostatics as open lacunae.
  - **Citation status:** checked.

- **NNP Arena: X23b Periodic Molecular-Crystal Benchmark** — Rowan Scientific (2025), *Rowan Benchmarks (Blog / Benchmark Report)* *(mixed)*.
  - **Identifiers:** DOI: `null`; URL: `https://www.rowansci.com/benchmarks`.
  - **Claim:** In standardized `X23b` periodic crystal relaxations, `UMA Small 1.1` using its `OMC` crystal head (`PBE+D3`-trained) exhibits a larger unit-cell volume drift ($4.79\%$ MAPE, $1.57\text{ kcal/mol}$ lattice-energy MAE) than `UMA Small 1.1` using its gas-phase hybrid-DFT `OMol` head ($2.70\%$ volume MAPE, $1.43\text{ kcal/mol}$ MAE), while scaling up to `UMA Medium 1.1 (OMol)` unexpectedly worsens `X23b` lattice-energy MAE to $2.23\text{ kcal/mol}$ ($3.02\%$ volume MAPE).
  - **What was tested:** `UMA Small 1.1 (OMol)`, `UMA Medium 1.1 (OMol)`, `UMA Small 1.1 (OMC)`, `Egret-1`, `AIMNet2`, and `MACE-MP-0b2(Large)-D3BJ` against `r2SCAN-3c` and revised experimental `X23b` reference lattice energies and unit-cell volumes.
  - **Relevance:** Solid phase; 23 organic molecular crystals (`X23b`).
  - **Proposed fix:** None (live public benchmark leaderboard isolating periodic cell-relaxation and lattice-energy trade-offs across model heads).
  - **Citation status:** checked *(marked as blog/benchmark report)*.

- **Benchmarking machine learning force fields for geometry optimization of high-energy molecular crystals** — Musiha Mahfuza Mukta, Osman Goni Ridwan, Romain Perriot, et al. (2026), *RSC Advances* *(mixed)*.
  - **Identifiers:** DOI: `10.1039/d6ra08562h`; URL: `https://doi.org/10.1039/d6ra08562h`.
  - **Claim:** Direct full-cell geometry relaxation of $>14{,}000$ high-energy organic crystals causes hundreds of optimization/connectivity failures for materials-trained `MACE` (`MACE-MP`, still leaving 283 failed structures or $2.01\%$ even after `GAFF` pre-relaxation) and rare but unpreventable failures for `MACE-OFF` (8 direct failures, 3 after `GAFF`) and `UMA` (9 direct failures, 6 after `GAFF`). Critically, the authors report that "some MLIP failures are associated with excessive cell compression and cannot be prevented by GAFF pre-relaxation alone," alongside unintended breaking of molecular connectivity in strained or nitro/azo-rich crystals excluded from `OMC25`.
  - **What was tested:** Pretrained `MACE` (`MACE-MP`), `MACE-OFF`, and `UMA` (both directly and preceded by classical `GAFF` pre-relaxation) across $>14{,}000$ periodic high-energy organic molecular crystals.
  - **Relevance:** Solid phase; nitrogen- and oxygen-rich organic molecular crystals (relevant to energetic motifs and strained/heteroatom-dense organic polymorph screening where topology-free MLIPs break covalent bonds under cell compression).
  - **Proposed fix:** Pre-relaxing initial crystal structures with a topology-preserving classical force field (`GAFF`) before MLIP cell relaxation reduces failure counts and computational cost, though excessive-compression sinks still require better short-range/high-pressure training data.
  - **Citation status:** checked.

- **The good, the bad, and the ugly of atomistic learning for 'clusters-to-bulk' generalization** — Mikołaj J. Gawkowski, Mingjia Li, Benjamin X. Shi, et al. (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/ae3c57`; arXiv: `2509.16601`; URL: `https://doi.org/10.1088/2632-2153/ae3c57`.
  - **Claim:** Training or transfer-learning MLIPs on finite gas-phase molecular clusters to simulate periodic molecular crystals (`ice-Ih`) without force supervision and multi-fidelity regularization produces deceptive failure modes: "training only on energies introduces artefacts: stable trajectories and low energy errors conceal large force errors, leading to inaccurate microscopic observables".
  - **What was tested:** Differential learning, single-fidelity transfer learning, and multi-fidelity transfer learning from finite molecular clusters to periodic bulk crystalline `ice-Ih` (evaluating both energy+force and energy-only regimes against ground-truth finite-temperature observables).
  - **Relevance:** Gas-cluster-to-solid transfer; explains why molecular cluster potentials degrade in periodic crystalline MD and structural observables even when energetics appear stable.
  - **Proposed fix:** Multi-fidelity transfer learning regularized jointly on both energies and atomic forces when bridging cluster quantum chemistry to bulk crystals.
  - **Citation status:** checked.

## Pharmaceutical Salts, Cocrystals, and Hydrogen-Bonded Proton-Transfer Failures

- **Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs** — Cameron J. Nickerson and Erin R. Johnson (2025), *Physical Chemistry Chemical Physics*.
  - **Identifiers:** DOI: `10.1039/d5cp00593k`; URL: `https://doi.org/10.1039/d5cp00593k`.
  - **Claim:** Zero-shot `MACE-OFF23(M)` works well on neutral organic crystals resembling its `SPICE` training set, but fails severely on pharmaceutical/organic salts, unusual functional groups, and excluded elements (`B, Si, Cu`), while generating spuriously large initial forces on certain targets (such as Blind Test Target XXII). As the authors state: "The performance of MACE-OFF23(M) is found to be highly dependent on the particular compound, providing good accuracy for compounds similar to those in its training set, but failing dramatically for compounds containing unusual functional groups (such as diazo) and organic salts. Physically motivated inclusion of long-range electrostatic interactions remains an open problem for development of foundational machine-learned potentials".
  - **What was tested:** `MACE-OFF23(M)` (`MACE//MACE` and composite `DFT//MACE` protocols) across candidate crystal landscapes of 28 compounds from the first seven CCDC CSP Blind Tests (spanning rigid/flexible molecules, cocrystals, and salts; 3 further targets had to be omitted due to `B, Si, Cu`) plus 12 helicenes, benchmarked against periodic `B86bPBE-XDM` and `B86bPBE0-XDM` DFT.
  - **Relevance:** Solid phase; directly tests pharmaceutical-like CSP blind-test compounds, cocrystals, and organic salts.
  - **Proposed fix:** Recommends composite `DFT//MACE` single-point reranking only for neutral in-domain chemistry, and calls for physically motivated long-range electrostatics and broader ionic/functional-group training data for organic salts.
  - **Citation status:** checked.

- **Open Molecular Crystals 2025 (OMC25) dataset and models** — Vahe Gharakhanyan, Luis Barroso-Luque, Yi Yang, et al. (2026), *Scientific Data* *(mixed)*.
  - **Identifiers:** DOI: `10.1038/s41597-026-06628-2`; arXiv: `2508.02651`; URL: `https://doi.org/10.1038/s41597-026-06628-2`.
  - **Claim:** Introduces 27 million `PBE+D3` crystal relaxation frames across $\sim 50{,}000$ organic molecules and trains `eSEN` and `UMA` crystal potentials, but explicitly documents in its *Limitations* section that `OMC25` covers **only** neutral, single-component, pristine $Z'=1$ crystals of 12 elements (`PBE+D3`), omitting all pharmaceutical salts, cocrystals, hydrates, solvates, $Z' > 1$ structures, energetic bond motifs, and frames where proton transfer or covalent connectivity changes occurred.
  - **What was tested:** `eSEN` (`eSEN-S-OMC`) and `UMA` models trained and benchmarked on `OMC25` relaxation trajectories against `PBE+D3` periodic DFT.
  - **Relevance:** Solid phase; foundational training corpus underlying `UMA-OMC` and `eSEN-OMC` for organic molecular crystals, explaining why downstream users hit OOD failures on pharmaceutical salts, cocrystals, and solvates.
  - **Proposed fix:** Identifies future dataset expansion to multi-component crystals (cocrystals, salts, hydrates, solvates), $Z' > 1$ packings, and higher-rung DFT functionals beyond `PBE+D3`.
  - **Citation status:** checked.

- **The use of machine learning interatomic potentials for the verification of experimental molecular crystal structures** — Michal Hušák, František Fňukal, and Jan Čejka (2026), *IUCrJ* *(failure / mixed)*.
  - **Identifiers:** DOI: `10.1107/S2052252526006949`; URL: `https://doi.org/10.1107/S2052252526006949`.
  - **Claim:** Deploying `UMA` (trained on `OMC25`) across the Cambridge Structural Database (CSD) exposes major practical blind spots and PES artifacts: first, "Due to the limitations of the MLIP available when this study commenced, ionic compounds, salts and metal-containing structures were excluded. The current methodology cannot process disordered structures, and available computational resources limit the maximum unit-cell volume that can be treated to 4000 Å³". Second, across the 216,919 remaining neutral organic crystals, optimization revealed both experimental CSD errors and "limitations in the reliability of the MLIP PES calculations. For 1867 crystal structures, bond-pattern change was observed, while 3331 structures showed a root-mean-square Cartesian displacement greater than 0.25 Å".
  - **What was tested:** `UMA` (`OMC25`-trained; plus preliminary benchmarks of `MACE-OFF23` S/M/L, `MACE-OFF24(M)`, and `MACE-LES`) on full geometry optimizations of 216,919 prefiltered experimental organic crystal structures from the CSD.
  - **Relevance:** Solid phase; largest-scale test to date of a foundation MLIP on experimental organic and drug-like crystals in the CSD.
  - **Proposed fix:** Discusses extending MLIPs with explicit charge/electrostatic handling (such as Latent Ewald Summation) for ionic/salt crystals and specialized hardware memory management for large unit cells.
  - **Citation status:** checked.

- **OMC-bench and AtomBit-OMC: task-aligned benchmarks and robust, interpretable machine-learned interatomic potentials for organic molecular crystals** — Muyu Lu, Chengxi Zhao, Siyu Hu, et al. (2026), *npj Computational Materials* *(mixed)*.
  - **Identifiers:** DOI: `10.1038/s41524-026-02315-3`; URL: `https://doi.org/10.1038/s41524-026-02315-3`.
  - **Claim:** Off-the-shelf general-purpose and foundation MLIPs exhibit a pronounced transfer gap across practical organic crystal tasks—showing elevated structural-recovery failure rates in multi-component cocrystal relaxations, degraded out-of-distribution stress/force predictions in large unit cells, lattice-dynamics errors, and polymorph mis-ranking. As the abstract summarizes: "Benchmarking off-the-shelf MLIPs reveals a clear transfer gap, with improved but still task-dependent performance at foundation scale".
  - **What was tested:** Off-the-shelf universal/foundation MLIPs versus domain-trained models and `AtomBit-OMC` across four `OMC-bench` tasks: large-cell OOD force/stress prediction, lattice dynamics, cocrystal relaxation, and polymorph energy ranking.
  - **Relevance:** Solid phase; directly tests organic molecular crystals, polymorphs, and multi-component cocrystals (`H, B, C, N` + 7 other elements from 303,000 CSD seed crystals).
  - **Proposed fix:** Training on 2.07M near-equilibrium to strongly perturbed CSD-derived crystal configurations (`OMC-train`) using `AtomBit-OMC` (an $\text{SE}(3)$-equivariant Cartesian-tensor network with physics-informed gating), which achieves the lowest cocrystal relaxation failure rate.
  - **Citation status:** checked.

- **A Hybrid Machine Learning Approach for Structure Stability Prediction in Molecular Co-crystal Screenings** — Simon Wengert, Gábor Csányi, Karsten Reuter, et al. (2022), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.2c00343`; URL: `https://doi.org/10.1021/acs.jctc.2c00343`.
  - **Claim:** Pharmaceutical cocrystals combining an active pharmaceutical ingredient (API) with diverse coformers feature large multi-component unit cells and directional supramolecular interactions where purely local ML potentials fail unless long-range electrostatics and dispersion are supplied explicitly. The abstract emphasizes: "Crucially, these ML potentials need to account for the description of long-range interactions, which are essential for the stability and structure of molecular crystals".
  - **What was tested:** $\Delta$-ML (`GAP` over a long-range physical `DFTB` baseline) versus standalone baseline and periodic dispersion-corrected DFT across variable-stoichiometry cocrystals of an API with multiple coformers, including ambient-temperature MD.
  - **Relevance:** Solid phase; directly targets pharmaceutical API + coformer cocrystal virtual screening.
  - **Proposed fix:** $\Delta$-ML pairing short-range machine-learned corrections with a fast physical baseline (`DFTB` + dispersion) that captures long-range electrostatics and dispersion.
  - **Citation status:** checked.

- **Quantum-corrected NMR crystallography at scale** — Matthias Kellner, Ruben Rodriguez-Madrid, Jacob B. Holmes, et al. (2026), *arXiv* *(mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2603.06236`; arXiv: `2603.06236`; URL: `https://arxiv.org/abs/2603.06236`.
  - **Claim:** Static 0 K crystal optimizations (even with hybrid-quality MLIPs) yield large solid-state $^{1}\text{H}$ NMR errors for short intermolecular acid–base hydrogen bonds and temperature-dependent salt–cocrystal proton-transfer crystals (such as `GEHHIL`), because neglecting thermal fluctuations and quantum nuclear proton delocalization misplaces protons along $\text{O–H}\cdots\text{N/O}$ hydrogen bonds. Sampling path-integral quantum ensembles with `PET-MOLS` yields "a 33 % improvement of the agreement with experiments for hydrogen-bonded protons, without the need for empirical corrections".
  - **What was tested:** Static 0 K relaxations versus `PET-MOLS`-driven MD and path-integral MD (`PIMD`) quantum ensembles across crystalline $^{1}\text{H}/^{13}\text{C}/^{15}\text{N}$ NMR benchmarks, short hydrogen-bonded acid–base pairs, the `GEHHIL` protonation free-energy surface, succinic acid, and neat amorphous pharmaceuticals (`GLP-1RA` and `AZD4625`).
  - **Relevance:** Solid phase (crystalline and neat amorphous drugs); directly addresses proton placement across pharmaceutical acid–base hydrogen bonds and the salt–cocrystal continuum.
  - **Proposed fix:** Combining a hybrid-DFT-trained organic crystal MLIP (`PET-MOLS`) with path-integral molecular dynamics (`QNC-NMR`) to capture anharmonic thermal and nuclear quantum proton delocalization.
  - **Citation status:** checked.

- **The seventh blind test of crystal structure prediction: structure ranking methods** — Lily M. Hunnisett, Nicholas Francia, Jonas Nyman, et al. (2024), *Acta Crystallographica Section B: Structural Science, Crystal Engineering and Materials* *(mixed)*.
  - **Identifiers:** DOI: `10.1107/S2052520624008679`; URL: `https://doi.org/10.1107/S2052520624008679`.
  - **Claim:** Across the CCDC Seventh Blind Test targets (spanning flexible drug-like polymorphs, cocrystals, and salts with polymorph differences as small as $1\text{–}2\text{ kJ/mol}$ in Target XXXI), general or lightly adapted ML potentials (including enhanced `ANI-2x` workflows) performed inconsistently compared with periodic dispersion-corrected DFT + free-energy workflows, whereas target-specific `AIMNet2` potentials (Group 16) ranked consistently well.
  - **What was tested:** Community-wide blind evaluation of empirical force fields, ML potentials (`ANI-2x`-based, target-specific `AIMNet2`, $\Delta$-ML), and periodic DFT + free-energy methods on experimental polymorphs, cocrystals, and agrochemical/pharmaceutical targets (XXVII–XXXIII).
  - **Relevance:** Solid phase; benchmark pharmaceutical, agrochemical, and multicomponent organic crystals.
  - **Proposed fix:** System-specific MLIP training on target clusters or periodic DFT + harmonic/quasi-harmonic free-energy corrections and monomer/dimer hybrid/MP2D corrections.
  - **Citation status:** checked.

- **Efficient Molecular Crystal Structure Prediction and Stability Assessment with AIMNet2 Neural Network Potentials** — Kamal Singh Nayal, Dana O'Connor, Roman Zubatyuk, et al. (2025), *Crystal Growth & Design* *(counter-evidence)*.
  - **Identifiers:** DOI: `10.1021/acs.cgd.5c01001`; URL: `https://doi.org/10.1021/acs.cgd.5c01001`.
  - **Claim:** Counter-evidence demonstrating that while zero-shot gas-phase `AIMNet2` struggles in periodic crystals, training **target-specific** `AIMNet2` potentials (which include explicit long-range Coulomb and dispersion terms) on gas-phase dispersion-corrected DFT $n$-mer clusters extracted from crystal packings accurately reproduces periodic CSP landscapes and polymorph stability rankings in the Seventh Blind Test without running periodic DFT.
  - **What was tested:** Target-specific `AIMNet2` potentials trained on gas-phase DFT $n$-mers across Seventh CSP Blind Test pharmaceutical, optoelectronic, and agrochemical targets against periodic dispersion-inclusive DFT and experiment.
  - **Relevance:** Solid phase; pharmaceutical and agrochemical molecular crystals.
  - **Proposed fix:** Target-specific cluster ($n$-mer) training of long-range-enabled `AIMNet2`, noting however (as subsequent papers point out) that training a new potential per molecule limits zero-shot high-throughput screening.
  - **Citation status:** checked.

## Collective Polymorphic Phase Transitions, Lattice Dynamics, and Finite-Temperature Entropies

*(New failure mode identified in the literature beyond the Step 1 brainstorm: failure of zero-shot foundation MLIPs to capture collective solid-state polymorphic phase transitions and temperature-driven entropic stability inversions.)*

- **Efficient fine-tuning of foundation atomistic models for reversible polymorphic phase transitions in organic molecular crystals** — Muyu Lu, Siyu Hu, Chengxi Zhao, et al. (2025), *ChemRxiv* (also published in *Chinese Chemical Letters*, 2026).
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-499st`; URL: `https://doi.org/10.26434/chemrxiv-2025-499st`.
  - **Claim:** When tested on the reversible $\alpha \rightleftharpoons \beta$ single-crystal-to-single-crystal polymorphic transition of 2,4,5-triiodo-1H-imidazole (`tIIm`, which couples concerted halogen-bond switching, hydrogen-bond rearrangement, and intermolecular proton transfer), all four tested foundation models fail zero-shot. Quoting the abstract: "Out-of-the-box, none of the models can reproduce the complete reversible transition, reflecting their limitations in capturing subtle and finely balanced non-covalent interactions outside their pretraining domain".
  - **What was tested:** Zero-shot and fine-tuned `MACE-MP-0b`, `MACE-OFF-small`, `SevenNet`, and `CHGNet` on MD simulations of the reversible $\alpha \rightleftharpoons \beta$ polymorphic phase transition of 2,4,5-triiodo-1H-imidazole against DFT and experiment.
  - **Relevance:** Solid phase; halogen- and hydrogen-bonded heteroaromatic organic crystal undergoing coupled polymorphic rearrangement and proton transfer.
  - **Proposed fix:** Parameter-efficient equivariant low-rank adaptation (`ELoRA`) fine-tuning on targeted transition configurations recovers both forward and reverse collective phase transitions.
  - **Citation status:** checked.

- **A complete description of thermodynamic stabilities of molecular crystals** — Venkat Kapil and Edgar A. Engel (2022), *Proceedings of the National Academy of Sciences*.
  - **Identifiers:** DOI: `10.1073/pnas.2111769119`; URL: `https://doi.org/10.1073/pnas.2111769119`.
  - **Claim:** Static 0 K lattice energies and standard harmonic/quasi-harmonic approximations fail to rank polymorphs within $1\text{ kJ/mol}$ when dynamical disorder, thermal expansion, anharmonicity, and nuclear quantum effects compete, while conventional short-range MLPs alone exhibit $>1\text{ kJ/mol}$ out-of-sample errors and low-level (`DFTB`) MLPs lack chemical accuracy unless corrected by *ab initio* free-energy perturbation.
  - **What was tested:** Short-range MLPs (used for path-integral constant-pressure sampling and quantum thermodynamic integration) combined with *ab initio* corrections on benzene, glycine, succinic acid, aspirin, paracetamol, and Blind Test Target XXIII.
  - **Relevance:** Solid phase; directly evaluates pharmaceutical polymorphs (aspirin, paracetamol, Blind Test XXIII) and biomolecular crystals (glycine).
  - **Proposed fix:** Using surrogate MLPs for path-integral NPT sampling followed by end-state free-energy perturbation to correlated/hybrid periodic electronic structure.
  - **Citation status:** checked.

- **Accuracy of Vibrational Properties of Machine-Learning Force Fields for Molecular Crystal Transformations** — Natalia Goncharova, Oskar Schweighofer, and Johannes Hoja (2026), *arXiv* *(counter-evidence)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2610.13902`; arXiv: `2610.13902`; URL: `https://arxiv.org/abs/2610.13902`.
  - **Claim:** Addresses the concern that "a good agreement in energies and structures does not necessarily imply an accurate description of vibrational properties, which are essential for characterizing transition states and determining free energies at finite temperatures," providing counter-evidence that **system-specific** `SO3krates` MLFFs trained along reaction/transition pathways reproduce `PBE+MBD` $\Gamma$-point vibrational frequencies with $\sim 3\text{ cm}^{-1}$ MAE, yield clean single imaginary transition-state modes, and predict 300 K relative harmonic free energies within $\sim 1\text{ kJ/mol}$.
  - **What was tested:** System-specific `SO3krates` MLFFs against periodic `PBE+MBD` DFT for solid-state NEB transition states and minima of the $\alpha \to \beta$ polymorph transition of 1,4-diiodobenzene and a single-crystal-to-single-crystal cocrystal Diels–Alder reaction.
  - **Relevance:** Solid phase; organic polymorph transition state and reactive organic cocrystal.
  - **Proposed fix:** Active pathway-specific training of equivariant `SO3krates` MLFFs on `PBE+MBD` forces along solid-state transformation coordinates.
  - **Citation status:** checked.

## Out-of-Distribution Crystal Motifs, Unsampled Packing Basins, and Large-Unit-Cell Memory Bottlenecks

*(New failure mode identified in the literature beyond the Step 1 brainstorm: optimization instabilities on unvisited high-energy CSP trial packings, OOD functional-group breakdowns, >6 Å void/channel cutoff limits, and GPU memory spills on large unit cells.)*

- **Machine-Learned Potentials by Active Learning from Organic Crystal Structure Prediction Landscapes** — Patrick W. V. Butler, Roohollah Hafizi, and Graeme M. Day (2024), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.3c07129`; URL: `https://doi.org/10.1021/acs.jpca.3c07129`.
  - **Claim:** Neural network potentials trained passively without active-learning exploration across full CSP landscapes fail to generalize to the wide diversity of high-energy and close-contact trial packings generated during quasi-random crystal searches, leading to poor ranking fidelity and unstable structure minimizations.
  - **What was tested:** Behler–Parrinello / committee neural network potentials trained iteratively via active learning on CSP landscapes of oxalic acid, flexible resorcinol, and porous triptycene trisbenzimidazolone (`TTBI`) against empirical `FIT+DMA` and periodic dispersion-corrected DFT.
  - **Relevance:** Solid phase; rigid, conformational-polymorphic (resorcinol), and low-density porous organic molecular crystals.
  - **Proposed fix:** Committee-uncertainty-driven active learning sampled directly from trial CSP landscapes across diverse space groups and densities.
  - **Citation status:** checked.

- **Genarris 3.0: Generating Close-Packed Molecular Crystal Structures with Rigid Press** — Yi Yang, Rithwik Tom, Jose A. G. L. Wui, et al. (2025), *Journal of Chemical Theory and Computation* *(mixed)*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01080`; URL: `https://doi.org/10.1021/acs.jctc.5c01080`.
  - **Claim:** Evaluating `MACE-OFF23(L)` for early-stage CSP geometry relaxation and ranking reveals "significant variability in the performance of MACE-OFF23(L) across chemically diverse targets with particularly poor performance for energetic materials," where `MACE-OFF23(L)` misranks and poorly relaxes nitro-dense cages/rings (`ε-CL-20`, `δ-HMX`, `DNI`) relative to aspirin and Blind Test Target I.
  - **What was tested:** `MACE-OFF23(L)` (and a system-specific `AIMNet2` model for `CL-20`) against periodic dispersion-inclusive DFT on six organic crystal targets: aspirin, Blind Test Targets I and XXII, `HMX`, `CL-20`, and `DNI`.
  - **Relevance:** Solid phase; compares a pharmaceutical crystal (aspirin) and blind-test organic crystals against nitro-rich strained organic crystals, illustrating sharp accuracy drop-offs on underrepresented functional-group densities.
  - **Proposed fix:** Retaining up to 5 structures per cluster within a wide $10\text{ kJ/mol}$ window before DFT refinement so the experimental polymorph is not discarded by `MACE-OFF23(L)` ranking errors, or training a target-specific `AIMNet2` model.
  - **Citation status:** checked.

- **Towards Foundation Models Trained from Crystal Structure Prediction of the Organic Molecular Solid State** — Roohollah Hafizi, Hannah Gittins, Christopher R. Taylor, et al. (2026), *ChemRxiv* *(mixed)*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15000584/v1`; URL: `https://doi.org/10.26434/chemrxiv.15000584/v1`.
  - **Claim:** Demonstrates that MLIPs trained only on equilibrium crystal structures or isolated molecules lack coverage of the repulsive and non-equilibrium packing configurations encountered during unconstrained CSP relaxations; however, while `MACE-CSP` trained on 2.24M CSP structures (`CSP-25`) recovers global DFT landscape ordering across 1,600+ molecules, its initial release covers only five elements (`C, H, N, O, F`)—excluding `S, P, Cl, Br, I` and ionic counterions—and focuses on global landscape trends rather than sub-kJ/mol near-degenerate polymorph splitting.
  - **What was tested:** Three `MACE-CSP` foundation models trained on `CSP-25` (curated from 40M quasi-random crystal packings of 1,600+ rigid and flexible organic molecules) on unconstrained crystal relaxations and landscape ranking against periodic DFT.
  - **Relevance:** Solid phase; rigid and flexible organic molecular crystals (`C, H, N, O, F`).
  - **Proposed fix:** Pretraining foundation MACE models directly on quasi-random CSP packing landscapes (`CSP-25`) withenergies, forces, and stresses, with planned updates to expand element coverage beyond `C, H, N, O, F`.
  - **Citation status:** checked.

- **UMA: A Family of Universal Models for Atoms** — Brandon M. Wood, Misko Dzamba, Xiang Fu, et al. (2025), *Advances in Neural Information Processing Systems 38 (NeurIPS 2025)* *(mixed)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2506.23971`; arXiv: `2506.23971`; URL: `https://arxiv.org/abs/2506.23971`.
  - **Claim:** Introduces the mixture-of-linear-experts `UMA` foundation family (including the `OMC` organic molecular crystal task head), but explicitly notes in its *Limitations* section that `UMA` lacks explicit long-range interactions beyond its $6\text{ Å}$ graph cutoff ("Currently, the UMA models are limited in their ability to model long-range interactions. Our small and medium models use a standard MLIP cutoff distance of 6Å, the actual receptive field is much larger due to message passing, but this can present a problem for inputs where sets of atoms are separated by more than 6Å"), which affects porous crystals, desolvated channels, and crystal–vapor sublimation gaps.
  - **What was tested:** `UMA` (Small, Medium, Large) trained on $\sim 500\text{M}$ structures across molecules (`OMol25`), organic crystals (`OMC25`), materials (`OMat24`), and catalysis, evaluated across multi-domain energy, force, and thermodynamic benchmarks.
  - **Relevance:** Solid, liquid, and gas phases; directly provides the `UMA-OMC` and `UMA-OMol` models widely used for organic and pharmaceutical crystals.
  - **Proposed fix:** Identifies explicit long-range electrostatic/dispersion heads as a necessary future architectural extension beyond $6\text{ Å}$ message passing.
  - **Citation status:** checked.

## Not found

- **Non-stoichiometric pharmaceutical channel-hydrate dehydration phase boundaries and water-sorption isotherms:** Although the `OMC25` dataset paper explicitly flags hydrates and solvates as unmodeled and Midgley et al. (2026) deliberately exclude the channel-solvate families (Types A and B) of mexiletine hydrochloride to study only its anhydrous polymorphs (plus the empty isostructural Type A framework), we found **no papers or preprints** benchmarking NNPs on critical water activity ($a_w$), grand-canonical water-sorption isotherms, or dehydration phase boundaries of pharmaceutical channel hydrates.
- **Amorphous solid dispersion (ASD) drug–polymer miscibility and glass-transition temperature ($T_g$) biases:** While Kellner et al. (2026, `arXiv:2603.06236`) use `PET-MOLS` to sample neat amorphous drug ensembles (`GLP-1RA` and `AZD4625`) for solid-state NMR chemical shifts, we found **no papers or preprints** testing NNPs on binary drug–excipient amorphous solid dispersions (such as drugs formulated in PVPVA or HPMC-AS), cooling-rate $T_g$ predictions, or drug–polymer Flory–Huggins miscibility.

```json
[
  {
    "title": "One Size Fits All? Development of the CPOSS209 Data Set of Experimental and Hypothetical Polymorphs for Testing Computational Modeling Methods",
    "authors": [
      "Louise S. Price",
      "Matteo Paloni",
      "Matteo Salvalaglio",
      "Sarah L. Price"
    ],
    "year": 2025,
    "venue": "Crystal Growth & Design",
    "doi": "10.1021/acs.cgd.5c00255",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.cgd.5c00255",
    "kind": "journal",
    "failure_modes": [
      "sub-kcal/mol polymorph mis-ranking"
    ],
    "claim": "General foundation models MACE-MP-0 and MACE-OFF23 misrank experimental and hypothetical polymorphs across the 209 structures of 20 small drug-like organic molecules in the CPOSS209 benchmark.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MolCryst-MLIPs: A Machine-Learned Interatomic Potentials Database for Molecular Crystals",
    "authors": [
      "Adam Lahouari",
      "Shen Ai",
      "Jihye Han",
      "Jillian Hoffstadt",
      "Philipp Hoellmer",
      "Charlotte Infante",
      "Pulkita Jain",
      "Sangram Kadam",
      "Maya M. Martirossyan",
      "Amara McCune",
      "Hypatia Newton",
      "Shlok J. Paul",
      "Willmor Pena",
      "Jonathan Raghoonanan",
      "Sumon Sahu",
      "Oliver Tan",
      "Andrea Vergara",
      "Jutta Rogal",
      "Mark E. Tuckerman"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00735",
    "arxiv": "2604.13897",
    "url": "https://arxiv.org/abs/2604.13897",
    "kind": "journal",
    "failure_modes": [
      "sub-kcal/mol polymorph mis-ranking",
      "polymorph resolution collapse within model MAE"
    ],
    "claim": "Zero-shot foundation models MACE-MH-1 (omol), Orb-d3-v2, and UMA (omc) fail to resolve polymorphic energy landscapes across nine organic crystals—predicting flat landscapes, inverted rankings (>7 kJ/mol error in niacinamide), or collapsing polymorphs within model MAE—whereas system-specific fine-tuning recovers the DFT ordering.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "The Acridine Polymorph Landscape: Characterization and Selective Control by Additives",
    "authors": [
      "Adam Lahouari",
      "Hengyu Zhou",
      "Nikolaos Galanakis",
      "Michael Kilgour",
      "Daisuke Kuroshima",
      "Jihye Han",
      "Bart Kahr",
      "Mark E. Tuckerman",
      "Alexander G. Shtukenberg",
      "Jutta Rogal"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2610.37597",
    "arxiv": "2610.37597",
    "url": "https://arxiv.org/abs/2610.37597",
    "kind": "preprint",
    "failure_modes": [
      "sub-kcal/mol polymorph mis-ranking",
      "anharmonic finite-temperature free energy sensitivity"
    ],
    "claim": "Standard foundation MLIPs (including UMA-m-1.1, Orb-d3-v2, MACE-MP-0, MACE-OFF23, and MACE-MH-1) cannot capture the shallow lattice energy differences across the seven unsolvated polymorphs of acridine without custom fine-tuning and anharmonic free-energy calculations.",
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
      "Xavier R. Advincula",
      "Mark Asta",
      "Matthew Avaylon",
      "William J. Baldwin",
      "Gábor Csányi"
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0297006",
    "arxiv": "2401.00096",
    "url": "https://doi.org/10.1063/5.0297006",
    "kind": "journal",
    "failure_modes": [
      "large cohesive lattice-energy errors in molecular crystals"
    ],
    "claim": "Although inorganic-crystal-pretrained MACE-MP-0 (+D3BJ) is broadly stable across chemistry, its zero-shot absolute lattice-energy MAEs on organic crystals (459 meV on X23) and ice polymorphs (190 meV on DMC-ICE13) remain far larger than typical polymorph energy differences.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Data-efficient fine-tuning of foundational models for first-principles quality sublimation enthalpies",
    "authors": [
      "Harveen Kaur",
      "Flaviano Della Pia",
      "Ilyes Batatia",
      "Xavier R. Advincula",
      "Benjamin X. Shi",
      "Jinggang Lan",
      "Gábor Csányi",
      "Angelos Michaelides",
      "Venkat Kapil"
    ],
    "year": 2025,
    "venue": "Faraday Discussions",
    "doi": "10.1039/d4fd00107a",
    "arxiv": "2405.20217",
    "url": "https://doi.org/10.1039/d4fd00107a",
    "kind": "journal",
    "failure_modes": [
      "sub-kJ/mol sublimation enthalpy errors in unrefined MLIPs"
    ],
    "claim": "Unrefined foundation models and conventional MLPs lack the sub-kJ/mol accuracy needed for first-principles sublimation enthalpies and polymorph stabilities, but fine-tuning MACE-MP-0 on a few tens of structures achieves sub-kJ/mol sublimation accuracy and sub-1% NPT density error on ice polymorphs.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accurate and efficient machine learning interatomic potentials for finite temperature modelling of molecular crystals",
    "authors": [
      "Flaviano Della Pia",
      "Benjamin X. Shi",
      "Venkat Kapil",
      "Andrea Zen",
      "Dario Alfè",
      "Angelos Michaelides"
    ],
    "year": 2025,
    "venue": "Chemical Science",
    "doi": "10.1039/d5sc01325a",
    "arxiv": "2502.15530",
    "url": "https://doi.org/10.1039/d5sc01325a",
    "kind": "journal",
    "failure_modes": [
      "inherited DFT functional bias in crystal lattice energies",
      "sub-chemical accuracy gap in zero-shot foundation models"
    ],
    "claim": "Sub-chemical accuracy for ambient sublimation enthalpies of X23, aspirin, and paracetamol is hindered by unreliable reference DFT functionals and data-hungry training, requiring DMC-validated functional selection, ~200-structure foundation-model fine-tuning, and anharmonic/nuclear-quantum corrections.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Data-efficient machine learning for molecular crystal structure prediction",
    "authors": [
      "Simon Wengert",
      "Gábor Csányi",
      "Karsten Reuter",
      "Johannes T. Margraf"
    ],
    "year": 2021,
    "venue": "Chemical Science",
    "doi": "10.1039/d0sc05765g",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d0sc05765g",
    "kind": "journal",
    "failure_modes": [
      "missing long-range electrostatics and many-body dispersion in local MLIPs"
    ],
    "claim": "Purely local ML potentials struggle to capture long-range electrostatics and collective many-body dispersion in organic CSP without large periodic datasets, motivating delta-learning over a physical DFTB+MBD baseline.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry",
    "authors": [
      "Ilyes Batatia",
      "William J. Baldwin",
      "Domantas Kuryla",
      "Joseph Hart",
      "Elliott Kasoar",
      "Alin M. Elena",
      "Harry Moore",
      "Mikołaj J. Gawkowski",
      "Benjamin X. Shi",
      "Venkat Kapil",
      "Panagiotis Kourtis",
      "Ioan-Bogdan Magdău",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2602.19411",
    "arxiv": "2602.19411",
    "url": "https://arxiv.org/abs/2602.19411",
    "kind": "preprint",
    "failure_modes": [
      "missing long-range electrostatics and polarization in short-range MLIPs"
    ],
    "claim": "Short-range non-electrostatic MLIPs and speed-optimized biomolecular models underperform on X23-DMC and CPOSS209 crystal lattice energies due to missing long-range electrostatics, whereas adding polarizable electrostatics in MACE-POLAR-1 achieves sub-kcal/mol accuracy on X23-DMC.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Toward Routine CSP of Pharmaceuticals: A Fully Automated Protocol Using Neural Network Potentials",
    "authors": [
      "Zachary L. Glick",
      "Derek P. Metcalf",
      "Scott F. Swarthout"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2507.16218",
    "arxiv": "2507.16218",
    "url": "https://arxiv.org/abs/2507.16218",
    "kind": "preprint",
    "failure_modes": [
      "sub-kcal/mol polymorph mis-ranking",
      "architectural plateau of general foundation NNPs on pharmaceutical CSP"
    ],
    "claim": "On pharmaceutical CSP ranking tasks, Egret-1 achieves only 50% Top-10 retention and scaling UMA from small to medium yields no ranking improvement despite higher cost, whereas a many-body-expansion pharmaceutical NNP (Lavo-NN) paired with DFT reranking recovers all 110 Z'=1 polymorphs across 49 drug-like molecules.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials",
    "authors": [
      "Laurence Illing Midgley",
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
    "doi": "10.48550/arXiv.2605.28905",
    "arxiv": "2605.28905",
    "url": "https://arxiv.org/abs/2605.28905",
    "kind": "preprint",
    "failure_modes": [
      "conformational polymorph intramolecular vs intermolecular cancellation failure",
      "sub-kcal/mol polymorph mis-ranking"
    ],
    "claim": "On ROY and pharmaceutical CSP benchmarks, PBE+D3-trained UMA-OMC fails due to poor intramolecular conformer energies while hybrid-trained MACE-POLAR-1 is limited by intermolecular packing accuracy, motivating a split intramolecular OMol25 plus XDM and delta-learned intermolecular potential (CSP-MACE-Å).",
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
      "conformational polymorph delusion from PBE-D3 delocalization bias"
    ],
    "claim": "UMA-OMC ranks experimental structures of 28 mostly rigid organic crystals within 5 kJ/mol out-of-the-box, but requires gas-phase hybrid-DFT conformer energy corrections from UMA-OMol and quasi-harmonic free energies to resolve conformational polymorphs such as ROY.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Machine-Learned NMR Shieldings in Molecular Solids with Built-In Hybrid-Functional Molecular Corrections",
    "authors": [
      "Matthias Kellner",
      "Ruben Rodriguez-Madrid",
      "Jacob B. Holmes",
      "Pablo A. Unzueta",
      "Gregory J. O. Beran",
      "Lyndon Emsley",
      "Michele Ceriotti"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.6c02955",
    "arxiv": "2608.21313",
    "url": "https://doi.org/10.1021/acs.jpclett.6c02955",
    "kind": "journal",
    "failure_modes": [
      "inherited GGA intramolecular bond-length bias in organic crystals"
    ],
    "claim": "GGA-level crystal geometries suffer systematic intramolecular bond-length biases that inflate solid-state 13C and 15N NMR chemical-shift errors compared with hybrid PBE0+MBD crystal geometries from PET-MOLS, which cut errors by 40–50% when paired with ShiftML4.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accessible hybrid DFT-quality NMR crystallography via gas-phase machine learning interatomic potentials",
    "authors": [
      "Shubha S. Gunaga",
      "Robert W. Schurko",
      "Sean T. Holmes",
      "Frédéric Mentink-Vigier"
    ],
    "year": 2026,
    "venue": "Chemical Science",
    "doi": "10.1039/d6sc04941a",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d6sc04941a",
    "kind": "journal",
    "failure_modes": [
      "inherited GGA geometry bias in PBE-trained crystal MLIPs"
    ],
    "claim": "Gas-phase hybrid-DFT-trained models UMA-omol and MACE-POLAR-1 produce higher-accuracy organic crystal geometries for solid-state NMR crystallography (1.78–1.84 ppm 13C RMSE) than PBE-D3-trained UMA-omc (2.3 ppm 13C RMSE), discriminating monoclinic and orthorhombic L-histidine polymorphs.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Exploring celecoxib polymorph landscape using AIMNet2 machine learning interatomic potential",
    "authors": [
      "Peikun Zheng",
      "Yuriy A. Abramov",
      "Changquan Calvin Sun",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "Chemical Science",
    "doi": "10.1039/d5sc09784c",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d5sc09784c",
    "kind": "journal",
    "failure_modes": [
      "conformational polymorphism and thermal expansion sensitivity"
    ],
    "claim": "Predicting the polymorph landscape (Forms I–III and high-Z' candidates) and elastic properties of the flexible sulfonamide drug celecoxib requires active-learning refinement of AIMNet2 combined with quasi-harmonic thermal-expansion free-energy corrections.",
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
      "missing periodic stress tensors in ANI-2x",
      "exclusion of ionic salts and long-range electrostatics"
    ],
    "claim": "ANI-2x cannot compute periodic stress tensors to relax crystal unit cells and yields a 20.5 kJ/mol X23 sublimation enthalpy MAE even on fixed DFT cells, whereas short-range MACE-OFF23(M) relaxes X23 cells with a 7.5 kJ/mol MAE but remains restricted to neutral 10-element molecules.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation",
    "authors": [
      "Elias L. Mann",
      "Corin C. Wagen",
      "Jonathon E. Vandezande",
      "Arien M. Wagen",
      "Spencer C. Schneider"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2504.20955",
    "arxiv": "2504.20955",
    "url": "https://arxiv.org/abs/2504.20955",
    "kind": "preprint",
    "failure_modes": [
      "unit-cell volume drift under variable-cell relaxation",
      "lattice-energy errors in cluster-trained potentials"
    ],
    "claim": "On the periodic X23b organic crystal benchmark, zero-shot AIMNet2 exhibits an 18.52% unit-cell volume MAPE and a 9.44 kcal/mol lattice-energy MAE, while Egret-1 yields 4.38% cell-volume MAPE and 2.61 kcal/mol lattice-energy MAE.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "NNP Arena: X23b Periodic Molecular-Crystal Benchmark",
    "authors": [
      "Rowan Scientific"
    ],
    "year": 2025,
    "venue": "Rowan Benchmarks",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/benchmarks",
    "kind": "blog",
    "failure_modes": [
      "unit-cell volume drift under variable-cell relaxation"
    ],
    "claim": "Public X23b periodic crystal relaxations show PBE+D3-trained UMA Small 1.1 (OMC) exhibits larger unit-cell volume error (4.79% MAPE) than hybrid-DFT-trained UMA Small 1.1 (OMol) (2.70% MAPE), while scaling to UMA Medium 1.1 (OMol) worsens lattice-energy MAE from 1.43 to 2.23 kcal/mol.",
    "evidence": "mixed",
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
      "excessive unit-cell compression during crystal relaxation",
      "unintended covalent bond breaking in periodic crystals"
    ],
    "claim": "Across more than 14,000 high-energy organic crystals, direct MACE-MP relaxation fails on hundreds of structures and even MACE-OFF and UMA suffer rare unpreventable failures driven by excessive unit-cell compression and unintended molecular connectivity changes.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The good, the bad, and the ugly of atomistic learning for 'clusters-to-bulk' generalization",
    "authors": [
      "Mikołaj J. Gawkowski",
      "Mingjia Li",
      "Benjamin X. Shi",
      "Venkat Kapil"
    ],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ae3c57",
    "arxiv": "2509.16601",
    "url": "https://doi.org/10.1088/2632-2153/ae3c57",
    "kind": "journal",
    "failure_modes": [
      "cluster-to-crystal transfer force errors masked by low energy errors"
    ],
    "claim": "Transferring MLIPs trained on finite molecular clusters to crystalline ice-Ih using energies alone produces stable trajectories and low energy errors that conceal large force errors and corrupt microscopic structural observables unless regularized via multi-fidelity energy-and-force learning.",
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
      "dramatic failure on organic salts",
      "out-of-distribution functional-group breakdown",
      "missing elements and long-range electrostatics"
    ],
    "claim": "Evaluated across 28 CSP blind-test compounds and 12 helicenes, MACE-OFF23(M) performs well on in-domain neutral crystals but fails dramatically on organic salts and unusual functional groups such as diazo moieties while omitting elements B, Si, and Cu.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Open Molecular Crystals 2025 (OMC25) dataset and models",
    "authors": [
      "Vahe Gharakhanyan",
      "Luis Barroso-Luque",
      "Yi Yang",
      "Muhammed Shuaibi",
      "Kyle Michel",
      "Daniel S. Levine",
      "Misko Dzamba",
      "Xiang Fu",
      "Meng Gao",
      "Xingyu Liu",
      "Haoran Ni",
      "Keian Noori",
      "Brandon M. Wood",
      "Matt Uyttendaele",
      "Arman Boromand",
      "C. Lawrence Zitnick",
      "Noa Marom",
      "Zachary W. Ulissi",
      "Anuroop Sriram"
    ],
    "year": 2026,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-026-06628-2",
    "arxiv": "2508.02651",
    "url": "https://doi.org/10.1038/s41597-026-06628-2",
    "kind": "journal",
    "failure_modes": [
      "training-corpus exclusion of salts, cocrystals, hydrates, solvates, and Z'>1 crystals",
      "inherited PBE+D3 level of theory"
    ],
    "claim": "While OMC25 provides 27 million PBE+D3 crystal configurations for training eSEN and UMA models, its construction excludes all salts, cocrystals, hydrates, solvates, Z'>1 crystals, and proton-transfer/connectivity-changing frames.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The use of machine learning interatomic potentials for the verification of experimental molecular crystal structures",
    "authors": [
      "Michal Hušák",
      "František Fňukal",
      "Jan Čejka"
    ],
    "year": 2026,
    "venue": "IUCrJ",
    "doi": "10.1107/S2052252526006949",
    "arxiv": null,
    "url": "https://doi.org/10.1107/S2052252526006949",
    "kind": "journal",
    "failure_modes": [
      "inability to treat ionic crystals, salts, and disordered crystals",
      "spurious bond-pattern changes and PES artifacts in CSD relaxations",
      "GPU memory bottlenecks on large unit cells"
    ],
    "claim": "Optimizing 216,919 CSD structures with OMC25-trained UMA required excluding all ionic compounds, salts, metals, disordered crystals, and cells >4000 Å³, and revealed both experimental CSD errors and MLIP PES reliability limits including 1,867 bond-pattern changes and 3,331 displacements >0.25 Å.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "OMC-bench and AtomBit-OMC: task-aligned benchmarks and robust, interpretable machine-learned interatomic potentials for organic molecular crystals",
    "authors": [
      "Muyu Lu",
      "Chengxi Zhao",
      "Siyu Hu",
      "Danyang Chen",
      "Chen Wang",
      "Yixi Zhang",
      "Yaolong Zhang",
      "Man Luo",
      "Fan Yu",
      "Zhuoying Zhu",
      "Bin Jiang",
      "Guangming Tan",
      "Weile Jia",
      "Jun Jiang",
      "Linjiang Chen"
    ],
    "year": 2026,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-026-02315-3",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-026-02315-3",
    "kind": "journal",
    "failure_modes": [
      "cocrystal structural-recovery relaxation failures",
      "large-cell out-of-distribution force and stress errors",
      "polymorph mis-ranking"
    ],
    "claim": "Benchmarking off-the-shelf foundation MLIPs on OMC-bench exposes a clear transfer gap across large-cell OOD force/stress prediction, lattice dynamics, cocrystal relaxation, and polymorph energy ranking compared with domain-trained AtomBit-OMC.",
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
      "missing long-range interactions in multicomponent pharmaceutical cocrystals"
    ],
    "claim": "Multicomponent API-coformer cocrystal screenings feature large unit cells and directional supramolecular interactions that require augmenting short-range ML potentials with a long-range physical baseline via delta-learning.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Quantum-corrected NMR crystallography at scale",
    "authors": [
      "Matthias Kellner",
      "Ruben Rodriguez-Madrid",
      "Jacob B. Holmes",
      "Victor Paul Principe",
      "Seio Inoue",
      "Lyndon Emsley",
      "Michele Ceriotti"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2603.06236",
    "arxiv": "2603.06236",
    "url": "https://arxiv.org/abs/2603.06236",
    "kind": "preprint",
    "failure_modes": [
      "hydrogen-bonded proton misplacement in static 0 K crystal relaxations",
      "neglect of quantum nuclear effects across salt-cocrystal hydrogen bonds"
    ],
    "claim": "Static 0 K crystal optimizations produce large 1H solid-state NMR errors in short acid–base hydrogen bonds and salt–cocrystal protonation surfaces because they omit thermal and quantum nuclear proton motion, whereas path-integral sampling with PET-MOLS improves hydrogen-bonded 1H agreement with experiment by 33%.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The seventh blind test of crystal structure prediction: structure ranking methods",
    "authors": [
      "Lily M. Hunnisett",
      "Nicholas Francia",
      "Jonas Nyman",
      "Nathan S. Abraham",
      "Srinivasulu Aitipamula",
      "Tamador Alkhidir"
    ],
    "year": 2024,
    "venue": "Acta Crystallographica Section B: Structural Science, Crystal Engineering and Materials",
    "doi": "10.1107/S2052520624008679",
    "arxiv": null,
    "url": "https://doi.org/10.1107/S2052520624008679",
    "kind": "journal",
    "failure_modes": [
      "inconsistent polymorph ranking by general ML potentials on blind-test targets"
    ],
    "claim": "In the CCDC Seventh Blind Test, general or lightly adapted ML ranking workflows performed inconsistently on sub-2 kJ/mol polymorph splittings and multicomponent targets compared with periodic dispersion-corrected DFT free-energy methods and target-specific AIMNet2 models.",
    "evidence": "mixed",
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
      "cluster-to-crystal transferability via target-specific n-mer training"
    ],
    "claim": "Target-specific AIMNet2 potentials trained on gas-phase dispersion-corrected DFT n-mer clusters accurately characterize crystalline CSP landscapes and reproduce DFT polymorph stability rankings on Seventh Blind Test pharmaceutical and agrochemical targets.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Efficient fine-tuning of foundation atomistic models for reversible polymorphic phase transitions in organic molecular crystals",
    "authors": [
      "Muyu Lu",
      "Siyu Hu",
      "Chengxi Zhao",
      "Chen Wang",
      "Weile Jia",
      "Guangming Tan",
      "Jun Jiang",
      "Linjiang Chen"
    ],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-499st",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-499st",
    "kind": "preprint",
    "failure_modes": [
      "failure to reproduce collective reversible polymorphic phase transitions"
    ],
    "claim": "Zero-shot foundation models MACE-MP-0b, MACE-OFF-small, SevenNet, and CHGNet all fail to reproduce the complete reversible alpha-to-beta polymorphic phase transition of 2,4,5-triiodo-1H-imidazole without targeted ELoRA fine-tuning.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A complete description of thermodynamic stabilities of molecular crystals",
    "authors": [
      "Venkat Kapil",
      "Edgar A. Engel"
    ],
    "year": 2022,
    "venue": "Proceedings of the National Academy of Sciences",
    "doi": "10.1073/pnas.2111769119",
    "arxiv": null,
    "url": "https://doi.org/10.1073/pnas.2111769119",
    "kind": "journal",
    "failure_modes": [
      "static and quasi-harmonic polymorph ranking breakdown",
      "out-of-sample MLP errors exceeding 1 kJ/mol without ab initio correction"
    ],
    "claim": "Static and quasi-harmonic rankings fail on aspirin, paracetamol, glycine, and succinic acid polymorphs when anharmonicity and nuclear quantum effects compete, and standalone MLPs require end-state ab initio free-energy perturbation to achieve sub-kJ/mol stability fidelity.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accuracy of Vibrational Properties of Machine-Learning Force Fields for Molecular Crystal Transformations",
    "authors": [
      "Natalia Goncharova",
      "Oskar Schweighofer",
      "Johannes Hoja"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2610.13902",
    "arxiv": "2610.13902",
    "url": "https://arxiv.org/abs/2610.13902",
    "kind": "preprint",
    "failure_modes": [
      "vibrational frequency and solid-state transition-state Hessian fidelity"
    ],
    "claim": "Pathway-trained system-specific SO3krates MLFFs reproduce PBE+MBD Gamma-point vibrational frequencies with ~3 cm-1 MAE, single imaginary transition-state modes, and ~1 kJ/mol 300 K harmonic free-energy errors across a polymorph transition and a cocrystal Diels–Alder reaction.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Machine-Learned Potentials by Active Learning from Organic Crystal Structure Prediction Landscapes",
    "authors": [
      "Patrick W. V. Butler",
      "Roohollah Hafizi",
      "Graeme M. Day"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry A",
    "doi": "10.1021/acs.jpca.3c07129",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpca.3c07129",
    "kind": "journal",
    "failure_modes": [
      "out-of-distribution failure on high-energy trial CSP crystal packings"
    ],
    "claim": "NNPs trained passively without active-learning exploration across full CSP landscapes fail to generalize to diverse high-energy and close-contact trial crystal packings during structure minimizations of oxalic acid, resorcinol, and porous TTBI.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Genarris 3.0: Generating Close-Packed Molecular Crystal Structures with Rigid Press",
    "authors": [
      "Yi Yang",
      "Rithwik Tom",
      "Jose A. G. L. Wui",
      "Kamal Singh Nayal",
      "Manny Y.ipu",
      "Olexandr Isayev",
      "Noa Marom"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01080",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c01080",
    "kind": "journal",
    "failure_modes": [
      "chemical-diversity degradation on nitro-rich organic crystals"
    ],
    "claim": "When used for early-stage CSP geometry relaxation and ranking, MACE-OFF23(L) performs well on aspirin and Target I but degrades sharply on nitro-rich strained organic crystals such as HMX, CL-20, and DNI.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Towards Foundation Models Trained from Crystal Structure Prediction of the Organic Molecular Solid State",
    "authors": [
      "Roohollah Hafizi",
      "Hannah Gittins",
      "Christopher R. Taylor",
      "Graeme M. Day"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15000584/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15000584/v1",
    "kind": "preprint",
    "failure_modes": [
      "equilibrium dataset coverage gap on repulsive CSP landscapes",
      "restricted 5-element coverage (C, H, N, O, F)"
    ],
    "claim": "Equilibrium crystal datasets lack coverage of non-equilibrium CSP packing configurations, motivating pretraining MACE-CSP on 2.24 million CSP structures across 1,600+ molecules, though the initial models are restricted to elements C, H, N, O, and F.",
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
    "venue": "Advances in Neural Information Processing Systems 38 (NeurIPS 2025)",
    "doi": "10.48550/arXiv.2506.23971",
    "arxiv": "2506.23971",
    "url": "https://arxiv.org/abs/2506.23971",
    "kind": "conference",
    "failure_modes": [
      "6 Å graph cutoff blindness across voids and long-range interactions"
    ],
    "claim": "While UMA unifies molecular (OMol25) and organic crystal (OMC25) predictions via mixture-of-linear-experts, its 6 Å graph cutoff limits long-range interactions and fails to pass messages across interatomic separations exceeding 6 Å.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEexJsoLJdn7M_pifY38_6mbOaGeAm64afD3PNm0H0z3VyHGvH-NxOOQD2SkGXVYYC2DMKGo6vOs55kRBTKhLy6bCxVUmNIqdnImZ-mdrJ-pOoNfgVb)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFKjpa4oaOYoMnsyG7-kZwNZ_m8qlLhECPQQ3HXO1X8EjDhYkMnxT33ds1NnWua76TFF4T6_t9ksUSRF23JaEYbtp28v7YBxBIYTzQ81SlXqR5K-iKB3e6nvL1HL31T)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEyiTmor2QIwT6_SAcQFJkUgf3HH-jGku3nqTHX7vuor6q4jhzofOeZvvscstfxVXyIcp5vvsnwrRNmvir8GAylA_V2KnzzEJsZ2RVLnmYRRhqRKALY)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8Ztgfy49N96lJZ8VpNRmGvPafvW-wyBNzNPrtu9NjhsEhl6lKldGmw97L-J_HItyTKSWkO1hkOdRCYSOrH9W8VoLNkruKbADiu2n9x6XJDJOiiMbWtCKe4-ajuZk7hg==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAGpmh73WFJY1IIf9CmFL5A1sMo7BvmiBHrT79qctUy2ya0_-XlPsdDup7ec6t86mbMupuwJnlPLEwOyplbN1Ejv9B3gBZuWMgym-EXoOTzOdHLae-G42UExAs-2QUoU7DBcLkT1ENqg==)
- [lbl.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG8USDSh3qTHWrAmPIJiqwho-bBU2kXd2i6UIHnUICNUgOKkyLl535AlDXR2Ghtn-NrVEIiYw964o7KbUS1vHku3XWRN2Q05_t0-sTUVaLZ-XyMkOG24gIQLahKAIc8SK4c8y-RSx34pSozkPIHvqqZApgn_fVTNsvIzwhx)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPDsblTZkPSOOmROpxE5iz2RXFEKlPKAkMaJvylT91I-is-38_jFkcz4fFh62foEhyLE6rlB-qBVyCMcBEuSqUd8-00EY5cjegne3d7PFIFc8m6gG5)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEqvYV6RmseSjYxD1irshBzFUVyMohkt3IPkc_QQ3343KIZ6qna-EfayA-FNt656XvvsPSlmS2fR3NBWtK_e5-TrNYc4vBNK50idFCgGSB5wFiks6YHeBaMXXTiCKaYvBYhzVq4-K-8jSa4sVzCd6ErXKl6cfvPqPn-hQiMuCFoFsJ5qtnUoV5941x-YZohnLw-jBy6U-LilkzIz5JTK_0PyUs5n5hpaeGbEzx4Y6U7PDyMnLw=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJFgKILaLL__4H78Kmlo97_Nvc09tsEyrVTDN3orA7i7Q5E-tPfn6_tLOeQ2uT7RzikNKUV7nGZ7zpK6rI1H-sJREFEY63-yQIoFOaXedv96KrT0C6EuV9lEmLtTVJDayyBrclDphNr3RoiFnbXL7Mp-lZxBkpPqTQnW5OEqWQN7G3xf7FPZGC6kBWLhLYO1uIIFnwToqXUADZlT7QzQ==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGS-X1QPdf7p1K6IvN2okKjjlC2eo1BrP4D_YWSuxftHaqHTdUppX90MeTTF-WuqmDcW-acJxzkSEvVQFE6zZcsvJccOlaC4JNy3QquIqXrvqD0UwdSKcWBZ5j3067Ond0EaFRp5euLpGyFDn26dQR99ODhhlVt6r0OtlLxtN6AxPlJ2M-ZTyQB)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH9Z1liyyDHRl7fwcE4gHwzwJP5fD5dwYO3j3Rrr0DaO5uQkKtPTV-dInVV2Z9dpGxFzLjFfVnrSWBnD1ipkhwTl268xhO5CZaSY4t0PQgSw2RsZ1WshCpGug==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEDwBGdQDtBjqwdDZTdwlrMsnUzCoHjywbZYAK6A3JiczVfulx-q7nIledS11dMPFUT5lFiKwMhx8R1IEJ63Zb2UMczeZ_v-X9-Ra3tr5tuyJdaFjBPyAHCQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH0NVKW02huVlRBQBtYGrlFkuhIRwdp8C4EPkCtE7TYXm1Nx0fqEIlytVXXFWkTDluughlnNxkrhkH-JB7_bKJ9BaKMY7sp0Qw0o9mFtN87moTloWF7m9fkT_9ulinERsr2IPyRL5LjMEhpPQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGd5tuvKYv2wIDX56B5ZgUfyqS0vZRnbnPkpReYDOYqJX160htJIo3f5OhtxSe2UBBHFDe1SoEu_RrJ0koS4BPLSgJsM-1ws4UuuEwUJrfnHxLDFFJIJCrQTCbBCyS5MQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzJAOEt0TCwKNfx9jPkMDhGJ7DAXyDtdLvm9D-L-MI5DVLs5KMbaU7JWbi28tOXZy_jGXBWbSWFpQuUyWvo_5Js3xwCdvy3voE09MSKxoBpXPXzbhIGEBU2DXY5jb2vEYuqxdshMP0AihVRJ9lOvbsorYliAb7bZs_84r62sr4RU4FoWUE8YPTyjzP2Q==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRO5A7mPHB58og3ePhZqc5-MslOymxJ1DveWHEZHf5GWHeVGJP4XTPrbIi5FmRgkuTSupXLK_ShU5gLZ9yoIxZ9sS4yqqbBIB4rJV6016YJwScNNqYV0c=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF7flEFsvr0BbofJqkTTc7sAJFjWMGL8AxLsQ-gj4cMEAv-PZs7Az_LlNaK1EN7eiW6ojWHdIp62I667eRYmiuIrbX_m78V7b0SsuTKSkMetpnNRpa_882CQWzNrCNtquvxZKpw6WSNGrreN8a9ju2wA0iGk2VVm7pEoOn0eCDCWlT2SEG5ES4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFjPOIAe3xgnQzEkNstJ50BFA36FpXFmQ8UYV64qwpdEF9Oih2TniNlTSzMxJehBHWbCy3pv8vE80gckVsQbc__xDNqSgxQJfjRiMsjItiW214eZX_zWg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAY9UJ4oynG63LkqNu8MrREfY8Fed4obKDxmGAR7fEp2m3GfOXYgBtI-GtDhgLlKLuKrytMgGNp3H6WhXotyYWPB2xdSF1COCg_2ohiq9TDLDrC__n)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEm2gc419SXgFzmqgz4rfvIaLYy4CZGzOS1BFwcYfYefEYe6miTw5zRn636KNP3_pJdqh2bk2laW17ydLo6hqOg0_3TafUjVgAJ83sxy5vyeVBzrSUHjFhDL_Hvkws3ToGbdDMIK3Cj1COvuC8F8BrVAxo5w5pcNSD1LWdq7vqO4oswJ8XmQcKQxZl9GJJK2uGMIyzourogiUU=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3Mv2CGHpnKHn8Lq1OUbI2J1LIMvZFG_yirUGdYRpcFXdOAJrGvsYq66UpG6of1m_E5NLudDx_nZXA1juy_wKBGWHQEb3pSiQIkizIEMTksLk53DiMBMHBa8Sgp5n9qY61WdfWp8w21eI0AGAQ721yiWCDMRgtHl5_2oNI09d1kl-dh7vcFfnR72KIkLliiwL7BvsSogH3E6c=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQKicXLmsuGC-8K2C_PdnITo5hjvNn-_vGY_xXO4tJptBmSdayliUYorHvRwMU07VU92-WiEDF3D72YKWHj4WOXr5hQ7rT1s53CbXkOHfufPskGtAizg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhYS5LwiMGF41J0cKFSJPkZEfeVWYCRhOBA0mOiRj7-t4L3Zcf43TjeS9jiv2SKvoW4A8BPK0yFbfD2xKHk0jrZuEGsKa3OZEofqSnbclZfmWWpv3W1ym8KQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOxcGvcjV4VxO8LV_BbJmO9wYcQda-GYQK9qu_E0ppqbOwNGVTufQfRIPY-TW-S7TnEpLXTaxTDrQqGLI-pcGVD7DSJE7Qt6NymR8m_4qYzPOHvlVfjXisU9IZxf8VYnR23dSHcg3VzjTn75rOmexIplGd5f25f_K0yoV_B5qGgbLqktMUogfGBR7-13y8w3PrVLn_pf8pORmQrvvzSlyKnRGSpnp8_k9g6o5EY2iyMPblsjA2z6iQDQhQ-eRV)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_NvwgvNlibOvFHD6j4spnK_Loxy6O1KFo3ha9rYdfCC2sjZIV-GY8X_w6BQL1kUHMN1lpG8n3HcqTaL0SMQF-k_cHKiDi2RtiDsF1XvZBKUjx1ZW9XsqelXW_dbA5vKnuktSWilWR50hWCdRIsgepDqLccJ8G2pcMeXXZY3Mlo9L_JRSV3_RYKxU-HxSpxX7eYmCwh43lY_T-vj8yv1MoLt4TgzThgdeR3sVhTIcDvun0IhxDC9BA4A_8Ree8)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGw22j3ORHxH14pwoWEuU-Oc2U9JPR_GujXHtAESMsHScUF4m3PbojgTaocJWXyn1dQsYVN_CToJg8WgUe99V0_U2LBwBYjEav7dS5MsGUydJnrDyYiP2c=)
- [valency.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPvE0Yb-ORim-lqdblZBiowYUET8DMBg7T2zhe5tbwzIJDUg9nyZ0lMDmEnZf_Uh6g9pXWvI1nqKqNZxaVye_5vunJP24_2qF2Wx82YGpN5aFmKV1MBCi0dhPijZ4=)
- [valency.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiedxWfWVh2OIviJwxr3zbikSJiTimSwR0dxQdUkgEgICvjxRHMXvhzkQQok00R7M3NQEKyYVMgSgEiQArJg3BDNhjRZYuqGGXj_g7wZeO-eCEot16wnl2t-pRxhw=)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwNu852F5PMQlFTakf4-xeb47c5MmNNUeDlT-APayeaUFbioqzA16MUwBZ9C1QDZ-Nsh4jZuDQAfm-cjsGkIe7NKEG1a_AC5M1LDAE-cUZHIXYJbYILyCUUpNM0fAKbJWO3nody4cn_6Jwb8xEV_l4Mx98STzbpy-k1GjxEkuWgsaEYEtVqPhadws8EgjiNalJTbZgwahqtUzS)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3MJQIsScwrHBr0W9J_s1LqCHoAc_3nzN-NcWRaEJYJ_mdI--f7RofC22UUWheLbSc6XyjfTXUS3fzCbIJ765xP5p9zUmuwnyFYR1qwVNnTJVzK6Fq_aBTbOJ_Km8o)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHcd7jfwbxxdOzKvIrqlM5S0zQ7ZZhPpyDWqghmv58Xzmt4hQGFokJ-K8DmwgoE5Z9CHaQXT_JMdFZ4JxJj2irwJ6h85Urdd8sWQCLba99J5x34i1xdk0r00o8Zcc5_53T4kHlLpFs7pxq_lZIepU_OpBk=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNs7SfWbsnQZfa8awctPvfkKE72y4y46_SLuC3AHiSpA1MMSRCLmG-VimQ_cQ2OkhhFbnoPfgUnWrZc-jcJsO8Us4C4x8czBqkUWWYJ3QQYOMSWRf8RE1Uw3A8VFEN2t3-yHW7u0Nenfy_f0o=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjr8_4UBC7berxOdIVoTWdVKk4HavL7q5BnEeEcrmESRUmQDmqy10rkXMNBWJbvu7B4a6dTnQEegG7oVT6CWEqdR_aODCeGK9FRAHYygRtQ6NSWLddveeyh4UNJOK8j28Couu7ckkIocArVhztMXZnkgZcd4brrFhuiBfs10EJcRy8JB6j0HB5QK_PLO5fMPp1gX6o3mKU1LybtkQkuBOcffP0vW8=)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQExhdgKzUznaWLwJQbrm49kivHDWZphkg1fyS-2O4J7AfC0h_5q4bb-Q03hHAg2VIWFb0kNBKNZRsDFozBv34Fua7uM0QzfFn3QEVCPOLBbWX24Lz06QzlvANcpVNhWXXPsgqnLLRAGhxge0GxAt7kgB1g=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQESc8NsA4_j56FGAa5_raKhp8npQi7oZNGntjtQ_RyEYwoBS8RJDG-C-7wvjMvlZLaj5Fj7JY5Mdb-S2nWRb99WLeODd5iPJT7iBv-HnGCRLvC8ZsQk0427CbXN)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJYELQXY0NYkdmMhjKBWE11pV50OXa87A0TgN0giOIv5qbfYPEl3me9JKfofRkyZDpcl4FgWnqePuxXXA5mtjR-48dwcuU6O-NcgHnBjiABwnPyYkysQ==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2Dxe0IZAhPGSSsdhOzc5266LShBqj_rM_A7JIEqdUtcl-CyzP8gD67vtdgqYJioRIaIv4mwVP1bpERxKpLFiwfVLPJEDzz1lo13z785_Q2qXcGcuJDbuH-E3bNoQpmjh3gIH1tPEQDHGOgOS7AL8So21JHyOix50qixTIIhtI-Fj-yI-H7DRcwnZBv2VPUg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMhlxMBXzMSxAHPZUCEs4rLElBO63BMSpeJv0mQ7RvEAh5aukkdRTTq5DxloxoPjssHDfP5cTNF8W3JUjc-K_1X4JTbV3P73HiFX6SdkPPA_9WQzSSHw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH7ly8a-0VXZh6TW1Sr_QdQxtgOA2kz4CTinny3opYLxT-veNR0OrbfGuMwMDisS_4A76qwlmhBUe-_aqPqn07k8Nlol6zBPA00GA7icSZXfJnFGL6g7FtJ5A==)
- [dbpia.co.kr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrcfnRAnMttf-v1FlZK3dXw8jyQbltdwltwiZn2JEcNswpz5ZTEt6h76kDIPCsIfmfdpPSCl3OFHrNWdxQs6rkiGVpkEp4YZCMpF514of5DQ9azJP1yHM2Hq6lLvonR7mA0sED0xZ9gSPd8C5d02PqxAoiuEXu)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPREaAtUV9R7R0pANBkv1eaoOVby3WJVcLjkR7oFhbvxZuzV-90UOi0cCjXZTC3NrZstWxUAsQqv8E7_71J5Xrhib-xozQ8KG6-phIv1yAyDbykCiOdOpq2Rv2VSU4h3MZ66HHwaC0BQ==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkkBe692mbH4nuKofq2E3AJAQhOkwYfGirz2JHOOSrsh5i_lMtXcPb6Ny3tJKrY0c4bAvLUuUQhmxhd7itv9OhOK_-DzEGwJz8TdqLEIaZxqYJAotC1PJ3weSDGFqQTALtlmXT0or-JTAgZKnA2e31DdhMBVUta3BW0X6GkqksOuj4hOyBEqy6uoSseoENeA==)
- [ucl.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHgOsgMfsgz18uzStmuxA2gQaTvHH7Yp60bHqUon6aavh8Zt01WeC-ZJ2GZzHYxXLoT3ggoo2SXxtWBwIwMJaRZIZhVKziOfcLuEnGLrowzbhZ0QzOcqE3xgraYF0VP7lIx0OdBtueBqERJmu9DcWQ9Ie-mFKgEo9fF)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMINYs7gwJLSOBxguWKJWzicyE1PvhxUUMWBP3vrKtvTrdsMvar5CIfaOduYynwYOPoxpIohC2kQYaRHeXRSv2hvcLab_3jxm0B5SF_Bhl_3kN1jNZMPOnGz8223Da25IE1PSff4m_FJETl6KO-QScKWNCvjS_JCQwp3W0c5VeeI6StvWXOU4lTHyc7QNROZjBlhzQWEX7uvJMYItd9bOg3Ni7uypxGQmZyAEpNt6MRcxGtHSgXY3Vax8oUPoUXw__6ll1VcE1lBCnTXCLTReS1RGbj-ay1NWUtqKlVwSm)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUXtDS1IHZlOY186Jx9XFFZV0AuZrla8-WMCq9dMbGeG4Lwa9uV0BzW4QPGQjfIs5gNXQ4EFl7yWevDvQkqrouUNS51NzZQz8ybf4uYsJfdujs9MzpmhrUGJ3s6mGr-nNuKlAn_TFHmDN97xiLE0Z7TCz3Kgtp7Svx2Ax-WAT_6xrUVD7HXQOTNWYNkYr8Ip76PVZzMg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEezkckGthCdQ1TUs7aboIs7C-UdFsrNToKGk6yY6OOIFhX3uYN3_SfiwsD4WgNM3kCTqtNcURUUQcGETEBikZNRsyprtWeN77pl2JAnYE3qh7pOuXUpG3mZ4C2eVv3Aw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHSD4whVQ4lMPDE7EwW3w3fFVfkHmMvHsnqUFMacYkE4x3OyU_f7RHgHrt_8y5LP8vxoRv-tpkwG6PnvnDvLgGP8E_bH9V03TGVhR70aRwdI0bAdNtGchLzGKy8vWgrEqcouLh4z8Y=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPscIgWQS_AiECx7vCcQ0vc_J60wdT7t_Q0VkljlP6Fjz2sYlzFIGtSKunxKyC1RNTIXI7kRthmSqYVAp8Pj9F4ApQ77TKLIH_NQb7Sbz8vLfAczeZbpQ12kuMv-rJq7goePl7rqUo)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiGJPOG6grdPuKO1mM7VEb8rfU_5KpIyYBqIaLgOyio5TgiHbmprXRav3gwaK_KR_pzImXNHVqT5WgBHTK4vdcwO4cSI64ZioFHjugnTkTC9Sl3qKe_u3ng8nFVjNZhepyXJN1XtTzyP-U0vBGiW9cNstAOq6-G4yLV690OYZM0knwK_kcllRaawl-T1nVJX6zgxYR0qQVKknBOrNR8ncNp4IlDTkA6vmwr6Vg5NOkrEu_hQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHXS6X4V9RilPuhXgwcFGBaQ5dVLkOKyIZZpuPzkzLLzjYi3Cvcj5zhFo_Je3GUmd7Y96_c7e_4KGpTyNL7fotghfXYZUHzXUlPA0p-JGoyQGjqncB4HQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_GCud1dd1ExIF2opyD8EWSKHR1hDceMUHhpV2r-HIcjqurF2v1GAMn0MhN5Qjo6MgermsA9fusKx5RESMMwb5isd5JkrQR3_2H0Rsz9Qkfkj3cPqk)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIkuBxhWlaA4S7Ab57m20YJQu91vpgprrgrT_XhTfFBDCPEhVhXklPQRsmcwyqV9NVGmIh0sdqD8s1R4u64j3UpkckXsXHJiJFuE2Gn3g3LCzLqGIzyLD00WV49YJ8bH49vVAauVGZ6wuQF3wNOWwgFh35S8ittmkYw_zhPu6khxgalBy6FkwumgdAboUAzpTYUPMTncZKPYySCi0yo1JH0QVapi-fWQo-mGiMQ8lj7PWluEquJxwC3yuExqpq-A014oatxO4FuypCVw==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFbkXuAUHBZJTFsZawJ1wRJASnb-bMEszY9eGBAK9qL4szh4XXIgyIa_Ib8E_ali4Cg4O5rYJpSNTZ9KNpaP57-2qGl_zA8lcokPYe4ToKKu7dzhyoH9A2w-FZUETkdQsI07CLC8fr2IeFSsVFViKOeDUwjSdPbiPtDiyXsx-uz2MxZsh1uGcU=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEiQBxdGfkj5UWmKUkmN1cbQc0uWZQL7jXbI_3H00eGz6GmlGROx2x1KDgVwYk7X2gLGgu2VJaETgI1X-YZ8vMDN--QHvws06rlaGdTEf10ij8EX2Vx4g==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3FsU8dyQgI6kCIZjj7NP-9pwCcujWr6uymHi1Ua8YxhVm69TkZP5FwWRlT9BZwODOJbEQRiJQnSHlaEJZp3vL_M5hrmKnY11NVgCgJGT4efTRjXlve1s-BVzx0fvuSI55vvO-7ykH8MITW2Xbzw9iQHnCZk9fPmaB4aUc-tjfj1f96H4jLluVj9TF50wap5Pn-fCJDz0fuph5dmDe6woRm_aHE3nOjTRzmVelWXgZctdu_jt9rW73rBhQscQ5zcFZoSZvF7pnPFy4)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGaGMWE5AXBZnLqZLGVNsIZREzmwERwDvAg8-tK6dTqTzgUP349WPIcuq5KCJGmxar1wUjImoONPcMmAchII0WEZbYS8RueAwpY9XsuoILdxfhNMBXWoKtGDg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOGh0oSbjawY9wmsdfBg7u3JHfaDnAy_f7HKOjRxJCkm8WlCfNH1HJt2UUs2TsCx563SW-lBCGKR36S1d66EgiyM59EeVt-s2c7DUpSF_o7pK8PQ71DzM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvNO3ZECIAUraBZR63iq7m_x4PVb-spjEUixyBjmJb4mElb5O6SQ7imcVZybaGqbwwHUdtDJEUTkwV5HWNM0JJkJmyd3pGYuDnTdTgGcz76DRwcGHoobRKSg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlf9BPIw2mTTNLxbQb1ikMisvNmOPGYhoj4mfBJVY5EPFaJCdsejrwL41hEx8QcKJiXkeHNsXam3xuabFZeYD_2AcnAUlBFAoe_QsnyafDtQMgkOEJ-QUf)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0UN21T2NhuVW7MhZqBk9lBScBHIgpYWBJSsUwbp704v6f4Bc1Qd1euklVycrqHP4zYTEyYECdU8lOKTyHVk2DL7QTUCE1BSxti6Muj9NHhceG8iTCU7E5RkS98EOfkJlrQe3TPWCGL1w2hcDLkNiuUBS_q50n1QuzB22Gm46iGwHTFzAyzcDBES7bT1I151Mecoz1Rp_LDPtcP2SP7Yse2e_PnhXwFCdTbA1dsCNPHKe2dbMKn5o242xSHY4RiRn9VA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3nm2RTuRbLj0YSDjYqoc_BRyJtNr--v_Y4eXsYRshtzouz1oPn4yBbfv0xh8ibDet7sh68SY0FFJfhMVI6pc5xnn5pMTK-8o3OfrG93F8SH7vUPI-qg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELu58TaFAoF1Wi4xPibzrjkhDj7I0i5kCyLElmTVAxCQkKKL1hXROFkinKbNuandDI4cpAAxpkUSf-ZUu2BGxDEoM3_5XaStPmCb0CK6A8789MFUOfaA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHi7myF6FLs8qsIKhXVDiMWewxWgkGWXgcRI0c70Pr8JZALuIrFLvXiwOnXi5Dn0zSGaI4VzJv5sIjqKzMUhMvlv0qJFF3BsCMnqLf8elqw5KYC0t0ZOqP6Vw==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-qloJ7GaEhhae6kovxUhKzvSMjn7IBKSQKDneMFivkjLWpkQdRmNHUX2lDaG-9ruzlpJ4Fxy6kJ_z5wEarZGGDYAneQanywR9-S6CJN8ZpYcq4jfypjesg2JFwCMHYEz9JaiaHSciMA==)
- [meta.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHo1MIKhNSOLqQUPocSKbtixMxp8OWInKnFWbc6FsR8yL6R1mw2g3Myl8uAZbRNpfb7jf-n8_DYGpVTex_q-nymy-9IWjYQeKgq1EciFgB2qpxlAeReqJELxwqbcQiFCbat7deG5jt0L8o0vYPWY3lI7YBXeigpL-GrL2nhnVvhyHBOlH-5LWbkmTTj17T0gDEJFsWyLRfVPb4a-SNUMk5rADVxIp_dCMLh4Vk2jIdG0YCA09CkJAsyJV1F)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFnR1MZV5GqBSRBWcMTK2yIV3y3nG1QkdMhctdL9TM6x-_IuOgXNB7PdNN2OQc3IG-gIlia0Zd_EUbVF3cabssRtI7gHIIfxO2aZ5fWS_crBez6NwAHFR9RUHp49q_seGOjZsdZhSQAVRqjJDrlDqCzzq0h3kWWLwfnPIPaIbVjG6pog7mpk-pAjXtRN4_zBWs4_8LBUm0VnvafwE52)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQpo0iIBtCYiwYzlm6VDAfLBiA7uxhaga9RzwsFxyJqBjtutFyLhoHkXHKZLRB92jgNmIvvXPHaqBA0Tcm7kL9d-I7rDnQ4tw_W4NZx3pfKixfIzjLVd411A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTDCNVDqCGmyJB84RQ5M5uJI7gb8hvjT1IEHih4zVQ5COPmF1U1DpvOy4k-5WcMeDm_JUM5JMC-RvtR7C6q0r5HuwlBbtOaCmUJ975jHgDhyYU21BgVeDpFA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFU7kBsdTf8Q534hMucZ7a5PxBs45D2WKyUqg1Kc_fcxKNvWw8JgNMRvgOhXTvRHT0-sZXWWQQPeGCjmJwUku9g8UNXSeICLvW2Gm53zMc2Q8tG4OrxO-4WHR2AhL_EZTjWS4Ft0HAkQDvsYgeylMbcwP9-FkfYoa2v5EdnXZPVqtgrvr-GvHY1fUnVXniCVrzXRRlUCgIyGR5CT2uQzU9hmbgX6B6DX0kftpmAbOA4s6oUGp8=)
- [epfl.ch](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEK48-9hhm3TMztsEPryfLTduqA_xiejB8bpz-vY1vmF3eY1lod45mB4losBEIkDJHaEXqxPBmF15cQwUEmN7v6sKcNTmF7rvE_g5_jUCWSD_MuzuiK9mfmZl02_EIzYI6r5HjqQeHzFPKmzAso6WIYJivbN_CuqTuYOJEpw7j-0EdDTVdCH09-w0iXVmgxlvL7Tj0qbRp9leby)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTwI1Ow0jXqSmhtgkyjimBM74QyXGbdCRXB-7aphck2WhqUQYjgXMpDXscEC2jQAlvMW1jYrHQUAtMEQleFsaiiruDT6-fUnnncDINi_XBoNncsdHuZQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGbIqiU8O_PVFyhHeFnmLWimvItUa__lO4sBLN_GjOYjDLgrDQxMD_d9hFKvpGaG6H5cbZgw5X5h6jCXJxZYaoFDHddFu7nPQCoIKTh2P2xigMy28FdIP3n9_Ib-HDpvd32WOsKhLdbEIwcoanzoiNWRxxr-FKRjbP2SrlIYPVC_WNpbixAdD2qjqN7YTqWVOPAfzPTw-dHcVul6uCLoy4zKAwCuh8hHwTQqPWgqx3-qXZzKg0=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDE4UcUiuU7m0qmnbWF2vb5hLuycSsARYfRjovR19ZU9OMSd1VS3mg3sVK3nkDtyyHAXdRIx1yKCjsl9oqKfoGbVajeaa04ZYaczbgUdDIvxfYDrG0GiltGg==)
- [atomistic-cookbook.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELV2XcvNY5aE6LIcGYyAJvHaX7TiNczy6vpgNY80rk7A0KHInM7oiVqviQ6GxhAc1aNY6KP7ut7fUrgO-vm8bmbqsB4hRVa7w8mjljAeHyONoAlp1JTfj0VVrWF22x7lRy_y1B9k1emQg7UWDdHelMXtUVLOsqm1Y15Z4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGV5fIN4_pGY-1Hbb61RjDsTWLnLYyfgdgT9QGHkJEVLy_-UOyeyuLsORgIkWCguWwEeHVgRO7KarKccLAcN71nxhYlG-YR-kyn7Ve23fYb9coiO_2JrA==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwYBxxhIBWBAgtIF4EgAMBu_4Q6qC47xSNHuBob0CzzYgfIiMHUtNnAZAHq3YNHxlqgU6HeZi3mJV_dOX7EPrhZoa2QJfgigzgk7tyWf-9RPQdaHJciWHoU3DvLWJ5puWUseOTaSM5dEhjnHLHW0jRyNrM-p3YrIdw42eAVqVjEH57Bke0Ust9nqJNuBwYVLi85t1RixWtslAOzqsSIBwqvVcoP0A98F6m)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHA7Gon_wIyaX5m8aQpCRTKv6NWr0_68THRc81iTOtL2a6-xjMqhjlv97pN8zo80SR_w_K-IgFAHugc-_OzEfP7obE9PjmOZX2v8o6NdTUkNlDxvfhJrlVqwWo-nVldxzNB_9_eOmE8OFWQPHpNnCZiTzVjab--vKVi-v__DChY8h2TbAgnpv4o572ENMb2Ti9qmQm0K-z3-KZFTw==)
- [nationalmaglab.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElPu5Zc_SbpE9J72qVsUHsTbvipdllbySm_MFxlsCtWhx3jz3t7rG6FGZgoH0R_GQlCACpeY8vpG3vacpkk64-g89ebHeiVzIH171IbJhTZkYlvB7jSroJ7HyOb1F1JpUGgXsYnyFFBUqs0Owhpnbxyja_m24OOiJmqlGvSSA9391udPxL)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGQlFx3wrzs19KGU2V3YAukl5lnzGXBHYQ9pMSPBgur-ou1v7o1dzvgiyexIkxoeY9msXfQ0bmZe7bFHUKvHQ--kdOZHXKA5iNxwiBmySk-SOXc2gldaZTHbB5OFjl4HM2OEZfj3rspEsCa2BgsicI_ZGjH6tQFHWhSjbpFu4X3xGyiJlkxq9OwKJ2Fh9jVMrmCDUdbkU4CCUyALbixzykFvvNBc6yWXvjZxv5yPDfD_FTE271JsI5O62Gz-S9UUeqm1hkDlfqxz6lojcM9nwhyA==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHE64XSRVMRxw14AJlJImzGFzz88R8If8QoXmP0Bj4AVdb-TpykFzdxhuyGqX7lHT4Ii04jT9kA0ask-XxXDiDlv2nMMqVhiISpbC_xqpkMX_2aqrMw9bagvkyipf7dh_jvy9nqdv3iX5_j1imyMiE08WA9kmNUVWNwcTObYhIOAehHI-mRU4p00ZEpDOkBNCzUy4cBCFUmu_omoQ==)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGI02on9zwIge7JMa2nOlTbLeN96AaLJ8HtrirL9NiG1rBITCa4uQ2V3Y7W4GYT_cBEKknl07DfYgL8wBOO3Xspzy2cJleXJXwVytUJYzTqBijQJ_TzJoZ1r3t1VEdwUOZz)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQROTbKOWe34GSFR9jALOWV78ZpGlaBPzfeVkGNC9rfoKCoI-F6TLKNjwOtIJDEgTgozY--3kpTR2j-2ZDOWPeDLFm6Tj2p9KprpnKRjoY-RIhfna2wqvnWA0lBRX3hQ==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRrMjgEV0EbrXBC7qTZzCEXJ_04XDqyEG8v-VUznn16VyO6Vl0CeCj1CB24YK-XjAS-HnIVxxXs1ZFVaRwjKq7vD_J0HkJOmm9unHMdSpHfoY80pXPecfZWX242XAePozUBQWWMudsKDWPsyExY4IIOeeytT-5A3Vk3jd-Ct9xBPmX1gO-AAYxbiN3VwxXNDmM8ZaWuMo0)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhRfV-inGVXzfegxYumjnXsDG3kYwR5hajnIHdS8woqMuA8r80K6aUKL_HZ4uEIciwvpbmQZEqYfDjFN8P2ExhxFtRbWpNVy1lPK1OWDQu4fRXFwpmu3zLVA==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGfYn2cNBdM0lsb8uhz8efzUidnwx3fMQXF7trUw7oI4G57aG-wHiCwGF_KrqExG9KuIjqnHgOYUV4KwPqy49Ws9hU2gjhoZyzEkbD7PMHAzw5H_aiGNsONPpR44697CjdVefyKHh61aUF4xUE-c0LmnOk4STP-HgVodMptPs-s)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGq-SLdnubJEfz__m9MttdderzRZJsv3zRc1BeaXQKfDeZernAY5joF4L18JiN8lZmivTaHqECbVy9pCltQC947141AP-pbO1f1FFxLo4BUPnXyLh0HiAHHU4MowU5SDULFcCZ9kplB11pBNVnoBbyDwmPE3yLBXdrc3YRRBslBOjDLmBI0z2OIhqA31blThYhlMAJXScwj)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGbMNXxP8GCpn1kNVME9CdD_PW_KOG2LH8UZvSwDUUiES7E4LxuvyE17MdlhqfatAueK1KwCtwFQ1xN-K2seicXcMNhIQdrLu9RsXTo0ZWVH0PgefykvfMOwbiG34H7zMZjDujGFIGlE0wE0RkhWvddFd7ldhCQDGb3jg5RMSSlNojtCcGD0_0KpoeEQ2NIgyuZ6wlvOYMTt6clkPq2VUtPDQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHb7JGXBxCFky4ysuqQZTvYWd8jieuGibnRyM-zpQAs7BabGvtjCGUqoZJZKSzFVz8y_ZCUuMavKNM41JGmmnsdvmbdFkoNd2N4cmyUcC09NqJDjFjALY5etp9ujsLXOA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGWCBpF3ARKIi1k86aoKwg7wXMfBZlPSqFDv6W4hCFL4noVsX404UGV3BhyaDahNkSgfgbxPesT8WmNQKt33wr3qbsG8kjJbkIY54L0sRylP5IUA4h9sznBTDHo3h2D_G-9_HLA3Dp_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcSC_qNXPVBNgn3vpLSfHuhX4wYzZplS9komZ3ezkA3TIm65IgDIw30HCHyH4EqnAv7O3KqrLAVCCiGC5kOJ924LnvDZasB30OGdEdn0aDDFhmqDs0lbSoEQsHDABZblg2ZhvfnFCEUBigY1loPAmLn8M=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1ORNdnMA0veV0_4lZn5ngYWr6Ct7SVCcElc3OfiWvtnoc82Yiv2zLY2_CIfRnyWcaO-9Poq85Fd4OS0q5zMpzzIk2G1Ym2419bJJisYb2ngGyNkAPfmFTMf9_4nvSeC9ttrh6OKUn4ehFdsxQtzZ9Cayix6zCKB145qEZso0l549PYm0KkTUFkXmK0k6uh5ubDiJfGQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlrDIo-GV83g4Th700YlKqYKaMawvW5cpzu7qxuT361dqaDWJSsdUWoAnhiaLmOyR58PYbEkRBkQP2JcOEvun8xyJi8L_ZLBjmXkKyeKBaVCeclkFWJ-Ob)
- [nsf.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmq_LwUfhflyabJBNSov2vTVNQ-T0lxfEVkDHMkHq19KfPviyYA8XziPs4heP6kdmPFXb-_xUd3rABGowXfhrkAQ3aFldyOlBEkKbmJpxEf-mPG5OsRmWKNXBoYqxLGA==)
- [sci-hub.box](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFKT2YfY-NZoEjeOG0NFBykzm9sPpSkgiXCH6D04rxTFwMH3sGqM7noDS3RiJFnbh8Y8FWCch_yk19afzXZXrVZSeAMYg3vcJcPiCebDlZ-G81ICie9ctaQHHHD2sO)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIrgVsZ3WZybrGzB4ohh9Q7n8CZS4MqYeo9kjPzxKKEswk435hn_WbOMfC465UhI3auEhnOGqxPrLDIyoTv5yEi0cTHQYWFIZPGNwMiCZVlO9lS1MprEjPGvaGqFpUj6D2ulBewq5TiMTC5IQefD_PjAXVanJZpLfUFsStUK7rvb-RZNiEyYbXGPh1eK3jZNrvygJjy01rD1gxZblFvp_beg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHfR-HSYYW59_Jdfw2Vf4wlDPMmzaJHYcCbuNCudymH2TTbHQW-ifZXHFQKyyNS4NyXMxxbI0KEfiVaV9HWAT7I5x4E9DZQQZ3bCgyvXp5wYBKUfy0oIA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHemkJJIpH4aztTzgv4LW6FVG2XD92h5vtMJwuTFiXBnQRsZk0lB7Jv9iTZrBBza1gnx9S2Jus3_jQ-RnG7p3YSC9oTlXx-QIdGk6LjTRDo72q4lsPsRvwcbjSWpgLE-gcJqQMh5wJ5wCGzokqfZ272JnbQZUhMW4pCsNbIwKKlBtqzuP7t8B_wQKQAVZEfRr70g_cFvORafSGqsTvq0IROUaTcqEZK9sugeaHFjr0AdUAnJtsNMdmFBeRC7Y3hFMcjpFD7Isfv)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFd-mbITXQNL0wlQLRXP-9fofH3BZRBv_ToIE4Z3aQ9TshNsOyujyt_D9GiX5Z6xAjjJjLndzCs_4wZKvc1DMQCqP4ReCM-JdAvtDHWWQL11zgW8benu87A8PfOGSlF_gr9D53jd6TArqhEZwIbWwzmdAqg0Ahg00cHsN-pMVS-TUllx3baD1Pg)
- [maaso.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHafQ_6TYzXUcyNivjuTm9IP_Srp9IdYG3XSLqAUYcUv4yCwwTvEQNr0Ot_ngstK9AYbPeg13_aTr8c1l5OBtdApjK5hPhCdTjfVS0t36QOlxCX_BaewAkiDDobZEQo7toWcpn0QLK0QWILp8oA)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsVxcUrhI7Ag2CoGpGRF4eWsTtNz5iu-LA79SlSsE0Lllq1YGiuFLVxrxyLGOSGFwHpGq1ejEjMgmODySFzNL81aACj50lq-AJwn2G4ar4OOVv4iCFJ8m2MEjCXIuO3lekDizM1w==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHV-UjWpx_r8rI4yxD0QZmpX1uyYV2K3l9RoLjklK2ng_ff_KB6sm9PqkXZHwdtOdXDjsV3yhM06PXMTNzj2RoHwENKasKz2ZBZQVF4m0eqgkm0PQedB6JcC56yMkPOMZh-ZCe9wg==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEkw6xffF-VtzaVjBtwo0PGMOqfXBT8Cy39Ln-Ud-eg8FI5BqEdUt0qMCPjenHtT8pE3pr_lE2TqIUk0PyEg6FzMwVZKiReTUDRH46EqqtVNx91OkulRFz_-69LfzW4LREVTaeaKF99xdl8-2qZNYb-EW-LANg7kJirUCDgzx1-Mf79punXRWraznXEg7Ni79wpwSquYVJtGZlYaKSo7lXlaMa2)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8M3eD-KM-PlFXfftTREOsK44NvVAe2tfv7jjSENWlmf7inWcBoRHfd359LEN4bONdwFz-lJqVIkPFLeBoDHNXMonHpTayKRBvEuht-99_H1fs-lom20IrmO0B6swP3moLYTwY9L1r73uKZQvb-XunljpS7HV61T3Iyl6gNiAQIKW1WNuh4QfTG7Mw7r4hm6OfHnWXgmb3zL-H-J5ErDYW4cAhhrTbSe-jiCRE0TZDWib2Jj-02qqBByqBtfQ=)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwmwGTerRASgOiEBnwyeRgc4Y5zL4KvF2_Nom3_McRHKGBE41WGzv4X2cdr242geO4tz4x1h2RrWgyoNhVieojzE93qKAIa7yLcsyo9PETT-y7gLRltXRaqUg5zX9YOa4NzwRO8obL2ROdUOex1Yn2ChY=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5VHgDSE6qe7rDcMspMxdOtKtEGuxixIMTxw4XhE48_NayegG2GH3OTcWgpQdGEGSc1muOgMjdjYA8gCSB7_D5A7fCFbj7sTZ7ovbGpZjuQbFOTMItNTsPZV2ogfESl-EYDPqZ_yf1rg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNX-IDSE4wz9EBCnYxNiDXbNjcTrU_D0FdvQvphSHgCbDGPTet70_xbtXVhgvh7IgmR1MnTNu6NL-DXv5NuEQPwYDWtNLNXy7iNOk5NSgJVOtCjR-tEQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElF5qI_ktG5y2bso-PZMd5Qj0AI_2hNPzfq-l045bvD5vrpvj1eTV9Gh51FcRNbQL9aVs4hYKAR3fmZtfJLO4XqFa0Hd4PpE-kCPkAFk32SmkgEUIqdNbP6-ayFPqK3rhN1Y1NR1CcBrTHufCkaOZbK2PbCRh6LUg5p0kf2w58LlaOg1GE4p-SsBl4q4Rf6c0_eNahaWzy4DuG7Q==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERHTb9zm2phrz-CANHAcxWgADsX8jR8HjS0KC8O72lCtCMbqOj5LH-w8j_2mwCT_vi4_H7uWnc-1NGL0jw7xBLF4GwR-x1onKnhPFUoNdOLnUAvfB5ZudwtzEdWfVJy8bCVpyxzekwq8OpvvQL)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNFLadBxwhGZOtDNQYProhEcwilKUvmT0t7GObrsHEglMMekUeQ4vQbX_ujIuDDmsgX8B4aa6NbGicmSnX_F5Z2NMxPxwFmdWcr26hmRqs7TWT-tVzx0a7tw==)
- [researcher.life](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFCfk9DYzSqTsyWT3X2t0nNqdSmb-Blxrn5BCKu-7L4URIBL6_FA7QuDEcrXep-12s1IW-l6IFpfKYbvcTNuJTJ0-uzxR16CBAuiDVHeyXzlNL_cjkDYzCf2G0YqeOCiTNTA0R0WrrxdpKiOHPjvVfPEbXZbpkUvYUWEeukpP5hxvFIlV-PrFlvJ9ZBJO7GjK2eTKBh3KaPffhOlj9BS0Z2L6e4Y0bQPuaAZc2MZasd-VoNUa8=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUyHJFAdqMloBNRUF7S3D-f_lcuRuRkmiF-3m2k-BCKygMS34_vNkG-Qg3EfJGX1QYEFzal-gW7a2PYjaLQJYgJBYFtjFIvVptkmp_tQo7ozWveKYnUOtZBFHjQ86Ogd7U_S78b5OG2l1v96BFjy8aRE7V-CoSM-rGYAg4VOfX2-hL-mnkH5_lrOIn8y8_Gcn2Lhm-)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGs01dy2oRMD3uFt2oOAvHkOARwzGOua_DgAdWmBg7i7FUgdz4d9dlnWMBLDkzN2DHj7g-FsTh287sOfampcyf1Y-UXwUrfV3S1WQhyitMTcWmxkIVRvEW4)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4xUaKzLulaKskk8ve4ncKiF8c7m86UIBAJcvTTLAZlslR7ijIHesFCwWbNLSwvqHXwsUXYMaDfgic4v9kbsJgQqMUOjHX5II76NM0q5CMfH_hYWQosQC6pxiLpgqhqnXtfwTettrxX5BDRgKJes7cHJhx33gZrqqDP3p490F2TDH9hPskQE8MpWdEWUK98NNO3v6Ogw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFHFr1f5bGPu1q6yom7nCnoeHEfYSwvMPaF_IVmxFOSrkiICKhndC38JJRJ7rsyGwJjOJijD-N7NDLF_l2c0DGk2jP_u5Yuwdxz7WvR2rzv-zppagVrbFBCEPG0eDa6cJhgnENxgM_QmmcO50b4bmRgedzyf56CPSjy8Y9Wpm3E4fuMEKuygCyTSXX3B3jAxN3lTz3eiM-y8l4D28RdcGSy634KpoIAPZfB18TkJnU-zC0PHMx61v2qGc6fpcERQDpfdBAC27PsFqX6rv7RVStafv-T)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_tCVmiqSwJbY6m2ktP7MWhb7QsBNW-zm2UscMCnpen6ibQibJQZM3a9qUNGpONhrwc5mHY0et9wbyc2XEz6Y3wHuHetLdMx5u7wF1eUCWFPNkxJnVtMVxMq8LEdeLdYjvrSZLPB4Tgd1s-ZYdqRGpN-FjSBXzBCosPl8wrqQ_3xkIkcy79W0_UjPIRe8RGLgNkYiEBXL_dv9BosRlx66RK1B0i6boCR4oajy7apx9TxqIVafA8l38s_5-6-4vyW6-R36ghNtNXUKtMz3pxTVuMH64)
- [meta.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIQfVUoekDOyD5UQrqzSPHl-HD4PNeDtxdzvIlRRvKIgVyGZF2von_9ambdV8Mx0k7ESwmEY3XosxDU-NH2rzP76pB0P89zJljQxQrmNo0EB-ZK1k5W50NkBsbzFXrJ8BACN8FKh99KQAoBMqFCITc_qDcecopFLyfrCGapRJLIFljhEKBkeN9PfFwnPj--XlWps-Sxg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEHh9g0GE41GbEf7zfb3Q3Opfr8ETtUKv7Qcm99XUj1geyEe_t0Tpk9COq5ZRe7WaOxH1pvbUCAxQFGvhr4pypp3sMnYZm37AWOSIdzPLDXdcsxuooyYfcu5kSMnyydKRx01mGw1tAmKaNddUPBl7APwbqu4uRVjK3IoBM2e3StG9eRnFY28CVM2OX8-1KNiAE9uj10HAFa4w==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWRjUJXWWihIXXCEDPhzaNoCmR76iiUpXGirhR-ljcbQmdXtspceFTPDPKcIssmdbT-xKU7L4i3aU_cI_8WfGEMQ_kaShDQO0yGgeqUAjzpL3ZxlUud9Ut87FqTZahCA20-5w9PSTEFyhKP3i2kVw-wkk=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFdVMR0pVc0D5h30GzmuU9tK4x-swOvj_NGqEbb_Ah7_YZjq9bCBLE4B3xzVbYoD4rWpFdktqmQbvify3f3BaPamWVXt1NmpVj_LRFCDe2m8RGeeszwght1XA==)
- [chapterpal.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFxxuIy8XYZqTvCOAXYLgVateVrtXDEYBGQB0n1g1F7__YkjrrtitARdg1oUaeN8xM6mUhlD0tZDUR1Ukz90suYsphErej3cu9ibcqOOep8hYts3o73IgJJAdKbNajyRpxvoaLxlkAreGnM3n8uGpa6BIAqvXMmrwyreGwzZw7SpE2VhY0rma8pCvmsl7kQfHY)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFe68JLkZnO3I977SQwmdBAwNIswXWlQ4kMznIolRUoRn_Btt3p_Xqu6T55S0PMPCSxmdTQNgXVhTT6xkSmARWBh7a-Ym_wM9FpDRmx5T9dxdLce1_SN0KmPirgmS_7U2UgSredxG_3JW1Q-J9EmSvNrIr_IG476UpfCzrMd1m0kmqzNyvmUA_8IZhaH3GlLtHVp9I7g_tXLiGMWUaKXl-vFSLASjbL7w7h6pchpy96vRUYW-3OBooBnm9EYwzZvvHMgXi8sKj6vffaU37LA5iNLN_L)
- [iucr.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFkKag4z6vdJimG4P5cst9fLcoAZqB2U84Y2MfjQadE9kucCgUTgb-wVtA4osPaF2O1fCIlp6CXDDsxxnvUJ8sOJJEoVo1Qxx7hjiluN8wtwFoZiLa_DeMxOr9TpznGhfFn6oOlAAWr-bMMQA==)
- [birmingham.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH91bTSXW2eYJN08_IHEQTTrf06kN8frCKPvy5RdXG2K2JRsJOnQWsigAzyFAqGpnKUs1SdOzNoRfpfHT--XMohD7eGe4K7-t2oUmFyEjDGHiHL_5XQTMh6bmlXEgTViGsEDv9C-qSJLbRPlNomYxTX7kWck1cdmuiLyE2OPEb2nr2UlgW6Mb3q)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHU8Mlc033nAllhF23hvsbuOO8mE5LqkoGLW4H3IvGEGOH7E6Xbk65qDly04LpvY8_ccyTlkzC_oE1b7afKyTyDECMLX5DnIXoNgR_et4lQvn9861cfK7liP2AcSr97qUtWIFezjRI3gub-XHIeORE8PxHUuZs=)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFC2NdaMzSgTYTXstxGHNvVmacWMN1OKU--JBImytnZTItszrG5OtFiDuTcnvcAdGSxU6c_Tw_ET3jwPdAZ9YcR2ivYcfsRiNZkPyDEhCA5YlxnzwkLJZebsIydgxi6ILWhfLmgGcfRoEfhccmVl4_irg==)
- [uni-stuttgart.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEIQpXQJ6QFgWnE_8JJUM0Z2CR-nskVmLmQfb5fNAoTBBlu-8lzgZzS1O23l8Pmxwde25DOZk9cUHNv3Wu6ljhez71uObcLqjHEmPbhKmt0GuILmHiO4oarDcAuPWrlblNBzH7pqrVnGb6yQhXc4wvsEChlg4EAt56DzliMLgMOr3oA3A==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQESEKRJh0lvivpLAOcofGkGLiUxugIXnP2uhEVKrPg5bDVeJnMB5ZjPvm_OUB4I_lhs274sMONsbPpVfOkuMZ3p5WVWT8QSyuOHKJxZpRubO2MBKMeg9jBO8A_Bp72Wdy7rx7KkcJctO0F2DA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHY8Dv7vzpTnnAqItmKiqsDe3lpnBGOC6h0CpalzHHHlp2hiI_NUnOQkDHRlSCuVLaQF1FJ0Dlbz3Yd6QeMsMjrP4UApH54V4i7xprtlFV1tGWpgKsMWExQSdEHCOGAcAdr8jJHgY6HZVLhSZMFG-2zIw1-fYEusAa85guAdjN6SIxt8oIq_bQU53xB1SQS-9wBUdDDvDkxyhNTw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYcQXLjQCoXd6OqBAYlqFDuVcNsKrlMN-QFBGOHcrpK7L6HBDcV9mmOw2LJMKhNCYdZiSHVYO_ao9QtgGSmF1tP4IEY72Af46Uia3HJq8HBOYyRLn18yhO2fKuMpKJFw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyBEzQlc3WraomEFEZaAihF8pAtsyPNMchBnVROxNCXezjsJD8GB0ul3uZpiGTKYsSs3TJ05O90qgU0rr_2Urtz3ixMjKkXvG6zUn3yQzDjnUhjggZnS9yhUBL2DV485P9vcdCME1R2XW8HUjPDDLbHN-aQ7UZzkr5yU94t9YYaE5ahCv31h1Tz7Fd-S3BjdXpCNKbiNCyeAc=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBuip0TWxbEHXPy39flDvK_SyL2zZJoMoFNgV7HHZhpIg3yqHXt_7bBhqLfItvM04_n4pCHMIEop3a_yHqq5fFarMG8r7eeMmLo5qtvFSjRshy1phP9DrEMFdDRI3Ih_twDkZz6NTM2A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHx7cxUg4FqXRhXLMUzc4mntl8WT1gXPaJ5Ves4oKs0LuX262nR0QXn9bN6XcB7SdupbCXdphAutb5_m7zr4HAmti8aQPdT_eMNEPzv48ex8mTpBVgPSw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3paGlkj-JqWmXoWHAIkfpfO-bIdxv4TN-XGjUe6gXXsAQfQTxXEMQnTcWFeOC5Sujpb5s69B6wr_kM0qKpwSEesOf9qw37_sRwad0IdcBYoGHwifC)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGOk4uic2HTUobuE3QUQ-isDouwI0tNB5413Ql3BPgfV-QJ-Z6dry5B1RSSTJ4TB4D-MHzkjlwq0-D5tJLIixlsog-EmKkzsg6K_VAmGNI2TRJ52eJ9gYksGQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHrSYxJsA5G6ulGGWwzXAs3PIVuSZz0cxjD-8JmWCgOARAqvG4BFdqD3y4yHNdkyMmP0Q9qGAukm_76PMRPEtQeelXjnzbn9cffILegSwOyQBg92woQ2PA_om1BuYQXRQ==)
- [uky.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHqq5yprpM6Acso0pkKoCDZddopcA33NNZAw_ZlACzlIMQVHulJctXoKJpIt7EWQPe38UMG5vBm6D_M6a9QRDH8uG_Virg9uFpfWM8Dd7SGYVucs44w6mjux94_-ScIdj588I7ft3i2cEQ_UNbrtdcKWKao5-5AehsrDY_ZjuEvDC0SQVgipeU8jrT5UEXHy5Qtig1KbBN-9t-KnoxUNjtwXw==)
- [elsevierpure.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFN8NggXW79ld7oYuh7gbVetpy-53kpIHdZdbTOq9b0Og91T18wK1K8zJfS6vVnkbE5Q1P9otlppYYq90piINTul3tAtIIYSBB_JjPYalf13vzzo_vDeidcYzxWyFAgp6MdckpJq6FIMwhS65rV_9Ve_kNgPVK0IcBQcivN0h_LTyP65_tDUKIhTbw62ovNqTmKw-SZRlQ1JVLuq8yMkr46xyhue6Dq475eUw==)
- [iucr.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWfOZ0Ubfa3scCaYCF6373qF5NvPZZ8fh60wLkgse3EB605xK_RvI-tBgdSnq4MWsFz1lhskRK5ePRyIKeq20g5ruMe9w63VgZdIOTwkVEcOjXB5V7FYVg7l4x8Tp_lvCK5GfaJbV8M0JAadDIBnS6IxrUZw==)
- [olexandrisayev.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGXu5YNzPF_Ppry3XDOT4xvCll4cIHdDHcYUPaupuy9-VavxKzwJ_gyz3Dbk08EGZQ1qOOixU2BMiJ32WhILo2s6a6PqV2SCt519NEEw2LJld32PjSHFLYWa1NMML8jiA5VIJLciDHj)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-moFH4at_1y3IQ5nWipNJ9hcihVipT3DvpUF3nzSw4P6R9EVr3MnRqyNHFlqHTWUXGYyY_1GQ_76YdIVPxHE_cwJcF5QSAobv5Y-EG6SuVqRndDuz68d_r3pxOie4c2W-QYoyAzJq5tNOzrjsh5JGpxh9zkYUWP_kvHlHdpU13uoZVjwqXHwZ0-eGFd0wTxUDr7eYV4wTYOuvsi8=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHOCgR1g5Ivlkl5gHwVgRZOctp5Z5HtYucLHAqud85oey4nUXw0aLwqXBB8fqITw8wpe6inS_VNEsPWMMvxNigzFM3jkATNPyi1SCYFwQ-St50dUmplt4fJMnGx2hW)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEas7xO19IfO24KU50I7tduTjS2JrZWbhZBV3v4qJvanJduX5U1uuE0cYgEObVY18Iz9wK6GpdzIcWX_90ndbUVwPfRo46hKgCXi2tsyLJWaX1s4QdbPddcKEI1tzZqdkIjrkOwjE_LaJ7JmZyeJag5gvuE_bWV7yCPP4VQ6GWDlRfCsH0bgnny_cIVXpVpvxseSy1WSjX9_9shwSY5quEkNJj7p3Pa16PCb2XgWFdtc97tMhxUEVuzICih6GwRZo-9q_s=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH7Ym0QGm5pNFYEUxZ7J8WGrnkk-xpecO85qSmrlvbY-Ji2U_2CQ6gZDXIV-UqS_zoAdTRecKZdOJx2H5EzF7_Fum_B3y8eG4n_EICED3fR0dFIVhpPhtOAIueufntbJEo-6WUR9EYKt6aJMyxWWwY=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsBoRXJI8bSiiaxfekx1O3VHZMvpg8KQiBGoiqyzwU9Coo644pfDtcJOyOffI41MgGZShxwH5BzfHrB493FMLW_-qCJwLyrCSPcwuoA3kZovtf_k6On7g9jCDwhKnM9RtoBMUpheSQUWaCspWCcpvoZUQZurt2wYMwmkjkUfui5SA2mA7qTCfrlbrv-fpmCTIoMugTdICW3u9_WMPoHzmOh4hI4dyBkn5j36X1OIEy9tXSkbNityMg0Orl60SMR_U8R1GZ0ORE5RaDzloSl-sj8RnI)
- [pnas.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFljV8NjgXBA_GU0U4uq9cOAmhYWAbzT4Roaljxf1NgIp6NuaNkRA-nPnM_bBXj267Zuk_-SM8Z5a3T_gsHnoVs1xXztcxkLPAHEfNKc86JA3a4FZr2TQk3pLsk9eiRy4dph4dm9EZCoJp8)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGd-04ECg-vWhro--U5wOKAY-OfpzSdpSxc-TCgf9N3Aj46eg7Vcd-4E4VHskMO4Jj_yywbhFnU3Z47wZ9v7aTaBu8Geat5qHfNN4Fbgwj4rsG9epxeu9lppDw75Yl1Kfq-tb4vlFLtKIL65VzYvK9aO6hGBSDeB5MW0sM_TjclqQ4emTugNuDuVElKl2ZHIUi56Ojg3A==)
- [pnas.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHf3Tgb2ItevFYm6EKqR_w7dKNeMdVQQtmTkgawYHTATN7RyzlMwcLPRdcFvuS0PtKdTKg3qJ6EJZ1kz-TyuRzKeFBBEhsYaJIXhqRDvzTMdI4l0PiWLdcuRnwi047-18u6F1xQIbI=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGICF-9yJ23D25N-amGsm5OViLmdqSeTkad3D-VY0Lgc1ozETVqMZz2m3LrHTS23b7bHOAGQZLbzLjvPFgS_eWGJ5mVvHBErB2Q7NyR0qcXxAVNZu3lcQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHaN9pN8q55kL0Wmv7Upos6zS9UPEueWRDUeCbEVi1KHiw2lzuUcWah2s7GeNJxdySZ5wvdUmwBLb0ItyjO7ENMqHcjwaYNuFO9kMXjWVaoLD-tGbpH9sA=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlDBFQt17QqgMEbioq23HlsH8LJ5hkDdl54zST9p3J0cF1fpmt4rLfCoXfhQX7Ab-lguaNs8tDca9bH0xlJMNCwPs28QGUZixHrkFIsR6-Jns2yJH5dw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHk2QbbsCRPmkyh0iit89oZHZoOFynb52HylnhIKKxjrPKr8PrcI-6WGbAFSPesVPByZhzxeUFE-sxHmJ2Hkv9csNVeU1LCQ7bODwv-iFqt5goEnLvET8C-RLittPl3JlU1FqpuNt9m-OUvMrTf2jVg6WV8DXvD227KlDkXtaXRybOm17L1W805W8PSdA9U4ic6ijPC7xLZMkjK1IIxiPnZLuLs4hkXVq_HRblJUEXfRtlBA_8jskwld8rk-w==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGEQdvwtNh7c_DKRMWWJSjU6Rpo9_GjH-WIUZNNxqr51O12pZU3ySMUgrYh0kP1MSpzu6w86KBlCBLykvTJSQQjkQL6tt9nvpkcja6BNLFwzlUmcVJeS4x8PzJmc_YADA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_DCS0bAIS67mmUF8bu5CtUrHhm_vAAA-wqoDjcGLI0V0sPjSCf80IihAdXX2VPuIMe4wH7YegbT185zftrwKhT7BtBVdaBh-drpv3FjNFc1fI0kAFVNURMoW7)
- [soton.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFPI78a8OkXCB20flSPQHSgmGL_vZkO4nK58rvVAvZrK47bLZvKtDzFPHkiNMGxwVqDbtEHgBgxkGb6JXq5JH4wMPAOtWs_MVd9FzL_smIw13GWjZM63Kr1m-MPoYD54_tWKLraNJbNcN7Un_wPzm1VZmG41koE0_DUUrlBhKTLWA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhzyNJf9svEQ5bS4bPj7OwejZXhsl9MlsCdIbKDyxIFWHa-2mvvXYyIFTsHU7EWn4c9evMBXx-r_OdL66PPE68UgwtIBd57gjHBkC_BJzzRWX7ASTEYSpYtbNYTmxf-q5S79-LFLBnls49PPj5SN6rIxlxdnAhM9bkRDNevSQfLBpgZ4TBffXY-F6z6cH6h0_oWdFz-F2oxitaQLrgLP4cmVpT1S96POBebUAZwB8hmAP-3Vwpd7KsULFxOR4A8ejNdPII6Ixw8MiGm7I=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGFgs-TJwyuOhuE4Rc13Q43UalLpxEzPgiaavwL7i9cYS6grHL-Ylu2nQ97632aI6NFq-MfPPQYB9FCz1szjDopqyPRLBsFhm7gVYepZQJ23tB8vGxeJFyw3PDJph-Zins1Kkx7C09Kc3Y_bowfqOHcGbVNUsvzIvhyACI3O82amM9CKt40gKNcVsqQXZe1tnJNTFjCghvbkNpGmGzi)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG_Bqp_7RwVlUwrpivYO-xDXaojf6xRgmX_urjlS3_BC-hgbHOZZu0CumDPr5u7bkWLdMNw9iCdDKC9oYuHjYZGC3nGO9M9J4AE9KlW8OtlHFACfuo1UjGjbJKFICepejM5fXhOxigw89KBEQ==)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1z-OyXbPcoZOebMCHULotmyO3ooACmkaU3HPuSTW0_dqLH-b99Bll1QIAqWybaTJXm7GxDJCpP7ZP_M2Ml19XMTcFAaJPCgsXOvAV7ZALEJNGzUSw4Ka7Z9nm7rSQKQmSRnt3esEabZGNIWbbcbeDZWjyZP-6)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEF2ShpGqozAE4vJXlxMEouJSk2u3qtgSsxyZ_E03WKEKOwAnE0XhkZIJ8wfFN4I6YRYuLkMEHroUSUl3CsliHnCNQ8elGCmTG9MkNJQhgvs50o1547oxRvQWO_Ti6yTksaibaDuwV7hcwfdBZkpVOaqJsVm-XgMnR1NlbhrdPix11oOwkPeAV74o6N4mPKr2x-ffuM4ouu5jbxbU8=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4newivz9gMyIPjdUvSzhz8SCmP978zoYfEk1QZItJ7mWV-x552Ox07ttjTLEsD5qTRdkqpxu99XNeHUtZXx0MKVf3gT7T0RRcqlTIykvb0w5XHYK0TVhFMrAyJOwzZJIVcrNeuKNu5g==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiEm-1lpMrif6KzhSx-0-ehp0nkVZXp9GxPejG4TXoa5F3N0L6Y2xN_LHS-kJAZx6zc4vup3N8bV4sAvNHOyl5Xob4IAqCu2ss4guXf-XmAu9OGewWvCkvtcCMYQifyAkaNVk2JJSkLnw=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMM7Xu25WWs6nUEWCyuJ0kHF7aGvZAduInpz8yCG35URYVJCTHspFQShH22L-F_j6TdSjcPpvVunyilxVPsAU83vu3G2FIGwyTtWJZmD7LZmVfpISy4tYV9D9R)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGj7g8f5cQf7F8xvgCllAxO1PSh9FCh5T9z1iQ9f0tsR9EkjNkGKBQrXdciApQ8Ca56NuLn2Tv0UFWg7CPHrd3e5bxisVmeTyADPW_CupF8c87jlLBL7XSRfNg8Fo58UB_WjDx4DiWKMMKtlji7kk2a8lMM9xafxv-3FxqyKaNg2O9W-UkQJoMfMX2s0Lv9bVwEHL-0goLgYooIg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbXWrrm92x2BM8DMwQ_tBjbDTJKrv8j93yoqlaX53T3hKjiq4t9_f3VvGZopqBEltRTzMOaE_Fx4SkkOq52B-f1oYtDU728wyF9YdIAtYRO7dOoRvL7gkNKtX_CijoadL_mad2rMR3xSdxzwXWGmNni15gUQFsiW2gchhwry0ONO6qtoRW6eCk23n0nQn0THo5mbeFjVVLvNSgLYUg1lkK05M7MrxPTGt6zZxl6NDqVWlsr0slzJGh4Urd2ua4GrM7eFjlioxwgPME9485bFV_2Z0=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGxctSaNSv1iUoVvkUIQBErHX8Cg8Wmzmky6nDPiapTnRRoTaMd1jLe8s7Q_QCoANFvwyOelwiKZ-tvfOsriA7alfg4RA9Plmj9YG0MPr6GdjkbArlN6WzI_KBJjk87Rs9KJOGsMOdgEQ=)
- [bsky.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAhrFKYAHo3u0wz9kJxsX5lPvV_3QxxOCBwLShVsEAi5Xc686eJPFUJ_cu_qUUaR-qpcmcAtHF_cilVNausp9juvBzBJiA_7KFEflYn40lqA_Ut48RVy2tF05lTM__Gb-8vNGA)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyLTyoCpFZDu4Rj-ccBkAGKNGiEOna2QKI4SJIG4wvw_boqUtNXzm6mjW3EkHE_09vgfxhGLenp1KeTGAOosfDQmaCDFVyYc7bqYhr0f66dzjG0PU9M3zOJw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFB-IB-jiTYmzwteOb3ruf-WjM3xwPnX-YMQDNeAuea3KDTn_vyqhGLuW9GoXOEM9QZDA6DfLU-tPH_4j0LBlDaaHTK6Fs8nr_DMa4Fmrcs2YS8NpkEaw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvBFZ6lliPwvLRsiwt77bTycaMY62Ks5zh2x1XAfQK-SHLCoLktyOSb6CY3jglk9bfJgkU4NoevrmLBFf60t3sKGN3FZPTUnYMmp4nwRj99m55Ygg8WL0Uwg==)
- [samson-connect.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEUY4GUNsl5_lsc2sLp3jqspl1GanByngulIbpI9F8KwvRaodYUBxZgsr7wg5g-vUjZP8hOYYbaVM7YlKGdD-O26C7NQNmv5wreSiN_VUXrOa6kpjjGTnJ1fxEJyMTMPcRlO4k7GmjKAhDsQpjPpUhXbXkbDuP8yiXSUF1MNKNH6Wf7s4M=)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGf7IklvsYiiGxSLBQeIYuTSSjoEmYLxwe_i6A5MyxutRge5SrEdzCZdLk0RTeWi-_6eYvl9T3eI0TjQgKIQvwRoqyHX_khm3TwOoa2oI9Aptb4utEEYOiF75tapq1_w6pQi1M=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGIxZIT-Apht1PFnNrKnQifvKK_i6hIuqiPvBUwCfb1_avrCGe7qigKhpftBf1g1mrG7pPhBUxk5j7Dgi1hK3gB_NnqCVXKEBOhPXaGWjRXcgb3g19ckc0aVmhcGpLWMY-cHZcrSx_bcXeQA1hHC9wYkzXqLZszvlWQSO1T6LYB6CjpVdDJ7gsF37p-l6XdfvEg6E37uuscoPOfOxRyRw==)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC12063060/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12063060/)
- [https://arxivdaily.com/thread/76901](https://arxivdaily.com/thread/76901)
- [https://rsc.66557.net/en/content/articlepdf/2025/cp/d5cp00593k](https://rsc.66557.net/en/content/articlepdf/2025/cp/d5cp00593k)
- [https://www.researchgate.net/scientific-contributions/Muyu-Lu-2222995257](https://www.researchgate.net/scientific-contributions/Muyu-Lu-2222995257)
- [http://arxivdaily.com/thread/70155](http://arxivdaily.com/thread/70155)
