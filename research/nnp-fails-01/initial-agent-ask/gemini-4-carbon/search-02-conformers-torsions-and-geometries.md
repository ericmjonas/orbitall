# Gemini (gemini-4-carbon): search 2, Conformer Ranking, Torsional Profiles, and Functional-Group Geometries

*Gemini (gemini-4-carbon)'s literature search for area 2 of 13 of [its brainstorm](brainstorm.md), "Conformer Ranking, Torsional Profiles, and Functional-Group Geometries" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 14 min 34 s (15292 input and 31559 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched journal articles, arXiv and ChemRxiv preprints, machine-learning conference benchmarks, and technical benchmark reports from 2020 through December 2026 using queries targeting conformer energy ranking, bioactive ligand strain, relaxed torsional scans, bespoke force-field parameterization, macrocycles and cyclic peptides, strained non-equilibrium conformers, atropisomers, $\sigma$-holes/halogen bonds, and sulfonamide/phosphoramidate functional-group geometries. Overall coverage of this area is **strong for torsional scans, small-molecule and macrocyclic conformer ranking, and bioactive ligand strain**, with a surge of rigorous drug-discovery benchmarks in 2025–2026 (`Wiggle150`, `MLIPAudit`, `StrainRelief`, `AIMNet2-CPCM`, `AceFF-2`, `Egret-1`, `OMol25`). These studies reveal both clear counter-evidence—modern multi-layer equivariant potentials largely solve neutral gas-phase biaryl and fragment dihedral scans—and sharp failure modes, including **gas-phase electrostatic collapse ("self-solvation") of polar and charged conformers**, **charged-torsion outliers**, **degradation of torsional accuracy under multi-task charge/energy training**, **shallow 1-layer receptive-field breakdown**, **optimizer stalls on noisy PESs**, and **elevated error rates on hypervalent sulfur and heavy halogens**. By contrast, direct evaluations of **sulfonamide/aniline nitrogen pyramidalization angles**, **chiral P(V)/S(VI) prodrug stereoelectronic conformer preferences**, and **full-length PROTAC ensembles** remain nearly absent.

## Torsional Profiles, Conjugated Rotors, and Bespoke Force-Field Fitting

- **Benchmarking Force Field and the ANI Neural Network Potentials for the Torsional Potential Energy Surface of Biaryl Drug Fragments** — Shae-Lynn J. Lahey, Tu Nguyen Thien Phuc, Christopher N. Rowley (2020), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.0c00904`; ChemRxiv: `10.26434/chemrxiv.12780056`; URL: `https://doi.org/10.1021/acs.jcim.0c00904`.
  - **Claim (Counter-evidence with scope limits):** Early transferable NNPs already outperformed classical general force fields on neutral biaryl rotational barriers (`ANI-1ccx` barrier MAD $0.8 \pm 0.1\text{ kcal/mol}$ and full-profile RMSD $0.5 \pm 0.0\text{ kcal/mol}$; `ANI-2x` barrier MAD $1.0 \pm 0.2\text{ kcal/mol}$ vs. $1.3\text{–}3.6\text{ kcal/mol}$ for OpenFF, CGenFF, GAFF, and OPLS), though `ANI-1ccx` is restricted to neutral H, C, N, O fragments. Quote: *"Significantly, the neural network potentials (NNPs) are systematically more accurate and more reliable than any of the force fields."*
  - **What was tested:** `ANI-1ccx`, `ANI-2x`, GAFF, OpenFF, CGenFF, and OPLS across torsional scans of 88 drug-derived biaryl fragments against $\text{CCSD(T1)*}$ reference data, plus NNP/MM umbrella sampling of ozanimod isomerization.
  - **Relevance to us:** Gas phase (scans) and explicit aqueous solution (ozanimod NNP/MM MD); drug-like biaryl fragments.
  - **Proposed fix:** Hybrid NNP/MM umbrella sampling or using `ANI` torsional scans in place of empirical force fields.
  - **Citation certainty:** checked.

- **Benchmarking Quantum Mechanical Levels of Theory for Valence Parametrization in Force Fields** — Pavan Kumar Behara, Hyesu Jang, Joshua T. Horton, et al. (2024), *The Journal of Physical Chemistry B*.
  - **Identifiers:** DOI: `10.1021/acs.jpcb.4c03167`; URL: `https://doi.org/10.1021/acs.jpcb.4c03167`.
  - **Claim (Mixed — failure on charged torsions/conformers, counter-evidence on neutrals):** While `MACE-OFF23` surpasses even several hybrid DFT methods on neutral valence conformer and torsion energetics, its error spikes sharply on charged medicinal-chemistry motifs (such as deprotonated sulfonamides, sulfinamides, and protonated amines) because charged states lie outside its neutral training distribution; `AIMNet2` maintains consistent near-DFT accuracy across both neutral and charged subsets. Quote: *"Note that MACE-OFF23 was not trained on charged species, and hence the error is much higher for this subset, but this will be addressed in future models."*
  - **What was tested:** `AIMNet2`, `MACE-OFF23`, `GFN2-xTB`, `HF-3c`, and ~25 DFT functional/basis combinations on conformer energies and MP2-driven torsion scans of 59 diverse neutral and charged (`-1, 0, +1`) small molecules against $\text{CCSD(T)/CBS}$ single-point references.
  - **Relevance to us:** Gas phase; neutral and ionized organic/drug-like functional groups used to parameterize condensed-phase biomolecular force fields.
  - **Proposed fix:** Train MLIPs explicitly on charged species (`AIMNet2` or next-generation charge-aware potentials) when parameterizing valence/torsion terms.
  - **Citation certainty:** checked.

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099`; arXiv: `2312.15211`; URL: `https://doi.org/10.1021/jacs.4c07099`.
  - **Claim (Counter-evidence for neutral rotors; capacity-scaling limitation):** Higher-body-order equivariant message passing in `MACE-OFF23(M)` and `MACE-OFF23(L)` reduces mean torsional barrier height errors on `TorsionNet-500` to $\sim 0.25\text{ kcal/mol}$ and full-scan atomic coordinate RMSDs to $\sim 0.025\text{ Å}$ relative to SPICE-level DFT, whereas `MACE-OFF23(S)` and `AIMNet2` show larger barrier errors (and `MACE-OFF23` remains limited to 10 neutral closed-shell elements). Quote: *"It produces accurate, easy-to-converge dihedral torsion scans of unseen molecules as well as reliable descriptions of molecular crystals and liquids, including quantum nuclear effects."*
  - **What was tested:** `MACE-OFF23(S/M/L)`, `AIMNet2`, `ANI-2x`, `ANI-1ccx`, `GFN2-xTB`, and OpenFF Sage across `TorsionNet-500` (recomputed at $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$) and 78 coupled-cluster biaryl torsion profiles.
  - **Relevance to us:** Gas, liquid, and solid phases; neutral drug-like fragments, peptides, and organic crystals.
  - **Proposed fix:** Increasing equivariant model capacity from Small to Medium/Large eliminates most neutral torsional barrier errors.
  - **Citation certainty:** checked.

- **Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation** — Elias L. Mann, Corin C. Wagen, Jonathon E. Vandezande, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2504.20955`; arXiv: `2504.20955`; URL: `https://arxiv.org/abs/2504.20955`.
  - **Claim (Mixed — failure of universal/inorganic and earlier organic MLIPs on torsions; counter-evidence on `ROT34` geometries):** Materials-pretrained `MACE-MP-0b2-L`, universal `Orb-v3`, and `AIMNet2` perform substantially worse on `TorsionNet206` torsional scans and `MPCONF196` macrocycle conformers than MACE-based `Egret-1` models, while `Egret-1` also achieves lower mean and maximum errors on `ROT34` gas-phase rotational constants (equilibrium bond lengths, angles, and dihedrals) than composite DFT methods. Quote: *"We find that the Egret-1 models equal or exceed the accuracy of routinely employed quantum-chemical methods on a variety of standard tasks, including torsional scans, conformer ranking, and geometry optimization, while offering multiple-order-of-magnitude speedups relative to legacy methods."*
  - **What was tested:** `Egret-1` variants, `AIMNet2`, `Orb-v3`, `MACE-MP-0b2-L`, `GFN2-xTB`, `B97-3c`, and hybrid DFT on `TorsionNet206`, `ROT34`, `Folmsbee`, `Wiggle150`, and `MPCONF196`.
  - **Relevance to us:** Gas phase; bioorganic molecules, drug fragments, equilibrium functional-group geometries, and macrocycles.
  - **Proposed fix:** High-capacity MACE architectures trained on curated high-level bioorganic DFT corpora (`MACE-OFF23` + `VectorQM24` + transition states).
  - **Citation certainty:** checked.

- **MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials** — Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. (2025), *arXiv* / *NeurIPS 2026*.
  - **Identifiers:** DOI: `10.48550/arXiv.2511.20487`; arXiv: `2511.20487`; URL: `https://arxiv.org/abs/2511.20487`.
  - **Claim (Failure / mixed):** Standardized downstream auditing shows that while organic-trained equivariant models (`UMA-Small`, `MACE-OFF`, `eSEN`, `ViSNet`) achieve near-perfect scores ($0.93\text{–}1.00$) on equilibrium bond-length distributions, ring planarity under thermal fluctuations, and reference-geometry stability, inorganic-trained `MACE-MP` drops to $0.50$ on reference-geometry stability and $0.40$ on `TorsionNet-500` dihedral scans; moreover, even top models score only $0.65\text{–}0.71$ on the 500-molecule dihedral-scan benchmark and struggled severely ($0.00\text{–}0.29$) on the initial strict conformer-selection test cases. Quote: *"While model hubs and categorisation efforts have emerged in recent years, it remains difficult to consistently discover, compare, and apply these models across diverse scenarios."*
  - **What was tested:** `UMA-Small`, `MACE-OFF`, `MACE-MP`, and internal SPICE2-trained `eSEN`, `ViSNet`, `MACE`, and `NequIP` models across 220 reference-geometry stability tests, ring planarity trajectories, conformer selection, and 500 `TorsionNet` dihedral scans.
  - **Relevance to us:** Gas and liquid phases; small organic drug-like molecules, liquids, and flexible peptides.
  - **Proposed fix:** Task-level leaderboard auditing (`MLIPAudit`) rather than relying on IID force/energy validation MAEs.
  - **Citation certainty:** checked.

- **AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules** — Stephen E. Farr, Stefan Doerr, Alireza Moradzadeh, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2601.00581`; arXiv: `2601.00581`; URL: `https://arxiv.org/abs/2601.00581`.
  - **Claim (Failure on charged torsions & older NNPs; counter-evidence on neutral scans):** On torsional scans spanning `[0, -1, +1]` charge states against $\text{CCSD(T)/CBS}$, `ANI-2x` lags far behind newer MLIPs, neutral-trained `MACE-OFF23` and `AceFF-1.0` exhibit severe outliers on charged torsions, and even for top charge-aware potentials (`UMA-s-1.2`, `OrbMol`, and `AceFF-2`), charged rotors remain the largest residual errors. Quote: *"While UMA, OrbMol, and AceFF2 demonstrate a more balanced performance across both neutral and charged molecules, charged species still represent the most significant deviations for all three."*
  - **What was tested:** `UMA-s-1.2`, `OrbMol`, `AceFF-2`, `AceFF-2-OMol`, `AceFF-1.0`, `MACE-OFF23`, `AIMNet2`, `ANI-2x`, `GFN2-xTB`, and GAFF on Sellers et al. relaxed torsion scans, Behara et al. neutral/charged $\text{CCSD(T)/CBS}$ torsion scans, and `Wiggle150`.
  - **Relevance to us:** Gas phase and MLIP/MM condensed phase; 12-element neutral and charged drug-like small molecules.
  - **Proposed fix:** `TensorNet2` with neutral charge equilibration and explicit charged-molecule training data (`AceFF-2` / `OMol25`).
  - **Citation certainty:** checked.

- **Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations** — Stephen E. Farr, Gianni De Fabritiis (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2608.13355`; arXiv: `2608.13355`; URL: `https://arxiv.org/abs/2608.13355`.
  - **Claim (Failure — multi-task charge/energy tradeoff):** Co-training a single MLIP backbone (`AceFF-2-RESP-1`) to jointly predict energies, forces, and per-atom RESP charges for electrostatic-embedding MLIP/MM degrades relaxed torsional scan accuracy compared to dedicated single-task energy/force potentials (`AceFF-1.0` and `AceFF-2`), regressing torsional performance back toward `ANI-2x`.
  - **What was tested:** Joint energy-and-charge `AceFF-2-RESP-1` vs. single-task `AceFF-1.0`, `AceFF-2`, and `ANI-2x` on constrained `geomeTRIC` relaxed torsion scans, `Wiggle150` ($2.67\text{ kcal/mol}$ MAE), and RBFE benchmarks (`TYK2`, `CDK2`, `thrombin`, `p38`, `JNK1`).
  - **Relevance to us:** Gas-phase torsion scans and explicit-solvent protein–ligand RBFE simulations; drug-like ligands spanning charges $-2$ to $+2$.
  - **Proposed fix:** Highlights the unresolved multi-task trade-off; decoupling charge prediction from the valence PES head avoids degrading torsional fidelity.
  - **Citation certainty:** checked.

- **GRACE-OFF: A Machine-Learned Interatomic Potential for Organic Liquids Using the GRACE Architecture** — Anna Katharina Picha, Johannes Karwounopoulos, Linus C. Erhard, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01169`; URL: `https://doi.org/10.1021/acs.jctc.6c01169`.
  - **Claim (Failure of 1-layer models; counter-evidence for 2-layer models):** Strictly local one-layer `GRACE-OFF (1L)` models deliver only mediocre accuracy on `TorsionNet-500` torsional energy profiles because a single interaction layer lacks the semi-local receptive field needed to resolve coupled through-bond and steric dihedral interactions, whereas two-layer `GRACE-OFF (2L)` models outperform `MACE-OFF`. Quote: *"For the single-molecule benchmarks (single point energies and forces, torsional energy profiles), the one-layer models showed only mediocre performance, whereas the two-layer models outperformed the MACE-OFF models to which we compare."*
  - **What was tested:** One-layer and two-layer (small, medium, large) `GRACE-OFF` models trained on SPICE v2.0 vs. `MACE-OFF23(S/L)`, `MACE-OFF24(M)`, and `UMA/OMol25(S)` on 500 `TorsionNet` scans ($\Delta\text{AUC}$, $\Delta\text{BH}$) and organic liquids.
  - **Relevance to us:** Gas-phase torsional profiles and condensed-phase organic liquids/peptides.
  - **Proposed fix:** Use at least two semi-local message-passing / tree-graph ACE layers (`GRACE-OFF 2L`).
  - **Citation certainty:** checked.

- **Fast training of bespoke SMIRNOFF-format molecular mechanics force fields using machine learning potentials** — Finlay Clark, Thomas Pope, Sarah Maier, et al. (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15004169`; ChemRxiv: `15004169`; URL: `https://doi.org/10.26434/chemrxiv.15004169`.
  - **Claim (Counter-evidence):** Fitting bespoke SMIRNOFF valence and torsion parameters (`presto`) against `AIMNet2` or `MACE-OFF` metadynamics energies and forces cuts `TorsionNet500` torsion-scan errors by a factor of three relative to OpenFF Sage 2.3.0, matches direct QM torsion fitting on drug-like fragments, and significantly improves relative conformer energies across 510 `Folmsbee` molecules over both Sage and `espaloma`. Quote: *"presto reduces torsion scan errors by a factor of three relative to Open Force Field Sage 2.3.0 on 400 molecules from TorsionNet500."*
  - **What was tested:** `presto` parameterized with `AIMNet2` / `MACE-OFF` vs. OpenFF Sage 2.3.0, OpenFF Parsley 1.3.1, `espaloma`, and direct QM fitting on 400 `TorsionNet500` molecules, JACS neutral/charged fragments, 510 `Folmsbee` conformer sets (including phosphate/sulfonamide ablations), and RBFE sets.
  - **Relevance to us:** Gas-phase parameterization for explicit-solvent drug-discovery MD and RBFE; neutral and charged drug-like molecules.
  - **Proposed fix:** High-temperature metadynamics sampling scored by `AIMNet2` to fit all molecule-specific classical MM valence terms in ~15 minutes on one GPU.
  - **Citation certainty:** checked.

- **Torsionator: Dihedral Parameterization and Conformer Search Made Easy** — Giorgia Brosio, Alice Triveri, Pietro Vidossich, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01006`; URL: `https://doi.org/10.1021/acs.jctc.6c01006`.
  - **Claim (Counter-evidence):** Modern equivariant potentials (`MACE` and `UMA`) integrated with multi-conformer clash-free scanning reliably reproduce DFT torsional profiles across all 500 `TorsionNet500` molecules and antiviral drug leads, preventing steric-clash scan hysteresis during automated MM dihedral reparameterization. Quote: *"To thoroughly evaluate its robustness and general applicability, we benchmarked Torsionator using MACE on the TorsionNet500 dataset, comprising 500 chemically diverse small molecules with reference QM torsional profiles."*
  - **What was tested:** `MACE`, `UMA`, and `OBIWAN` across `TorsionNet500` ($\omega\text{B97M-D3(BJ)/def2-TZVPPD}$ reference) and antivirals T1105 and emivirine.
  - **Relevance to us:** Gas-phase scans feeding condensed-phase MM simulations; drug-like small molecules and antivirals.
  - **Proposed fix:** Multi-conformer clash-free NNP dihedral scanning (`Torsionator`) to avoid high-energy steric traps in 1D scans.
  - **Citation certainty:** checked.

## Gas-Phase Electrostatic Collapse ("Self-Solvation") and Solution-Phase Conformer/Strain Errors

- **Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins** — João Morado, Paul N. Mortenson, J. Willem M. Nissink, et al. (2023), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.2c01510`; URL: `https://doi.org/10.1021/acs.jcim.2c01510`.
  - **Claim (Failure):** On conformationally sensitive $\gamma$-fluorohydrins governed by competing intramolecular $\text{O–H}\cdots\text{F}$ hydrogen bonding, Gauche stereoelectronics, and dispersion, `ANI-2x` predicts overly strong hydrogen bonds, over-stabilizes global minima, suffers from missing dispersion, and fails to outperform an optimally tuned GAFF force field against QM energies and experimental NMR $^{3}J$ couplings in chloroform. Quote: *"The results and discussion presented in this study demonstrate that ANI-2x tends to predict stronger-than-expected hydrogen bonding and overstabilize global minima and shows problems related to inadequate description of dispersion interactions."*
  - **What was tested:** `ANI-2x`, standard GAFF, and QM-tuned GAFF on 10 $\gamma$-fluorohydrins against gas-phase QM ensembles and experimental NMR spin–spin coupling constants in $\text{CHCl}_3$ solution.
  - **Relevance to us:** Gas phase and organic liquid ($\text{CHCl}_3$) solution; fluorinated medicinal-chemistry fragments.
  - **Proposed fix:** Bespoke QM-tuned classical force fields (`ParaMol`) or dispersion-corrected/solvent-aware potentials for condensed-phase conformational sampling.
  - **Citation certainty:** checked.

- **Strain Problems Got You in a Twist? Try StrainRelief: A Quantum-Accurate Tool for Ligand Strain Calculations** — Ewan R. S. Wallace, Nathan C. Frey, Joshua A. Rackers (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c00586`; arXiv: `2503.13352`; URL: `https://doi.org/10.1021/acs.jcim.5c00586`.
  - **Claim (Mixed — accurate relative strain on fixed neutral conformers, larger errors in end-to-end global search, neutral/vacuum-only):** A SPICE2-trained `MACE` model predicts neutral bioactive ligand strain on `LigBoundConf 2.0` to $1.4\text{ kcal/mol}$ MAE when scoring matched `xTB+CREST` conformers (outperforming `ANI`, `NequIP`, and `MMFF94s`), but when run end-to-end starting from raw bound poses, model-minimized local and global minimum MAEs against DFT are $3.56$ and $4.83\text{ kcal/mol}$, and the SPICE2 `MACE` engine is restricted to neutral molecules in vacuum. Quote: *"StrainRelief uses a MACE neural network potential (NNP), trained on a large database of density functional theory (DFT) calculations to estimate ligand strain of neutral molecules with quantum accuracy. We show that this tool estimates strain energy differences relative to DFT to within 1.4 kcal/mol, more accurately than alternative NNPs."*
  - **What was tested:** SPICE2-trained `MACE` (with `eSEN` and `UMA` added in software), `NequIP`, `ANI`, and `MMFF94s` on `LigBoundConf 2.0` protein-bound drug-like ligands against DFT.
  - **Relevance to us:** Gas phase (applied to protein-bound X-ray/docked poses); neutral drug-like ligands.
  - **Proposed fix:** Loose local NNP minimization of the docked pose before conformer generation and strict global NNP minimization to remove raw docking coordinate noise.
  - **Citation certainty:** checked.

- **Efficient and Accurate Ligand Strain Calculations in Solution with the AIMNet2 Neural Network Potential** — Hatice Gokcan, Olexandr Isayev (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.6c02468`; URL: `https://doi.org/10.1021/acs.jcim.6c02468`.
  - **Claim (Failure + fix):** Evaluating bioactive ligand strain with gas-phase MLIPs (`ANI`, `MACE`, gas-phase `AIMNet2`) systematically fails for polar, zwitterionic, and charged ligands because unscreened electrostatics drive unbound conformers into collapsed artificial global minima held together by intramolecular H-bonds or salt bridges, inflating apparent strain (while gas-phase MMFF94 overestimates strain by medians of $11.6\text{ kcal/mol}$ at charge $-2$ and $20.3\text{ kcal/mol}$ at $-3$). Quote: *"In vacuo, polar and charged ligands relax into collapsed global minima held together by intramolecular hydrogen bonds or salt bridges. These minima are artifacts of unscreened electrostatics: they deflate the reference energy and inflate the apparent strain."*
  - **What was tested:** Continuum-solvated `AIMNet2-CPCM` vs. gas-phase reference protocols (`LigBoundConf 2.0` $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$ and single-point vs. reoptimized `MMFF94`) across 8.16 million conformers of 7,887 neutral and charged PDB ligands.
  - **Relevance to us:** Implicit aqueous solution vs. gas phase; neutral and charged protein-bound drug-like ligands and nucleotide cofactors.
  - **Proposed fix:** Train a continuum-solvation-aware NNP (`AIMNet2-CPCM`) and optimize both torsion-restrained bound poses and unbound global-minimum ensembles directly in implicit water.
  - **Citation certainty:** checked.

- **Prediction of Charged Small Molecule Conformations in Solution Using a Balanced ML/MM Potential** — Christopher D. Williams, Neil A. Burton, Richard A. Bryce (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c02706`; ChemRxiv: `10.26434/chemrxiv-2025-9hps8`; URL: `https://doi.org/10.1021/acs.jcim.5c02706`.
  - **Claim (Failure + fix):** Naively replacing a classical MM ligand force field with an accurate gas-phase ML potential inside explicit MM water *doubles* the conformational free-energy error for folded vs. extended protonated 2-phenylethylamine ligands (from $\text{MAE} = 0.9\text{ kcal/mol}$ with MM-only to $1.9\text{ kcal/mol}$ with standard ML/MM) because fixing intramolecular cation-$\pi$ folding alone destroys the fortuitous error cancellation with underestimated classical solute–solvent interactions; meanwhile neutral-trained foundation models (`ANI-2x`, `MACE-OFF23`) struggle on ionized conformers outright. Quote: *"A straightforward approach to an ML/MM potential, in which the intramolecular MM representation of the solute is simply substituted by a ML model without making other changes to the potential, disrupts this error cancellation and results in a systematic underperformance relative to the MM-only approach, with a MAE of 1.9 kcal mol-1."*
  - **What was tested:** Standard mechanical/fixed-charge ML/MM vs. GAFF MM-only vs. dynamically charged `PairFEQ-Net` + polarizable `SWM3` water across 25 ns metadynamics conformational $\Delta G(\phi_2)$ profiles of protonated 2-phenylethylamine drug scaffolds in explicit water.
  - **Relevance to us:** Explicit aqueous liquid phase; protonated cationic drug-like ligands.
  - **Proposed fix:** Couple conformation-dependent ML atomic charges (empirically scaled to correct gas-phase underpolarization) with a polarizable water model (`SWM3`).
  - **Citation certainty:** checked.

- **ConfRank+: Extending Conformer Ranking to Charged Molecules** — Rick Oerder, Christian Hölzer, Jan Hamaekers (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c01259`; ChemRxiv: `10.26434/chemrxiv-2025-xkwk6`; URL: `https://doi.org/10.1021/acs.jcim.5c01259`.
  - **Claim (Mixed — addresses total-energy offset noise and charged-conformer gaps):** Standard neutral-trained potentials (`MACE-OFF23`, original `ConfRank`) cannot rank charged (`-1, +1`) or zwitterionic conformer ensembles, and L2 training on total energies wastes model capacity compared to pairwise conformer energy-difference training; `ConfRank+` matches `AIMNet2` and `MACE-OFF23(L)` conformer-ranking accuracy with an order of magnitude fewer parameters. Quote: *"Throughout all tests, we find our model to be as accurate as current AIMNet2 and MACE-OFF23(L) models, while requiring an order of magnitude fewer parameters and matching the robustness of the state-of-the-art semiempirical quantum method GFN2-xTB."*
  - **What was tested:** `ConfRank+`, `AIMNet2`, `MACE-OFF23(L)`, and `GFN2-xTB` across `SPICE 2.0.1`, `DeProtoGEOM`, `QM9star`, OpenFF, `Drug20` zwitterions, and out-of-distribution charged `Folmsbee` conformer ensembles against $\omega\text{B97M-D3(BJ)}$ and $\text{r}^2\text{SCAN-3c}$.
  - **Relevance to us:** Gas phase; neutral, protonated, deprotonated, and zwitterionic drug-like conformer ensembles.
  - **Proposed fix:** Pairwise ranking loss on conformer energy differences $\Delta E_{AB}$ combined with QEq partial charges and multi-fidelity dataset embeddings.
  - **Citation certainty:** checked.

## Macrocycles, Peptides, Flexible Scaffolds, and High-Strain Non-Equilibrium Conformers

- **Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers** — Rebecca R. Brew, Ian A. Nelson, Madina Binayeva, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00015`; URL: `https://doi.org/10.1021/acs.jctc.5c00015`.
  - **Claim (Failure of early NNPs on strained geometries; counter-evidence for modern NNPs):** Equilibrium conformer benchmarks hide large NNP errors on non-equilibrium conformations combining simultaneous bond, angle, and dihedral strain: on `Wiggle150`, `ANI-2x` degrades to $4.41\text{ kcal/mol}$ MAE ($5.41\text{ kcal/mol}$ RMSE), whereas `AIMNet2` ($2.39\text{ kcal/mol}$ MAE, $3.13\text{ kcal/mol}$ RMSE) and later `Egret-1` and `OMol25` models remain robust. Quote: *"These geometries—generated via metadynamics and scored using DLPNO–CCSD(T)/CBS reference energies—exhibit substantially larger deviations in bond lengths, angles, dihedrals, and relative energies than other conformer benchmarks."*
  - **What was tested:** Multiple DFT functionals, composite QM, semiempirical methods, classical force fields, and NNPs (including `ANI-2x` and `AIMNet2`) on 150 metadynamics-sampled strained conformers of adenosine, benzylpenicillin, and efavirenz against $\text{DLPNO-CCSD(T)/CBS}$.
  - **Relevance to us:** Gas phase; strained conformations of nucleoside and small-molecule drugs encountered in MD and reaction exploration.
  - **Proposed fix:** Include off-equilibrium metadynamics/NMS distorted geometries in NNP training and validate on `Wiggle150`.
  - **Citation certainty:** checked.

- **Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery** — Kavindri Ranasinghe, Adam L. Baskerville, Geoffrey P. F. Wood, Gerhard König (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c01150`; arXiv: `2503.11537`; URL: `https://doi.org/10.1021/acs.jcim.5c01150`.
  - **Claim (Failure):** Large normal-mode displacements of 14 simple organic molecules away from energy minima expose severe PES breakdown in `MACE-OFF23(S)` (reaching $75.6\text{ kcal/mol}$ RMSE on the `CUT400` displaced subset), unfavorable steric-clash behavior across tested `MACE` models, and nonphysical extra minima in bond-length and bond-angle space for `ANI-1ccx` in condensed water. Quote: *"A normal mode analysis of 14 simple benchmark molecules with large displacements from the energy minima revealed that the published small MACE-OFF23 model shows large deviations from the reference quantum-mechanical energy surface."*
  - **What was tested:** Public `ANI-2x`, `ANI-1ccx`, `MACE-OFF23`, and `AIMNet2`, plus eight in-house `ANI-2x`/`MACE` models, on relative conformer energies, large-amplitude normal-mode scans, steric clashes, and gas/liquid water MD against QM references.
  - **Relevance to us:** Gas and liquid phases; organic drug-discovery benchmark molecules and water.
  - **Proposed fix:** Mandatory normal-mode displacement, clash, and condensed-phase stability screening prior to deploying an MLIP in drug-discovery MD.
  - **Citation certainty:** checked.

- **Extending AIMNet2 to Macrocyclic Peptides through Data-Efficient Continual Training** — Runtian Gao, Roman Zubatyuk, Olexandr Isayev (2026), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.6c06253`; ChemRxiv: `10.26434/chemrxiv.15002334`; URL: `https://doi.org/10.1021/acs.jpca.6c06253`.
  - **Claim (Failure + fix):** Zero-shot general-purpose MLIPs exhibit an accuracy–cost gap on therapeutic macrocyclic peptides: baseline `AIMNet2` (with zero macrocycles in training) beats `MACE-OFF23(S)` and `ANI-2x` on `MPCONF196` but trails `MACE-OFF23(M/L)` (which require $5\text{–}63\times$ more GPU memory) and exhibits elevated force/ranking errors on unseen `CREMP` macrocycles and cyclosporine A; moreover, 9 of 10 tested fine-tuning strategies degrade non-macrocyclic `CONFORGE` drug conformer accuracy via catastrophic forgetting. Quote: *"On a sequence-disjoint holdout of unseen CREMP macrocyclic peptides, the resulting model, AIMNet2-macro, reduces conformational energy RMSE by 25 to 27% and DFT force RMSE by 20% (25% on backbone atoms) and improves lowest-energy conformer recovery relative to the original AIMNet2."*
  - **What was tested:** `AIMNet2`, `AIMNet2-macro` (`AIMNet2 (2025)`), `MACE-OFF23(S/M/L)`, `ANI-2x`, semiempirical methods, and 15 DFT functionals on `MPCONF196`, sequence-disjoint `CREMP` macrocyclic peptides, `CONFORGE` drug-like molecules, and 6 metastable conformers of cyclosporine A.
  - **Relevance to us:** Gas phase; therapeutic macrocyclic peptides (including chameleonic cyclosporine A) and non-macrocyclic drug-like conformers.
  - **Proposed fix:** Continual training mixing $<25{,}000$ curated `CREMP` macrocycle conformers ($<0.13\%$ of corpus) with replay of the full small-molecule dataset, achieving $0.78\text{ kcal/mol}$ RMSE and exact rank ordering on cyclosporine A.
  - **Citation certainty:** checked.

- **MARS: Machine-Learned Force Field Framework for Automated Conformational Sampling, Vibrational Spectroscopy, and Microsolvation** — Sergio Suárez-Dou, Miguel Gallegos, Florian N. Brünig, Alexandre Tkatchenko (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01588`; URL: `https://doi.org/10.1021/acs.jctc.6c01588`.
  - **Claim (Mixed — strong accuracy for `MACE-OMol`/`SO3LR-2` on macrocycles/phosphamides, but numerical precision & charge failures in `MACE`):** While `MACE-OMol` and `SO3LR-2` outperform semiempirical methods on conformationally challenging `MPCONF196` macrocycles and phosphamides, neutral-only `MACE-OFF23/24` cannot treat ionic hydrogen-bonded dimer conformers in `NCI-ATLAS`, and `MACE` models (including `MACE-OMol`) suffer run-to-run numerical instabilities and optimization failures in `float32` single precision for larger conformational sampling systems. Quote: *"MACE-OMol exhibits intermediate behavior, remaining stable for the smaller systems but showing single-precision instability for the largest system. These results indicate that single precision is adequate for SO3LR, whereas double precision is recommended for production conformational sampling with the MACE models."*
  - **What was tested:** `SO3LR-1`, `SO3LR-2`, `MACE-OFF23(S/M)`, `MACE-OFF24`, `MACE-OMol`, and semiempirical methods across `MPCONF196`, phosphamides, and 406 conformers of 20 neutral/ionic/halogen-bonded dimers from `NCI-ATLAS` against $\text{PBE0+MBD}$ and $\omega\text{B97M-V}$.
  - **Relevance to us:** Gas phase and explicit microsolvation; macrocycles, phosphamides, and biologically relevant H-bonded/halogen-bonded complexes.
  - **Proposed fix:** Enforce `float64` double precision when running `MACE` conformational searches, or use `SO3LR` for stable `float32` sampling with explicit long-range electrostatics.
  - **Citation certainty:** checked.

- **Performance of Meta's Universal Model for Atoms across the Conformational and Configurational Space of Diverse Transition-Metal Catalysts** — Adarsh V. Kalikadien, Evgeny A. Pidko (2026), *The Journal of Physical Chemistry A*.
  - **Identifiers:** DOI: `10.1021/acs.jpca.5c07061`; URL: `https://doi.org/10.1021/acs.jpca.5c07061`.
  - **Claim (Failure on flexible multi-rotor ligand conformers):** Although `UMA` ranks conformers of rigid complexes reliably, its Spearman rank correlation ($\rho$) against DFT conformer energies frequently drops below the $\rho > 0.6$ reliability threshold on flexible structures bearing bulky multi-rotor organic bisphosphine ligands (such as dCyhpp and Dcyppp).
  - **What was tested:** `UMA` (`OMol25`-trained) against DFT conformer and configurational energy rankings across two datasets of rigid and flexible organometallic/bisphosphine complexes.
  - **Relevance to us:** Gas phase; flexible organic phosphine ligands and homogeneous cross-coupling catalysts widely used in medicinal chemistry synthesis.
  - **Proposed fix:** Restrict zero-shot `UMA` conformer pre-screening to coarse filtering on highly flexible ligand scaffolds and verify low-lying ensembles with DFT.
  - **Citation certainty:** checked.

## Unrelaxed Geometry Mismatch, Optimizer Stalls, and Conformer Scoring Protocols

- **Assessing conformer energies using electronic structure and machine learning methods** — Dakota Folmsbee, Geoffrey Hutchison (2021), *International Journal of Quantum Chemistry*.
  - **Identifiers:** DOI: `10.1002/qua.26381`; ChemRxiv: `10.26434/chemrxiv.11920914`; URL: `https://doi.org/10.1002/qua.26381`.
  - **Claim (Seminal failure / mixed):** Across ~700 diverse organic and drug-like molecules (up to 10 conformers each), large PES mismatches between classical force fields (`MMFF94`, `UFF`) and QM/ML surfaces yield poor cross-geometry single-point correlations, while on consistent `B3LYP-D3BJ`-optimized geometries `ANI-1x`, `ANI-1ccx`, and `ANI-2x` achieve only `GFN2-xTB`-level conformer ranking accuracy—with `ANI-1x` penalized by missing dispersion and the `ANI` family unable to score charged, phosphate, or broader heteroatom subsets. Quote: *"In general, due to the large differences in the potential energy surfaces predicted by force fields and quantum methods, we found poor correlation between both single point energies at the same geometry and optimized geometries using different methods."*
  - **What was tested:** `ANI-1x`, `ANI-1ccx`, `ANI-2x`, `MMFF94`, `UFF`, `PM7`, `GFN0/1/2-xTB`, DFT, MP2, and `DLPNO-CCSD(T)` across ~700 organic/drug-like molecules.
  - **Relevance to us:** Gas phase; drug-like organic conformers including charged species, sulfonamides, and phosphates.
  - **Proposed fix:** Pre-optimize conformers with `GFN2-xTB` or an NNP rather than `MMFF94`, and include explicit dispersion corrections.
  - **Citation certainty:** checked.

- **DeepConf: Leveraging ANI-ML Potentials for Exploring Local Minima with Application to Bioactive Conformations** — Omer Tayfuroglu, Irem N. Zengin, M. Serdar Koca, Abdulkadir Kocak (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.4c02053`; ChemRxiv: `10.26434/chemrxiv-2024-xqbdp`; URL: `https://doi.org/10.1021/acs.jcim.4c02053`.
  - **Claim (Mixed — nonsmooth saddle-point traps far from equilibrium, strong bioactive RMSD after torsion-driven relaxation):** When initial bond lengths or geometries start far from equilibrium, standard `L-BFGS` optimization on `ANI-2x` can stall at spurious non-physical saddle points in nonsmooth PES regions (demonstrated e.g. outside $0.6\text{–}1.2\text{ Å}$ in $\text{H–F}$ where DFT converges cleanly to $0.96\text{ Å}$), whereas combining systematic single-bond rotor exploration with NNP relaxation recovers bioactive conformations to $<0.5\text{ Å}$ mean RMSD. Quote: *"We show that the method is efficient when the initial starting structure is far from equilibrium, when the ML potentials are stuck in nonsmooth regions, and when the quality of the conformers in a less conformer size is demanded."*
  - **What was tested:** `ANI-2x` and `ANI-1ccx` (`DeepConf` and `Auto3D`) vs. `RDKit` (`MMFF94`/`UFF`) and QM (`Gaussian16`) on bioactive X-ray ligand datasets (including `PLATINUM` subsets).
  - **Relevance to us:** Gas phase (evaluating protein-bound bioactive conformations); neutral drug-like ligands.
  - **Proposed fix:** Torsion-guided conformer enumeration and robust optimizer fallbacks to escape nonsmooth NNP regions.
  - **Citation certainty:** checked.

- **Which Optimizer Should You Use With NNPs?** — Ari Wagen, Corin Wagen (2025), *Rowan Scientific Blog* (technical benchmark report; **blog**).
  - **Identifiers:** DOI: none; URL: `https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps`.
  - **Claim (Failure):** Despite matching `OMol25`-trained `UMA` and `eSEN` on single-point energy benchmarks, `OrbMol` (`Orb-v3` trained on `OMol25`) failed to converge geometry optimizations of 25 drug-like molecules within 250 steps at `fmax = 0.01 eV/Å` using Cartesian `Sella`, demonstrating that subtle PES noise/roughness in an accurate single-point model can stall quasi-Newton/eigenvector-following relaxations. Quote: *"OrbMol matches the performance of the UMA and eSEN models trained on OMol25 for single-point-energy-derived tasks, but it failed to complete optimizations of 25 drug-like molecules using the Sella optimizer with 0.01 eV/Å fmax and max. 250 steps."*
  - **What was tested:** `OrbMol`, `eSEN-OMol25-sm-conserving`, `AIMNet2`, `Egret-1`, and `GFN2-xTB` paired with four optimizers (`Sella` Cartesian/internal, `geomeTRIC` Cartesian/TRIC, ASE `FIRE`, and ASE `L-BFGS`) on 25 perturbed drug-like molecules, plus imaginary-frequency checks at converged geometries.
  - **Relevance to us:** Gas phase; drug-like small-molecule conformer relaxation.
  - **Proposed fix:** Switch from Cartesian `Sella` to internal-coordinate `Sella` or ASE `L-BFGS`, and prefer conservative smooth potentials (`eSEN-conserving`) for tight optimizations.
  - **Citation certainty:** checked.

- **The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models** — Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2505.08762`; arXiv: `2505.08762`; URL: `https://arxiv.org/abs/2505.08762`.
  - **Claim (Mixed — strong conformer/strain counter-evidence when tightly relaxed, coupled with long-range distance-scaling degradation):** Static energy/force validation MAEs are insufficient to judge chemical utility, so `OMol25` introduces explicit global-optimization benchmarks for conformer ordering and bioactive ligand strain (`LigBoundConf`), where `eSEN` and `UMA` models trained on >100M $\omega\text{B97M-V/def2-TZVPD}$ calculations achieve near-DFT accuracy—yet distance-scaling evaluations still show error inflation at long range (e.g., `UMA-S-1.1` rising from $0.47\text{ kcal/mol}$ short-range MAE to $4.49\text{ kcal/mol}$ at long range). Quote: *"Ligand strain energy and conformer optimization/ordering, both of which involve a global optimization where many conformers of a structure are all subjected to a tightly converged geometry optimization."*
  - **What was tested:** `eSEN`, `MACE`, and `UMA` models trained on `OMol25` across conformer ensembles (`CREST`/`RDKit`/`MacroModel` global searches), bioactive ligand strain, protonation states, ligand–pocket interactions, and intermolecular distance scaling against $\omega\text{B97M-V/def2-TZVPD}$.
  - **Relevance to us:** Gas phase and biomolecular pocket cutouts; organic, drug-like, biomolecular, and metal-containing systems across 83 elements.
  - **Proposed fix:** Massive high-basis ($\text{def2-TZVPD}$, with diffuse functions) training coverage plus explicit global-optimization conformer/strain evaluation suites, while flagging explicit long-range electrostatics as a remaining need.
  - **Citation certainty:** checked.

## Anisotropic Sigma-Holes (Halogen Bonds) and Hypervalent S/P Functional-Group Motifs

- **Learning Atomic Multipoles: Prediction of the Electrostatic Potential with Equivariant Graph Neural Networks** — Moritz Thürlemann, Lennard Böselt, Sereina Riniker (2022), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.1c01021`; arXiv: `2110.05417`; URL: `https://doi.org/10.1021/acs.jctc.1c01021`.
  - **Claim (Failure mechanism + fix):** Atom-centered partial-charge (isotropic monopole) electrostatics used in classical and hybrid ML potentials fail at short range because they cannot capture conformation-dependent charge redistribution or anisotropic electrostatic features such as halogen $\sigma$-holes and lone pairs. Quote: *"The commonly used fixed partial-charge approximation fails to reproduce the electrostatic potential at short range due to its insensitivity to conformational changes and anisotropic effects."*
  - **What was tested:** Equivariant GNN predicting atomic monopoles, dipoles, and quadrupoles vs. MBIS monopole models against QM electrostatic potentials across conformational ensembles of organic molecules.
  - **Relevance to us:** Gas phase and QM/MM / ML/MM condensed phase; halogenated and polar organic drug-like molecules.
  - **Proposed fix:** Predict equivariant atom-centered multipoles up to quadrupoles directly from 3D coordinates without local reference frames.
  - **Citation certainty:** checked.

- **Efficient, Equivariant Predictions of Distributed Charge Models** — Eric D. Boittier, Markus Meuwly (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2602.07234`; arXiv: `2602.07234`; URL: `https://arxiv.org/abs/2602.07234`.
  - **Claim (Failure mechanism + fix):** Reducing atomic electrostatics in ML potentials (such as monopole-based `PhysNet` heads) to atom-centered point charges neglects the anisotropic ESP of lone pairs and halogen $\sigma$-holes, distorting directional halogen-bond energetics and molecular dipoles. Quote: *"The ESP can be highly anisotropic leading to a variety of chemically relevant features including 'lone pairs' and '$\sigma$-holes', for example, which cannot be modeled with atom-centered charges."*
  - **What was tested:** `DCM-net` (3–4 equivariant off-centered distributed charges per atom) vs. fitted atom-centered monopoles and multipole expansions on molecular ESPs, dipoles, and halogen interactions.
  - **Relevance to us:** Gas phase and hybrid ML/MM condensed-phase MD; halogenated and lone-pair-rich organic molecules.
  - **Proposed fix:** Predict 3–4 off-nuclear distributed point charges per atom via an equivariant network (`DCM-net`).
  - **Citation certainty:** checked.

- **Critical benchmarking of machine-learned interatomic potentials for intermolecular and noncovalent interactions** — Kamal Singh Nayal, Ilkwon Cho, Olexandr Isayev (2026), *Machine Learning: Science and Technology*.
  - **Identifiers:** DOI: `10.1088/2632-2153/aea39f`; URL: `https://doi.org/10.1088/2632-2153/aea39f`.
  - **Claim (Failure + fix + benchmark leakage warning):** Across 21 $\text{CCSD(T)/CBS}$ non-covalent datasets, `AIMNet2(2023)` and `MACE-OFF23(M)` exhibit elevated errors on $\sigma$-hole (halogen/chalcogen bond), repulsive non-equilibrium, and ionic interactions (and all tested MLIPs suffer large outlier errors on supramolecular `S12L` and `L7` complexes); furthermore, systematic overlap detection shows that partial training-to-benchmark overlap inflates apparent accuracy—most strongly for `OMol25`-trained models. Quote: *"Across these chemically diverse test sets, AIMNet2(2025) delivers consistent and systematic improvements over its predecessor, with the most pronounced gains observed in the hydrogen-bonded, sigma-hole, and repulsive regimes, while remaining broadly competitive with the substantially larger MACE-OMol and UMA-S-OMol models."*
  - **What was tested:** `AIMNet2(2023)`, `AIMNet2(2025)`, `MACE-OFF23(M)`, `MACE-OMol`, and `UMA-S-OMol` across 21 datasets (hydrogen-bonded, dispersion/$\pi$, $\sigma$-hole, ionic/charge-transfer, repulsive, `S12L`, `L7`) against $\text{CCSD(T)/CBS}$.
  - **Relevance to us:** Gas-phase dimers and supramolecular host–guest models; drug–target non-covalent motifs including halogen bonds.
  - **Proposed fix:** Continual pretraining on 3.8M targeted NCI structures (`AIMNet2(2025)`), while accounting for training-functional error floors and benchmark leakage.
  - **Citation certainty:** checked.

- **Knowing when to trust machine-learned interatomic potentials** — Shams Mehdi, Ilkwon Cho, Olexandr Isayev (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2605.00640`; arXiv: `2605.00640`; URL: `https://arxiv.org/abs/2605.00640`.
  - **Claim (Failure + diagnostic fix):** Evaluated across 3.76 million held-out molecules, both `AIMNet2` and `MACE` systematically exhibit elevated prediction failures on molecules containing **hypervalent sulfur groups** and **heavy halogens ($\text{Br, I}$)**, and standard ensemble-disagreement uncertainty quantification correlates weakly with actual per-molecule error on these motifs. Quote: *"These methods scale unfavorably with foundation-scale MLIPs, and their member-disagreement signals correlate weakly with per-molecule prediction error."*
  - **What was tested:** `AIMNet2` and `MACE` backbone representations audited with `PROBE` vs. ensemble disagreement across 3.76M organic/element-organic molecules.
  - **Relevance to us:** Gas phase; drug-like molecules rich in sulfones/sulfonamides (hypervalent S) and aryl bromides/iodides.
  - **Proposed fix:** Post-hoc self-attention reliability classification on frozen per-atom MLIP embeddings (`PROBE`) to flag unreliable functional groups before trusting conformer/energy predictions, paired with targeted active learning.
  - **Citation certainty:** checked.

- **A general-purpose electron density model for molecular chemistry** — Paolo Pegolo, Joseph W. Abbott, Michele Ceriotti (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.34732`; arXiv: `2611.34732`; URL: `https://arxiv.org/abs/2611.34732`.
  - **Claim (Failure mechanism + fix):** Standard energy-and-force MLIPs provide no direct access to anisotropic electronic-structure diagnostics such as halogen $\sigma$-holes, while low-cost tight-binding/atomic-charge baselines (`GFN2-xTB`) assign a *negative* ESP on the polar cap of iodine—predicting no $\sigma$-hole and no halogen bond.
  - **What was tested:** `PET-rho-OMol25` (trained on 4M `OMol25` $\omega\text{B97M-V/def2-TZVPD}$ densities) vs. DFT and `GFN2-xTB` on 39,845 test structures, substituted aryl-iodide $\sigma$-holes, H-bond basicity, and enzyme active-site electric fields.
  - **Relevance to us:** Gas phase and full proteins; halogenated drug-like donors, H-bond acceptors, and enzyme pockets.
  - **Proposed fix:** Directly predict auxiliary-basis ground-state electron densities (`PET-rho-OMol25`) to recover quantitative $\sigma$-hole ESPs ($0.4\text{–}1.2\text{ kcal mol}^{-1}$ from DFT).
  - **Citation certainty:** checked.

- **PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale** — Sebastian Dick, Peter Skopp, Alexander G. Donchev, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2612.04288`; arXiv: `2612.04288`; URL: `https://arxiv.org/abs/2612.04288`.
  - **Claim (Architectural diagnosis + counter-evidence):** Cluster-trained MLIPs that treat polarization only implicitly or rely on atom-centered point charges fail to generalize cooperative dielectric screening and anisotropic lone-pair/halogen electrostatics (`FeNNix-Bio1(M)` also required separate solute/solvent charge equilibration for halogenated molecules and excluded methanesulfonyl chloride); combining short-range equivariant MPNNs with displaced virtual-site Drude multipoles, short-range charge penetration damping, and MBD reduces errors on protein–ligand cutouts several-fold below other MLIPs ($0.18\text{–}0.35\text{ kcal/mol}$ MAE vs. local coupled-cluster). Quote: *"Together, these charges represent the atomic monopole, dipole, and higher multipole moments, which allows the model to describe anisotropic features of atomic interactions, such as those caused by lone pairs."*
  - **What was tested:** `PENNe`, `PENNe-nonpol`, `FeNNix-Bio1(M)`, external MLIPs, MP2, and DFT against local coupled-cluster interaction energies on 16 protein–ligand cutout targets, host–guest complexes, organic liquids, and `CLN025` miniprotein folding.
  - **Relevance to us:** Gas and explicit aqueous condensed phases; neutral and charged drug-like molecules, host–guest complexes, and protein–ligand pockets.
  - **Proposed fix:** Network-predicted off-nucleus diffuse virtual-site charges coupled to self-consistent Drude oscillator polarization and learned MBD (`PENNe`).
  - **Citation certainty:** checked.

## Atropisomer Rotational Barriers in Drug-Like Scaffolds

- **Prediction of Atropisomerism for Drug-like Molecules** — Ty Balduf, Philip A. Gerken, Mee Y. Shelley, et al. (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c02720`; URL: `https://doi.org/10.1021/acs.jcim.5c02720`.
  - **Claim (Counter-evidence vs. classical MM, with NNP barrier caveat):** Classical force fields (`OPLS4`) systematically overestimate hindered drug-like atropisomer barriers ($5.4\text{ kcal/mol}$ RMSE, misclassifying 12 of 25 pharma-critical Class 2 atropisomers with $20\text{–}28\text{ kcal/mol}$ barriers), whereas scanning and optimizing planarization transition states on a neural-network-corrected surface (`QRNN-TB`) followed by DFT single-point scoring drops barrier RMSE to $2.0\text{–}2.08\text{ kcal/mol}$ ($R^2 = 0.89$) and achieves $>90\%$ class accuracy—though final DFT single points are still retained rather than relying on pure NNP barrier heights. Quote: *"The automated protocol classifies organic molecules into atropisomeric classes with a greater than 90% success rate when applied to a test set of 65 molecules containing rotationally restricted torsions (68 torsions in total)."*
  - **What was tested:** `OPLS4`, `QRNN-TB` torsion scans + TS searches, and `QRNN-TB//`$\omega\text{B97X-D3/def2-TZVP(-f)}$ against experimental barriers, $\omega\text{B97M-V/cc-pVTZ}$, and $\text{DLPNO-CCSD(T)/def2-TZVPP}$ on 65 drug-like molecules (68 hindered torsions, neutral and protonated, gas and solution).
  - **Relevance to us:** Gas and solution phases; neutral and protonated pharmaceutical Class 1–3 atropisomers.
  - **Proposed fix:** Use `QRNN-TB` to locate hindered rotational saddle geometries and score extrema with hybrid DFT single points.
  - **Citation certainty:** checked.

- **Automated Classification and Representation of $\text{sp}^2\text{–sp}^2$ Atropisomers in the MolBar Identifier** — Nils van Staalduinen, Christoph Bannwarth (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.6c00688`; ChemRxiv: `10.26434/chemrxiv.15000699`; URL: `https://doi.org/10.1021/acs.jcim.6c00688`.
  - **Claim (Counter-evidence with borderline-window limitation):** Contrary to fears that foundation models would fail badly on sterically compressed planarization barriers, `UMA` single-point electronic energies on `GFN2-xTB` minimum and transition-state structures (`UMA//GFN2-xTB` plus thermostatistical corrections) reproduce experimental atropisomer rotational barriers with $1.2\text{ kcal/mol}$ MAE and $1.6\text{ kcal/mol}$ RMSE ($R^2 = 0.90$), with classification errors restricted primarily to the $18\text{–}22\text{ kcal/mol}$ borderline window (and $\text{sp}^3$ hindered bonds remaining out of scope). Quote: *"The protocol shows excellent quantitative agreement with experimental results, yielding a mean absolute error (MAE) of 1.2 kcal/mol and a root-mean-square error (RMSE) of 1.6 kcal/mol across the data set."*
  - **What was tested:** `UMA` (`OMol25`-trained) single-point energies on `GFN2-xTB` rotational TS and minimum substructures against experimental rotational barriers of biaryl, heterobiaryl, amide, and thioamide $\text{sp}^2\text{–sp}^2$ atropisomers.
  - **Relevance to us:** Gas phase (compared against experimental racemization barriers); pharmacologically relevant biaryls, heterobiaryls, amides, and thioamides.
  - **Proposed fix:** Flag barriers within $18\text{–}22\text{ kcal/mol}$ as borderline cases requiring higher-level/experimental verification.
  - **Citation certainty:** checked.

## Not found

- **Sulfonamide and aniline nitrogen pyramidalization / inversion geometry benchmarks:** Although classical MM force fields required dedicated improper-torsion fixes for sulfonamide/aniline pyramidalization and `PROBE` (`Mehdi et al., 2026`) demonstrates that hypervalent sulfur atoms are among the top sources of per-atom error in `AIMNet2` and `MACE`, we found **no published study** directly measuring sulfonamide or aniline nitrogen pyramidalization angles, $\text{O=S=O}$ angle distortions, or nitrogen inversion barriers across modern NNPs against X-ray CSD or coupled-cluster geometries.
- **Chiral P(V) and S(VI) prodrug stereoelectronic conformer biases:** Aside from a small neutral phosphamide subset in `MARS` (`Suárez-Dou et al., 2026`, where `MACE-OMol` and `SO3LR-2` performed well), we found **no benchmarks or failure analyses** testing NNPs on subtle Gauche/anomeric stereoelectronic conformer preferences or rotational profiles of chiral phosphoramidate/phosphorothioate nucleotide prodrugs or sulfoximine drug scaffolds.
- **Full-length PROTAC conformational ensembles:** While therapeutic macrocyclic peptides (`MPCONF196`, `CREMP`, cyclosporine A) and charged PDB ligands up to medium size have been rigorously tested—exposing zero-shot macrocycle errors and gas-phase electrostatic collapse—we found **no published study** evaluating general-purpose NNPs on conformational ranking or chameleonic folding of full-length ($80\text{–}150+$ heavy atom) heterobifunctional PROTAC degraders.

```json
[
  {
    "title": "Benchmarking Force Field and the ANI Neural Network Potentials for the Torsional Potential Energy Surface of Biaryl Drug Fragments",
    "authors": [
      "Shae-Lynn J. Lahey",
      "Tu Nguyen Thien Phuc",
      "Christopher N. Rowley"
    ],
    "year": 2020,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.0c00904",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.0c00904",
    "kind": "journal",
    "failure_modes": [
      "conjugated biaryl torsional barriers",
      "element-coverage limits in coupled-cluster NNPs"
    ],
    "claim": "ANI-1ccx and ANI-2x predict drug-like biaryl torsional barrier heights with 0.8 and 1.0 kcal/mol mean absolute deviation against coupled-cluster data, systematically outperforming GAFF, OpenFF, CGenFF, and OPLS, though ANI-1ccx is restricted to neutral H, C, N, O molecules.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Quantum Mechanical Levels of Theory for Valence Parametrization in Force Fields",
    "authors": [
      "Pavan Kumar Behara",
      "Hyesu Jang",
      "Joshua T. Horton",
      "Trevor Gokey",
      "David L. Dotson",
      "Simon Boothroyd",
      "Christopher I. Bayly",
      "Daniel J. Cole",
      "Lee-Ping Wang",
      "David L. Mobley"
    ],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.4c03167",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpcb.4c03167",
    "kind": "journal",
    "failure_modes": [
      "charged functional-group torsion and conformer errors",
      "bespoke valence parameterization"
    ],
    "claim": "MACE-OFF23 achieves exceptional accuracy on neutral conformer and torsion benchmarks relative to CCSD(T)/CBS but exhibits much higher errors on charged functional groups (such as deprotonated sulfonamides and protonated amines), whereas AIMNet2 maintains near-DFT accuracy across both neutral and charged subsets.",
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
      "conjugated torsional barrier distortion",
      "model-size accuracy gap on dihedral scans"
    ],
    "claim": "MACE-OFF23 medium and large models reproduce TorsionNet-500 dihedral barriers within ~0.25 kcal/mol and relaxed geometries within ~0.025 Å RMSD of reference DFT, outperforming MACE-OFF23 small and AIMNet2 within neutral 10-element organic chemistry.",
    "evidence": "counter-evidence",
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
      "torsional profile errors in universal MLIPs",
      "functional-group equilibrium geometries (ROT34)",
      "macrocycle conformer ranking"
    ],
    "claim": "Existing pretrained potentials such as Orb-v3, MACE-MP-0b2-L, and AIMNet2 lag substantially on TorsionNet206 torsional scans and MPCONF196 macrocycles compared to bioorganic-trained MACE models (Egret-1), which match or surpass routine DFT on ROT34 rotational constants, torsions, and strained conformers.",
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
    "venue": "NeurIPS 2026 / arXiv",
    "doi": "10.48550/arXiv.2511.20487",
    "arxiv": "2511.20487",
    "url": "https://arxiv.org/abs/2511.20487",
    "kind": "conference",
    "failure_modes": [
      "dihedral scan errors across TorsionNet-500",
      "small-molecule reference geometry instability in inorganic foundation models",
      "conformer selection failures"
    ],
    "claim": "While organic-trained MLIPs score near-perfectly on bond-length distributions and ring planarity, inorganic-trained MACE-MP drops to 0.50 on small-molecule geometry stability and 0.40 on TorsionNet-500 dihedral scans, and even UMA-Small (0.71) and MACE-OFF (0.66) leave substantial room for improvement on dihedral scans.",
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
      "charged-species torsional scan outliers",
      "ANI-2x torsional and strained-conformer degradation"
    ],
    "claim": "On neutral and charged CCSD(T)/CBS torsional benchmarks, ANI-2x performs poorly, neutral-only MACE-OFF23 and AceFF-1.0 fail on charged torsions, and charged molecules remain the largest torsional deviations even for top-performing UMA-s-1.2, OrbMol, and AceFF-2.",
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
      "torsional accuracy degradation from joint charge-and-energy multi-task training"
    ],
    "claim": "Training a joint energy-force-and-RESP-charge TensorNet2 model (AceFF-2-RESP-1) for electrostatic-embedding MLIP/MM degrades relaxed torsional scan accuracy compared to dedicated single-task AceFF-1.0 and AceFF-2 potentials, reducing torsional accuracy to roughly the level of ANI-2x.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "GRACE-OFF: A Machine-Learned Interatomic Potential for Organic Liquids Using the GRACE Architecture",
    "authors": [
      "Anna Katharina Picha",
      "Johannes Karwounopoulos",
      "Linus C. Erhard",
      "Stefan Boresch",
      "Esther Heid"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01169",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01169",
    "kind": "journal",
    "failure_modes": [
      "single-layer receptive-field breakdown on torsional profiles"
    ],
    "claim": "Strictly local one-layer GRACE-OFF models achieve only mediocre accuracy on TorsionNet-500 torsional energy profiles, whereas adding a second semi-local interaction layer enables GRACE-OFF (2L) to outperform MACE-OFF.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Fast training of bespoke SMIRNOFF-format molecular mechanics force fields using machine learning potentials",
    "authors": [
      "Finlay Clark",
      "Thomas Pope",
      "Sarah Maier",
      "Simon Boothroyd",
      "Joshua T. Horton",
      "Kevin Ryczko",
      "Andrea Bortolato",
      "Daniel J. Cole"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15004169",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15004169",
    "kind": "preprint",
    "failure_modes": [
      "bespoke classical force-field torsion fitting from MLIPs"
    ],
    "claim": "Parameterizing bespoke SMIRNOFF valence and torsion terms with presto against AIMNet2/MACE-OFF metadynamics data reduces TorsionNet500 scan errors threefold versus OpenFF Sage 2.3.0 and matches direct QM torsion fitting.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Torsionator: Dihedral Parameterization and Conformer Search Made Easy",
    "authors": [
      "Giorgia Brosio",
      "Alice Triveri",
      "Pietro Vidossich",
      "Sergio Decherchi",
      "Marco De Vivo"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01006",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01006",
    "kind": "journal",
    "failure_modes": [
      "dihedral scan steric clashes and bespoke MM reparameterization"
    ],
    "claim": "Integrating MACE and UMA with multi-conformer clash-free dihedral scanning accurately reproduces reference QM torsional profiles across TorsionNet500 for automated MM dihedral parameterization.",
    "evidence": "counter-evidence",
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
      "intramolecular hydrogen-bond over-stabilization",
      "missing dispersion in conformer ranking"
    ],
    "claim": "On 10 conformationally sensitive gamma-fluorohydrins in gas phase and chloroform, ANI-2x overestimates intramolecular hydrogen-bond strength, over-stabilizes global minima, suffers from inadequate dispersion, and fails to beat an optimally tuned GAFF force field in condensed phase.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Strain Problems Got You in a Twist? Try StrainRelief: A Quantum-Accurate Tool for Ligand Strain Calculations",
    "authors": [
      "Ewan R. S. Wallace",
      "Nathan C. Frey",
      "Joshua A. Rackers"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c00586",
    "arxiv": "2503.13352",
    "url": "https://doi.org/10.1021/acs.jcim.5c00586",
    "kind": "journal",
    "failure_modes": [
      "bioactive ligand strain estimation",
      "end-to-end conformer minimization error vs fixed-conformer scoring",
      "neutral gas-phase restriction"
    ],
    "claim": "A SPICE2-trained MACE model predicts neutral ligand strain on LigBoundConf 2.0 to 1.4 kcal/mol MAE on matched conformers (outperforming ANI and NequIP), though end-to-end local and global minimum MAEs from raw bound poses are 3.56 and 4.83 kcal/mol and the potential only supports neutral molecules in vacuum.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Efficient and Accurate Ligand Strain Calculations in Solution with the AIMNet2 Neural Network Potential",
    "authors": [
      "Hatice Gokcan",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.6c02468",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.6c02468",
    "kind": "journal",
    "failure_modes": [
      "gas-phase electrostatic collapse of polar and charged conformers",
      "bioactive ligand strain misestimation"
    ],
    "claim": "Evaluating bioactive ligand strain with gas-phase MLIPs fails for polar and charged drug-like ligands because unscreened electrostatics collapse unbound conformers into artificial intramolecular hydrogen bonds and salt bridges, an artifact removed by continuum-solvent global optimization with AIMNet2-CPCM across 7,887 PDB ligands.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Prediction of Charged Small Molecule Conformations in Solution Using a Balanced ML/MM Potential",
    "authors": [
      "Christopher D. Williams",
      "Neil A. Burton",
      "Richard A. Bryce"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c02706",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c02706",
    "kind": "journal",
    "failure_modes": [
      "intramolecular-vs-solvation error-cancellation breakdown in ML/MM conformer sampling",
      "charged conformer ranking in water"
    ],
    "claim": "Naively substituting an accurate gas-phase ML solute potential into classical MM water disrupts error cancellation between intramolecular cation-pi folding and solute-solvent interactions for protonated 2-phenylethylamine ligands, worsening conformational free-energy MAE from 0.9 kcal/mol (MM-only) to 1.9 kcal/mol.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "ConfRank+: Extending Conformer Ranking to Charged Molecules",
    "authors": [
      "Rick Oerder",
      "Christian Hölzer",
      "Jan Hamaekers"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c01259",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c01259",
    "kind": "journal",
    "failure_modes": [
      "charged and zwitterionic conformer ranking",
      "pairwise relative conformer energy learning"
    ],
    "claim": "Neutral-only conformer rankers and MACE-OFF23 cannot rank native -1/+1 charged conformer ensembles, whereas pairwise energy-difference training with QEq partial charges (ConfRank+) matches AIMNet2 and MACE-OFF23(L) accuracy with an order of magnitude fewer parameters.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers",
    "authors": [
      "Rebecca R. Brew",
      "Ian A. Nelson",
      "Madina Binayeva",
      "Arnav S. Nayak",
      "William J. Simmons",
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
      "highly strained off-equilibrium conformer energy errors"
    ],
    "claim": "On 150 metadynamics-sampled strained conformers of adenosine, benzylpenicillin, and efavirenz scored against DLPNO-CCSD(T)/CBS, older NNPs such as ANI-2x degrade to 4.41 kcal/mol MAE (5.41 kcal/mol RMSE) while AIMNet2 remains robust at 2.39 kcal/mol MAE.",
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
      "large PES deviations under normal-mode displacements",
      "spurious bond-length and bond-angle minima"
    ],
    "claim": "Large normal-mode displacements of 14 benchmark molecules reveal severe PES deviations in MACE-OFF23(S) (up to 75.6 kcal/mol RMSE on CUT400), steric-clash pathologies in MACE models, and nonphysical additional bond-length and bond-angle minima for ANI-1ccx in condensed water.",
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
      "cumulative conformer ranking errors in macrocyclic peptides",
      "catastrophic forgetting of small-molecule conformers during fine-tuning"
    ],
    "claim": "Baseline AIMNet2 beats MACE-OFF23(S) and ANI-2x on MPCONF196 macrocycles despite zero macrocyclic training data, but trails MACE-OFF23(M/L) until continual training on <25,000 CREMP conformers with full-corpus replay cuts unseen macrocycle conformer RMSE by 25-27% and ranks cyclosporine A conformers to 0.78 kcal/mol RMSE without degrading small-molecule accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "MARS: Machine-Learned Force Field Framework for Automated Conformational Sampling, Vibrational Spectroscopy, and Microsolvation",
    "authors": [
      "Sergio Suárez-Dou",
      "Miguel Gallegos",
      "Florian N. Brünig",
      "Alexandre Tkatchenko"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01588",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01588",
    "kind": "journal",
    "failure_modes": [
      "float32 numerical instability in MACE conformational sampling",
      "macrocycle, phosphamide, and ionic dimer conformer ranking"
    ],
    "claim": "MACE-OMol and SO3LR-2 achieve high accuracy on MPCONF196 macrocycle and phosphamide conformers, but MACE models exhibit single-precision numerical instabilities and optimization difficulties on larger conformational sampling tasks, requiring float64 precision.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Performance of Meta's Universal Model for Atoms across the Conformational and Configurational Space of Diverse Transition-Metal Catalysts",
    "authors": [
      "Adarsh V. Kalikadien",
      "Evgeny A. Pidko"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry A",
    "doi": "10.1021/acs.jpca.5c07061",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpca.5c07061",
    "kind": "journal",
    "failure_modes": [
      "conformer rank correlation breakdown on flexible multi-rotor ligands"
    ],
    "claim": "While UMA ranks rigid catalyst conformers well, Spearman rank correlations between UMA and DFT conformer energies frequently fall below the 0.6 reliability threshold for flexible complexes bearing bulky multi-rotor bisphosphine ligands.",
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
      "PES mismatch noise on MMFF94 conformer geometries",
      "missing dispersion and charged/heteroatom limits in ANI conformer ranking"
    ],
    "claim": "Across ~700 organic and drug-like molecules benchmarked against DLPNO-CCSD(T), MMFF94 geometries exhibit poor single-point correlation with QM/ML surfaces, and ANI-1x, ANI-1ccx, and ANI-2x match only semiempirical GFN2-xTB conformer accuracy while lacking charge and broad heteroatom support.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "DeepConf: Leveraging ANI-ML Potentials for Exploring Local Minima with Application to Bioactive Conformations",
    "authors": [
      "Omer Tayfuroglu",
      "Irem N. Zengin",
      "M. Serdar Koca",
      "Abdulkadir Kocak"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.4c02053",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.4c02053",
    "kind": "journal",
    "failure_modes": [
      "spurious saddle-point trapping in nonsmooth PES regions far from equilibrium"
    ],
    "claim": "L-BFGS geometry optimizations with ANI-2x can become trapped at spurious saddle points in nonsmooth PES regions when starting structures are far from equilibrium, though torsion-driven NNP search and relaxation recovers bioactive ligand conformations within 0.5 Å mean RMSD.",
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
      "geometry optimization non-convergence on drug-like conformers despite low single-point error"
    ],
    "claim": "OrbMol (Orb-v3 trained on OMol25) matches UMA and eSEN on single-point energy benchmarks yet fails to complete Cartesian Sella geometry optimizations of 25 drug-like molecules within 250 steps at 0.01 eV/Å fmax, requiring internal-coordinate Sella or ASE L-BFGS to converge reliably.",
    "evidence": "failure",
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
      "Aditi S. Krishnapriyan"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2505.08762",
    "arxiv": "2505.08762",
    "url": "https://arxiv.org/abs/2505.08762",
    "kind": "preprint",
    "failure_modes": [
      "requirement of tight global NNP relaxation for conformer ordering and ligand strain",
      "long-range distance-scaling error growth"
    ],
    "claim": "OMol25 demonstrates that eSEN and UMA models achieve high accuracy on conformer ordering and bioactive ligand strain when evaluated via tightly converged global geometry optimizations, while exposing sharp error growth on long-range distance scaling.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Learning Atomic Multipoles: Prediction of the Electrostatic Potential with Equivariant Graph Neural Networks",
    "authors": [
      "Moritz Thürlemann",
      "Lennard Böselt",
      "Sereina Riniker"
    ],
    "year": 2022,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.1c01021",
    "arxiv": "2110.05417",
    "url": "https://doi.org/10.1021/acs.jctc.1c01021",
    "kind": "journal",
    "failure_modes": [
      "anisotropic sigma-hole and lone-pair electrostatic collapse under monopole approximations"
    ],
    "claim": "Isotropic atom-centered partial charges fail at short range because they miss conformational polarization and anisotropic features such as halogen sigma-holes, which equivariant GNN atomic multipoles up to quadrupoles accurately capture.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Efficient, Equivariant Predictions of Distributed Charge Models",
    "authors": [
      "Eric D. Boittier",
      "Markus Meuwly"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2602.07234",
    "arxiv": "2602.07234",
    "url": "https://arxiv.org/abs/2602.07234",
    "kind": "preprint",
    "failure_modes": [
      "anisotropic sigma-hole and lone-pair neglect in atom-centered point-charge MLPs"
    ],
    "claim": "Atom-centered point-charge heads in ML potentials neglect anisotropic lone-pair and halogen sigma-hole electrostatics, whereas predicting 3-4 equivariant off-nuclear distributed charges per atom (DCM-net) matches multipolar accuracy for directional halogen interactions.",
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
      "sigma-hole and repulsive interaction errors",
      "supramolecular outlier complexes",
      "OMol25 benchmark overlap inflation"
    ],
    "claim": "Benchmarking against 21 CCSD(T)/CBS datasets shows AIMNet2(2023) and MACE-OFF23(M) underperform on sigma-hole, repulsive, and ionic regimes until continually pretrained on 3.8M NCI structures in AIMNet2(2025), while all evaluated MLIPs still exhibit large errors on pathological S12L/L7 complexes and OMol25 models benefit from training-benchmark overlap.",
    "evidence": "mixed",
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
      "elevated MLIP failure rates on hypervalent sulfur and heavy halogens (Br, I)",
      "weak ensemble-disagreement calibration"
    ],
    "claim": "Atom-level PROBE reliability audits across 3.76 million molecules show that AIMNet2 and MACE errors systematically concentrate on hypervalent sulfur groups and heavy halogens (Br, I) that standard ensemble disagreement often fails to flag.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A general-purpose electron density model for molecular chemistry",
    "authors": [
      "Paolo Pegolo",
      "Joseph W. Abbott",
      "Michele Ceriotti"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2611.34732",
    "arxiv": "2611.34732",
    "url": "https://arxiv.org/abs/2611.34732",
    "kind": "preprint",
    "failure_modes": [
      "wrong-sign halogen sigma-hole electrostatic potential in atomic-charge/tight-binding models"
    ],
    "claim": "While energy-and-force MLIPs omit explicit electronic anisotropy and GFN2-xTB predicts a negative ESP cap on iodine (missing the sigma-hole entirely), predicting the ground-state electron density with PET-rho-OMol25 accurately recovers halogen sigma-hole potentials across substituted aryl iodides.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale",
    "authors": [
      "Sebastian Dick",
      "Peter Skopp",
      "Alexander G. Donchev",
      "Michael Bergdorf",
      "Abhijit Raman",
      "Simon Axelrod",
      "Milena Mathew",
      "Mihail Bogojeski",
      "Mark A. Moraes",
      "David E. Shaw"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2612.04288",
    "arxiv": "2612.04288",
    "url": "https://arxiv.org/abs/2612.04288",
    "kind": "preprint",
    "failure_modes": [
      "anisotropic lone-pair/multipole electrostatics and cooperative polarization in cluster-trained MLIPs"
    ],
    "claim": "Augmenting short-range equivariant message passing with displaced diffuse virtual-site charges, self-consistent Drude polarization, and learned MBD captures anisotropic lone-pair/multipole interactions and reduces protein-ligand cutout errors to 0.18-0.35 kcal/mol MAE relative to local coupled-cluster, several times smaller than other MLIPs.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Prediction of Atropisomerism for Drug-like Molecules",
    "authors": [
      "Ty Balduf",
      "Philip A. Gerken",
      "Mee Y. Shelley",
      "Mark A. Watson",
      "M. Chandler Bennett",
      "Mats Svensson",
      "Abba E. Leffler",
      "Art Bochevarov"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c02720",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c02720",
    "kind": "journal",
    "failure_modes": [
      "atropisomer rotational barrier heights and transition-state geometries"
    ],
    "claim": "Locating hindered rotational transition states on a neural-network-corrected QRNN-TB surface followed by DFT single-point scoring lowers drug-like atropisomer barrier RMSE from 5.4 kcal/mol (OPLS4) to 2.0 kcal/mol and achieves >90% class accuracy across 65 molecules, though final DFT single points are still used.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Automated Classification and Representation of sp2–sp2 Atropisomers in the MolBar Identifier",
    "authors": [
      "Nils van Staalduinen",
      "Christoph Bannwarth"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.6c00688",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.6c00688",
    "kind": "journal",
    "failure_modes": [
      "atropisomer rotational barriers near the 18-22 kcal/mol class boundary"
    ],
    "claim": "UMA single-point energies on GFN2-xTB minimum and rotational transition-state geometries reproduce experimental sp2-sp2 atropisomer barriers to 1.2 kcal/mol MAE and 1.6 kcal/mol RMSE, with misclassifications largely confined to the 18-22 kcal/mol borderline window.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcmt6ZPp81xksGmLbVSUntOSO8i2wHauUxFJwlg7UE9SllTvuZtPWlqJ3-hmLDjsMc7w5mcWCp7Qq7Fg_tw6iGAfgG5bIJ6hJlN1QJPGZvD2We2XZffxKnL50n1MMFyA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHs_BeWa73pLPqcn1yb3m7xF0edGbgMCasqGCTH2qEKV5pa-NioQFuVe5X1cupz_BtkzyOFjsMKVzd7VoO6QPK3EKOHG9Gt5qxsqAmTSAoY7unzutUS-56SwCEeGvbFzS-gjiLf9psKdWU=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHw82nzcEIv0fJI26H-SYW031F2nrHUTGxSaP8rhDzOjxBukNbf0nEwN6PAImqQMx47zV4yK7WE61kQnEbLA8bXrj0r2hk617MkobfvEb72LBry7wc_h53V)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRbqAsVl-ncxH0WDK_YX-2W0SGHaDot2mMJ75AO8cdIakzaRJCQOMBxidoBNSJhxIseL60Ysv46O0G-pOax4RV0aQQhLRw2VNvW0yQeQl7jaiqkwHl8yZd9LSppRtM)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEDzCZL2rl6yAEUXHyxF_MSTNrd62vJl31tkuKQFtfxZqPrJ7BMvKb4ALNgyyYWWHEtSKGAdwuJ_yoplOku_F7h5XAw-5FV-T6ur0O1LL8t8hN-BQX3XCfCneYDqpae4du_fk4kpd9iNI2Maa2ax2L5cKqldmMS0TK3PG8QVi9iDoF89YuS8c2gCLCf-EkyfbSk3Jdq-RSxDzqH0QTp-qeISJk2_RSqSpNVVn5kcy2w1PK1Glp2hUsZLCpjXq4jN3ApY0R34KeWALlm1VbLrU6EtkwKhP7YHCpW2M3FvMPoBOmJ52eIbMwO8SauVMh5cA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF7Sii7rd9vPNoU1KJpqDkn2MNqtuzAIiqo5aFbkU6zM0P2Q9ocBfhIXa5XL8JMRO-rfNCnC3NcpT4MDyQE6qoEQwDkKYsqBfGceN6JSUFW_L4VmqBI93b-RnZc3Nj-Zw==)
- [sci-hub.box](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG09-DyKrLU4v4-SBotkas2qMg8EKv8EJyZsSoOsCrJLWKkupuiT866_Nj4e2xpW7EldKpil_ms3YjkHxnEz-36JVvu48SsY1mQHE_I617Rwy-oxWvXKA7NcL57Leuf3mX6vA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGSiszPlnKN3AtWfejytD63pkyqoD93FAg6WF08m8REPHreEl8SSX3fsswWMdfRATgg92zVTlRcILC_tzo_QOobAyb-DVVCBGNB7c3eHzWVV0SnauUVNJzdc1qcegEgyNS5OUWO8T2jFh_tvRaX-1kGeCzjs2kpaj3-rhyI3i4eiG3ueHJW2T_xYcO3NsZ-v-sd-L-okh5M9IyBVHpx)
- [scribd.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEg_7Rco1GiVjyS2E2o0AcPAwcHz5w63VzGdvX9M2ZstL06v6eeBMzyTcgVBxcwZq8W4lV_rDEu5HaEka19P77WZdKT5YJpNZZT2QS_aR8fJ9T8thy_4GWHOA8TPQn1-9EEIoLhpJLXBhIi9TVazAHeqM504Nwo8ZRAApWk3vgPyaqJEmX5BLOqQcoUhqeG-rO6ruzGXLdxBInjySj2gzB4S_LnNAFor1giR7s6RK9ktMDWd13peo7FgrHJoqNR1jAKTapdm8iX5vMF4KyZ9Eo=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGApI4GEJQTWlsT_55RxxrDENJtc8KqWe02RTgQsXci57xlvfs_RylXfs7jnRoEvfTjeg5nQTqCj1LUcSP5efzA2P6rqD5-gBSbtRDnk85BPdatqjH5-18)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG9Uqy6aD7DPcD7bRgfGvBzoX5ZQ4Z3Kkg0weMPX-0naAY0CNgdpWftb0HHknag2zRcSHtHzlhrelWKbCXnPmXYW6IhWSy4L9NF6HucW9WTC6rosgMR2r_HZe5bYtltJXsbgmgxSYKUVhCozRzMglElwgI008nYm42xwesqBB3uXVi4gVdyNfGkXRvBNshgY8bCxClcTxVyF5RS2dPoyQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGCSM5esMdGQccApyTbf39UAWtQSYB1qj-Xz3sOBnRwva-7YfrrZxasoc8Um3o8oCibv3Q2LpURRGP2tU6dYs4kiqik6Fv6RerZ-NKoR4hAPJXzva7esMozrVfnHKP4Z3FVyO_3K7DcRyKMRGZhEe9gyesWvHsTVx4useTOaxmqCC7YWhphqNYDxCxqG6hNWlLpdA8sdmHMa9F9NRVb7f0RWA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFprPgW5XXyIqScUHhjHmShr0nD1fMAiiwzqY-DB0oV4sTeghS6Vb2y5dgeJltARfgVoJUUy5QgwgDwAdaZnOTT30kDzYl6AsIwUCjoGUBQsBc5oVx3hA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErq4_TJdaCxp_xEP-i0VuKdHP-FRsZwufnVwY5mXBNHrueYIpDOBkp9s7aogva6t_ZCaTdU0vMFKEs-leqwyBfPxYDgPyCIyPkQqNEVVEVsikHbfIPPzoh)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFhcXMvct52wU-HwdrwJcRNv7s402Sg4iCzUSfPRHgy8CW5gvyii21AHGFU-2BqTMPKQgsiLc_ecwSPmNIk2DtrGY2Nreo3K_lF4FsjnW_1on04HxlZwiYwg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECc3zkOhrPe5wk-2DaOX43s3-Y-CmtjtZQ3nmJ8wJOMjwdvd_F9w7ZaNJit0JPC6_kG_UPp__pOc7l3Ys7tE7oQiORRAM15CVHQzEZvlcZ3KptTeg2k1eHxivArSsKSFRMpdUf-HvBZYTct21tpfAcjiMyK8rsO4WmzYCZmQcEPrCI-lW-nnQrfY7QSL_o8I8FKffLyPu4odX9mi6s1Iy5)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfK_8aYkHVO9hAysY_kCyU01aPmyKo89yqhXdBJLQI2ntOP_QyV9MKKgjrayX0qSOV-E76fhMb52iWlHoB43emnEGwBtJIxNQIG8mRHR0dgHSy7xEhgw==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGvrWeaH4Pr1DUCCPiRWLfJshFM2VtJqEv4hGG4EeZj0SoFgvGpXIgBnI7iwmiFQJh_baTNvuhk_aNjx682BaskXU1QD7oFOUffiroYhV35ZDOCuuqwf7wwTjjyrrMv-0lMtqkcL4TlJDMCA8bR1fi2g5MVuhU7CygrZ55Ot9k6Deu5oTMtRzZN)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQETdlsiBJBeMu6hk7anSkvUf7rUtvGP8Glt43nMjBQ_UlZlL0dorqfAJ1DgqAneZQRtDGf5LhdeMoIeEGyhl7tYQINdtdAv47aHwFXyUq4nxr5x7VIcntUWQaZCZKtokjZsL4U7DPx-rPTsPOOz9h8ME088Iqq_TJ-sEPr3nsys-UaORdBTPACyHS2wAwf06FWWK4J5A_i6xnI9GJQ54_aL4V9-7lS-wb8FwITTidSAKArBk31Wb3_JnLKDp9-EHCYvlN782Zav)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyswPd4OYORO5fylUGhRA6EbedTB-tyakPuKlR7noSaHsftc5Lg8HleZZ5YV6aKXBzkqPso45g-vLNGVsg9FTcVgGvIDqAqILKbkI4AkD2QAha0DIQfUBK3i098sxEyvXVatQibsXL57DzRkQ_rzpkfgFxSGhCEZd1zdqxSXLnJJKhnWltNSM=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGurWFFyjb3Y9CPVAEc-rrBhURJ2IA_JUD-hTByOSLLngszpoM1xw1kEe7rRJaf_5mEaX7_en69ps5CTy86mQ9JD-YCtmWcZN1gseAGCaEO3VcJ0HvQ6xWyFnHvyA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHP7ifZKxjTEYXFGvMOom1jfRXdLy4gk6_QxKd6s-Ey3-ojcUnSNoj54HU38QOc4EKZzuoKRBVajO7SuGoShMYM73G-ihn9QzNYSxscq1iKgPuCemEgfR76H2pmjPqSNyDODcikuw4Ke8m1E5cQd-LOB91j99hCdRl_D-uXCuRkzR02j-83Tkk=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnl-p7mF_qv0BkGFELZq-GxRdUVmsh6g5ziLvU-M2fe9RzDW1O7-bs1YC_9rWDB7Vptu_UWhDFUqGS1lvv0HSoW4diyYEYKJ5Ne6pG6bo60FqYm5Ro-THIkUUBibY1GxSevQoVWyKyS5QqSuoc71lHWFSHcLwHj46I1sGs4VSzNvOcx24Mfl_h)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0bY0krDBVZHRGog0xitA6EBnZg-6UAlhrUnSsvglVGf4ZGb8OrGqvi2dbSoi2CE-uEX_Abx8DRiIXq-9Qt7zlEKDHrASIdWM6lcOpBTZC3X_8gq4ZPG-ZOdqnL897KsQNbU01aGsr)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEf03EOO3W4h058kolSKao3THZUPUuwYntFLJjEUMp1lnvmsrcDpRyKtcW5Pj6KzPgsK3mh3eYXg-ENMgfWbSPb2rt0d1E9wZggkCOYNVynxLFbZKati2mJAOI0gOIW53awCFvPLDL6QiqrHh3frfDgQd7es4WtcP70skZjY3XGi6B-UbELIvIv)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHySdk5bMkonT0NMXc6NEhIkKfacqSHyKMox7Llk3NBHzY4X7MaWTrdjZ2Etsuej-FbIxXpsWbsCwEzdBu1wTjDwEnZjmkf0xDRzcFlE9e6Z7ZpGrJhyB4wP9bl2A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH2X5_xTm2cr1ZkLYAd3FMJFbpvKgE20pcv8db-XfAOggbp38FrgYd-HAUBp72_LnmRq61yBp7MF81b5MmksOVEFoy3Y9u_l2s6pN9cfdUiOhGJazWRfA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF__65aJIHD3o0qeLGs6nJjQJP5CVOWDZrWc13qKcmyESGHCg3gtY-_Ep-Io0yL3RaxOi9UjCssaq7duDCWK_wVaWQ5F98AwC8o8D0vft78z1hunB0b-RlbNJzIp2tfHkM6Gpn2cV3jXUexpRuM8yHPISYUJ1BC2jcdSKSuo6pMhJA0lY64hdBmwmeDTBxEClBbgGLe-Nmnk6cfU8sg9ZjgTHlJe0J5XWGgwrKeliBevA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGA5Zjzbr_zFz1f8h3wNFzmGOXh4CJWNyzJgAoIxJU-cwtY-eDhvDCiSNzF5J-28dgRCGI0wZHVKbOt8lcl0GZne-QcL8XYJAZDkWy7vZiY3zfLAHndUJgW)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEO1hZFAaDUr0ZHuhSiI7cdX6HhM97WnvK151M6M-OYjmd-1HVm0Z10nZnAts2zG9lS4ZQu7toQRMlrUOzN-LZN_gJrBFHU0wnfsQdZaS8Of3iIX0iWuPwQ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsMBnh69NMrZXPAPtRrNRWRQ8IoSM8uAParWgEOh1ls8ZGV4u_YUKC-5dusNggol2otoLoshCghgIZVAweWq08JCiUK96MmMqvFWwZw4hfdzx98NBEhIHFDA==)
- [emergentmind.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFgwcHohDNU-kngnnVfG5c2EJD4Bl12KcqRPQ_-yVoBBy3DVtOtDC68GCmxBwM4diGdk3o4FVHpRQFeRegBYbWL-fTd1ExMrOI6veXwTYLDdqEaej7FLpa9gxH8BH7kELySUo=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpQBzXNho7ox5Qwhtu5QPuFbh8qzTVABamyW-fUay07AR4CoXAAvutdcFfpXwDlxALnTh71xVq7TstwpNU8OhsGKLI9gX5oxDfsA3RXgrx2Bszm9I57Q==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVnQ2ow8B2lwodlcUnhkuyjMXBKUNFxz3s_2Y3yO1MTHRBSThvdLWE_JHRCD8KB5-gJPaedTjqV9CfYRnIPVInpfVpP2wuQ7WiOXFClXyyOSAoaSAhbuINBA==)
- [acellera.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpZV5x4eoMf6LYQyCo9_tCyiLRKHq7eMvCJaNxhFNkdeXC7KT2XAOFeVzI6pqdzmaiEtIA36OGpm4MqDbV7TDErH_04dct4fmIrpcfBavTmTgAknDxPy9F4vQwBjA0ns6gDOe1yaNSJP04wA0_MFEsYDqd1s0GczRD8Uc1ZxpJjJrbpoiXuTjIwbC84W3tRacuFviQnjpc7_I=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFcDLHQtydVP-d_XvVlTZebv5gs78-p9xLuSgovjZKSTh4mzDWBf_xe9sftOC5fdZqtd3yRrvuLrzbnqFFr2xCummZ3IJX447vTdMcmxMEhLh7XItIDCA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmIgCelr_SnKKd-LhhZw_9WZsaWIR2Zl5V8zSErm84xnypCG64HgHYF2IQDKB8Xvi2iKdlN9s-hojqHXNjrvyfY6jX2JdkuCmbbePw50ztoZDbiMleUrvzxg==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHX0qprm_ccGyjpea9PMjBjsreEsuav82hMKQQ1U9VrQri6sKNHzTjq9x75ezf2Nk8fQhZ7zDdkjq-3uJofblCLJ794isiv4wIbCFIwV_5FGTdD0-Y2F0SBtPk9nH7BnN3mSfTH)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGShmpTd8oLA3WBmfoELKRbUDrw1CwuxdKHo4xq-AgQRUM_nZjAi1_kGJaaiuZDZKjcnzW6c5ZRXTC_Dkr8ELA9SxIxL3DanzkCPeYh8DLoo7SK2gem1MDOHg==)
- [emergentmind.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGc0MNr7Mx53kZUQg3p2sqze8AnKWbK-ZV-14FDbmHYHzmcxeDAXBeNf8Gs0FOqoe9I_iTD1Wt_oj_GiyesjMaMP8vpVbFmRBi0ZExDEuvhFBnwBap6rcaDJGT0klZRCqi0F2U=)
- [semanticscholar.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEyQOwzv2CvMRKJ9peUgy5zs0Wp1GZnpq1gmiLJVUrgwltT1o-rlCFF_5oj-mSW42JUic0HN1YwjmMJWj-H_7UYFWxyiQbpTiitiWjjJZnZw8HfClLghfzniuGGXXt3aAlXmkPl_liXfdb6KwLwDNK30gH0mo8NCqV3DE7z-PosVBVjitBb5QMU2ildtwqa0PWlQSc03L7n4z-B9rIH0EG_ZkZtCY3k7d2FAMNU7J6reelvXouzgSrid_QTMyS8VOvi)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEl15UaiMm5EvH9rKSSx43yax-Yjci7Pg83uGHZt_aB0oYRqj1R1rg9CRyh1UGjAUVaIrGrTs01cFSzPwW8Hj-GfU4yBOAw1qLs-InVUTHbXwUDom4EdELMagexhA==)
- [dntb.gov.ua](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFcdxaPlrK9SQEpTx7OY10vRYkoPx8SrY82OVLFRTlYCdvUv2cjipbkGN7NEiTTZJpHZ_wZvrF0LAtDe6biSuHhITBZFdiRPAXfuTxzac84vKwlecJHUdvcjMWWhVIG)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4NRk9bH04nwoSYBpCRXybmnE9qqIir1tfla2ws3bzXWUvlbSI-Qt4wFAMqWn7Lb5psk0YkZygsq9wnzGqMBBO2-1MLP8f9YNB4kNwSamQoPrdn21crc-MNsDORPccibrxd5QoHqSR8EJGUs1DveWG8gkvrWcRCWW_1DjwRHrh33G3u2vPoMjU5TpcR90tCeQLBuNL1UhkM3GXvBEK)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2C-f4YhwsLl-ngZxG3-ljXZFtdydBP3TJRJ2-rC3P-5W7GVNMwglElvrsdIuh1lgiUNHsCR9Pc61dFYIzF2druPeI_QlLI7QYsmeQqfTpjtLMi5FZWH6xNEmzUSxqEtxsG7UiouA=)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFFUoqPMDjjr4cex5eUszzPup2MPxhsvVNGfZRLwYCmcvuu4vhzYiCQUgjU0mKbn4XW8B8s0-MpcQFk8BR-N3rFcOzH_QAB-gz1nb3gs9dT3c8ls7bHtcIDDl3N8rF2uZYnyRd28v_Xmig2BFt8idtEUS9CQQ=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGyFPaKLIlbPFiNU_mpUU9TvJkobpGzdEdy162kSg2Bk_6h3So_Qym3BDYeoRDPt9nVcDlvTprT-GLNCbLwiiuMe-CZ86U3OuNMt2P7XC1Bw6iQGgVdqlxvrz9o24QFgKGXpz-N0QbPIxso7iNNnnRDd8zSCT_Q5fcOWAFZHq2PhrCcWw_qv7U_3ItB_FYNNtok_aEkA_jmp09mYjwzH1_xA7kMPAvxYZbrqdywHwG_V_1ugiLsuIlIrqzJ2aWiL-NJXwZeY2Ih8UFt64ZnIhOHO9Qkcw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjuT9q_rMqOApbepx4M4Yus5iHpBtSPLVuonbCj81wNnoL7uAkTnsXJm6AxnDNpaUBsxm3UMtsQeDCbk2E3wGyjVto_Js1UzB7sWDEWepJb3FLp0SDBI-gjkFKHMWhwe70_x07cfXuOQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_dbqOtS86LNck5dMZ69J_GlaHkBeRzSfDmuE5OYxHyxAwOKbW7JVxEYPD6IDHygQk0Zhs7GiiSSF-sstCWyjD6mmKNvZCZN0X8HmGhXIUWJ952VoXe8j3-7cQlqI=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSL3W0a3H2cn80uhKuSC7064UgdmxXwaNeInJVZxE39ZBhUAdEuy1hRYtstyC3QQP15d-ZrDouRgK6521mQ1gmsO3bGVUSZ6BrcSckHZ-yInHNFvOih093hYLY1V-Nu1MuOo57O0G4h-nSs-yKlANE2gJHA-L3bXZD_wflO7c6MmSMb4iSXYBWxMkhfDr-Dre1TIbKDuI=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFoCplWr76VF8KtW6u1vw0hqw6PnoRjkJUszM7R6DcGKotXy3inAxQ_5b_ZJn60l_G7lSe4QdMBI4aMGdhBtzUx3At2IOxl75xybOzHWT-CyYfGr1S-paBFVNWXjLLgYGXkpPregcrFJQKxT4z4DTclgx6CaKczH6uQd6K0vcADshtg0OO6HyzE_dg3I-iJeXe5p05BVDC5G6tZc3GEY1hPdf5tZ_YzE4fUPOj1tIDPYEtQkdetlOQSODAHQg1SElMnwgy9cfxyiVQNgRhbw258hv6k43Phkx57OdMTXOyp9OU1atTAYCynp7UEfbY=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGL-kejvma4gohK0f-kOk_xSRhC4Bo06CmVHkYVWMTKYcVU6I6mYuV-kfq6zIgh_YJw6x08QLWQEm2QzhkiTxfkJYJbh3DbuoUGv1uAGbnw2RSJ4c2Pj3_O2pScEMQ9)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmvsVKVZkQ8KDIVAAhTd9e0agQTtoNRsdxx6jzC3IVJtvO6iZNzjWp7VVxpqb7Fy4luEKFWldUyA65WgUtgWRzBq8V5IggmEYDxBfKF-teFPWw9-R9OMKgyEFy76gxlumT6EZ53anTD4qkKTI9Re2pQuTVcpGaV7nPzoJeReK7BYGUgil7s_ryKD-xsAPGEqT6yGcIRSbSqk8=)
- [dblp.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHwAZZrR-lwP7nlelKtrE00_CZu_DNWPgLbl3BkLcmepa6__aeJDcxECCBVPGwWrxacxO8nGqNPWYez-y5tKBgkAAxGfVEBiLScgj5jwYZ_7p4y)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFC65gNuR_FbJLO35Xxc9yEyRGYKGw8MduMOfg9RW82VS0sOKtfCCkoS8T_TdZD_d3raRzcmzVKae8sVStsoNAirJM12Orh5eHU3N9dIgmyZ27S_3cY6nyRmFuomigEFXs9c380IJohBnnv1H2BWiW4mw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6K84ZwSjU8edlZywqvGs9zE0H5zzsC6-l-6EYBiq87Q4Q1ko00FKCRvuzd85ije6yPJljGncKOv9n5Ygd_eTuafBGLVRX3WcfTDF3WrH12tki88ypk6BKHjFEL7zdRsUhdJfs1qhc5dzF6hPMPAO3y2HEFyE3WdZGA2MdHCwwTR9HnWh6O_9DPlf0qUHmATm1yDt0sw5EKDlO0UKtSg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHvoA0OhfftDw0o4xsdLHnQGELSdEewHY_cJV-wvfBBar_snCzrYQwvdG1zFTUQN68-74VtxgRaYUvv6yF-KaisED-uksgloFbRYV3xQYhD8GICLgZ4)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE_pWTno_udt2eDSmejyeGypuw_sbPOL-isaAdmFNretu_r_FeGKGWx2y-Ajqpdp6x7r_It6OcLUPwwIe1qr69mfuM9cFJ_QV0NJW_nTKf1HE7kHi95KraNpSuWpR5JX36R1rE7oTS303UEv4JH3iSy-bsWUGQEAxlPYDWOfWE_nRy9cxF1-ymk9Q6fI5ySB1FxMQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHf8HFpgSA2udY3Y3c5Bb8Layktyur2LLdRwSRGlkESXHd5J-QacGVbYIhSRdm0FGM2xgzvxyL4EeDeHW1Yjru6YEEteav9Myhrv6wO4LqQgKwe44bHqQk1FE8zRi9o70oR5T-RhBiaZ1BAHtBlEH6Ch5-GO_L2bqZm7dun2FGkWx0h6-3DDuf5Q9lvY3vl1pM4BClAXNJFHrpFcUhK2wmLBqJq8nFndZ6OISAKIv8n97kqluIe7c2XJq_EHJ9MyGA8r5zqV1KNkz4fdeh8slc5Ienp8A==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSeJLeLbwiSw3XWDeHpGGdZ-Dra8F1KP-hFreL-K9UJtkJ8B-h4t-iIK4jsj9Xhl4VLNN-111lawHDWbv8b3kQV7oINHf-qOWDHoeem9DB3mhmCHI4HUgjU1gbesk98j-9s8HDPQ==)
- [themoonlight.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzyfKml9wK6lN52o0fwr1voW63utUFlIYr0iDqUcpV7lHNbBy9P7POTtKbX1NAHW8fvf-hM4otqbLIbzzktNke5QcHgcBvLnbYOFNawFlWUDTCkWYnhxI7uokH4vbqRWyox5A4kHw6wDT62FM5EXZffjYrNCCQi0P6N6kEcBfVR-T4nMxhw0mHRQxwgcQaGNM1cMsKu_4L5wWbHrrYr4YyD5qvikVM5Yy6PEo2SfnrTV8QPJ9qYH4zga4wBrP-JVwwzW9HCiTw)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGG0I4WeBUbrsiyOOsw9saQH6CWBZcoIQwvZ_-hdBaytsx9qg353YxvXJlGyTfpXBNghkO8TM8zCa6g8eeUnqQDNXfJ-psU0Yi6_WLIwJxE722YbaEXQ0q1QPNBCdzua0BvqBBSUgcXliKdUM6mHqfV6-g-TGCMZzwHdgeCiSCMZaHfnNdyiz0YrTkStCTHk1Mt7xxFsJKoqADnzKQ2Gg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmiv3MBcgfef_R-Tgwm22gehPgw3vScIH1frPoRAEyp3vfdVJX_HWNDNM-xjLQFY_mBXTsyzww75YnjeRB2ZcdiYIWAjZWuIJkydHjjRKs3fs8I5uQUOf7ibpJupL9qE6N2suwaDha_j2PWuuAvw02VRU3Ig2WnZRymazVM8NZnuu7tBOtkyO7gEsnW4n2AdrnawV3F9GJMMztfP9COcs=)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE7azBRurQiB1rC3mjVrgpN7m4rVT-afVxh1FMNH-bXjZEgug52-XjPaBKfMdO3mYZ5H1JcoebpuDeKwAqZBRwGRHh3mX4zfy9nsekYm8uvuy_NjeuNT0i6CDYUIe487fElUDCEPpvc6w==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFgN-J_y5NqM3_zBgqW8gfiXJvOnu1au2VGH39oYitm0REFjD02fKd2DdIeQhjq0YLf7ekpqojwNhwQgtvXgT4knBEvhGDOtWaSWM-JO_wS1hr8aHjcEWIZqo9PXRxy8D0c7S3lRDiXVvs1ExPPRVzMxSIKCrnAxD8Vmigd1wghuD7ylCbzM14Db9nXoEms-RuW4dtgxIrupXt4zlTRnmc=)
- [bsky.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHShBabKwp-7OcPlUMIympZSFtPFW7UzR1AhtCpWUND7G-SjZhh75XNywfRma4oT4jTca0lCIsbIJChiQ1i1A4WvB6Q_zyw3fWPzgBK6z3r_HHmkhm2Ocd9A3Xb83Xf6JpBFFrIwWyuMKo-k5DwVSoL37OTnv4=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiKka-AYLWQ1HFe6uD7jpg1MNVvZaGquZO9_x5iF67ghCuTFEpaBiTs5DVw7t5fkKJHVk7o34rC2dKSNa5bqsMXYSlW7tJom74iKJ2FhsoM7ilkQQrOnsfuvlJ__6jJolTaKXn5_gEeHURJN5FdD7uWEgfu5_RIJxUKQn-i2EPXVUFVN6ZEN9tNPsDG7BdF9cNPcwTJrn71oycrxJ3cw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1y3--ERhWRrmXrdrfICEPaRvOLMNb-_77xxyrnTS2_Co35BvLnYYT3PdWP8BdQFCoHkZyb8z80qWtU3DIQfajIZHJ3dOjl-TGDcqKTg645Izo14zyKmNYjXYo6g==)
- [n8cir.org.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnynXf85QngMyAWNGgzKl13LbuPnCFkVX8y5EsD06_k4tgVQjH7Jx94VGHOtEsB1mZrmyf1Dv_iKG71wXrwQEDFINzrLTCyJ80YOmfjiRr6SKZIJPRrP59Pcfs0Kg7Ml5fyU6Qeq2m_9XCedsE)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHO6mG8OQxhBIuCI6rI460IDX3yKJ216Yh7R3F4lQ9emsr3SXM5eFXBzCIZa9cyruMEnRRxQbTzHLJzVuMChMNzL3o6DmlPlZRWi5YhBW4VlPNCpikYJCKIDkyY9iBNfejTnOZLfvXtwbVEJQQMNtQ=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTUrq25_ETfSY5nYtTQL_LJv1egq7ehIvWdMfd9QkdMIkyyXU8BJL1uziIvgWEPcvO238ozfW9bHAD8lcaH8Ghh683iGQTv8y6m94hY3wXUtn8D8ZdG8AJxgFBkdYdQNWt7gywTfVxOK3Mzd1qR-lZrXLYdWFF-fByGnv6arfmQDV8FZZginIT2E8TKs8Y7ZNxZJhllRMt4wtpw2eB)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEUQZIxna6CXq-MnwPRS2HzV6nc5Dqb2tuwlm_V8O9R8gD3PrmMdos39e1kc-Ss3x3svINz_8EHjHGGDwyB5yQaQMzWyN5Taub6HcXPLYziMjqAolzHC1IsTPfcRILkTRHteZ1S_KBu2ccbsNZZWL80ufDk4_a_RxWuvEDr2-toOz0f)
- [fraunhofer.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElEU9qEll6nPsJFm5sHyT48odyuTXn0qNz0mlIQpmyRw9P1XzLfi2u-KDlI_-zPX7hlVrsFC6npnsFHbZ0laq0SdaObBY7UwKkfqSXwc4b8MQpOVPl9yhTJ1d3ue3rzXPIDPtqDPIJpMi5L6KDlCRs1sm2w5ArPlcL_MYN7BitsvEbvoJJ06mFlg2_L_uCKeRbzf6EG_DHxjLNAbsp5za9ZWXR7jqy7Co7RMWZ)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIarHBWyuHTwbTa6Lne47Dj3QjN6L7Dlup3ZqqEHYmJSG-0VxXZ7PcolErGFYMH2mvCUBpJ00QdksNB4Rk_rANN75Dea3H1fmwDpjf9J2afamoLn2HvWg5I05pPuQX)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEeIF-j2nYV5sCuS3i3NGCezcxvWwr0K3cjy2pDha2sd2seF84czYL4_SlNjVk0jUi4e1y4eOPWfC2Tnul7aOzvf8vVTRtbatArlRl0mOG63rLso2VbF8E4nNlftPoQDuYmqCJncM6FshF66Q==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH4ISeDlviKLLDFGJT9Wmj9CQTrpoQij294a-UQTTuzvNSiP3j3StgJz-Fsh1eE61Ov6Qk8o4td_ud9yghV7ZSvNEz5w1qqlcFDeM3QygUIsPTDGrEEwYOEwYPx1B31yUU3wTfYSbg2IFlIFYd7GA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1C_VhJFb6hglwjoP1SQievBzaK6lrTRHKtNTOZbkPCkb8_WqlOdOEiTnuoCzMvxPNJG_OjHBgECvHUDIk540hwKTqA8FNK9cHmZ7HSx_dkuzV3HdU9uFRGin0Q9Uu5BfM0Q_7zM3E230DOKMlF6uGIFEf9oQY62w0YTMc9tVsFF6j5KawcRBxKQoZCg6J3O4_tRm1gLRu2KpFZIs=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1maEai8TaR0XKuW1M-FGIujCeZz6anoFHg1o1lpoDuw-ILDpF1YZLIptcNjFWnxtxLclPkkGRUoeKAHGfRExf4asFMXBonFiZRy1yNf6JFPcLXJV7YC5BMsOlIHWAzzDPPLqk1cKiIt50LaI87Kj-lECbk0EbEQawIJnUt9ufpOsdATVtDc7YdhYFkbD8nCtel9iNT8lColeToxJCpRIA2A==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDzWsg4x67lay-psVWYrcJzlyvvqFmtwkv_FWiegwtS40XQx_NzO6lxzF5diWeELIs-gNFkETuyrZPOxzDs0h8Rflb6hn7hNc3-ABo1v7SXSKYeqGyZDqjZS0EHGL3X0pYGbt-vH2k9_rke3QkeL1ftI-Q3OBRf-1a7IOE2emfL9KUpxesVQfhxjbrQvwmdt6qZrU4BnTa5gq02w==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWlnCKOtI4_uAf4yusuPCjJjYBSWqAl3muYFSNe9HXyPM_fB8yxdV6d8lvQZ5qHJYuJEAjZMJs6UdQE5wW6lz_dg6f35izPaOVqbCcpofQRnR_43q7dS_CMiOO5oVoDeOLK8RsLjVjcCuUPHDlOKW-pFbpm8OFpopdX21YHlXeQt61abPVh3ZxY_e9_iVN3dljijzDeGaxJh0=)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjSsAYknCT_83DasVoOhZA115rovocbV1Bl-c8Yb5_wQYhEZ3GasYSdnUbxAtpM2XA_FQJFGwrgUcBF6mx7GdOSgMgrjwaJaWkw1ouEB2mlaFF8idL_fcOVebyqW8Lo_K1X490E3inLOSFppZSlH-hbHw=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGZmS8jBi2m05Qjum9q6--UhM0uVQjsurWyOzjJZF1oq-iL7Oe7CmDffJgu8fPLknDnIu6Il4wCPc0tkW-hNThZ3F0NshQWusBV3ay_jnbhrQG9zFz8xaZnUTvDdDxN)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLv7sVDTnIHWPgAZiDJPniJSEil-1AxA0TDh9i7IWvIYqq90btRRp1vTqk9Tso8Bjlha4zDjQucVNk6uHjpT1uCGc7cMIITIRQpRIBiUjGiQyyzhjGKZIkz2aQbSucG6kVRgN6gRq8vxebuA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE9exGzAhzgRSVr9Av7DVbtsnoXzeCefk74mZOA-w04ft1CZRJP6V958BukVMiKWKnjPBQ0291lAXCTtfkL9MiMX32t3aKxkZrf3PP_bLaUFtULqggpwZ5Al7h3jd4c)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcQwVD5yM1byc4F0qyePmwcoR4ZthUaLjdYqzkg2AvvLBWOEUVHMGhCDAJQH0YvEOgNJLlfNL0nj3OtXPUN8GCuVIr0cgbhctvu4pXOOGtEgouqIgDyPrviJEtjbXOSMoopYZoNM-zQD0foRthj4rLtzuZMvtFmFR_vUFY3uqhZgz1C5WJOqMFX5HHz4weuS16suc8CibVt3BAxGoCPGHQMzG79l0Ve3r4U0Tiw6eHC6B9kdOllfiGwo_O-vUuz8olmDjiovSweWsOSOI=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9SS6SBR08KOPYdTS-J0nfn2751x4w4oZTPk3637t3soYoCdbV6WECIKL3FXMhVH_PJ3b6kSi7J5Px8laulGWfyjgzW7KlTF4VOyix1NsLKma5OL_qZ7XasiYivaXY)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_M66LkiagQae37Z4Q9MQwdQW1AvmisDgrcGAeMtaC_GnkdJmEFhShNWr0iE45ali4ABH2ov-pbf74sZtp9XU8J1rOY67bqc4qtjSVlwa1KUoRcS19)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQESq_oBGczOSrk7fR1Mdn_DKXNVTFE8M3R1wUldIYYKBy1_YBR4QuEIrPD6hUbqPLzWUKy5wQkpkhunIpekz732hRtAnidmZ_gO4ENQ-WwUrupE6c1pvqnY)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGQtXnGxcaV9J5PKTSihVmpNjb8QERiwSrylKOxGkwH5lmvy3rjJFewNCSRc7Hjh560VmGytaYUisIPpp09YxyUnR5GisUOsjy5lfj4l8V0-_pvVkmgtfmb)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHJlQ4mRUcqaFJJMmNGNh4kTY0yH60MGOvxSMKlTdWfQ8lFb2xVPtqEw5F468TXpt3Cn5LidvjaD8KLw-rdG9noHaJ0xnualQCIVGbSH0rxDvGF3HC2ovhJaVCuvi3y24C_jegA6K9p34oKRxiaeZtpCYcpaJvLPyWvEcAR6M1NcrojOJEibVNtFFuIh92fIvJQeY99PoqmQlIgd7bHrgUjO0KL_ntoHMhtVQPPhGKndhqKwjnOir-kSaw2NKkfm7QtHSekSd5g36ferGUnpeB-iBr9jiPqrw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFXf_C2f6gWIQRlU_IRFGtAJ_s-l_Fhddm83_vUKnpHYHJ7lokwRAcgSz4AGAP2X3QPPfZ1Ke5tQNaF1fePgaE_syARyJNwnDIK23OwmNddPig1_RlZjH-i)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF2CPt_WbrpDY6Lpz_nci4hgpNuH2g0ShSRbLm5VfiPK_pvFeL8qDQXq07MjojW7rqxt8FGbxjPC5HV14u46wKOPkZc8z0odAG5u1HDLz66vzJkcsMgiuedxrF3sUsV)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNRDPomwcXxw5TUQddG_GD5YiX2aODHqO5mBIiY1n_SHAtFrrBAkiiL5T98iTzMnHX_BcJNITTXBiO5zjHr8fz-7xTc41B5lEafUwUl_eWs-Vy-a0tDU_ukNxX)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlJnpcCs0yEXoKWjSAkCNOpHd6doKNZPqx7FF_wgjWNooYfWHTonomPMoQ8HUu-cYI9vO-G6wJrDzK2Hxch0WJ7rsG0syrIiQ7RVq5G2xxJ0nw9kUDtqKevuFDFEEtqpL61eZxbgeZjuc=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7kgAMda8zj0iuPOHoPxDxB8R17BHYMwn5ghSamrdZyCOxIjnj_GTQoHNr6WaGlJfPm3vC938RbiiR6z6RBTw_oeuqAcSSo34oN4N3KGrG3X3wd81l2q29X7QlMGQM3tYP9N4XIoMdPlTc4KIkinro-xBMesyeyvlzSd5UFgUVDx6Lr3EQu7RS4WGbr1RF_m3R0c_9CSFzFCPC8S4m9g==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPvfUwfvEQChT6J4-lxOiJ6y0iDH6eJ0X1cbuVDBfPPYzbVF4o5S87bDKPBY7XttQkoYUnpNwjcmM5TK4JoAASnqdgIL3oIDmfbrCsWKjT1YbSJKzNb5CsBw5bQcRfwDF6IWfjJFP_y0lxW5IulgROgXA68giDc8vek7dwGjyAijemyRLw1CCcEdAsQheQhtIE-5eqZz_j-H-wxW2ylljmHUKGIZXbRXTE67TFU8SUxT4RvF7WSiq2b_UtAg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEkjvZH5V6N2wMQLjGFIt-NtbJ99cnsIBvkESBbltPqgpPFfICikBHtuwaSj1HFcWHePFhEy43QYnnuqcB-BbHEiKz4QYMAYc_C6Mw1D8b3ckeBvVER9cLGqQasqN9HzgX84wykWZdesevltyfIiZLGhFH9JWAT6qNvm7xTLxVEOnoqcWNSfcsu0HKz5wPyONXyso80zrPtXLvgl6DcMTI=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGfrWxOAnkjKGRvHK3rPUD3s0itwISk7IYJU38Se3wLetcqxuJqDGix3D51waOKSW7UBEvl7yRIhBsZbOkDW-PivYNdqMkeR6zo2IoWA4LYHtN8en-9XnEowY32dQL2wQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmk5_FeaaRRU8vAteBnga4wibfj_NtWLSy1ZfnaqjV4O36EXMVAEihpr1YtW-h2BibhoKM4JL0rJkcxNzujQRGq0M5lUkwyWwjvGBDx0COSe48KbeWY7G6RJcHXvrP5vHYBgfRhgFzbQqZ1KCBiwjZ3qO0My0ZZ47C34MWiyE1747pr1dOdNNPqFnZTEHarkWN2Lb_0qUn_Q==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGy9bJUrd8mSPxacpTw_TB-iHU4VPPfOaergQM5JLCb008UJ84daWSeBGjvrPvuOraHkMQN9dV-HTm50hXjPy4DrtdYaVQ16LR21K8mi7qafIRQqBJnwZkyGDKNOZKtIxuZlHJcRWgzourej7zk-aoJK8v9AaxXfZivqQOSSG5Cxs_z5eQ084on3P4cYyVA9aA5b-PUCAF65X3izA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEdbuRw-8dJna8WIqWi5JcJvNb85tj-OyaRFJ1kEiGbCM9UBsbt4lI28TyhSAXa6OFWXMErq1h-hMM1S1w-unLaMbBOSlEblHIIH0lt-4iMA728VYkAjQTgkVtzJti0BbVCNaWNR59F9x4B0ARZ9R2B-Zxo1I01XDncLz-zOxB0_bAC5dP1NCA0Bym9aKw_aJHXmYQn_BJRTQTFuUw=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHMDffnZ9RNqcwvhTx0oP2fSdd9aPKnCBJCV4AGn0U1SAAxkj6Ob-XjryGjQP9RYCG7Fz3zBkI8NyIhJQLpUdfb9LeESBjPSJxGfWJvuPiWxwd2vUR8F9fJQ7mYf5HyQ7vflF0J5r-QAiPwzmWzvI3gt2fjU6xH5UKbn_GQkO7vHYWqMf0nIKg5ChiS1eYL0wiDsg_BtqkltC_39cV68MQp9Wn9FwQKWth5bnQsAQd6zEN65QqKeKiG9E3d_kmQXCg00oFTGDKIei2rqoOoM_hLIT9uXUDIfYSo6pEFUPjvwVvDdXZxRQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCdgYd3A2Vv7Ub_GVRhLxtt23cDPghNg57mooQUpT7z4Y-LDavafrQHlnlpOBRo-wFDsze2NdUe10iVyzT_H8Arr_lZxt7ePBvC__VtT8f-RUtWA-rFRpmg7_XLP5H)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1d8XIQ6NlhEncwcwnrViAAdG6gpyIvJr8ywqHpcP-jgnSAjh8dlHAL3qAWUz1jmmEB-uOHU6kEoKg9F7JnJWZnZrSkiIMTWN7DsUlKJEdameNBd5nbYP-RquWFiTYIaSZ1nypc_M3ljp4cTpofNALBZXx_BUOJEhTm_NLBbOXR4n9eZvrJiUM39WDR5DOVKN8H5uifUdtRXhKuss=)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHSnvbh5Tzqx2y62MddOqN0463y79svaEK3v_t24HiE60jUGJxzRhDRvYOE9jdjZF0XJ8bUeZL8QACGvPlbSIxZG0wYCPhtcWTZxOr5rPx5JKwsuaYL5AEgwyPwfxXF6LsbSTY5h5ohIVJrBLXUMdo7CCSdDB4=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHg89oEtsQ7VPnzes_t_1_Al_1u91UVshLwsFwPhdqnDX-sMRcOH7gMDYNzs8zBcAObKFl9R3oCrMqe-VRfIdSqtrtvtOu-Fl2BEZfzgd1THRN5he2nys6h-AlyHygyuxSH50qsZsPqiiqhr4T6YF3mmtN3lErXbIj9hDQ_Xb8Vg-elgUxPfczbf3d9WorKUQAnwAHrDwSfiDCFUmdNfxcQpDaCDgzP3JPR-K4ey1PSLiXAZigtpz5dsjvdrEw1)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFaS45_CNvjGdD3802vVONOcoBkGF3GP69l2I9FLm__usY5nnkhT4wIFHsDIQ_oXA0Lcc4O1KGBa3z0-zfbzv1feJw7N_mE6T7xpDGvM9Lq8F2nYWDddJ-YW8BQr4tbpPlZHdVlQraP)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFg8jmF5uDdiUrkytPfZ6kFusvQujd7sijX8q4wNhkKk5D1FYf_e7U1nK0yibj7xNljM1Rvp4CPL9d2dvLRnesmgAQAXhjD5uqAIkbVDaaj_pQ82z7Ctqy8cXsN0vQfIh-SDIuDRXsOSqdSWOdLbKOOEgqC8U-GlDkntk4WLHEOqrL-dV1iPc08wwOjjn5E2vSQYptE9uydXiTfcVucPqz9p9KvNjmlv4lsISTPaw0AvFyGG1-jaUUrzRhntC-J)
- [nsf.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG9-DrTskVu8uM5JaUHK_MZzuZq2IaFJwpzzorJEKeno9wStwcOTNY9XJdWZW6D1nJpBL5-QmrH2cSLeTjSZRA5pvAD9_d5mvLv1mMVnK6xZ3LhLlov8bAgcqVIAr6rWu4=)
- [stackexchange.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJMWGKDm8NrnJAb0ZvS5S2B8FqNJ-PQF2ycTmbPtqnLGJs85fOqk5NgezBXRIOqc64rJADcS6W-BPz5ZtnCrct1SKK0YYPiYe8Nn5gUyaC-6CTEWmfn-DDPdM30tPhsgIIohWdAT4448pdc2eQrm0Nufm3v4FS8dKOVorD0YgiSx_LQxNeiibqRxw0FRgMW9OCwpd4if6-HyIFrBpVXj6HGSY=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGvpCVKYJrrZcGznHnEfY-AgniyX5dMyYkbSsjTEMYWuD6qHlTksUfmz_Xbbuj3FvSIVrqx0S_RkpIfXqAQhYGzIcqGZLngOvjm8Fx97S9tpWQxz5uB_6QXGoo3TASmCBqpFgK4-JGC)
- [nsf.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJT4WWaJZb45_Sl7bwnJE_3LpcI7uRe4b6o8JzLccCAtzYyrPoqb6VXNGePsD0ZR01nVzg9wQDlF-OAIGZBspu_dDphMnQExGSJzZbiOEzfBSDakqUdQX5kDM23PcP7wc=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG2HpEbPXvbOq7wIBVAqcV60hHhCGz-P4AJAWq1LHZGDejG36YPVFScAbzP9SY1nDEG57mpi7HoDylrZqpju_ABQmlIdk1UTRQaEGvvytr8K2S0W4RSgoFk9LcUAvIw)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEZ6PTSuijumWgILJLYy7SoIrX76bGdZvpwAcOWXVnhAGjxJiVUd8letbngScsmh0RmTYuk3iFBeqGWxVjUL6TbZXaoXz2QFdiuPktcegeUnD6ugx5buTV2P25tuHR-Sa--jWNIcFhmv0mzfD2-Iw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERL8YOuoGMShFMBKRp1iIYqk4f7n0RsoHoRF-hUIxq86gMZas7taC7usJz4FIilWeNGY0frilal_AGJZV6F_jf7cxxQPHF3FceMzR3nxrJa_3Wzl_qIPdh-klCRAxsQO_rvVCdWoz0Np3GY-9HOjM=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNpzimBVCiEm12HIuzwi7lF2DaJKsSGsFgEBBOW_1kXWRyl9_2AilZ7gzjsOdyJUDslmtnM4e2XGS6dZh-8s9cPF8Db6HL3SIbOejlFxqW8eBT6XDublDueWvyD1Y7AqdrUoe30S2RNw==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNY059jd-jmiwf5I6vkdUpa-erTQUFlr8-dK4aXt3YSuaqPqf1C2x3IdYZaWZoaAlwHf9iFBIGcqPtMRgi_pqWWwnjkxnM7pWZf65UN1WNNM00EJOwedxO-yMCyaqqc6QhLQK54WcaSs9m7t8-9mi-tlfrup9iHHMFT5I_)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFPmNsPhut1sS-G_cmwSI_TJG5BmUlaBOEsTqzqGRCZI0iOD61bqJhtdOCiDYjdSLK-0zJmqWOr6BYYhYuRTFOtW69JYJrXZDuvGeFUExvtWbNerpe-R9RnBA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2h2aGqnXGN4P388ouMaR4cCAlGyT78ZVDCCbLRd8nJTbpPOE5FXFrZ_UA5ePJyPNgURuP1jX5Dxwi-66e6uc6C_iKxYoiMdmnbMTKwgTAqLs5sIfdvbDutjFjW5J_L3qdbbOeJ5EsrMwfbbrfZCeTIE5ehZZISgFYC2q-)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKhNOsRevKE7JWo8T2aIIQOMew-D9wyW5Feh6ObK7yBRC5kvYapMt64K6qexJe1_sbXOIhicFsz4npASt22CatJ6RcQecUi1SeOqHWuvIQPCRG3ep-2w==)
- [ewcss.info](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFFond5grr3FplQSV1tplsnCrwI37JA6YnMooEwKLesb4SafKVjZq63SyCCXMZYNPSLKyNaToiGmztN0Jq2d2JId2jwNkWFlmwABNHXVVyNnU2w4uKtVprJuMBCGZWOtwM1ZShGd606n_9pX1JXg5-uotXu)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1h_jTx0A8Sd6Ua3l9aHsKguunOrCE1O2MFVSjBIYWY2Q5ffN_LBQqQQAl8p8-hzFGw3wFwAARG0-sJWogzxOEBAQbixh8BD2R_rtaiMjv91z4U_tWsACO6Pzd0QolDPN9J8AJ7xFCbpSCLd5S2QVUCz5_fac0B-yQtgXwQpeWKPrFaLtz_P63bUls1Oi6KUItvSsJx6N3Meq2h7UlCpddDWW0ewc=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwX4B6pGiB2rEbLCTjwKSOIQBMqxllj8YaK_2NP5n9dRJMVZm1QCryuLWXCIYsAbGjFWX5WUcWQHQW9q0iOUIBsO3bDw9PlLcxLLIA9e1GJcTCxaprCNjRwpXJbV4=)
- [atomistica.online](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmh10uXeI_fQWNEtAhQwtnEChjvoFjAwsYP1hsKApf85mniS7IV19WvEuAjDOodUHg6fxcETY55zh1O6egIwhBl0lnH7KJsPPXjbQ3Gl19JBBPRJfz9i_pSb8eDF0XtA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwR1vdiQEky_gKsxsd_1Z-GtP4d9ZawwSfi-oB3fhAsZswwQWOYs1MA6H0B57o1rFdHAlw2RVPgNwhsO4T9nASt_SzQ9gdLA6IXLMF57ic6qXJEB-csy5npw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFAz7KCziFEmNX6aOmKbinPAMgjXqLWSDmqeoyywceco2TqiaT81o1Hmw8JULHNMz4g7QeBOLS9K3WNB-Ts7poh8-U42JzyN-pFPfRLhirWyS7Lj4pjY4c4WRSGONrVTDFTYB_keQoOzBAalnH_Myswgq7uO3d_LZnSqhZewJce54odnHXTfUIvdp5pLzBIjW7lyp3Z3hqP)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqn62CpEY3cT9I_OcOYoya_gPFvJkGHgXjDbNhH63uab0qGzeG1TQpbmWgFRH5EgDzZ_kRoIoHuEzP2hd3wQX7Z2nLaTksm1VfnUynSo07KUwVdl4_Kw==)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEUP2pdfMssueIrmII9SCiha8B0F1U0QIfpFGDUwY9hpoaqzUBzMSlHLQ1g9-o5PhNSIg9YBu5vbLTujv0TZfxHXmfgDRNzWN7dJzXffbdenkbLsY44Em2kaAZQxuJBj7x9O6Ha80Yuhy9LRkX8Dbi4c8lI2EnVITVGrODVzk2WBhW8hvBMBMKtVT-kezw9qb20YaOhedZLRYj9p9RhbqEgxn3jpS_1zV5TlYY8qwfUgfbZ5ZOjLQgTcz3bkS-D0jaJStwgNgdOyHafVGpUF3dnHHDvsktqdsn9AiCPZjg=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG2-3L6Ua0FOdEyiIIxwcbAJmONVv4oY6iHC0WjzmS6SHuDk8JUN4edh661goVQh6NPinXl2e1YoyKJsSZhDlsZZZM_lvud6PR6Ep6Hr9UUEWLBJdkfCZoOaGKcJDU9U9sFDRd2hEXTp1NKuRy9)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlLf9HySG0VIOhX1izTPukeZ7YfPaYuW465oMBYZHqz1Qb70dSX_CWUWJl71ryqiuCivjCGLzRAm9NGoPX44xM5vwF9QDHYSkIpkddgUJ3NGhN7kGWf2bqci_IX67Gc_ZODqFnvEi7mg==)
- [iclr.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxvUJu2_UnBp1qqZjq3Xc-n5RetX-d52VMx9JttUHjE8hFxA5DjgqGIx-yIWBzFwTu2vKBS_xRXyRBB2zDrzWnrT5KDMlrs8WNnjCuf24B_guWxmp-sTQFe_icfG372A==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHDZCUosgAP7J_j5OsVdO0KVbRN5MTjkHU-xAF2MOdoOcH0w-jwVqq__U64cBYywR9AmYR2sdduKtYlkmIamT0cnU7gl4WnHgSSDJKOc4japbZaxyMOCw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYeEcIn2GkIDOv6yKuaxtyxKa44mf3pv84wjTKdr16VHy7Dvj5Ruh01RNlB1KoV7rrW9th5sj5Yu7ezjd51R_InxmMXhiJzfggWA7yrPxdRyxu8QCOjKY=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGM5kK2nYcmTNurcdxElpAVQPEzXxWtYon0hbODZCPiM7eaDSnqhlym5b7mKCopd0cCcr1_4wokzoFWzHAgpZV4dD8_ub7VHrSos2kbItGqbARg66jxo-xS_vHAZRL9NTtXNo7ZrW4b_oiSmoUT4uHc4fgQuTapua3clXIaagnVjWjjwhyMI8DI41CECuqC9lGLK3dNmh2_Dr8UO7oR1nFkTGlJ-cI-zA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBiWlpU5J9uc5bAV3xk5j5acJXdueEywKlB64F_5TuHbGZWjPAXYPnhKcEiBOj9UqflA9EkH7xQlEQl-9Z_Aq1pkbx3CZxn04a8lKwvffmy5BPbdj2szQ=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBQp8yEd7NxtUagq_bkIlpb7TFPCSuRkguFG9Ofw7twNMTEA2AOsFGBnQaelf7KG1F_KhOZzRsMdb4w3W4b8vfTpsoySYZahmi5tghGgi2iVN44N0mTLp39NSUOU2tTRM0dp_LErV2Ng==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8nHu9NfU9nguoaL5ZjcJHY0KtdbApiM3wekud9ponCSqd5H-U6F2FtW2zI5BvFbwQrB9Nze61y5Dcjf8Mr2DtBjqx2XCUNCqg6-ssKrFfvaeb30rh82qb2Nkikv0kFSJQ4kdVMwjJDtVHgNp07l6WZBQ=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDv_oGDzw_WfYplrate7pqP4FIi4MuJyag2QnF9eQ9Q77jy_0jyGuevovWVkTFA6hY-FDl_MWrKGat22yXti2qMxQoturPyUmmhzM6OV0r87uqCIbf6aymwaCX)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlF6AXbJKx8ROvRqeOmpbiF4jqBK030WBK1-xVqpD-yyc8MLaDONMM8NYS9EShsxcXaKBOgSv43yPKXsxehgNmO4gPtKLzYrBOJgS3o61FMajfpx5P2yo04tJps2NueCJ7hTihQlOAjP8=)
- [proquest.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE6GJEFF6u-qwkpK-o44x39B86Y936vf5orF9-gNS0Bie6ah-0_itVQE0B8_Khhlu2Nf3WjS_KJs0Mw-FRqrlqMbqF6LY183P1R6r-MAZNO8zzSMsFjRVULyK-IX3sQGCq9VG_OUF5XOF9A0HrIm8xDa-8mDW8vf_5w887CJ-uG5CKUYmkC1v8JyOjjsqnB4bxP88Nk1qR_3kPz2lXWNQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHqUcqgJ_xLY0VykvomtNoJV5mjF9TnzyBSREvFz94SG0YoPUCi1adABL-vB2-h00NGVLSqWaIfU9tH_4Ast-eCobeBtbVjf3wzcJ29UbG9AkrJZ_9MMx4wcOxYauNErNTUvWKHcsNXhWmf17QoeIw9cYyLHOB1J63RYEfifNTtSw2mjJxcLaD4AN0zPVfjAs7MlZAXPFSNjwb2ZszGhkEPzgIXiZzHlGjA-WtOAtVbppIso_TkdO1p-32Vcq6stYcxEET5fBXFMXJwn1m6xMHcG255ST4s7HeT)
- [cmu.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtNQePLEtnFRL4cNPk67qH-Q2zHnHP2YAfSM5VlpTzEDIyz9BFpjxBU32pVV5z89-U-GWq66fY9yGdSWhtqgfc6xBc6T_7gGHPDjMUQBrI4O7oWG5AIEDl_jNW-MtYXWKhIOskQkXUAFo5YqL8snUPJjuF2rheLJu-delXCAmuxOxm-JS2-LojmtA2SX5fc37XDMUlVSSKXjOQzTTZZO0XjNhCyTX9O_BXAiDm_PY3nBJWNg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFE_x9-1kg3sKZ2K_1_nTTPkrM9o9WNv8JXkZUwbIAQwWjyyj7R700Xvppv0FUgZ-0YTM6NqNAj5JzoSrQZ8X5cD6_3dklVBdzXqnK8AKpPHbCJpONG)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFKNCROa5nUcrcLXcvoksc3k_ImUTSHAzM2xwpOYwFHBLDSfbz5YXiB2rWlubP7qKLVbHbSd5rxgScFw0hhkpqkCJUW2DmlIr2_eMth7HHBOrStwGfUeykT)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjHYeP9pp6rTKDRtGu_OgkCn4NzOrqOvmnyJZl2C-nhbes0-KxoeiGixjcxGOrQTLL51PFWzWMuWwVAphiXJ6GzVWdGJw3MDL7IpYcwBq2Uw31_rjiDORES5H5tko=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtzaqyFngusZNE90-XLmDWRzmjVN__xs_Y5Rhs9z_pmHsTUr3IB1kC6-XcX3ddAjc7q3jIw3GNJaHjz52R9qs7pFBV7ZvZclHIneo3p5xvIYg4_sqKn0Rgpw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhcuJdvDDThvXXd3jrHEJgq9YrI1QKFKb9UVnGedDDHSub1v9lmfxhDlV8iKCn-rJ3NMDM6u8maW2wdejpvYtCKaLUhmbV6b-XzeKaDQaZxd58Osr-DA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4YV73nkcW8QZLwfjAF69H9BPtZH1fRdQSvx3jvEno22m9mBCrZVKNou18__kmBRFdkE30eQxIP-eC6bxXofD6zQORTTKdfT0HXMj-Vt2OkXKBcG0xqua_zg==)
- [bilimkapsul.tr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBJnQzLD1-NpmbH2ZLhvqm0zqRxVhda0Jnaov87mQrAf2A3qbaT5XeAGxLxOWxNj_DwzZs2ynIoCDIEYEMU_fSycaIwTnjYvOsYSrHAtdWy2xqVbL0I6txDAbvaJ2NuXsG)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1Hmjb3mFhE4Zm4dw-BFdgfFJ8qTvxv-lARb9UDfinznar3yHM7KQoowTx4k2gfy6Uxx7QX0SHdKpycSBQV7M2uVqe_a3CHpD7CAbxsHMdyA35QsNXBnQJ)
- [abrarfaiyad.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAhWX94_DcX5HkhQltWOp621qIBYAGWXJNMUCo0o7CDRzhxfiYW9ExXkmmoE4LcsIk5oiQxbo_bjXLlubq02Q-ZeIaYw_lfZWngfMrbK1lJqLEgZoEoFh7akE9TNhn0dtMpw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzicae-EjjW9XZ5PSnB9tuy9rIZigQeI4MWWVsWCgKWRzuNpRyB4gPco-h2HS8aHj9tgN_aX7fEqi2yRtMsaf0-BM7EEI9JztKLUzRZygBBk8CqasYDubJ9gzveP9HiOc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1S9W8-fdBPp7f4Q88P2sMQk2j7XAs4iK4VT8dK5_kffG_CkkNofl-sMnw0-0wt3BhGe6T8o1Bsf-a3cK3BK07JNjnJC6Y8QGmZxfdZEljrXjW9UcFgL3RIA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnQdTXnWvKYVqOx-Gy83HUR71rJ_CeU0HQhL9kUibklHjbSAOz-5CzA6YxRF8j4p57KPZ-1WytaRUdZtd1qwvwbnH6drnqVO5rpiebADvTXGRjlmMI)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzpVHnJ-bubJFUE_JCEdedtSC1Fv1z0SIJDcZdnqOmqIar4rPn2kqycUHQlXsSaNQgkVc78qSPD4WeOEmcy_xTlk9v6JMme2_DIGXREuZQq0RmKTnjzZ86)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcK4zyHLQewkjxRQadBFUbha6JSVmCw_CnCGW7rvCaAX1HXoH9tXZYufR7TXd1PT897sEe0bQiZLC3AzcAn6NN0EigSTuOlYocQoZ_BlVCuM1EifPQHpc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0dArK4aPsvDs9u1eowPIwjk4xNzqc0Lx_Pq31zLjj0Pv1lSo_LcvPHTxl0kO0giiVbNI6S_LTt-aop-F_CqE8ylE0WaIYtHrO9EM3KNmLJ1R82q-my6zhGA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHswIhsDbKKo8Sz2ECL4NCbTgr2H8_pbik8xDJ0ADKQ9HW_irwVa4gM077XODBXI5XuMn6YjyUBKRtbkG_jGqU-gieMvV-D4fRG8XKzG_kj7xhRI8tPXeuKZQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFgq24nIMGQ9-1YNV1cSNj3wYmVFkn6eikkmS1YikXGO9ey13U5vfeXdo7mJ-4buv-3y9oECA2RvHEtMff-Lm7tWfXvAQGndMPLIAWYl6slR989QM1CMlwm)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGybCjz4LWUTH9UwvD1t6TINZe_vvpfXOk-TfT_jmSeUsSEeCvyTSyK5giDKE9TxoZx6Bf0o4z6-KcdQzzwILeNBLl-ifZ4QNSq9V3HzBWzvWfpXmG6bsdhNLpsLHmI)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcgkrv0eiayJWte7MVF7xBl2jAxB5tTRQeeTpKV-i6KjGpIzF8QVArlXZnZYWrYjb5hc_bBW7AnpcU5iUPbqe5qQyRM6pKf89M2KUtPRlEcYdoophtY4qelhjDkoW77UsEIHUf2WlQ5QoyUnMOCyTQLusFhlQPR5EzRTuMvGfe4RyfMlT6EXWdKEizCj4-XA==)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpNk8Y7O1Xgrh5KQVgHo-OTTWoT9Xfm8D-u4s1jI-0TlM5_kmQogYpIzBOxmOBBaup0BEYKzwvnwOnZA7x8Kq8qekfUZ9HSIMhssB0Bfzgl6uv5knBaNEhBpBFuIPY7zjSzM3bka1zVWMNHw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrdxysv-AjGWbyPp_JiAiYSnKJyW4XLScoA8yoIezNvT30ErpYFc3jbRktJXZmLhXcH6_CG9EtbMPg2Cu1mv0d4JnOqyBjZH8tfsupIyMDHkdK8p8x-KoZUmSEjajC3xUizn2POSGlT0ZEU_QBW4IA60umaf0x1mFZeRXWXMrVEKnj3MV2hjK-qNrHkQUler1s5ZaOMg==)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsntvQ5C6MC6jYc7G_Drw-rFdyuwv5duBq7VK70AafgEBygZEkJH5suH9cdfe7uyM9VDaAqjOfj5mLOZsAEVmL3lrAg-V9j4pgfbWQlXCySg-PrxMlwYhPu6GsLPIKBZl7uoZehMHCMSwvMHdyOz1SttIUNw0=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG9ugYhpPeHGK3XjT9pcoftAUxflhQhGZE7jlCS4lNFoxPgz2YPMI-VkSwdTGVAZK7EOk2Fh7PRmcavj2oDjFcd_s9qvarKmLloUpDBJNCrRxPraZlH5N6kCxs2fj8QLpL4ojPxGw1pgB3idrBv)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEyVda_XwUYJXFIyvD6mG2iBAGT8MhnyHCW90YuoCYe-zBipvT-jeS6ll921NV7TeclqTc-MFyktsAwWk3VZXxbhO9AFd6q2AOxNmn04lhiURc6b0tYKzCKwtXlujzJspwy24N8IYiL2YoMB-4C0-vUhU0yObser4Ox5y9QJEX1GI7iavSgxw8m8DV5V5Rf3ieTfh7L9SJaSLECuf_yMtQ=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzA5auovU1TbqERpY9COzqCOJAR3dKzuEQnkPDFfgtL3A6XrGOpsTm8B7_9E1Eg4NCIWfmz0CmWfHeU0JDETswU7eP67U7_-mp3Kpi9z9ylRbcnozopOgKXECTr48ymo8ihAIR9jQZEM_rlkP8Ks9HH6dhQ2z4ARMjlczKXvddyl07CnrWfDLnYEzCYdPdyGvYirbMpgfKhHYQJLQp-gQ=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGgOrqFsqcpzeYcicz9SbydGy1Uo3TCrvRjIHVllHByB30djzqZ4-A4OlV_HSTEgKnabbfR5DPFnePkz0uVMqQYALHZVAuG00OlF5jotJwQ-MA5N3K5lWmRp7oB4ibHXim76e6kldC8vmalWRSR-okDeoIoqGSFWo5hkJS5YzUXm0lDYhRFL4ID2DG1OWDBxwsNnWH7iCEuL_PZwPkosc=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGesThxKOpf3TWQGn90cS9bq9QzW44WzNlEsMJL9ZmCl7qfIEbwH6lILUf5z5RkGt2Hr9g9A9vZ74G-EtqJc32ZQEVjUNPj8EHz0aSgXQ_9KfjYusxftGjQM3xvmhXCUgQTU-FJy5GteuV77hQJ1xF-2ihM135LVIa6aytP6NEFABtL2nW_rNh9LEr5qqWKKG2tS7qmPqlA_Ft4Ct4ZizYE)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFqL8Z3I31i7iJ3e92zlDVogicMrq-_ngDC6RQEZfzuXCgjna1YA77nu1fAvg_p5kURJ90ApnwhE1RU4hTIClsmYetCI9-MtZVqO7-EMaq42vlmXA0-T4hwgBhh99jMVx4t_qSnJglm4Ycp_Qu27dNhRAu1lqxdLg9Hf6sVYgQh-l5XOPGTWYuB2k6yx-bAyWc0Dw5dy04QVC1oXMaycn5h4Dbs755h9AK_5b2BL0_oWQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGpuOWwFio125IQGnnimIe6RYLyijNapqMaouPwmXCtNkQ8aPF9UN1619mWN320mfnuFPAazRnP1gaqYNj7TYb8qdegD17wA6htYdXNxNHZuOLfStZl4GBAPMulCx2Xi7FgGfsLw2FdMQ==)
- [http://arxivdaily.com/thread/66855](http://arxivdaily.com/thread/66855)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC10170518/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10170518/)
- [https://www.arxivdaily.com/thread/65328](https://www.arxivdaily.com/thread/65328)
- [https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2025-9hps8](https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2025-9hps8)
- [https://chemrxiv.org/doi/10.26434/chemrxiv-2025-xkwk6](https://chemrxiv.org/doi/10.26434/chemrxiv-2025-xkwk6)
- [https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2025-4mbsk](https://chemrxiv.org/doi/xml/10.26434/chemrxiv-2025-4mbsk)
- [https://www.researchgate.net/publication/389894204_Basic_stability_tests_of_machine_learning_potentials_for_molecular_simulations_in_computational_drug_discovery/fulltext/67d791bfbe849d39d67c13c1/Basic-stability-tests-of-machine-learning-potentials-for-molecular-simulations-in-computational-drug-discovery.pdf?origin=scientificContributions](https://www.researchgate.net/publication/389894204_Basic_stability_tests_of_machine_learning_potentials_for_molecular_simulations_in_computational_drug_discovery/fulltext/67d791bfbe849d39d67c13c1/Basic-stability-tests-of-machine-learning-potentials-for-molecular-simulations-in-computational-drug-discovery.pdf?origin=scientificContributions)
- [http://d-scholarship.pitt.edu/42626/1/Folmsbee_Final%20ETD.pdf](http://d-scholarship.pitt.edu/42626/1/Folmsbee_Final%20ETD.pdf)
- [https://pmc.ncbi.nlm.nih.gov/articles/PMC11938341/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11938341/)
- [https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps](https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps)
- [https://chemrxiv.org/doi/10.26434/chemrxiv.15000203](https://chemrxiv.org/doi/10.26434/chemrxiv.15000203)
- [https://pubmed.ncbi.nlm.nih.gov/41544206/](https://pubmed.ncbi.nlm.nih.gov/41544206/)
- [https://note.com/handsomemaskot/n/n2181067b91f6](https://note.com/handsomemaskot/n/n2181067b91f6)
