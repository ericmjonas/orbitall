# Gemini (gemini-4-carbon): search 5, Solvents, Solutions, and Condensed-Phase Liquid Thermodynamics

*Gemini (gemini-4-carbon)'s literature search for area 5 of 13 of [its brainstorm](brainstorm.md), "Solvents, Solutions, and Condensed-Phase Liquid Thermodynamics" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 10 min 10 s (15289 input and 30679 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched peer-reviewed journals (*JACS*, *JCTC*, *JCIM*, *JPCL*, *JCP*, *Nature Communications*, *Chemical Science*, *npj Computational Materials*, *TMLR*), preprint servers (*arXiv* and *ChemRxiv*), conference proceedings, and model-release benchmarks from 2021 through December 2026 using queries targeting liquid water, pure and mixed organic solvents, virial/density drift, cluster-versus-periodic training, dielectric screening, electrolyte solutions, hydration/solvation free energies (`FreeSolv`), and implicit-versus-explicit solvation. Coverage in the 2025–2026 literature is remarkably strong for pure liquid water, single-component organic solvent densities, and small-molecule hydration free energies—including major counter-evidence showing that customized MACE, MPNICE, FeNNix, and physics-enhanced coupled-cluster potentials now reach sub-kcal/mol accuracy on `FreeSolv`. Our search also uncovered four concrete liquid-phase failure mechanisms not isolated in our Step 1 brainstorm: (1) sub-meV/atom basis-set superposition error (BSSE) and missing three-body Axilrod–Teller–Muto (ATM) dispersion shifting organic liquid densities by ~12% and diffusivities by >200%, (2) intramolecular-versus-intermolecular force-scale masking during training, (3) sluggish NNP solvent dynamics causing non-repeatable free energies and inverted tautomer rankings in explicit water, and (4) spurious covalent bond dissociation in solvated multi-ion clusters under global charge conditioning. By contrast, binary pharmaceutical assay media (such as water/DMSO and water/acetonitrile cosolvent mixtures) and full pH-dependent $\log D$ partitioning remain almost completely unbenchmarked.

## Bulk Liquid Density Drift, Vaporization Errors, and Missing Three-Body/Intermolecular Physics

- **Transferable Neural Network Potentials and Condensed Phase Properties** — Anna Katharina Picha, Marcus Wieder, Stefan Boresch (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c01355` | URL: `https://doi.org/10.1021/acs.jcim.5c01355`
  - **Claim:** Off-the-shelf organic NNPs trained on gas-phase single molecules and clusters perform poorly when deployed zero-shot in periodic NPT simulations of pure liquids, exhibiting systematic errors in density, heat of vaporization ($\Delta H_{\text{vap}}$), heat capacity, isothermal compressibility, and self-diffusion. Specifically, `ANI-2x` yields overly structured liquid water with sluggish dynamics, whereas `MACE-OFF23` systematically overestimates liquid densities. Abstract quote: *"We find specific weaknesses for each of the models, and seemingly small flaws lead to poor performance when applied to condensed phase simulations."*
  - **What was tested:** `ANI-2x`, `MACE-OFF23(S)`, and `MACE-OFF23(M)` tested on pure liquid water, methanol, acetone, benzene, *n*-hexane (at room temperature), and *N*-methylacetamide (at $100\,^\circ\text{C}$) against experimental thermodynamic, structural (RDF), and transport data.
  - **Relevance to us:** Liquid phase; water and common medicinal-chemistry organic solvents plus a peptide-bond model (*N*-methylacetamide).
  - **Proposed fix:** None implemented; recommends mandatory condensed-phase validation prior to running solute–solvent free energy simulations.
  - **Citation status:** checked.

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099` | arXiv: `2312.15211` | URL: `https://doi.org/10.1021/jacs.4c07099`
  - **Claim:** Mixed evidence (failure for 5 Å cutoff `MACE-OFF23`; partial counter-evidence for 6 Å cutoff `MACE-OFF24`). The authors report that `MACE-OFF23(M)` (layerwise cutoff 5 Å) overestimates the equilibrium NPT density of liquid water by approximately 20% despite extensive water-cluster coverage in training, while outperforming `ANI-2x` on 109 condensed-phase organic liquids. Extending the layerwise cutoff to 6 Å and adding `SPICE v2` solvated subsets in `MACE-OFF24(M)` brings room-temperature water density within 2% of experiment.
  - **What was tested:** `MACE-OFF23(S/M/L)`, `MACE-OFF24(M)`, and `ANI-2x` on temperature-dependent bulk liquid water and 109 medicinally relevant organic liquids (densities and $\Delta H_{\text{vap}}$) against experimental data.
  - **Relevance to us:** Liquid phase; water and 109 organic liquids spanning drug-like functional groups.
  - **Proposed fix:** Increasing the message-passing layerwise cutoff from 5 Å to 6 Å (expanding the receptive field) and incorporating `SPICE v2` solvated PubChem and amino-acid–ligand pair clusters (`MACE-OFF24(M)`).
  - **Citation status:** checked.

- **GRACE-OFF: A Machine-Learned Interatomic Potential for Organic Liquids Using the GRACE Architecture** — Anna Katharina Picha, Johannes Karwounopoulos, Linus C. Erhard, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01169` | ChemRxiv: `10.26434/chemrxiv.15001529` | URL: `https://doi.org/10.1021/acs.jctc.6c01169`
  - **Claim:** Mixed evidence (failure for `MACE-OFF23/24`, one-layer `GRACE-OFF`, and `UMA-S`; counter-evidence for two-layer `GRACE-OFF`). Even when trained on the exact same `SPICE v2.0` cluster dataset, `MACE-OFF` models—including the 6 Å `MACE-OFF24(M)` model—systematically overestimate densities of organic liquids and water by 5–15% with an overly steep temperature slope, and one-layer `GRACE-OFF` models give only mediocre accuracy. Conversely, two-layer `GRACE-OFF` models accurately reproduce experimental water densities from 270 to 330 K, water RDFs, and organic liquid properties, outperforming `MACE-OFF` and the more expensive `UMA/OMol25 (S)` model on water and *n*-hexane. Abstract quote: *"For the condensed phase properties, the two-layer models gave consistently better results than the MACE-OFF family of MLIPs."*
  - **What was tested:** One- and two-layer `GRACE-OFF` (S/M/L), `MACE-OFF23(S/L)`, `MACE-OFF24(M)`, and `UMA/OMol25 (S)` on pure water (270–330 K), organic liquids ($\rho$, $\Delta H_{\text{vap}}$, $C_p$, $\kappa_T$, thermal expansion, self-diffusion), and solvated crambin against experiment.
  - **Relevance to us:** Liquid phase; bulk water, organic solvents, and explicitly solvated protein MD.
  - **Proposed fix:** Using two-layer Graph Atomic Cluster Expansion (`GRACE-OFF 2L`) architectures rather than single-layer models or `MACE-OFF` parameterizations.
  - **Citation status:** checked.

- **Subtle Energy Corrections Reshape Condensed-Phase Property Predictions from a Machine-Learning Interatomic Potential** — Haihui Wang, Xinyan Wang, Jiashu Liang, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2611.06109` | URL: `https://arxiv.org/abs/2611.06109`
  - **Claim:** Uncovers a major, previously underappreciated reason why cluster-DFT-trained foundation MLIPs ($\omega\text{B97M-V/def2-TZVPD}$, the `OMol25` level of theory) systematically over-densify and under-diffuse organic liquids: missing basis-set superposition error (BSSE) counterpoise (CP) corrections and repulsive three-body Axilrod–Teller–Muto (ATM) dispersion. Although mean per-atom CP and ATM energies are tiny ($0.222$ and $0.205\text{ meV/atom}$ on `SPICE2`/`OMol25` structures), adding CP + ATM across 39 organic liquids lowers mean liquid density by $-11.93\%$, lowers $\Delta H_{\text{vap}}$ by $-18.32\%$, and increases self-diffusion coefficients across 11 liquids by $+230.36\%$ (with ATM dominating at $-10.38\%$ density and $+203.02\%$ diffusivity). Abstract quote: *"Accurate reproduction of electronic-structure labels by machine-learning interatomic potentials does not necessarily ensure reliable condensed-phase properties."*
  - **What was tested:** Baseline `MACELES-OFF` fine-tuned at $\omega\text{B97M-V/def2-TZVPD}$ versus `CP-only`, `ATM-only`, and `CP + ATM` corrected variants across 39 pure organic liquids (and 11 liquids with experimental self-diffusivities).
  - **Relevance to us:** Liquid phase; 39 organic solvents/liquids directly relevant to synthetic and medicinal chemistry.
  - **Proposed fix:** Adding a frozen-baseline $\Delta$-learned counterpoise (CP) BSSE branch together with an analytical D4-parametrized three-body ATM dispersion term at MD inference.
  - **Citation status:** checked.

- **Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent** — Ioan-Bogdan Magdău, Daniel J. Arismendi-Arrieta, Holly E. Smith, et al. (2023), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-023-01100-w` | URL: `https://doi.org/10.1038/s41524-023-01100-w`
  - **Claim:** Demonstrates a foundational molecular-liquid failure mode—intramolecular-versus-intermolecular force-scale masking: because covalent intramolecular forces are an order of magnitude stiffer than nonbonded intermolecular forces, minimizing a total force/energy loss yields low overall RMSE while leaving large relative errors in the intermolecular forces and virials that govern liquid density and prevent bubble/cavitation instabilities.
  - **What was tested:** SOAP/GAP machine-learning potentials trained on periodic DFT data for pure and binary liquid mixtures of ethylene carbonate (EC) and ethyl methyl carbonate (EMC).
  - **Relevance to us:** Liquid phase; polar aprotic organic carbonate solvents and binary organic solvent mixtures.
  - **Proposed fix:** Explicitly monitoring separated intra- and intermolecular force/virial errors and augmenting training sets with rigid-molecule volume scans (compressed/expanded non-equilibrium densities) and virial stress tensors.
  - **Citation status:** checked.

- **A foundation model for atomistic materials chemistry** — Ilyes Batatia, Philipp Benner, Yuan Chiang, et al. (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0297006` | arXiv: `2401.00096` | URL: `https://doi.org/10.1063/5.0297006`
  - **Claim:** Mixed evidence. While inorganic crystal-trained `MACE-MP-0` runs stable zero-shot MD of aqueous systems, it inherits `PBE` functional artifacts in liquid water (an overstructured $g_{\text{OO}}(r)$ and red-shifted O–H stretching vibrations), and in binary ethanol–water solvent mixtures (Appendix A.17) pure liquid ethanol boils off into vapor at ambient conditions due to `PBE` underbinding, alongside a ~4% density error at low ethanol fractions.
  - **What was tested:** `MACE-MP-0` (`MPtrj` PBE/PBE+U training) on bulk liquid water, ice Ih, aqueous NaCl dissolution, and ambient ethanol–water liquid mixtures against PBE AIMD and experiment.
  - **Relevance to us:** Liquid phase; water, saline solutions, and aqueous–organic cosolvent mixtures (water/ethanol).
  - **Proposed fix:** Adding dispersion corrections (e.g., D3) or data-efficient fine-tuning on hybrid/dispersion-corrected DFT reference data.
  - **Citation status:** checked.

- **Transferability of Data Sets between Machine-Learned Interatomic Potential Algorithms** — Samuel P. Niblett, Panagiotis Kourtis, Ioan-Bogdan Magdău, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00272` | arXiv: `2409.05590` | URL: `https://doi.org/10.1021/acs.jctc.5c00272`
  - **Claim:** Shows that zero-shot `MACE-MP-0` trajectories of organic carbonate liquid mixtures evaporate rapidly because the base model lacks dispersion; even after adding an analytical Grimme D3 correction, `MACE-MP-0+D3` predicts an unphysically low liquid density of ~0.72 g/cm³ (far below experimental and bespoke-MLIP values of ~1.1–1.3 g/cm³). Also notes that molecular liquids explore vast intramolecular + intermolecular configuration spaces where subtle PES errors warp thermodynamic distributions even without crashing MD.
  - **What was tested:** `MACE-MP-0` (with and without D3), bespoke `MACE`, `DeePMD`, and `GAP` models on liquid ethylene carbonate / ethyl methyl carbonate (EC/EMC) binary mixtures.
  - **Relevance to us:** Liquid phase; binary organic liquid mixtures.
  - **Proposed fix:** Iterative active learning and system-specific fine-tuning including volume-perturbed liquid configurations.
  - **Citation status:** checked.

- **SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table** — Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2611.06237` | URL: `https://arxiv.org/abs/2611.06237`
  - **Claim:** Mixed evidence. Despite training on 148 million structures across 85 elements and using Particle Mesh Ewald (PME) for both electrostatics and dispersion, `SO3LR-T-M` achieves a mean relative error (MRE) of 6.3% on the densities of water and 15 organic solvents—more than twice the error of classical `OPLS4` (2.4%). The authors also highlight conflicting inherited DFT biases in liquid water (`PBE0` over-structures water into an ice-like liquid near $0.94\text{ g/cm}^3$, whereas $\omega\text{B97M-V}$ under-structures it toward $>1.1\text{ g/cm}^3$). Abstract quote: *"Much work remains to be done: achieving predictive accuracy for static and dynamic liquid properties, reaction barriers, coverage of chemical and conformational space, and the sampling and inference speed needed to describe biomolecular processes."*
  - **What was tested:** `SO3LR Tauri` (S/M/L) vs `OPLS4` and experiment across bulk water and 15 organic solvents of varied polarity in 1–11 ns NPT replicas at 300 K and 1 atm, plus solvated ions and biomolecules.
  - **Relevance to us:** Liquid phase; water, 15 organic solvents, mono-/divalent aqueous ions, amino-acid $\text{p}K_a$s, and solvated biomolecules.
  - **Proposed fix:** Couples `SO3krates` with improved pair-specific repulsion, environment-dependent dispersion, and PME long-range electrostatics/dispersion, while identifying reference-functional reconciliation as an open challenge.
  - **Citation status:** checked.

## Vacuum-Cluster vs. Bulk Screening, Liquid–Vapor Interfaces, and Dielectric Anomalies

- **Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning** — Peter Eastman, Benjamin P. Pritchard, John D. Chodera, et al. (2024), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c00794` | arXiv: `2406.13112` | URL: `https://doi.org/10.1021/acs.jctc.4c00794`
  - **Claim:** Reports a striking failure of a `SPICE 2` cluster/monomer-trained model when transferred to a periodic liquid: despite high conformational accuracy on neutral and charged drug-like molecules, `Nutmeg-small` fails qualitatively on bulk liquid water, shifting all oxygen–oxygen radial distribution function ($g_{\text{OO}}(r)$) peaks to overly large distances and inducing artificial long-range structuring out to 1 nm. Text quote from paper: *"We see that Nutmeg-small does a poor job of simulating bulk water... We therefore do not recommend the use of Nutmeg models for simulating bulk materials."*
  - **What was tested:** `Nutmeg` (`TensorNet` architecture with injected precomputed partial charges, trained on `SPICE 2` at $\omega\text{B97M-D3(BJ)/def2-TZVPPD}$) on bulk periodic water versus conventional water models (`TIP3P`, etc.).
  - **Relevance to us:** Liquid phase; bulk water and biomolecular/drug-like force field transferability.
  - **Proposed fix:** None in this paper (flagged by the authors as an open research problem for cluster-trained biomolecular potentials).
  - **Citation status:** checked.

- **Limitations of Cluster-Trained MLIPs for Liquid Density and Diffusivity** — Viktor Svahn, Ioan-Bogdan Magdău, Samuel P. Niblett, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c02043` | URL: `https://doi.org/10.1021/acs.jctc.5c02043`
  - **Claim:** Directly quantifies the penalty of training short-range `MACE` potentials on gas-phase molecular clusters rather than periodic liquid cells: although cluster-trained `MACE` models achieve lower single-point validation errors ($0.4\text{–}0.6\text{ meV/atom}$) and run stable 1 ns NPT trajectories, truncated cluster-surface interactions and unrepresentative local coordination densities degrade bulk liquid density and finite-size-corrected self-diffusivity predictions and inflate committee seed-to-seed variance relative to periodic-trained models.
  - **What was tested:** Committees of `MACE` models trained on molecular clusters ($\omega\text{B97X-D3}$, `B97-D3`) versus periodic liquid boxes (`PBE-D3`, `PBE-D2`, `B97-D3`) for pure ethylene carbonate (EC), pure ethyl methyl carbonate (EMC), and EC/EMC mixtures.
  - **Relevance to us:** Liquid phase; pure polar organic solvents and binary organic solvent mixtures.
  - **Proposed fix:** Using periodic condensed-phase reference boxes (or explicitly accounting for cluster compactness/truncation and committee seed variance when fine-tuning on hybrid-DFT clusters).
  - **Citation status:** checked.

- **Predicting properties of periodic systems from cluster data: A case study of liquid water** — Viktor Zaverkin, David Holzmüller, Robin Schuldt, et al. (2022), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0078983` | arXiv: `2312.01414` | URL: `https://doi.org/10.1063/5.0078983`
  - **Claim:** Counter-evidence (with caveats on cluster size and stress estimation). Demonstrates that local atom-centered Gaussian-moment NNPs trained solely on sufficiently large vacuum water clusters can predict bulk periodic water RDFs, self-diffusivity, and equilibrium density in reasonable agreement with periodic-trained potentials—establishing why cluster training partially works for homogeneous water while highlighting sensitivity to cluster boundary environments. Abstract quote: *"We show that local, atom-centred descriptors for machine-learned potentials enable the prediction of bulk properties from cluster model training data, agreeing reasonably well with predictions from bulk training data."*
  - **What was tested:** Gaussian-moment NNPs (`GM-NN`) trained on DFT water cluster datasets versus periodic bulk liquid water datasets.
  - **Relevance to us:** Liquid phase; bulk liquid water.
  - **Proposed fix:** Sampling sufficiently large clusters so interior molecules experience bulk-like coordination.
  - **Citation status:** checked.

- **When do short-range atomistic machine-learning models fall short?** — Shuwen Yue, Maria Carolina Muniz, Marcos F. Calegari Andrade, et al. (2021), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0031215` | URL: `https://doi.org/10.1063/5.0031215`
  - **Claim:** Early foundational paper isolating the exact effect of cutoff truncation in water: using flexible `SPC/E` water as an exact ground truth, short-range `DeePMD` models reproduce homogeneous condensed liquid water properties well (where long-range electrostatics cancel on average) but fail on water clusters, vapor-phase energetics, and vapor–liquid coexistence properties. Abstract quote: *"Our analysis shows that while local representations are sufficient for predictions of the condensed liquid phase, the short-range nature of machine-learning models falls short in representing cluster and vapor phase properties."*
  - **What was tested:** Short-range `DeePMD` models trained and evaluated against exact flexible `SPC/E` water across clusters, vapor, and bulk liquid phases.
  - **Relevance to us:** Gas and liquid phases (vapor–liquid equilibrium and vaporization thermodynamics of water).
  - **Proposed fix:** Incorporating explicit long-range electrostatic interactions when modeling vapor–liquid phase equilibria, clusters, or unscreened regimes.
  - **Citation status:** checked.

- **Learning intermolecular forces at liquid–vapor interfaces** — Samuel P. Niblett, Mirza Galib, David T. Limmer (2021), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0067565` | arXiv: `2107.06208` | URL: `https://doi.org/10.1063/5.0067565`
  - **Claim:** Early foundational paper showing that local NNPs succeed in translationally invariant bulk liquids because long-range forces cancel, but fail at liquid–vapor interfaces on properties (such as interfacial orientation/electrostatics and surface tension) governed by unbalanced long-range forces across broken translational symmetry. Abstract quote: *"We find that neural network potentials based on local representations of atomic environments are capable of describing some properties of liquid-vapor interfaces, but typically fail for properties that depend on unbalanced long-ranged interactions which build up in the presence of broken translation symmetry."*
  - **What was tested:** Local Behler–Parrinello-style NNPs versus long-range-augmented models on inhomogeneous liquid–vapor slab interfaces.
  - **Relevance to us:** Liquid/gas interface; aqueous droplets, air–water interfaces, and hydrophobic cavities in biomolecules where translational symmetry is broken.
  - **Proposed fix:** Range-separating the potential—training the NNP strictly on short-range forces while evaluating slowly varying long-range electrostatics/dispersion analytically.
  - **Citation status:** checked.

- **Dielectric Response of Short and Long Range Models of Nonuniform Liquids and Implications for Machine Learned Interatomic Potentials** — Atul C. Thakur, Harender S. Dhattarwal, Richard C. Remsing (2026), *arXiv*.
  - **Identifiers:** arXiv: `2610.04224` | URL: `https://arxiv.org/abs/2610.04224`
  - **Claim:** Demonstrates that a local `DeePMD` model (`DP-Bulk`) trained on bulk liquid water configurations—even when the reference data come from a full long-range `SPC/E` Ewald simulation—learns only an effective short-range Gaussian-truncated Hamiltonian because long-range forces cancel in the bulk; consequently, it fails to reproduce the longitudinal dielectric constant profile and polarization fluctuations of nonuniform/confined water slabs. Even static mean-field corrections (local molecular field theory) fail to restore the missing two-body polarization fluctuations.
  - **What was tested:** `DeePMD-kit` (`DP-Bulk`), short-range Gaussian-truncated water models, local molecular field (LMF) theory, and symmetry-preserving mean field (SPMF) theory against full long-range flexible `SPC/E` water in slab geometries.
  - **Relevance to us:** Liquid phase; dielectric screening in confined water, membrane/protein interfaces, and binding-pocket cavities.
  - **Proposed fix:** Coupling local MLIPs with fluctuating effective long-range electrostatic fields via linear-scaling symmetry-preserving mean field (`SPMF`) theory.
  - **Citation status:** checked.

- **A Universal Augmentation Framework for Long-Range Electrostatics in Machine Learning Interatomic Potentials** — Dongjin Kim, Xiaoyu Wang, Santiago Vargas, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01400` | arXiv: `2507.14302` | URL: `https://doi.org/10.1021/acs.jctc.5c01400`
  - **Claim:** Shows that purely short-range `MACE-OFF23(M)` suffers twice the MAE and RMSE on ambient organic liquid densities and $\Delta H_{\text{vap}}$ compared to an identically `SPICE`-trained model augmented with Latent Ewald Summation (`MACELES-OFF`), and lacks molecular dipole and Born effective charge (BEC) observability needed for liquid dielectric response and IR spectra. Abstract quote: *"MACELES-OFF is more accurate than its short-range counterpart (MACE-OFF) trained on the same data set, predicts dipoles and BECs reliably, and has better descriptions of bulk liquids."*
  - **What was tested:** `MACELES-OFF` versus `MACE-OFF23(M)` (plus `LES` coupled to `NequIP`, `CACE`, `Allegro`, and `CHGNet`) on bulk water, ambient organic molecular liquids (298 K, 1 atm), and polar dipeptides.
  - **Relevance to us:** Liquid phase; bulk water and organic molecular liquids.
  - **Proposed fix:** Plug-in Latent Ewald Summation (`LES`), which infers latent long-range charges and polarization directly from energy and force labels without requiring explicit charge/dipole supervision.
  - **Citation status:** checked.

- **Performance of Universal Machine-Learned Potentials with Explicit Long-Range Interactions in Biomolecular Simulations** — Viktor Zaverkin, Matheus Ferraz, Francesco Alesiani, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01828` | arXiv: `2508.10841` | URL: `https://doi.org/10.1021/acs.jctc.5c01828`
  - **Claim:** Mixed / cautionary counter-evidence on scaling and simple long-range tails: across equivariant MPNNs trained on `SPICE-v2`, increasing model size lowers static test-set errors *without* consistently improving condensed-phase MD observables in bulk liquid water or aqueous $\text{NaCl}$ solutions. Moreover, adding explicit pairwise long-range electrostatics and dispersion shows no systematic improvement in bulk water or $\text{NaCl}$ solution properties, which instead remain strongly sensitive to training-data composition imbalances. Abstract quote: *"While larger models improve accuracy on benchmark data sets, this trend does not consistently extend to properties obtained from simulations... Long-range electrostatics show no systematic impact across systems."*
  - **What was tested:** Equivariant message-passing potentials of varying capacity trained on `SPICE-v2` subsets with and without explicit long-range electrostatics/dispersion, tested on bulk liquid water, aqueous $\text{NaCl}$ solutions, alanine tripeptide, Trp-cage, and crambin.
  - **Relevance to us:** Liquid phase; bulk water, physiological salt ($\text{NaCl}$) solutions, and solvated peptides/proteins.
  - **Proposed fix:** Rebalancing condensed-phase/solvated representations in training datasets and adopting simulation-based rather than static-MAE benchmarks.
  - **Citation status:** checked.

## Electrolyte Solutions, Ion Solvation Errors, and Liquid Transport Bottlenecks

- **Can DFT-Trained Neural Network Potentials Reproduce Structure, Solvation, and Water-Exchange Properties in Aqueous Magnesium Solutions?** — Sebastian Falkner, Pablo Montero de Hijes, Christoph Dellago, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01270` | arXiv: `2606.20105` | URL: `https://doi.org/10.1021/acs.jctc.6c01270`
  - **Claim:** Mixed evidence (success on structure/kinetics; concrete failure on ion solvation thermodynamics). `MACE` potentials trained on periodic `revPBE-D3` and `revPBE0-D3` data accurately capture octahedral first-shell hydration, self-diffusion, $\text{Mg–Cl}$ ion pairing/activity derivatives, and dissociative water-exchange rates (within one order of magnitude of experiment), **but NNP-derived $\text{Mg}^{2+}$ solvation free energies significantly underestimate experimental values** because local NNP cutoffs miss long-range ionic Born solvation electrostatics.
  - **What was tested:** `MACE` NNPs trained on `revPBE-D3/zd` and `revPBE0-D3/zd` DFT data for aqueous $\text{MgCl}_2$ solutions against AIMD and experimental X-ray/neutron structure, diffusivity, osmotic activity derivatives, NMR water-exchange rates, and single-ion $\Delta G_{\text{solv}}$.
  - **Relevance to us:** Liquid phase; aqueous divalent $\text{Mg}^{2+}$ and $\text{Cl}^-$ solutions essential for kinase/polymerase catalysis and RNA folding.
  - **Proposed fix:** Highlights the necessity of explicit long-range electrostatic treatments to achieve quantitative ionic solvation free energies.
  - **Citation status:** checked.

- **MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry** — Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2602.19411` | URL: `https://arxiv.org/abs/2602.19411`
  - **Claim:** Demonstrates a severe charge-allocation failure in aqueous solution for local foundation models using global charge embeddings (`MACE-OMOL`, trained on 100M `OMol25` structures): when a neutral $\text{Cl}_2$ molecule solvated in water coexists in the simulation with two solvated $\text{Cl}^-$ anions separated beyond the $>6\text{ Å}$ message-passing cutoff, `MACE-OMOL` cannot localize the $-2$ total charge onto the chloride ions and **artificially dissociates** the covalent $\text{Cl}_2$ bond. Note also that external benchmarks (`Wang et al., 2026`; `Dick et al., 2026`) report that `OMol25`-trained models including `MACE-POLAR-1`, `MACE-OMOL`, and `UMA` still systematically overestimate organic liquid densities due to $\omega\text{B97M-V}$ reference overbinding.
  - **What was tested:** `MACE-POLAR-1` (M/L) versus local `MACE-OMOL` and `UMA-S-1P1` on solvated $\text{Cl}_2 / 2\,\text{Cl}^-$ clusters, aqueous $\text{Fe}^{3+}/\text{Fe}^{2+}$ redox pairs, temperature-dependent water density, and organic liquid densities.
  - **Relevance to us:** Liquid phase; solvated anions, halogen/redox species in water, bulk water, and organic solvents.
  - **Proposed fix:** `MACE-POLAR-1` introduces polarizable Gaussian spin-charge multipoles iterated with reciprocal-space Ewald/Coulomb potentials and global charge/spin equilibration via learnable Fukui functions, preventing artificial dissociation in solution.
  - **Citation status:** checked.

- **Prediction and Experimental Verification of Electrolyte Solvation Structure from an OMol25-Trained Interatomic Potential** — Nitesh Kumar, Jianwei Lai, Casey S. Mezerkor, et al. (2026), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.6c01037` | arXiv: `2603.20183` | URL: `https://doi.org/10.1021/acs.jpclett.6c01037`
  - **Claim:** Mixed evidence. Inorganic-materials-pretrained foundation models (`SevenNet-OMat` and `Orb-OMat`) fail to capture experimental liquid densities and nanoscale solvation structure across organic solvents and $\text{Na}^+$ electrolytes. By contrast, `UMA-OMol` (pretrained on `OMol25`) accurately reproduces synchrotron X-ray structure factors, contact-ion-pair trends, and relative density trends ($R^2 > 0.98$), **yet systematically overestimates absolute liquid densities by ~8.5%** across solvents and salt concentrations.
  - **What was tested:** `UMA-OMol`, `SevenNet-OMat`, and `Orb-OMat` in NPT MD across glyme and organic solvents (`DME`, `DEGDME`, etc.) and sodium salts ($\text{OTf}^-$, $\text{TFSI}^-$, $\text{PF}_6^-$) against experimental densitometry and Advanced Photon Source X-ray scattering.
  - **Relevance to us:** Liquid phase; polar organic solvents (ethers/glymes) and concentrated organic salt solutions (triflates, $\text{PF}_6^-$) widely used in organic synthesis.
  - **Proposed fix:** Pretraining on molecular/electrolyte cluster corpora (`OMol25`) rather than inorganic crystal databases (`OMat24`) resolves structural errors, though the ~8.5% density offset remains.
  - **Citation status:** checked.

- **Distilling Large-Scale Machine Learning Interatomic Potentials to Predict Long-Timescale Electrolyte Transport Properties** — Ishan Amin, Yue Jian, Nitesh Kumar, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2610.39513` | URL: `https://arxiv.org/abs/2610.39513`
  - **Claim:** Demonstrates that large foundation potentials (`UMA-S` on `OMol25`) are ~40$\times$ too slow to reach the $\ge 20\text{ ns}$ MD timescales required to statistically converge liquid transport properties (ionic conductivity, shear viscosity, and self-diffusivity), requiring months of GPU time per solution; moreover, distilled student potentials faithfully inherit the `UMA-OMol` teacher's mass-density bias alongside its solvation structure. Abstract quote: *"Recent large-scale pretrained machine learning interatomic potentials (MLIPs) approach density-functional-theory accuracy, but remain too slow to access the necessary timescales to converge transport properties."*
  - **What was tested:** `UMA-S` (`OMol25` teacher) distilled into system-specific `PaiNN` (`FeNNol`) student potentials across 16 $\text{Na}^+$ and $\text{Li}^+$ organic liquid electrolytes over 20 ns trajectories against experimental diffusivity, conductivity, and viscosity, and classical force fields.
  - **Relevance to us:** Liquid phase; organic salt solutions and transport properties (viscosity and diffusivity).
  - **Proposed fix:** Noise-augmented knowledge distillation of `UMA-S` into lightweight `PaiNN` student models (~40$\times$ speedup, 20 ns in days without new DFT calculations).
  - **Citation status:** checked.

- **Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations** — Peter Eastman, Evan Pretti, Thomas E. Markland (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00130` | arXiv: `2601.16331` | URL: `https://doi.org/10.1021/acs.jctc.6c00130`
  - **Claim:** Benchmarks 15 pretrained molecular MLIPs on solvated stability and periodic water boxes (2,661 and 12,255 atoms), revealing severe condensed-phase throughput limitations for top-accuracy `OMol25` models (`Orb-v3-omol` and `UMA-m-1.1` achieve only $2.06$ and $0.16\text{ MD steps/s}$—about $0.18$ and $0.014\text{ ns/day}$ at a 1 fs timestep—on 2,661 water atoms) while finding no accuracy benefit on molecular test sets from explicit Coulomb terms.
  - **What was tested:** 15 pretrained MLIPs (including `UMA-s-1.1`, `UMA-m-1.1`, `Orb-v3-omol`, `Egret-1`, `FeNNix-Bio1`, `MACE-OFF`, `AIMNet2`, `Nutmeg`, etc.) on `SPICE` test subsets, 400 K solvated-molecule stability screens, and 2,661- and 12,255-atom liquid water boxes.
  - **Relevance to us:** Liquid phase; explicit water boxes and solvated organic molecules.
  - **Proposed fix:** Provides Pareto-frontier selection guidelines balancing accuracy, memory footprint, and water-box MD throughput.
  - **Citation status:** checked.

- **Overcoming Sampling Limitations Using Machine-Learned Interatomic Potentials: The Case of Water-in-Salt Electrolytes** — Luca Brugnoli, Mathieu Salanne, A. Marco Saitta, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00579` | arXiv: `2603.22099` | URL: `https://doi.org/10.1021/acs.jctc.6c00579`
  - **Claim:** Evaluates `MACE` potentials on ultra-concentrated $21\,\text{m}$ aqueous $\text{LiTFSI}$ solutions, showing two distinct failure modes: (1) models trained from scratch on short AIMD trajectories lack repulsive coverage of rare close $\text{Li}^+\text{–Li}^+$ contacts (whereas out-of-the-box foundation models lack quantitative accuracy without fine-tuning), and (2) adding empirical dispersion corrections to `r2SCAN` reference labels can *degrade* condensed-phase liquid electrolyte structure. Abstract quote: *"Finally, we show that depending on the reference exchange-correlation functional, empirical dispersion correction schemes can be detrimental."*
  - **What was tested:** Out-of-the-box `MACE` foundation models, fine-tuned `MACE` models, and from-scratch `r2SCAN` (with/without dispersion) `MACE` models on $21\,\text{m}$ aqueous $\text{LiTFSI}$ against AIMD and experimental structure factors.
  - **Relevance to us:** Liquid phase; highly concentrated aqueous organic-anion ($\text{TFSI}^-$) salt solutions.
  - **Proposed fix:** Fine-tuning a pretrained `MACE` foundation model on dispersion-uncorrupted `r2SCAN` condensed-phase configurations (preserving short-range cation–cation repulsion from pretraining).
  - **Citation status:** checked.

## Hydration/Solvation Free Energies ($\Delta G_{\text{solv}}$), Solution Repeatability, and Counter-Evidence

- **Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23** — Sara Tkaczyk, Thierry Langer, Marcus Wieder, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01774` | URL: `https://doi.org/10.1021/acs.jctc.5c01774`
  - **Claim:** Demonstrates how condensed-phase solvent flaws corrupt solution free energies: in pure-NNP alchemical relative hydration free energy calculations of aqueous tautomer pairs across five independent repeats, `ANI-2x` suffers large run-to-run variance and **predicts the wrong dominant tautomer** (`tp-1516` across all 5 repeats and `tp-558` in 1 repeat) because sluggish, heterogeneous `ANI-2x` water dynamics trap solute $\text{C–C–O–H}$ torsions in artificial metastable states. By contrast, `MACE-OFF23(S)` yields converged repeats and recovers the correct tautomer preference for every pair. Abstract quote: *"Our analysis traced this inconsistency to slow water dynamics and the overstabilization of artificial metastable states of the solute under ANI-2x, causing difficulties in converging sampling."*
  - **What was tested:** `ANI-2x` and `MACE-OFF23(S)` using single-coordinate dual-topology energy-mixing alchemical MD on organic tautomer pairs in explicit NNP water (5 independent replicas per pair) against experimental aqueous tautomer preferences.
  - **Relevance to us:** Liquid phase; tautomer equilibria and relative solvation free energies of drug-like organic molecules in explicit water.
  - **Proposed fix:** Switching from `ANI-2x` to `MACE-OFF23(S)` (and pre-screening NNP bulk solvent dynamics before running free-energy calculations).
  - **Citation status:** checked.

- **Architecture-Independent Absolute Solvation Free Energy Calculations with Neural Network Potentials** — Anna Katharina Picha, Sara Tkaczyk, Thierry Langer, et al. (2025), *The Journal of Physical Chemistry Letters*.
  - **Identifiers:** DOI: `10.1021/acs.jpclett.5c02980` | URL: `https://doi.org/10.1021/acs.jpclett.5c02980`
  - **Claim:** Addresses the end-point catastrophe when decoupling solutes inside non-pairwise many-body NNPs (where standard Lennard-Jones soft-core scaling is unavailable) and evaluates pure-NNP absolute solvation free energies with `MACE-OFF23(S/M)`, validating thermodynamic cycle closure while noting in companion analyses that unoptimized gas-phase-trained `MACE-OFF23` still exhibits notable deviations against experimental condensed-phase solvation thermodynamics.
  - **What was tested:** Neighbor-list distance-scaling decoupling applied to fully NNP-described solute + explicit solvent boxes using `MACE-OFF23(S)` and `MACE-OFF23(M)`.
  - **Relevance to us:** Liquid phase; absolute solvation free energies of organic molecules in explicit solvent.
  - **Proposed fix:** Architecture-agnostic neighbor-list manipulation that smoothly shifts solute–solvent pair distances toward the NNP cutoff radius as an exact analog of soft-core potentials.
  - **Citation status:** checked.

- **Computing Solvation Free Energies of Small Molecules with Experimental Accuracy** — J. Harry Moore, Daniel J. Cole, Gábor Csányi (2026), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.5c10940` | arXiv: `2405.18171` | URL: `https://doi.org/10.1021/jacs.5c10940`
  - **Claim:** **Counter-evidence** to the suspected 1.5–4 kcal/mol solvation free energy ceiling for neutral molecules: using an alchemically modified 6 Å `MACE-OFF24-SC` potential and replica-exchange / non-equilibrium switching, rigorous all-MLP condensed-phase simulations achieve experimental ("subchemical", $<1\text{ kcal/mol}$) accuracy for both aqueous hydration free energies (`FreeSolv`) and 1-octanol solvation free energies.
  - **What was tested:** `MACE-OFF24-SC` ($L_{\max}=1$, 6 Å layerwise cutoff, trained on neutral `SPICE2`) versus `GAFF` and classical force fields on `FreeSolv` hydration free energies, 1-octanol solvation free energies, and ChEMBL drug-like compounds against experiment.
  - **Relevance to us:** Liquid phase; water and 1-octanol solvation free energies (the direct thermodynamic components of $\log P$) for neutral drug-like molecules.
  - **Proposed fix:** Combining 6 Å `MACE-OFF24` receptive fields with soft-core alchemical MACE (`MACE-OFF24-SC`), replica-exchange sampling, and non-equilibrium MM-to-MLP end-state switching.
  - **Citation status:** checked.

- **Computing hydration free energies and crystalline solubility of drug-like molecules with MACE** — J. Harry Moore, Paul Mortenson, Davide Branduardi, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2611.33408` | URL: `https://arxiv.org/abs/2611.33408`
  - **Claim:** **Counter-evidence** (after targeted intermolecular data augmentation). Shows that augmenting organic `MACE` with targeted solvated-cluster DFT data yields $\lambda$-`MACE`, which achieves experimental accuracy for hydration free energies across 70 medicinally relevant `FreeSolv` compounds and, combined with crystal sublimation free energies, accurately predicts intrinsic aqueous solubility of 10 crystalline drug-like compounds. Abstract quote: *"We introduce $\lambda$-MACE, a potential optimised for condensed-phase free energy calculations, which enables hydration free energy calculations at experimental accuracy on an evaluation set of 70 compounds from the FreeSolv database selected for their relevance to medicinal chemistry."*
  - **What was tested:** $\lambda$-`MACE` on 70 drug-like neutral `FreeSolv` compounds (hydration leg) and 10 organic crystal solubility targets (hydration + sublimation thermodynamic cycle) against experiment.
  - **Relevance to us:** Liquid, gas, and solid phases; aqueous hydration free energies and intrinsic crystalline drug solubility for pharmaceutical formulation.
  - **Proposed fix:** Generating additional solvated-cluster DFT data to refine intermolecular interactions and optimizing $\lambda$-`MACE` specifically for alchemical condensed-phase free energies.
  - **Citation status:** checked.

- **Accurate Hydration Free Energy Calculations for Diverse Organic Molecules With a Machine Learning Force Field** — Xiaowei Xie, John L. Weber, Mats Svensson, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c02019` | ChemRxiv: `10.26434/chemrxiv-2025-p7r0r-v2` | URL: `https://doi.org/10.1021/acs.jctc.5c02019`
  - **Claim:** **Counter-evidence** showing that an MLFF with iterative long-range partial charges (`Organic_MPNICE`), when paired with enhanced solute-tempering sampling, achieves sub-kcal/mol average hydration free energy errors across 59 diverse organic molecules, outperforming both classical FEP force fields and DFT implicit-solvation models. Abstract quote: *"Combining a broadly trained ML force field, Organic_MPNICE, with sufficient statistical and conformational sampling empowered by the solute-tempering technique, affords sub-kcal/mol average errors in HFE predictions relative to experimental estimates."*
  - **What was tested:** `Organic_MPNICE` (`MPNICE` architecture with iterative long-range charges) with replica-exchange solute tempering on 59 diverse neutral organic molecules from `FreeSolv` against experiment, classical force fields, and DFT continuum solvation.
  - **Relevance to us:** Liquid phase; explicit-water hydration free energies of diverse drug-like organic molecules.
  - **Proposed fix:** Pairing long-range charge-aware `MPNICE` potentials with solute-tempering enhanced conformational sampling.
  - **Citation status:** checked.

- **A Foundation Model for Accurate Atomistic Simulations in Drug Design** — Thomas Plé, Olivier Adjoua, Anouar Benali, et al. (2025), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-f1hgn-v4` | ChemRxiv: `chemrxiv-2025-f1hgn` | URL: `https://doi.org/10.26434/chemrxiv-2025-f1hgn-v4`
  - **Claim:** Mixed evidence (strong counter-evidence on `FreeSolv` and water properties; explicit architectural warning on non-local charge size-consistency). Hybrid physics-enhanced `FeNNix-Bio1` reproduces temperature-dependent liquid water properties (outperforming `MACE-OFF`) and achieves an MAE of $0.7\text{ kcal/mol}$ across $>600$ `FreeSolv` hydration free energies. However, the authors explicitly warn that non-local total-charge encodings are not strictly size-consistent and introduce formal complexities into alchemical free energy calculations for all global-charge MLIPs.
  - **What was tested:** `FeNNix-Bio1` (trained on synthetic QM data, evaluated with nuclear quantum effects) vs `MACE-OFF`, `ANI-2x`, and polarizable force fields on bulk liquid water, solvated ions, $>600$ `FreeSolv` small molecules, and 30 protein–ligand binding targets.
  - **Relevance to us:** Liquid phase; bulk water, aqueous ions, small-molecule hydration free energies, and solvated protein–ligand complexes.
  - **Proposed fix:** Hybrid `FeNNix` functional form combining equivariant local embeddings with physically motivated long-range electrostatics/dispersion and nuclear quantum effects.
  - **Citation status:** checked.

- **PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale** — Sebastian Dick, Peter Skopp, Alexander G. Donchev, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2612.04288` | URL: `https://arxiv.org/abs/2612.04288`
  - **Claim:** **Counter-evidence** on condensed-phase accuracy paired with a diagnosis of why DFT-trained MLIPs fail: $\omega\text{B97M-V/def2-TZVPPD}$ (the workhorse DFT reference of modern MLIPs) systematically overbinds large host–guest complexes (MAE $3.66\text{ kcal/mol}$ vs coupled cluster), and five external MLIPs show wider residual errors on 61 organic liquid densities. By training instead on local coupled-cluster dimers, `MP2 + MBD` many-body dispersion, explicit self-consistent Drude polarization, and `DES-XFF` droplet forces, `PENNe` accurately reproduces water density and $\Delta H_{\text{vap}}$, 61 organic liquid densities, and hydration free energies of **both neutral and charged** molecules—though the authors note `PENNe` is still too slow for routine microsecond biomolecular sampling.
  - **What was tested:** `PENNe` and `PENNe-nonpol` versus $\omega\text{B97M-V}$, `MP2`, `SO3LR Tauri-M`, and external MLIPs across 129 charged/polar host–guest complexes, 16 protein–ligand cutout sets, liquid water, 61 organic liquids, neutral (`FreeSolv`) and ionic hydration free energies, and unbiased `CLN025` miniprotein folding.
  - **Relevance to us:** Liquid phase; water, 61 organic solvents, neutral and ionic drug-like hydration free energies, and solvated peptide folding.
  - **Proposed fix:** Multi-level QM decomposition (`PNO-LCCSD(T*)-F12b` two-body + `MP2/MBD` non-additive many-body dispersion + explicit Drude polarization + uniform-density long-range dispersion tail correction beyond 9–11 Å).
  - **Citation status:** checked.

- **Bridging quantum mechanics to liquid properties via a universal organic force field** — Tianze Zheng, Xingyuan Xu, Zhi Wang, et al. (2026), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-026-73566-3` | arXiv: `2508.08575` | URL: `https://doi.org/10.1038/s41467-026-73566-3`
  - **Claim:** **Counter-evidence / architectural alternative**: demonstrates that black-box MLIPs struggle to simultaneously achieve speed and zero-shot macroscopic liquid accuracy, whereas using a graph neural network to parameterize an explicit polarizable analytical force field (`ByteFF-Pol`) trained solely on QM data outperforms existing classical and ML force fields across densities, $\Delta H_{\text{vap}}$, viscosities, and ionic conductivities of diverse organic liquids and electrolytes.
  - **What was tested:** `ByteFF-Pol` versus classical and machine-learning force fields on thermodynamic and transport properties of small-molecule organic liquids and electrolytes.
  - **Relevance to us:** Liquid phase; organic solvents and salt/electrolyte solutions.
  - **Proposed fix:** Replacing unconstrained neural PES readouts with GNN-predicted parameters feeding physically motivated polarizable force-field functional forms (`ByteFF-Pol`; a similar hybrid conclusion was reached earlier for pure organic liquids by Moritz Thürlemann and Sereina Riniker in `ANA2B`, *Chemical Science* 2023, DOI: `10.1039/d3sc04317g`, `arXiv:2308.08984`).
  - **Citation status:** checked.

## Implicit-Solvent NNPs and Implicit-vs.-Explicit Double Counting

- **Can Machine Learning Predict Solvation Effects on Energies and Geometries of Highly Charged Molecules?** — Dario Baum, Lucas Visscher, Amber Pausch (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00804` | URL: `https://doi.org/10.1021/acs.jctc.6c00804`
  - **Claim:** Identifies three concrete limitations of continuum-trained GNN implicit-solvation potentials across charge states $-5$ to $+5$: (1) architectures without explicit total-charge conditioning fail across charge states, (2) neutral and singly charged drug-like solutes have larger relative errors than highly charged ions because their $\Delta G_{\text{solv}}$ depends on subtle conformational/structural effects rather than dominant monopole electrostatics, and (3) continuum-trained ML models miss explicit solute–solvent hydrogen bonds and ion pairing, and **must not be added unmodified to explicit-solvent MD because doing so double-counts solute–solvent interactions**. Text quote: *"It should not be added without modification to explicit-solvent simulations, where solvent–solute interactions are already represented explicitly and such a correction would generally lead to double counting."*
  - **What was tested:** Charge-aware vs charge-blind GNN implicit solvation models trained on `COSMO-RS` solvation energies and forces in water, acetonitrile, and cyclohexane across molecular charges from $-5$ to $+5$.
  - **Relevance to us:** Liquid phase (continuum water, acetonitrile, cyclohexane); neutral, singly ionized, and multiply charged organic molecules.
  - **Proposed fix:** Explicit molecular charge injection into GNN implicit-solvent architectures for continuum conformational sampling, while restricting use strictly to implicit-solvent workflows.
  - **Citation status:** checked.

- **Solvating machine-learning interatomic potentials for solution-phase chemistry** — Anton Z. Ni, Joonho Lee (2026), *arXiv*.
  - **Identifiers:** arXiv: `2610.17226` | URL: `https://arxiv.org/abs/2610.17226`
  - **Claim:** Highlights that standard gas-phase foundation MLIPs (such as `UMA`) omit solvent reaction fields needed for solution-phase reaction mechanisms (e.g., $\text{S}_\text{N}\text{Ar}$ barriers) and peptide conformational equilibria. Introduces `AnySolv` (an additive `UMA`-derived implicit-solvation correction trained on 1.4M `DFT-SMD` calculations in 36 solvents, generalizing to 179 solvents within $2\text{–}4\text{ meV}$ MAE of `DFT-SMD`), while noting that continuum ML corrections inherit `DFT-SMD` errors and cannot capture explicit solute–solvent hydrogen bonding.
  - **What was tested:** Gas-phase MLIPs (`UMA`) with and without `AnySolv` across 179 solvents (including water, DMSO, MeCN, DCM, THF, methanol, 1-octanol), 120 nucleophilic aromatic substitution ($\text{S}_\text{N}\text{Ar}$) reactions in six phases, and alanine dipeptide MD against `DFT-SMD` and experimental $\Delta G_{\text{solv}}$.
  - **Relevance to us:** Liquid phase; solution-phase medicinal-chemistry reactivity ($\text{S}_\text{N}\text{Ar}$), multi-solvent transferability (179 solvents), and peptide conformations.
  - **Proposed fix:** Additive continuous-descriptor implicit solvation potential (`AnySolv`) layered onto gas-phase MLIPs without retraining the base potential.
  - **Citation status:** checked.

## Static Test MAE vs. Liquid Simulation Stability

- **Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations** — Xiang Fu, Zhenghao Wu, Wujie Wang, et al. (2023), *Transactions on Machine Learning Research*.
  - **Identifiers:** arXiv: `2210.07237` | URL: `https://arxiv.org/abs/2210.07237`
  - **Claim:** Early benchmark demonstrating that low static force MAE on liquid water configurations fails to guarantee stable or structurally accurate bulk liquid water MD: when trained on 10,000 64-water configurations and tested on 512-molecule periodic water boxes, models with $4.2\text{–}9.7\text{ meV/Å}$ force MAE (`GemNet-dT`, `GemNet-T`, `DimeNet`, `PaiNN`, `DeepPot-SE`) collapse within $16\text{–}50\text{ ps}$ (out of 150 ps), whereas `SphereNet` survives 150 ps despite an $18.4\text{ meV/Å}$ force MAE yet severely distorts water structure ($g_{\text{OO}}(r)$ MAE $0.93$ vs $0.10$ for `NequIP`). Abstract quote: *"We benchmark a collection of state-of-the-art (SOTA) ML FF models and illustrate, in particular, how the commonly benchmarked force accuracy is not well aligned with relevant simulation metrics."*
  - **What was tested:** `DeepPot-SE`, `SchNet`, `DimeNet`, `PaiNN`, `SphereNet`, `ForceNet`, `GemNet-T`, `GemNet-dT`, and `NequIP` on 64- and 512-molecule flexible SPC/E liquid water boxes (stability survival time, $g_{\text{OO}}/g_{\text{HH}}$ RDFs, and diffusivity).
  - **Relevance to us:** Liquid phase; bulk liquid water MD stability, structure, and diffusivity.
  - **Proposed fix:** Recommends equivariant many-body architectures (`NequIP`) and direct benchmarking on long-horizon MD stability, RDFs, and diffusivity rather than static force MAE.
  - **Citation status:** checked.

## Not found

- **Artificial cosolvent demixing and preferential-solvation bias around drugs in binary pharmaceutical assay media (water/DMSO, water/MeCN, water/MeOH):** Aside from binary organic carbonate battery solvents (`EC/EMC` in Magdău et al. 2023, Niblett et al. 2025, and Svahn et al. 2026) and pure ethanol boiling off in `MACE-MP-0` ethanol–water tests (Batatia et al. 2025), we found **no published benchmarks** testing whether organic/biomolecular foundation NNPs (`MACE-OFF23/24`, `AIMNet2`, `SO3LR`, `UMA-OMol`, `FeNNix-Bio1`, `GRACE-OFF`) exhibit unphysical micro-phase separation, erroneous excess enthalpies of mixing ($\Delta H_{\text{mix}}$), skewed Kirkwood–Buff integrals, or preferential DMSO/MeCN aggregation around drug solutes in binary aqueous–organic assay mixtures.
- **End-to-end pH-dependent $\log D$ partition benchmarks for ionizable drugs:** While 2026 brought sub-kcal/mol NNP benchmarks for *neutral* water and 1-octanol solvation free energies (Moore, Cole, & Csányi 2026) and first demonstrations of single-ion aqueous $\Delta G_{\text{hyd}}$ (`PENNe` 2026; Falkner et al. 2026), we found **no studies** benchmarking full pH-dependent water–octanol distribution coefficients ($\log D_{7.4}$) where NNP protomer/tautomer $\text{p}K_a$ errors and ionized-species transfer free-energy errors compound.
- **Quantitative empirical benchmarks of implicit-in-explicit double counting:** Although Baum, Visscher, and Pausch (2026) explicitly warn against combining continuum-trained ML solvation potentials with explicit water due to double counting, we found **no empirical benchmark** quantifying the magnitude of over-polarization or free-energy corruption when an SMD/CPCM-trained NNP is inadvertently simulated inside an explicit solvent box.

```json
[
  {
    "title": "Transferable Neural Network Potentials and Condensed Phase Properties",
    "authors": [
      "Anna Katharina Picha",
      "Marcus Wieder",
      "Stefan Boresch"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c01355",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c01355",
    "kind": "journal",
    "failure_modes": [
      "bulk liquid density and vaporization enthalpy errors",
      "overstructured liquid water and sluggish solvent dynamics"
    ],
    "claim": "ANI-2x and MACE-OFF23(S/M) fail to accurately reproduce condensed-phase thermodynamic, structural, and transport properties across water and five pure organic liquids when deployed zero-shot.",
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
      "short-range cutoff water density overestimation",
      "condensed-phase organic liquid density drift"
    ],
    "claim": "MACE-OFF23(M) with a 5 Å layerwise cutoff overestimates liquid water density by roughly 20%, whereas increasing the layerwise cutoff to 6 Å and adding SPICE v2 solvated clusters in MACE-OFF24(M) brings room-temperature water density within 2% of experiment.",
    "evidence": "mixed",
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
      "systematic 5-15% density overestimation in MACE-OFF23/24",
      "temperature-dependent water density slope error"
    ],
    "claim": "MACE-OFF models including MACE-OFF24(M) systematically overestimate liquid densities by 5–15% with an overly steep temperature dependence, whereas two-layer GRACE-OFF models trained on the same SPICE v2.0 dataset accurately reproduce water and organic liquid properties.",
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
    "doi": null,
    "arxiv": "2611.06109",
    "url": "https://arxiv.org/abs/2611.06109",
    "kind": "preprint",
    "failure_modes": [
      "missing three-body Axilrod-Teller-Muto dispersion overbinding",
      "inherited basis-set superposition error in organic liquids",
      "organic liquid density overestimation and diffusivity suppression"
    ],
    "claim": "Adding sub-meV/atom counterpoise BSSE and D4 Axilrod-Teller-Muto three-body dispersion corrections to an ωB97M-V/def2-TZVPD MACELES-OFF potential shifts mean predicted densities of 39 organic liquids by -11.93%, vaporization enthalpies by -18.32%, and self-diffusivities by +230.36%.",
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
      "intramolecular-vs-intermolecular force-scale masking",
      "liquid density drift and bubble cavitation instabilities"
    ],
    "claim": "Standard total-force loss functions fit stiff intramolecular covalent interactions while leaving large relative errors in weak intermolecular forces and virials, causing poor liquid densities and bubble instabilities in binary organic solvents unless volume-scan and virial data are included.",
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
      "Janosh Riebesell"
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0297006",
    "arxiv": "2401.00096",
    "url": "https://doi.org/10.1063/5.0297006",
    "kind": "journal",
    "failure_modes": [
      "inherited PBE water overstructuring and vibrational red-shift",
      "pure organic solvent boiling-off at ambient conditions"
    ],
    "claim": "While MACE-MP-0 runs stable aqueous dynamics, it inherits PBE overstructuring in liquid water and causes pure liquid ethanol to boil off into vapor at ambient conditions in ethanol–water mixture benchmarks.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Transferability of Data Sets between Machine-Learned Interatomic Potential Algorithms",
    "authors": [
      "Samuel P. Niblett",
      "Panagiotis Kourtis",
      "Ioan-Bogdan Magdău",
      "Clare P. Grey",
      "Gábor Csányi"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00272",
    "arxiv": "2409.05590",
    "url": "https://doi.org/10.1021/acs.jctc.5c00272",
    "kind": "journal",
    "failure_modes": [
      "rapid evaporation of organic liquids in dispersionless foundation models",
      "severe liquid density underestimation with post-hoc D3"
    ],
    "claim": "Zero-shot MACE-MP-0 trajectories of organic carbonate liquids evaporate rapidly, and even adding Grimme D3 dispersion yields a severely underestimated liquid density of roughly 0.72 g/cm³ without system-specific fine-tuning.",
    "evidence": "failure",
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
    "doi": null,
    "arxiv": "2611.06237",
    "url": "https://arxiv.org/abs/2611.06237",
    "kind": "preprint",
    "failure_modes": [
      "residual organic liquid density errors relative to empirical force fields",
      "opposing DFT reference biases on liquid water structure and density"
    ],
    "claim": "SO3LR Tauri recovers water and 15 organic solvent densities to a 6.3% mean relative error—still more than double classical OPLS4 (2.4%)—while noting opposing PBE0 and ωB97M-V water density biases and open challenges in static and dynamic liquid accuracy.",
    "evidence": "mixed",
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
      "vacuum-cluster-to-bulk liquid transfer failure",
      "spurious long-range radial distribution structuring in bulk water"
    ],
    "claim": "Despite strong conformational accuracy on SPICE 2 molecules, Nutmeg-small performs poorly on bulk periodic water—shifting all oxygen–oxygen RDF peaks outward with artificial structure out to 1 nm—leading the authors to advise against using Nutmeg for bulk liquids.",
    "evidence": "failure",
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
      "vacuum-cluster boundary truncation and coordination mismatch",
      "high seed variance and bias in cluster-trained liquid density and diffusivity"
    ],
    "claim": "MACE potentials trained on vacuum molecular clusters rather than periodic liquid boxes suffer from truncated solvent environments and unrepresentative coordination densities that bias bulk organic liquid densities and diffusivities and inflate regression-seed variance.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Predicting properties of periodic systems from cluster data: A case study of liquid water",
    "authors": [
      "Viktor Zaverkin",
      "David Holzmüller",
      "Robin Schuldt",
      "Johannes Kästner"
    ],
    "year": 2022,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0078983",
    "arxiv": "2312.01414",
    "url": "https://doi.org/10.1063/5.0078983",
    "kind": "journal",
    "failure_modes": [
      "vacuum-cluster-to-bulk liquid transferability"
    ],
    "claim": "Local Gaussian-moment neural network potentials trained on sufficiently large vacuum water clusters can reproduce bulk periodic liquid water structure, diffusivity, and density in reasonable agreement with periodic-trained models.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "When do short-range atomistic machine-learning models fall short?",
    "authors": [
      "Shuwen Yue",
      "Maria Carolina Muniz",
      "Marcos F. Calegari Andrade",
      "Linfeng Zhang",
      "Roberto Car",
      "Athanassios Z. Panagiotopoulos"
    ],
    "year": 2021,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0031215",
    "arxiv": null,
    "url": "https://doi.org/10.1063/5.0031215",
    "kind": "journal",
    "failure_modes": [
      "short-range cutoff failure in water vapor and clusters",
      "vapor-liquid equilibrium error from missing long-range electrostatics"
    ],
    "claim": "Benchmarking short-range DeePMD against exact flexible SPC/E water shows that while local descriptors suffice in homogeneous bulk liquid water, they fall short on cluster energetics and vapor-phase / phase-coexistence properties.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Learning intermolecular forces at liquid–vapor interfaces",
    "authors": [
      "Samuel P. Niblett",
      "Mirza Galib",
      "David T. Limmer"
    ],
    "year": 2021,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0067565",
    "arxiv": "2107.06208",
    "url": "https://doi.org/10.1063/5.0067565",
    "kind": "journal",
    "failure_modes": [
      "interfacial long-range force imbalance at liquid-vapor boundaries"
    ],
    "claim": "Local neural network potentials capture bulk liquid properties where long-range forces cancel by symmetry, but fail at liquid–vapor interfaces on observables governed by unbalanced long-range interactions.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Dielectric Response of Short and Long Range Models of Nonuniform Liquids and Implications for Machine Learned Interatomic Potentials",
    "authors": [
      "Atul C. Thakur",
      "Harender S. Dhattarwal",
      "Richard C. Remsing"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.04224",
    "url": "https://arxiv.org/abs/2610.04224",
    "kind": "preprint",
    "failure_modes": [
      "nonuniform liquid dielectric screening breakdown in bulk-trained local MLIPs",
      "missing two-body polarization fluctuations in static mean-field corrections"
    ],
    "claim": "A local DeePMD model trained on bulk liquid water configurations fails to capture longitudinal dielectric screening and polarization fluctuations in nonuniform water slabs, behaving like a truncated short-range model unless coupled to fluctuating long-range fields.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A Universal Augmentation Framework for Long-Range Electrostatics in Machine Learning Interatomic Potentials",
    "authors": [
      "Dongjin Kim",
      "Xiaoyu Wang",
      "Santiago Vargas",
      "Peichen Zhong",
      "Daniel S. King",
      "Theo Jaffrelot Inizan",
      "Bingqing Cheng"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01400",
    "arxiv": "2507.14302",
    "url": "https://doi.org/10.1021/acs.jctc.5c01400",
    "kind": "journal",
    "failure_modes": [
      "short-range organic liquid density and vaporization enthalpy errors",
      "missing dipoles and Born effective charges in local MLIPs"
    ],
    "claim": "Short-range MACE-OFF23(M) exhibits roughly double the organic liquid density error of Latent Ewald Summation-augmented MACELES-OFF trained on the same SPICE data and cannot predict dipoles or Born effective charges.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Performance of Universal Machine-Learned Potentials with Explicit Long-Range Interactions in Biomolecular Simulations",
    "authors": [
      "Viktor Zaverkin",
      "Matheus Ferraz",
      "Francesco Alesiani",
      "Mathias Niepert"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01828",
    "arxiv": "2508.10841",
    "url": "https://doi.org/10.1021/acs.jctc.5c01828",
    "kind": "journal",
    "failure_modes": [
      "disconnect between model-size MAE gains and bulk water/NaCl MD properties",
      "dataset composition sensitivity in condensed-phase simulations"
    ],
    "claim": "Across equivariant potentials trained on SPICE-v2, neither scaling up model parameters nor adding explicit pairwise long-range electrostatics and dispersion consistently improves simulated properties of bulk liquid water or aqueous NaCl solutions.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Can DFT-Trained Neural Network Potentials Reproduce Structure, Solvation, and Water-Exchange Properties in Aqueous Magnesium Solutions?",
    "authors": [
      "Sebastian Falkner",
      "Pablo Montero de Hijes",
      "Christoph Dellago",
      "Nadine Schwierz"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01270",
    "arxiv": "2606.20105",
    "url": "https://doi.org/10.1021/acs.jctc.6c01270",
    "kind": "journal",
    "failure_modes": [
      "single-ion solvation free energy underestimation in local NNPs"
    ],
    "claim": "DFT-trained MACE potentials for aqueous MgCl2 accurately reproduce Mg2+ hydration structure, diffusivity, ion pairing, and water-exchange kinetics, but significantly underestimate experimental ion solvation free energies due to missing explicit long-range electrostatics.",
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
    "doi": null,
    "arxiv": "2602.19411",
    "url": "https://arxiv.org/abs/2602.19411",
    "kind": "preprint",
    "failure_modes": [
      "artificial dissociation of solvated molecules in global-charge-embedded local MLIPs"
    ],
    "claim": "Local OMol25-trained MACE-OMOL with global charge embedding artificially dissociates a solvated Cl2 molecule when distant solvated Cl- anions lie beyond the message-passing cutoff, a failure resolved by polarizable multipole and Fukui equilibration in MACE-POLAR-1.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Prediction and Experimental Verification of Electrolyte Solvation Structure from an OMol25-Trained Interatomic Potential",
    "authors": [
      "Nitesh Kumar",
      "Jianwei Lai",
      "Casey S. Mezerkor",
      "Jiaqi Wang",
      "Kamila M. Wiaderek",
      "J. David Bazak",
      "Samuel M. Blau",
      "Ethan J. Crumlin"
    ],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.6c01037",
    "arxiv": "2603.20183",
    "url": "https://doi.org/10.1021/acs.jpclett.6c01037",
    "kind": "journal",
    "failure_modes": [
      "inorganic materials-pretrained MLIP failure on organic electrolyte densities",
      "systematic ~8.5% liquid density overestimation in UMA-OMol"
    ],
    "claim": "Materials-pretrained SevenNet-OMat and Orb-OMat fail on organic sodium-electrolyte densities and solvation structures, whereas OMol25-trained UMA-OMol matches experimental X-ray structure factors and density trends (R² > 0.98) while systematically overestimating absolute densities by ~8.5%.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Distilling Large-Scale Machine Learning Interatomic Potentials to Predict Long-Timescale Electrolyte Transport Properties",
    "authors": [
      "Ishan Amin",
      "Yue Jian",
      "Nitesh Kumar",
      "Christine Zhang",
      "Jianwei Lai",
      "Casey S. Mezerkor",
      "Aaron M. Melemed",
      "Jonathan R. Thurston",
      "Neil P. Dasgupta",
      "J. David Bazak",
      "Ethan J. Crumlin",
      "Samuel Blau",
      "Aditi S. Krishnapriyan"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.39513",
    "url": "https://arxiv.org/abs/2610.39513",
    "kind": "preprint",
    "failure_modes": [
      "throughput starvation for converging liquid viscosity and ionic conductivity",
      "inherited teacher liquid density bias"
    ],
    "claim": "Large foundation potentials such as UMA-S on OMol25 are ~40x too slow to reach the 20 ns timescales required to converge liquid electrolyte viscosity, diffusivity, and ionic conductivity without knowledge distillation into smaller student potentials.",
    "evidence": "mixed",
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
      "severe throughput bottleneck in explicit water box simulations"
    ],
    "claim": "Benchmarking 15 pretrained MLIPs shows that top-accuracy OMol25 models achieve only ~0.014–0.18 ns/day on 2,661-atom water boxes and that explicit Coulomb terms confer no systematic accuracy advantage on the tested molecular benchmarks.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Overcoming Sampling Limitations Using Machine-Learned Interatomic Potentials: The Case of Water-in-Salt Electrolytes",
    "authors": [
      "Luca Brugnoli",
      "Mathieu Salanne",
      "A. Marco Saitta",
      "Alessandra Serva",
      "Arthur France-Lanord"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00579",
    "arxiv": "2603.22099",
    "url": "https://doi.org/10.1021/acs.jctc.6c00579",
    "kind": "journal",
    "failure_modes": [
      "detrimental empirical dispersion artifacts in concentrated aqueous electrolytes",
      "missing short-range cation-cation repulsion in from-scratch liquid MLIPs"
    ],
    "claim": "In 21 m LiTFSI water-in-salt electrolytes, zero-shot MACE foundation models require fine-tuning, from-scratch models under-sample short Li+–Li+ distances, and empirical dispersion corrections can degrade liquid structure depending on the exchange-correlation functional.",
    "evidence": "mixed",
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
      "non-repeatable solution free energies from sluggish NNP water dynamics",
      "inverted aqueous tautomer rankings and artificial solute metastable traps"
    ],
    "claim": "In explicit-solvent alchemical relative free energy calculations of aqueous tautomers, ANI-2x suffers large run-to-run variance and reverses tautomer preferences due to slow water dynamics and artificial metastable solute states, whereas MACE-OFF23(S) converges reproducibly.",
    "evidence": "failure",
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
      "alchemical decoupling singularities in pure-NNP explicit solvent"
    ],
    "claim": "Manipulating NNP neighbor lists provides an architecture-agnostic equivalent to soft-core decoupling that achieves thermodynamic cycle closure for pure-NNP absolute solvation free energies with MACE-OFF23(S/M).",
    "evidence": "mixed",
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
      "hydration and organic-solvent solvation free energy accuracy"
    ],
    "claim": "Alchemically equipped 6 Å MACE-OFF24-SC simulations with replica-exchange sampling achieve experimental sub-kcal/mol accuracy for small-molecule hydration free energies on FreeSolv and solvation free energies in 1-octanol.",
    "evidence": "counter-evidence",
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
      "drug-like hydration free energy and intrinsic crystalline solubility prediction"
    ],
    "claim": "Augmenting MACE with targeted solvated-cluster DFT data yields λ-MACE, which reaches experimental accuracy on 70 medicinally relevant FreeSolv hydration free energies and accurately predicts intrinsic crystalline drug solubility.",
    "evidence": "counter-evidence",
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
      "hydration free energy accuracy and solute conformational sampling in water"
    ],
    "claim": "Combining the long-range charge-aware Organic_MPNICE force field with solute-tempering enhanced sampling achieves sub-kcal/mol average hydration free energy errors across 59 diverse organic molecules, outperforming classical force fields and DFT continuum solvation.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "A Foundation Model for Accurate Atomistic Simulations in Drug Design",
    "authors": [
      "Thomas Plé",
      "Olivier Adjoua",
      "Anouar Benali",
      "Evgeny Posenitskiy",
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
      "hydration free energy accuracy on FreeSolv",
      "size-consistency complications of non-local charge encodings in alchemical free energies"
    ],
    "claim": "Physics-enhanced FeNNix-Bio1 reproduces bulk liquid water properties and achieves a 0.7 kcal/mol MAE across more than 600 FreeSolv hydration free energies, while noting that non-local total-charge encodings break strict size-consistency in alchemical calculations.",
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
    "doi": null,
    "arxiv": "2612.04288",
    "url": "https://arxiv.org/abs/2612.04288",
    "kind": "preprint",
    "failure_modes": [
      "ωB97M-V overbinding and organic liquid density residuals in DFT-trained MLIPs",
      "neutral and ionic hydration free energy accuracy"
    ],
    "claim": "Training a polarizable, long-range physics-enhanced potential (PENNe) on local coupled-cluster, MP2+MBD, and droplet data overcomes ωB97M-V overbinding and yields accurate water properties, narrower density errors across 61 organic liquids than external MLIPs, and accurate neutral and ionic hydration free energies.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Bridging quantum mechanics to liquid properties via a universal organic force field",
    "authors": [
      "Tianze Zheng",
      "Xingyuan Xu",
      "Zhi Wang",
      "Zhenze Yang",
      "Yuanheng Wang",
      "Xu Han",
      "Lei Chen",
      "Zhenliang Mu",
      "Ziqing Zhang",
      "Siyuan Liu",
      "Sheng Gong",
      "Kuang Yu",
      "Wen Yan"
    ],
    "year": 2026,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-026-73566-3",
    "arxiv": "2508.08575",
    "url": "https://doi.org/10.1038/s41467-026-73566-3",
    "kind": "journal",
    "failure_modes": [
      "zero-shot macroscopic thermodynamic and transport accuracy in organic liquids"
    ],
    "claim": "Parameterizing an explicit polarizable analytical force field via a graph neural network trained purely on QM data (ByteFF-Pol) outperforms current classical and black-box machine learning force fields on densities, vaporization enthalpies, viscosities, and conductivities of organic liquids and electrolytes.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Can Machine Learning Predict Solvation Effects on Energies and Geometries of Highly Charged Molecules?",
    "authors": [
      "Dario Baum",
      "Lucas Visscher",
      "Amber Pausch"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00804",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00804",
    "kind": "journal",
    "failure_modes": [
      "implicit-vs-explicit solvation double counting",
      "charge-blindness and structural errors in GNN implicit solvation models"
    ],
    "claim": "GNN implicit-solvation models fail across charge states (-5 to +5) without explicit molecular charge conditioning, struggle more on neutral/singly charged solutes than highly charged ions, omit specific solute–solvent H-bonds, and cause double counting if combined unmodified with explicit solvent.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Solvating machine-learning interatomic potentials for solution-phase chemistry",
    "authors": [
      "Anton Z. Ni",
      "Joonho Lee"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.17226",
    "url": "https://arxiv.org/abs/2610.17226",
    "kind": "preprint",
    "failure_modes": [
      "missing solvent reaction-field effects in gas-phase MLIPs",
      "inability of continuum ML solvation corrections to model explicit H-bonds"
    ],
    "claim": "Adding the continuous-descriptor implicit solvation potential AnySolv onto gas-phase MLIPs reproduces DFT-SMD solvation energies to 2–4 meV MAE across 179 solvents for SNAr reactivity and peptide dynamics, though it inherits continuum SMD limitations on explicit solute–solvent hydrogen bonds.",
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
    "url": "https://arxiv.org/abs/2210.07237",
    "kind": "journal",
    "failure_modes": [
      "disconnect between low static force MAE and liquid water MD stability/RDFs"
    ],
    "claim": "Across nine MLFF architectures tested on 512-molecule liquid water boxes, models with low static force MAE (4.2–9.7 meV/Å) frequently crash within 16–50 ps or severely distort water radial distribution functions and diffusivity.",
    "evidence": "failure",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkZEiySXQcS7vnlCeh6lTvo_JgwO0FLsREE7cMNemBvLw7ooYccJMk85-Fh8eRf7PUxY8R7mOchKdR_MHecyCrR6Ry5e9oKIaWjAAAiCRV4p2h2mu2lclcSo7JMqmj-prn6Maz5vcGEt5A-xg1H4GfTIxRt6zTPXxwqUitkL_9HzAxfFgEQMhicpii5JW-U75sOvzej9VI)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGeoC3nunjWG-bTJCkMjty2kLDoAnLALhJefKD2Etn3pau91H6RmSZS6fImR_5S3IcUJ2CvQnZ5TfriBUjWfLtMIGBrcWwMthuObcxxu_deDktW8Z1eaqCLPmv1tNMw_Q==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEaXyyF_F3Sx3DAI4jxkdy7unaHAXSOWd1VGU8n0JjEieW5iiREvUgm66v7-HoAZI-3jd8DhFbQ5Hd_6cN3Qd03uPvZAgzcoPMRWU6W-zSSDbl3TffDLxdSew23vmz2XtQZDfrmEmne4qEKb-r5fXT7xLr1rTm5AAGYZYMUeuvfgF63Tq4H-fkVhAsB5_xVUZrRjuyzDhgsMv96NfAqNZO2xbVaybDFEdvrcjfn1mqcuzs=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJrgSGuB7a9HB_1Ip_U03Ah7abwf3eIyf4PnkF2vPWiA-ByUgCjYtOfTrW2k1FcbB-iyPbOL-rw0WjgPtMgCjP1ZFj2nUY5OITI3m_sktqErTVYVEj2xfkorCpmc_gy9tkvVbzTXoTxSSPXoY9RHyk9WtRgx6_X198XAM8S8WFQEX_TES6cwLkgipYOMXclaewvvLfqNx7ItUotw3VqRaTMA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDM4sYzKJ-qU83XPXFEksS2p-uRWqdx-gAfsJuG5N5jMCteYx-mXF8wpONbu78WoWwuY3nN6GHYBiD55l6V-lSWXwCq1BZQ0NLShhIJ0fpN7x0Jw8Jzwr3NNhJ8aFS8lzMEmPzo-jh4vSMJN113kRaoeI=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyWkHeQmnpnO2QAKwOJNppCB8WNZjNmflHJo0scurVpPKfXr1OBR3PSXd7Vfm3eKyZ78jBdA_XOfkix8Wax-1T2bEzgg9Fzjf8gObuyr_vzPTx3BDo45Gb99wpFCxDrWAF67InQJg8aFbvgWOgFCPliEqu1uDZBJUqJbOj4i70XdUBlB6O9X68Cj5iTr21fgxX6DxdT3IAypTOFVV0Ygua_XuFOiPvGs0P4tvet3ydO3P8S4tXfXaIyAztZ-zZOQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEdl_TITGT827cWf5WB7ViZlBW4qx-4aEo-Z4GwvIzWvgkBA7rUKkI_3OLlOR_RLuYCCrTLZADC2MfwmScBRrTQdNi9K8weLJU7A_8c34QSgmaCWUFY4w==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEoZNJdFHrvG3stTmPZkxO_bvHSrUFiJiLfT1-aUaWCVwm2CNXYL6x__e0vtvlHgK-ht-KLKSv4RcUCWwU4GN6DvCTrmrcEANLn-9-7ZDU879tQtkyJbFVES1QRSKru5YnOlRIVkzkk_vvfGLjPNiPeHgw_zCu4CQ-BimioE8rjz-vze7O9Lsy2ZpNjZ_CstI3_owcSQMyoyzLCFGSXx3BczA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEU349Ku4vnU0VciXL-CE8baX5WdoKsoanXdPu9h0ATq4yPOjdr7uXXUJJx7u5t-sLF1CiPcmhXfp8zDqADvytufN2x8SjukDCEqxylc11iheggsNicyeByWB27NJSl79qXib-2CpQE)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELnLQ8gZ6Bb_edyAUL9t77shwuF-8DsxxP-nWU0QBOkJP2wDLYBaw9kfRNSUNfJfjfyheNos9GvV6Nl_2l7WGW17VxrXbH5ElAh6IdJh05Us3Csmk11gqEAg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCGFRxnU0YR11Pk5wwJk6EJoYSTX91xlhJiBISsKPcz3nskqXc3g0Ee6Iw5V_Sos3FfJHPAUtLXDvS3gb45e8alpSkPemKlJ3rd141dC-AnMoKfJ-SvyP_RiqGx2b_K-25502du36VWuv-F9lnTypAl5WNSmgOvZoOuIG5UHmJOCLmnFRGjGgxnIxher6-3n-aIL_4kOT1aI-Y3m4DlqNe_Ysb9GepzFKg1H9jr1wFA7ATmLHE0qjKkE27peTn1w==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOQryHRsDtK472R3b0OBM7taJeZhOaRBJGfDjQMq8u_mZWih_zXmLn3JrH5nQnyOhZpl9si7iz569efXOiZojTGR3BNCd8RbOJPFv9KKD8KXy1ZXiL_CxC)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-Sj-imu2_-oeEFttg3-Iqc2NlW2vtBYZ9uaYH-i7-7dvFQF_f-LY9GxjvUlcnT5th9ZGIgx71d1WuHZaTmb7isL8xonrcuYZrEilLw2Q-rCCdT5S4BnqZy4YN9ChKMGDXN7nrNTYrBLixZXs2uY9ldyCe6p-sFbC_4IWR-7l0Nu2LI_SN3bIquDqlNcttbhttVdKMKv15IJE0HWmCNkkA-leYOosHpSPC)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHaT9FM3hdkvQqkRrLzj4aAR2uLUEuBFtF5HCshv_v75v-YYU6oqQjyY1zEyCHKJu97D5Gsk-9DjjEe02jt9Uvx7xePPlEAaUSixeocpA6qwwA7YEnb5Yk3YEffCB1Al6ArJ-sJBM3ZZm-is_yNLaXPZ0YChnHThfZsiDTurBYDHqkRwAU4vcPLRVNkiTZQ5AEF8IcNsD084tOSv9ebSVi6fDUHKwZee2BveKVOv6O_5X5mkiZwwYZlhZYb0VgWqL9UkLpwF2ZciValcrY=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEqEIOhe0es3B58FX1CcMxzAzUCH4wmJdvJzZIhubocy9yP6SM5Y-xpM8anA1GiSpXaOpUzkHuWhkd_zqk-gdijHYRJkm93y-5NluHldX8mwVybWm40gXEaylWQX-C4TNd7WVyxm5kHUFZtE7DWGIXvJGU4ILeg_GEQ02euIeq9RVEc_ymuij1QJPmtvn3f4FwfxDh2pSJSaRcL80KHkw==)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGKnvZFnrL9GSRbRK5rnEe1CCZ7MxFyHapKSUMC4T8ObsXXLsZ4enfEzKcMb_8nsw2baaJlKyXANv2hMUT3UDu7F_ZFVz-AB8ueCQbJxPy6ACz4N6uaBnvMPxJtQwQEJRhBH9S_XIzFYdDaZ-MS8SEPWootg1wp-FEls6_vby4WmK7NJn0fBSfU1mw1eWxQKTHWl60CXd8ioNkGKl5tRbN4J7ySIV9_yuXn)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPrXwhOeCb3XKcJ_9JKj4nr5a-3YcANauapWqFuSXldSqpq_NxO2QEb5213oHCSM6Tx9UR_evNPDqBYsyHFaypFNGgnFrVtb0gBU-PlLffQ_cZArv3HJ6gylYyWsTY4mGm-PCjwbRyiznuWlu5GaRFV2nfkyTJ0yaNXBsUHtO1oXXIYsI6TPJ5bL0N-MfJEFbVSKq6n1E5rhSrnCNr-Q==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHkoooH4N5LXCrhGuxQIW5pKCpYNOqacdRZzxzTVuOmjHPCdeVcUWtx57GvWfTrClqTbLZTNGongRamBj7H4Rev2fWDvTsyRWKLZv1w2DjPgfBhSvaks1OqMKRenC6TQjVWQTl-2Gj97YW30T6aUtIIfKVbqGwr_WuGXVQUzwKdWkmPkZpsXZApMiEk5Yx8VlF_1saHWBBxKDNOpLJGCQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEAafVSivncY23QO7iHX8091Av8LOLOixNrWKsOXvH-zz39omgwgixz_y65A4IDzNghBSr89zUbXaKGDct1aqVjFlethw1G5JxWxouMUDHT0dBmYadyTCU-c-Tt9N44rJCym2w0)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkaO9FDjyt7XaHYBBUBNmj-3YYK8UYF7Z9eZFxgBJneygxggj7-0jW-mX8iJVaRIKEYlJqplRQPPQXXpPLAWPoP1QGsnIni2zOLkIypOt0aF8dy3G6wrZqgF7qAtXI0tDGmfcj-AM_fWRPHkkrXOLdW2amwJrrkCajJHIg)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNnAh2sJAs1QxiFji0gfw9EvBT7q5tC047WMhCwP_YAKdX1lBtrPetIslrumz-AhzJZgANKYd3grCuEKmWdpUCRHa-gwgOR8rV2wch0dvs9lruIo9NCsN5fc3ZZ_l42OQo)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxoGMm82rE84Hx5LdpJ2kokEykprzfZYfo8niU3z_VM2mozg0u5euZUy8-h6i1NkcWl_dn3joSP0WSW1VZoQyw8oo0wtPaoo0gTU1pWM3zMXFVTVZlU1wsKdg=)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4WW4_ROFZcWC7uzsgqzKPkjL7EAXxmZonZe-T0KnVFV_f0r4vw8uK6XCZ5IOuZjU0lqbe1DMMupU9bvxuG4l6Ar1IsOkr-hUEVcG9aNnFen5wHXOc8bmCtmYjs2zvTIyAGYs8Y2uDgBbMCQ2HLwlpIn9mHXHqcv0Bm730sj1Y3jPYPxysJaOJUsXaaKtSAYMCmIwQtjQGmUZ7DEEG5t13sXcoT5As_cNhHbBnUFL6n3Ehxqfbxvp5xoZ2eSjXffYrvM5UE0u7-Sni4cA=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHMQ5NHkBsgjDme4jz9ra0KKQvXcXQSNAVWTvgSUJc8oW5WjISYMI73M9rH_sLJBFDsAroEz2urQNZ3YZIwylpNUVF357t5Kfg_ifZjSIWYw_W-o_XLPvecAhO1Te2J4Z0_vpoFbuzkkbhQLHXX1xgEa3gNNCZM1SOkImNRYFpIVVEBon8Z9SfYeMWTgT_mjR0=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDLlYEi8vTQEyg-Mzt8_myqVy-6xoGRBP4fKl5m3lyDRJdUOu1MEbx6KR6Kvvhcmg9iX8F7c2QmGXXi-f6hIfR7EI40oQLdubfniW1zudKzU5WmzfI5yMC_udoZ7SRH3vCeKMDk2SnUNjX5WPmnmBpiVkslonbuf3C-dVx5_gDKqNi0BR002ezXPVXhAuCtL4icSHH3vkJzDo=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHa6Jvnzv_O6ZoPQj7_chXe2g-V41h0v6eD0l0qPbc_xPxBtfLeaEjL8gjQsJ5saZeV9Y4_bD6JvmtrQD9qkudk1vha5ryWXZH732v5tPZAi2E-7nk-00u5CMsu)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHWZFLNpeuhr2zddUKvghg2NM7EBWbAwHfv7SE8I0GTqyU8PK0on3pLrncT4y_nBxmJptMkIeg-yC4bzWPFNaRxdo-qkDJN8GEZ26kopHYS9z4CR95ELA==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpVzM49ONFjv8RieoKdFjeJ_g5u-TO2xzzysHId8YpnSFdkFtKYepycKDdz3Rs3ofPJK3XQA9UHCmVURQRw2cw5ONAZkWxYjEwel3czrLpQcBqaGf_I958W1gD4mrw78z-rPLrhox7donyNdm9)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH23HJxotNyAtwZsIjcwz_on1WaizoedKSh4FJrEj0DSQMWiextncoaJmhrgk_ZKv9V_jw_xqKq803o0aMbDekJ6ZeOZqer67xVsjfN04Vl00wn_Uzt3_mm7bSKciNicCnRfRccBA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEC5GgmmtU-ZNQWyWd0e_HvBiBrCA18ahbTBwMy2lxSVfljTmXKWllB2Do9ojA2oT7hFq1quWt6sKxiWpkUj88C084dJfleemDCf4lk5OkKXTIlWa1kxYJ_TQ==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbxQI_UZbPcrzD1MYE9XXEN8NRqw4XyNAA5X_myc4VTmJK2qBCiAw0p53eUZL8Rwr60tiFMMTXPKFGg2XolBcmXO-WK77zGLHpbbWaqifgov-vEM_FUNHeRvbY95qrMBCQT0rgII3vDPafLbaPrdXaAUGYmfIuMlfcSU6rx6w3XSWU2PBS90igCkPffzEsSaczfWFv4pyYTYgYNA==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHKllrlgh6XVINrqEJ85v2U9yYNwtTF3tnFoBW3bgGqiVwbFuexB-qrtOUk7MjoPVD6j47SUDMzlKfWzQBUGyJ4kplEHjiFT5k35ih88yNYqONZ6v_jL_dREk3L0gU2rTPuP3Pt)
- [lbl.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOYqajDvvNyLn3bij8MZIvlJYLsKcieIC_z-Tf7j2ExLIjyf_LAp_a9v_6h7KeWfwrtxhA3SgNUm63kMNE8Xr5NB50d6DxeLMINOJVZaj8uxMnP7KytdBpO2ScIW1CwsH08nwak1PZcUADeTV6lRslZJbZXWjr6SlcE3ayzg==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHQhXRA342Y8wWuk_6cfLQ7onuc8xbnF0Jo9ghhtE9HZMUZwFxI3NMvBRMJ_sLwjTXl4N8rDwqGysjHCYXOsW85TMy9kGeqUm21Nt_JVFjoj79RVxaCENgjudREwWY=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGS-o1EtschLGbFL36e_ADsgIGdPi7vaFk7ruQibgkj8KTtJ4vqHV7cW4KWglCYs6oIVzGwDXpz3daeWZe3cTLcB9enB3Dr1FpThC4NtTApVmBjdp2_t-zYoHmkNmvtrDwpVPklw5TtMQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGG1Izx3ocSvH2DbzPwGX9IdTPR-NVkLBhFaDhcd7U01FTLbEh9B_DOeKzIE_pzTBY2tyIdChoYoUx-NVJ84M4-cpIKdIWaueQh0q0Fzj_ZX6Ai0RYE_FW--hvM6Ze4kQ==)
- [n8cir.org.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQErx288PV0UbqWAz_s2PJi8trokuxsZUgmYJemWe42hT1xmezbrfx8h3eliaSOZrJE6bg2Cr9OA0xi2JoPaCfyXog1l3PeEwyvFrgpKlLwhX351hTL299m32_yEEwatQFbR6X7cqhu0qviST9m2gOmc)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFG61fMB6AlZABvtHPeBQmjx7lPcI2DcQpwQaFWo4S3lbZYFWI9eYpynG7Mzb2JcmG-59HWlROaFYiDZ5AvH-N-AJtC67gyE40ggif2bRDk8QttTNB7lIhnNVpZweCLu_t0Gg5wkCn_sqwsQOxj61yCoqPrcXX2H85TvcQwB--4GPM70ZGUcliWn-netRdh0zI6E_cYyMxO0Jto0Zx2og==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH_LuoU15d0CirJ72DEhuHc_UvKRDq7cPdou5S5T4kT64Dl2WXvHNKpmPyslpt5Msg7T4XSbI4g0YNaEmzkL77X86GArmXXny08rOEsjtpzVxcLNhoxaA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVWfFulVgHRYHy5o64SwfKyMCPtIqY47J-H0msYKDhO9uEf2yA73YLcw5JPogNS8ChA-9ZDCeCRkMlB0NwDEriZv6h1tmENoEJy7edg_aXjPus-RxDgRL0LEOMd8IyTH8kOhDzrd9vGKAB15Y=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFhQ3V_QucPAqGFBzya3im4PM2-uitYjucLRgSqzisDLMQF_RaLPRMal-WFxo5_BsfHvnI0LsCJ8N5Vy9ahVvvMVEpYXpkroqSzKk90DyGD3bhhatcNrw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJuRsGiK1z48Sh5N3QiGrEpFxHSoC0TZfoWf_sMJi0-r3EZ7usC1l2YyY-wqz9AWgUChKTamSBQnfDlgjZeU5AvNwxap8Ra40d9IoPI2YoXTJbkxXlntJdlw==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF3hPT7M3WWQtEjEIrrmbfZFt7ssBRY1qu-1n2MD73yIC0Ns52C9-QzB-1O4LSVBHpB6ef1wZ1Z2uSfLw5TWQWgG4mY2qfZN-wsLM2D-cyzBZv6B_pjKuXqRyR7qlNnz0kHVtg8wb9XCWKw-ig=)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTIVXXO4WYffwf931uJumABSLnRDgODQ3nhYFjN6oDN7e1nbxVffxbIMqcQ4TE7Wny69tgfb8XeuAcxZUtI6TQ7MV4hHLJpbXwDK29roL9CynzCJCphBT5jyOpi3NqCU74k4XQ75Gg97ttIx8S5Yi5-NCENMlydIxCD7ESnikpO4u4jyEPPJOmXDXYZkJWYnouQKLdoUdMHf9DS1DGc8ViZOk=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDZZZ3z42MJgQOSxZD0cYYwyrr2WVJmPaO43o4t4hIZUk7wQsopG70SdwMX3BlQ0kNG_hM-Ngk0shs9afOVPYK2VFb7swXpxKtPPWmGUTc7OQjwWsxyCC2gevZatU=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtpw9l-hCLul85FzM-DVVJfOUckQdJkWrr3I-0hbJzs9tHX2JyruOQZYLbzPo0OGOmhtAZler-T9f_DsVdj91VmQAcYX8ei7jJd42Ww2VvZQM20dzZsQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxckX3bcDq7obyB2MsPRCo0SVJtCPzXZszgUGAluzzL1gCpaW1zGCHZk1QSWYRP7-oke-CUbxjyBQ9IrtJjeRXi1zvIV4ejLzBSDLqGqF19Y75GrMslNB62KkWSINf7RMhtdZ1syOFdQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHTy8uczqp0SusQXBbKnO4rd9i98KFD-8lCt7KWn5EAxMOpsMzMeLTB5CUSmKwsgwnG1HYgugNFbrMtieY1nT4b3JpRc_VvmHrzp1lnGwDviCTDgaxD2pdO9zDOC_lcFQY4sZ2NRjiWhlBOUUySwnfC60uGzDxk1xkC2b7vKleqcSNP2L_T8-nnk8xH4wWoQqh5xunGyxbMCqk=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHW5KfyF4JZyvL_29ojEd7OCqMybe9fQWKDuR6yNa0H8Avha4rg4gU-1OKKrWws8yTwT7M-9yZPkHsBL3KDIpDHQccLZK3dQl2uceksSI7-DQ8R-65mUTIaPVBSben740CZZS6N_kqGI9wcBpy1mi6sLpR5RmpaKaAs29RGHXvLjyImWkneymHsQoB0FQiLWFv75MX56tb91-gNtA==)
- [phantomsfoundation.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHfVojiIqt8M6wwH0gbhlllOMSp4-bRwAvPgbSLOJ7vMiau8xRg_vLh96Z4YuTNn7ty3HGePi5ZaTqRb0cz2mva7dNG7d4xpsqnVm97fDc9r6z7UTCJZ0pET0lWW0Xu0hekGjia_7E6gWtHs7EheGhIepKcVHCPZFCUDXujXc2YQpnQN72uzYw=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG7l-lV2jz-5--9gNeinob9oEQF3PcIkb6Gha4pt7aTcMLkcVHHQlhRPmbtLwpgKk4d5_-QyZ1HIqKJho-mThtiijp8EgnmzhNekcTjClH0uaYoAW_N3WQjcq1lKVO0PXtucZGz4RpcB-Ikn6UQ6RD8MLEHhD3ysRn42LrA10Hg2bc=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_MRWeLRtn-b4zGclLR-oSUI8EJnhSBCZAJrNpvRFgT327yJy0LNC5fOqW_4Fl3Kvq3r86EIiBp7CsM_MGCrYwQTbyUh06ModoLCNio-cA0lZyYyVzJsPK6qK_xAasMJgj-RYWX3qt0azmIiQ=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG8Vrv7isH4HhQKiWTxb2brAipUJ301oVoYo4UQNmPtu5lmit1RCPtadAEUBnHDL0InNS9uKO42GrZt7zwZ-vZvUG3Kv68wqOSzxW28WGd4fpFuuS5RtCJPhkaA0ipCv-HFAYGZSVo6NkLt3G5AyaDMo3vXzl4qQpse39V8a4GX3_Zt-A==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFtrYyAx7zSkh8TZvXF8MCv_h3tQg-kWVyDiGpmGqrttEpyRfOtZNtVJ_acyG1asdRYfxP2L5df-Cg-YpuPAEyQ65GRCRf-HUR26w1uud4bRwX9VV4qXrzskKFZsUw2PXNt1ULciMaZjZpahRJfUHqN7aCSmIpQUamHdVA4BhjtKQx2fIRWMvJFiTCWYakNqmgcSErF34v7FYL8HQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsV0VKtVH9_6_fF_7gqFLnoDHVTN8y9buBav5SvilZED3z7GRqCJsQzmadfNJgrw0GZX1Ljyc3ikPvC1LgsPT7DWdUkDsDyeayMSxtHAIsPyBa-GSdrw==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-7ZK4wDr4VQbRsw-1w2ruN7GAP9MBURETMn3XIiPSa8J8qVkRbr54N0uiebkgB8EGP_nvbGG_HJVSIsIkfPb2IhQcymFnJopH3p12c25ItvcOtnDN-z5E)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG89NNaEl4_2gH2YM0mrsoJRC5t-_cxNZj6JTx2xTsGAy-_yrcrluaTHOmXU1BH3ixDsZUbtMg33BqkGfSk5fGGhHp94MdBvmVUfrhNVSDAiieYkmrdH5nJLMd7HRtBBYGEz-njdY_2H7dowEYmJcaEBvZQT2PzH1mtba7WC9NmyvtC0MY2538uH4k2fIpvkaYvOnMWjVHBxyMjwVF3Hww=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGaQkh4NA7WIA2xSaqQLB4owcxQHjNG_suGcicwj8KAkltSUx2zN0g9tIcJ3FB5WpnJNCh7uQJ5feu8V9_ub-S5xcXey9jrcnoXeN4BNuoqeakgPhx2OCYlK4-kn4jBhw==)
- [princeton.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxLAHmNe0d-d85m_WrWzlI67hmJVp7pByz5nmO-BHgxZx1lvss78Y3sqL3FmcqjJbkMRx6WKOttGzQOX1HvvM6d2bFqyfswwUYB3dXscCRRnJpFXWa6B-oVCSmkQsu3H_cPY_ucqVaSiF4-GkT1nDCvrUuE_xsJpjceZxUzNgREgPsYP1S2AmRWg-dlfF_X7B_jB_Ezef29G8-6n-HLupBySr81loCqdxD)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELzRzYodoWma-EA5BIONyPLA5l2nk-xlqyu57RiaQDjq4DJ3-bk3mOMXtladPZ9tQYUtqXAXIdiggbdM2Pf4hA8EFHYZM5lMgDfeQZgE86DgXSkUvTs82g1g==)
- [escholarship.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1bfpzx-p6KtAf5bg2Zhi-1DBwUKnQQlIQHVAtvQWaiKxYmP2jCcHv-3PWOqwDgWxv0Ji-Udz1XPbRPE4eA54pYihMQkoFe1Nm2zyABkspEDXQYkJuOI3zJxJobydd3hrVqK_iOR0BhzPaizMr9jdQ2KTDHAM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF0QOuatJx2DtFdBdWNw6ioRK3dlojco0w0E37Pg8Cyz0z8U7xaRuo0_iqipCq9M5bzlWqXCpXF6dhIh4MmOsgTY4TZ4Z8yO-X4Dr3cj6w06yXwe3x4OA==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIQs62TO0ZmqBfG2de1bDWfDDB0jPDl3SChuIidsX-jpi2ysPqU_kWV6k_Hc86DjfgeggRBSwqvqsWb_Jq4hXpEFD5tsfRthyw6lnJxcXcADSvkXugPjj0DcPcohXUJMTerDbYogZSkQJuCfkrDOGs69ePHOMtB8rYqlQ66IEnCFHIvQX0tiEOipBAA2N6JoxbSeuIpg2wK7R03FQq3RVbBOFolL8afJIQOCjml0jV-U1Fs-0X2mPb2Oc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFO-wHYZRg2YOoQ93hG3xQJuzCa-Dr06VSwlEKtKqMeNYaHpNeYzgpc8P-BMhpcjIp85W7Sc-Mu-QYzYzXS_P5coNmgkq9nrJGF42WlgJL2q0eHU4tAU1JH)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEi03iSY9QngmFNHsQMB58WWwC_gqhHmr96AddH3dkYREGqvDsMWMUj3rLZlaq-M4vYZkiw5YeoWIr720fsC9R5pn946fYHMGBGKD-aYFglfqYxFG36)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnc1Mo7LdThvlHf8lNvsvw_4x1DxquRG7ipJ9-Tesmrdug8O_A1usXTA0FHVmPz0AnDImTdX3bE7wjJaH9UGcsCK12mleOuvotS5AXlHezyFBDcnc1wdUr0MZZK9ZnBJwr0jlbNwBiMyECtffZUSTQe0SKYT1XYmTYBE-JTtXqHW4=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG33IU6_fQEF4UFb0OmnW3fkbQ4d5mS7LLRA6ckQLN_1dWq_WXMLU1-Q1EpcIyRWR_XUO4OGa7yl0rpRYgeUGaRo0QP6-YwKagW9hLMpzRW5ze5yq_Nx0ZXHA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgRuD4rfwTo73ZRxprf3dlAiLlicuwh4NMhkMlYxcVtyktk-xyg2tlRUyuNu42GBDGl_jxXqb4xR-LEn3b2fIL7AJP5uQv4jybANTjAhkpr5nxeXoRVQ==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-UpJO9V9xYmRRGDq17Gu2AkR1t671BXvHz5gytbu9_8RulUcOLHFc-WbnNYkXJuYEAG4IQX22_S9sjTHSer4TeeghpJxZeR1lEOI6JHGFQwm00rSQZOmHQWEZjyAqS3LR6MnSuoj7F47fHNwBagUZlp-85pFerXxaQMun-Zy8h5V-9C_pVByLiBDfAzuPU2vObzfRfjirJ5oFREsTFQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9SVQ-HwerJ4__20pWdgIhFV83SEATQSD0hkCA_cE569gONiKcV4lCPZtK9huV_wVQos7MobXEdqSacd_Cp4Fs5VfxZbdpywL6MYgINzOVaMK3FsRsKjTdO3PP9SDYJiVRGNzYK3_a2A==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRY_koYzeJvNPj9qJX_qk7HWr8CQgj3jzKJQQF_6RyhDcmlQs9BvgUpiDHNuq9ukhdjLD7IAzqzenxUCPyNKVd4b3qhyliWj4QWdw6_iMnnoLxfi_QK_rQP6BdLDu4yGTg7Ra4aijTw0sCJGdQUl2-P7f4WKVKnn1L0bpWrw8hgQxVTjzDZdDv-rHtwXC1PKN-BbRspyXv2RnNqVITLFcJNeKPBXHJt2Y=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHC_4hfcBwmN3_7OL-FtcMvFNUvHEQaax_d1QMgk3TurgWxUb8JbkrV1rKKt0q-5alSiOXBFtStj7ZddiRcxiTK9cfXhYz-Y3A72ZWrmHdcffEQfxh2uNnbnYZN-CFp)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8PEropgNM1StMPQi3fN-MZyagI3j0TG4tzLT-4hulXjCpPAsVpmysUrdP_qZK4MYIS0AzfMyRlwwju5V2yIWk9IwZRxRfl0wbhbqRk_NM_mpmCOG3Vw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF3x6NMu2cPZD7H-A9vWIwRGHC6p17KC2R7xqgiSD2D4O2LYWYepz1Td9o96LPHVoMqpo6Tgz0LOvLAPGFlUyvWHUTySlDUn385chq8e5gDwhs0VPksahY9svIk)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGzLL-UydSEv0WWwutLqg6YJ8f5voeg9vJnb0vLRFPc2TdCaLU7-BSnmbVhSfrVB-mW21438Xo9Ve6pp9OzKmLyfcA76IR1WWF4IN4sC1Tht5D8zZaeyelCp6mm)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFEeZCRRXULe-hPoVt1XnTnVrRpKnK57NnhB9rPBx_ZGggbK29cMug7hcK4FakCBTmGikzXLlynJHAACO06IrSa_7N-wRTNuzSgvCgmo8-q16-CpwRzaA==)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHgm4QjuIovEKDkS55Mf1DiUCyCOOH2EXXwL7_0TFB22Boo0JeMvXMjy2bmvk7CdK4QW3l6ev9Bl_gPTd7kllBBLS_nLgwHxsBwCXvEffzBEHNZRU-1Be42l0tEDB31Q32JAj34tNb5VIjLiTyLYcAYJpiGbw0eCAtU24U2IMJHs9X2vsiwbtNr5oqwPmCuXcXD-uXZu-WJjk2DHuHbIrRuxNUBCV6BHETF)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4UQix4qYjMElFRriIf85ESxVX6MJFl7VFGfyjbRYgk6mSTojJbb4pXoMveWIrGxbP9fkg3iSLHXIVT2-fd6JPmsDZeY1NJnbQVIa7IWfzP-xaIhEvSmv8DA==)
- [arxivdaily.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUefFRHHtqSizXSFz_uQG_saUDrIsDs0ogpiZKpTnYLC4ApXCtck4bID0q2jNtUu5Eeje_UEQgekERyWMDrz3rREEtTGtq85fHtmh7i_x2VkkShKTiPme3ujcUMm8vMxZqlA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFXGhS0GfgOu3Lx592MwBHIkItmflYgWj2aU3_IgyYMfiESfMVU3UnMHleU-ACmAOHF-LH-ocf_80ZdAGPMPfviepNI3UhlCKJ8bd21upqImAFkWAlO7g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPOFV4p3qagJZJ2axmhfvjpz3jPSHsLuzxHGQHaLtW2utcSA2p9pdm3eqG-58aR2poFS6t-EM6xGyy_2TcKkQQtBfwd1Slk8TPwvbaUjBDlzQlIaQdEJRvzw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFgsardlpa5_hhHm_5-ClAGL8d5Ev9DGcPrSWm7Z4u4P1PKKq-gRV3hEbk6L3HZZZQ-f9UwUKQgVYjs0TsxTMkEDf_50s3_LXpd33kjUMePpOlELbF0iO4y)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFzSQlKGpGU0YA4MoXuH3oheAXQTqs0LsXkGa5SYEcQR04Vr8XYFK-iQGIMSbhiyjQuWudBKwrXBeHE_QI3ODw_6uXW53eU0wffjW-BhNAhu9yIDa0WafiUQQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQESFxolGylorQASrjRSMhvPG7ojxeNXM2110aX6GJ4SBx1rs7BnQ1K-Qs_9uQjMho6_xaZN2PS0KNkQ184uqoH56RARpNDAUL6F1BOE5RaaffVxeBXICjFlSzCA9bLUDKBBfn2cw5x_XuMsDRXPY3-VNWcI91T51TMbiFveHYhOqyfnpwnPHt3v1Qo9VrulMhdBTexYwyq-bvLPgLpzMDnklfV7swK1ZpVZRMrhmAGKaNNfpwwUmpxTvpKW)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFr8sZihTab0tf_j1K51FDAx1mOz1j2DA3Ga0Keyqbha9Pm0YX77iBuS2euglg9HYKTtUSQsiqtScVU6zHSX-3pcmWBmelmwy8WGMcJV0j0CJkkRGd7Hk31)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFjfaCO7kkTAjCR-esh26w0IFwNLdx3LQAemO9fO4tp_rwFOmAxSd0g9h7w-kVBfz01OEuF4TTlphu47kQ-DGh_EXiiyuPgefofF8Wn8LK57hQMxzIDQlyt)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsO35VIJc18noYWpxDjSkD6OEuYIyhpz5652dn9XsVUfMbOxYFZyBU7Yli_-CURcT-Y0V401M3GIqm8KZkzsIgkXrdsI5u-cZ1satzcrBbFFaJKe1KffttHw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGFR6Oag5jJwKkB0RPUuMr89lEr1LH3B1zZVo2KoDopa5MuxXDrPfdQC3X4wZ8b7fUKug8vGv0XbivIBt9-MSyDrKD-3wQMsmOBJCtMm1LJ0_89NoRBo_WcQICzso2L7Q==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH0Pc-e2BF7EI1DfpVfFt1qKbfG0BN_5CDGGI_usuTvvscBRKZJQmzq6KvKbABfEusk9XkGfGsyO9p3tvaIYzqMx8qpGFS7NJD_WsGkxGy6MEpaJw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBX6vP5FSVvqFBNjzk34Gacz9SFX-6ldjsrmDcneEL5OgY-CY7l67hVL8I9C-HRs9tpyRquS2KMC0Fk41tkxIcJdOP481rJV7vQ7HOPAHB3Z6FOvukzQ==)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHW_39odDjLWTGCZAySjhu2mmRYymhsAUqx2AvDwhMN0_Bpuo_rhL9DTyDszWw_xnA0TZKAuveoC_7naBu42Kj2iGHHSaK10BsBMP_c9eI-8cdGxLOA4XQFow==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGa--TmKSoVRmcoS9phaSth-69jBCOs5GhXqT5L05XO_dkEKb_fLej7Sny90M5YRQLGJKN1AxL1hHMzrwvjkXbssc3I1atWjYxNyVoxa82RquTm2L04NTU1Zg3RKJAEsJ4bm2JUZk7ddqYZnJzX_PeUOGEnRW07Qr30Wxw3NZFnyWBiEkFJQ3EW87W881DBGdPetw-NLuH5ow==)
- [osti.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPAmVRQF5evIrZUJIiQgGiq049CaOMxrdf8omHi1w1obYln6rRIdZQj4RDX9kodevTQbPxGGerJiEu-fBshtKktcG2BrigKuMaem5Q6d4KbpEPPvLKTtIzPw==)
- [anl.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELUvV4RhA1hTw5qVwWmGGHWGgoZ7U-LExf_zH5qyxvrIq-pn8aE2WVO3KsLibdHPoxwAjxenhWA27jO2iK4DL0Im5oeYM0WwhwTS1xHpo7aZ9NyrI9jGDhwYn_aVDXoJ33OvzawTyqqXVBNsfDD8762F6TwIdwoISZmPSIPG0CM2lwUk8hpXvMUmQOSAmGhoWl1GhtXRj0ujZvRDQ6FrywftKyxMhG)
- [roboticscenter.ai](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFRtJN018aZeCy3wBx8PU0ljRSKCZSLXZPSoOtYLH8UMNPPhsNvF5rVQa1XeC2m6fnQoltNSzoILSNApx6VW6cIfBeOIsmrMd2u_klW_CKs-EBO_fhFNX72ZyL9LKM4uTxBArc3FbYoBCneJSxPY98DeH9X1NqEjkPn3E3syqmFs30eudZTfxVMvZMguzAwkfYaQJJkPXAGHtsVxAHKNn0i6SQtl6VF8X8RQm9hEJTZxaW-MAR_GkB56vcspGR5RTyoNqHH)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGC61OzbYc1uNbxyMcZpoOQuQnaafhYUOPnR46nvhCjNzvnAYt--atfLOVOKZ2rPFaDZ0USgNFjj9XAgiRtIYs8074FVAcIM5-Acfg1R88DXSbxg2US1w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwYyvdbjU5vSlMX1_Z5MXBU4AfzObVxhyycfqmtY0pUftJXklFzU5S4dEai_D0c8VTBbr--LWXmRJIhlTYQnsd4egVD3Y3UebMDCGm9o6KxeL9ojTAaYET7A==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHpTZhDSZGzqfS36_QzvJbm3ULBDB9MhhcrcJxROmln9li8N0I7fa0812-pruJyZzRXxnOdUo7Or4fCHLkgkBeMJS4S0-_KxlH8N9k7qcPN8nhHaZ6xOLNTuvxJrJI=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhKoCSyIm4tmWHvHdlvbw4vDrkLBjQYA8gO1SMUUGiOOtyRIvHwmptGamFaJ3eUeNMJPypnvX3hlsz10lJEBCTCAQnxO3o6OmthzAxCDlIW1YRfcMIJl-22fwO8_y9HpVnL_2FvJqipdB1wYnzljk=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnlIzyL7cEGQrmHYNw1Thv2eE6vWrBbMv5SOsF1gD6R1a13cYhNaPKh46ig-7L8s8uYvbLkydurm83OPZuvpROmov943JGkvXgk9OMn06RhScPqE_IBRMi0aZi5Y6vOgo3YOR6wFwqewQgSHzsX41IUI86P9HJQqpHx4xNQ-VKgZSqt2ExFJBt5YK0e9x5ia3tzDlVhApjxLuxnb4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEyy4m5Xws9jniqmAliit0odm46xCZOKlBG9yq9E_xvl0Tpfl2yrDX9dEhOu5xIrHH734hUtqPOVv2Kysano-owDfL6eRq0NfzXd99FwCgqVJtTVEhC)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1oQMq4_kOokqFGiQJ8kyIybDXF32SFwt7-8QEBw6-3vrQyNPyIsOZvGPVcD8ZA7fYKKjSAkQYjNI-gcraefPf-8TZHTBui3DAOHlh0IPFenMcJk_W0g==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXIcc8WaGNshEg440WxP9K5VhFoZbU66sncmMVZj0bHBd2spyfVSNFGYcaW2K0bcYkkrxaNVWQ2EzR2aQSHEKUqsN1H9antt6H9MgPx9TuzkOe_MUcAFQTwOqgr14ywaS4WNbXURHRoGEZ3j6VkoXltFVFKNo7lwPjCEOns6kXcugb2doW-xq1YJgR6x6MVJwbyH3b_oqUcCV0D4_I)
- [aiforsci.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHyybHxUnncp5O3QW7qhk6IxH4_DGmvOpwxLjalxgEC2lx1PXST6qD8QgiXAplp7BYIR8vQX5pUEcgg-p0EkuXHnPLbqjiLbX6DMKwRLrKcI9j8KAdfF2C5mLndNY-RXmcAZ5RCwOvWaArsat_3C_N2DABNhagfY1jO2YCWxQ==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRn31NdC21kE75DQaG3WBy0j8vWbYKmcoJH9iR9PufWSf3Mq-yLebhzTiwMpyhInTYnYe3NYa58ycHDlGix6VnhVMvMove_VAPJsyJGwuegyS6toYdjGUJAVOt-9lG6A==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhaTZ3hZo9VLjfshPCXYDm5niDCFyhLLqHl0rNwiZX7jWwGlKoLGEGbAm4b1dnSaTmkuuZPCZIZ9Kc8i5ip7DxEq-B8XMi8AbxGeQhT0b9RwmZhDzVGO2oIcO9dG3pK-g3W7n04SkJb5itLkEvH2EARfUGhsLLcUldbxx1HnbeEpfci-N_R5UHeAbsQULWKoGAdcDMghKgghIlX28=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHbbC-gLszmLNVfVpO4yGNYIYqK9VjFOKXO2U3UWUC0RkmGZQi2N0WMq-dO16fqrbj6dAbmOIj8rIzGkQrqVuOk1CfcsrmtioYiTOi1T_f44f97v7ZO2iaN1oC473ZJShrwSWwuW-_YgtBTWUuybiPrdjEwyAsCyMYxBkl39vsydHZx02MoczHY1r8Qn-lvGLrCQg10odbc8HJ)
- [cnrs.fr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhfbNH5hwDhgrIvPMeldq0lz23lFTcwiHCidWcwNhTShP6Qv8d0RfGHZbDCDoc5iigCcytc4yaGRDVbbQ_4raZ9KS4DQMkLhe_D27-mnDggqLZfzWwMvldaZVDcZzTIzOxzDZA7TZzVw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFnVtnzdybQ9ow2s8l3jDrvAr4kvm37-RyzrLS8-OuiQWp1vmsE8bGGaLQ4yAeX5ZLDjB9-drPt7pLrJaaEPPmXfng03LspIM_Pk9PLIYezzS-A7vYQCQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH0glnArUu7Gfg10MavEMmgwlSr1QiExWVTK1uGzAe0Z_BiLxnA3xVz7UAmgpD1BEh6rtpPKB60OShpY6Jc38Rv396u8AzEK8sg9MQZHID4PkboZn8u80rJfi_Xc93INHaeJspngeOE2AMmM-lqlFb9--T-r4C5bdPNKyiSIWnY_nnP9nidM-FluJjVVZqmX-wp5-71nanyrNvTxsbp2CYEVHAmYBc_xg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhbq_rVfkXJHPU6B_vahgdu5z_LtPn0PqofprOKBHCe4zFjSHFfhWkFYLhgAGwZf3ZSC1kNNNcljP3UBhPzpLAHErzPamajANf-1hIynLpV_lO1MLZ-UA=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElHsnvEkGK9775A94nOebAUimDyONOpsSHOP9DQQmmepkF2n-nQdo2ssDJPyDjPsNiRSl9JjYtPnWXSd0tZCOkcwVgCPmiBn031m7aOooVUkGiCmWwoA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcHrDLFJ_acYNCZeIsv6RPAsEZ1mobMDoF4Kgi6tL2kSs0lAl2fhvDaUb-etYWLXvhy0bou6NLrvQcdbaoBiiBP897lZop3XGZqfL9aufYME1p4FYp520vUq1LN9xi46GMMReO5Cw-cHclqdv65V2Xn3mG7Tn3tDJGKtiNNIE0TWTT6hitY8aESEcK1LGTS4DZogcDHnK18ySeNM4=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEpM5jRGonZlxNyIdeX3bozzZtxvXCQC484vC38wbQIPzn3Rr4DelX4XInaVAb9zJ2lihy7DYC6fB7lNIc65aYkCBwg5idrOpzup4ZQ_TtYjslw7jgTJFDnZqA=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmWWR6tZlcjbfEfyudP2YCv4uvNO5CirF2UU1imZcpyZayp_7wpW1y8cp10XJ8DefcLib3pERN-PLWgDKrcNGc6MlEwSs3t8B_wzjyFHKTZ22L0CWjcTv_otaGJGR7KeAQtPyPgjW_IA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVT4VzswoY39MXaaVII4CRhNzOkZFRtxZBcKWf3sD9uQBZcLRLOwnd9gB-zFZEH-vWg7ImBW2U8rSuXAhn7U6zL8wC5qnFiChkLROiTRfgsIiycBPTfe6mmJkh_kBIu6oJAzMz0iZ0wE3veDSmAltrY0yxVdSzLWfab-WMoBmIQh7PSiWm8TJdPqGxp9knfuHIcneJ8tSGstLY7C1u)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRawCbNdVWHQMSPS9c3-ECiX2Ao_5aXRszmlaYSzPvcQPgo9ZwL_ILG2nTU4M0j5oGI56GYZxSc4-R2p7vCp1Y4cUwiMhOl2k2ZZad_FdF8OeJWJYlzI3dXTz-0eiREoHWQ8wsq74p-rqdTQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHy1juEP9M_Mn1Yj3Ioz7VkHoMmgztqf7vLa1T5DavlumAZWIH1TXPuH8NCf2DIvL5vSo1BrUuYo1HZ0Jd8Xt4ibPI-DDH2Q9A0UoQJp19AuEDFimGi8lZnlvSBi4frEA==)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHBSsx_t1Y_-TaWunDPdHbRHbhEJvyy7EvhmITUV9IbSFPymRPEP7EwJMMGbgUE_2Mke_qo7a61IxlpryUNP2liBd3v0HnLJkINKj21c-KzlKzEE996GJbI_oGtqJtS5nd03s4C3V9NpFJkSQ8JT-NBiaJ9hpMugQmKA6MbJnwkwGhpcOjvmChBfKBNW2YpzGL1YDSUdzu44Vwj2ZmsivTzPRMDUu4JYyv-)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGgnaXLZOX5WGgnyL_3Tm1V8RrcTnFPBz6O0KnfJ4vVN79SwIsH3hJTxtWnb4L9PmyFiCXxv__pzbgw4dMjnxznLKRojgUA2Nf6FL7R1NOLJJpFP5n0qzYJr3e0bRXiAcxeOvIRPctYu9C)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8qByzY53oDrxZ81X36yJhaC0yxtO0oID2Jp1aPrgAJytAwuP-_OskoSttZZPqH-pVyvlESKUBjgAauluY_DHN9Nstf8AwO7-YAUD8Isrv8mCqrBTKi5ATB_HoOKnRuQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFptmtI83xeLfNy1UklUt0uoJqdiFpJcxY4yEJXBI1FyRHUrT14W7vQWgM0KrKBmc3p71sq2YWbqOK4YVWeQaNpRMX9dKntVukSJ0y7XzMS_d2mrygz-QaBEw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0k8DkyE-lAS3KYVmr8KdJUSNUif7dvDj62TSB9HL3O8x7d3MZieP_n3lmiLj-mxZIoz3lZa4PhT56ZgaWVnj-mcXGo0hWNubZHiHlCv6Hv0t-nymFABURLPUYofI=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFSp4Dm58FOsFo-ACNDQLWL69HUvKU0KheWPZ35GIyEBedxTYceN1YPKoK8rLe07Q-rlyWKJcuMBkOTEaTpvgNQHwzhKEyv3jNndJ2Y5LN1-ZorQSX_6GK33Xq70HHVECrTz0pJUfHhPPQ-0UgHV6x6LBIhMJoRJZpIlyhynplabJADVaYAIAuI_Q1NFylR33GrYwhtW9VU)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4zsbAkDyFN5R39a6jQ0WyBPF7zFAeep2dh4M3hYpM60YRajnh_Sk760f3PWcO2iVs7LD4kbduYXNN5ImhDZn9jbV2MC3cuTl8nwT8fFs5mSC4y9boFeWMYet5eM-beQFMExIuAVE1s-T97-WJXczQLBz82u3_5mb-6GcaGFjSlcDECwSe0n-5xP_x9mgCPoWEBlas2egi)
- [angstrom-ai.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFvZWGssgDdzcaPbAg4xZ0ihrLeqico7i31mSHb9kZWU7GkQA0605tTZEEapy0CtXXpdDp2t_YtFdJ70CzRDEh-YuHBys-jLVzHP3BtoGM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZy8PmW1VJcqA9egU8ZYzi_10XHSNBKacyhHQl49jL3preSi-bCY3j9bg867KWryqcRpIKayOeA4sgMDiIqDFASFTFciNndBTx8E6HVIT0yCuXiSDqsTiAQw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFEO1PJewCCRw_akJFanbOywxC3KnSjOT7yLqVJD0_FRALMQfH9xoz8Zjy0DyM_tr17IIct-BkJbQDPIA7Ba-mzi-l5mCpkVMZ6gUtXKNVbdgJLJbeKuw==)
- [bsky.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHxmHFp8pfElxk7HHUu8bZXzy-fTd5nC4iaH6NRTWNMUxKQ2ifQYds0fHIbOlwX-1WZgUtPOPkEscUfDvNEnSVsSF9YuOW88IUNlIEEY_JhiDRRzsUpZPrDKfyFFwGF2tA25-brIDKuYh9OpZgGI_cuqNGdCIxzsj61nah_3qQx)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1dxMfJvBHRVggJIpl3xgZlrrPo-b4PFgF9LmT6g09_S8-8QEjOI7839E4qvsshPJApReFUAcIjuv9Yr-ei2n55z2IM9Wxtkm8yDXvr-SjvTV4OUCFKBhYMA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYLihpdc15mN-FigsLwyxtMYleEs9YhNpNy2w19b1VokAcx7-3_wY5cI7NAsZ7DRVNENisWoOXGbhC9rJc2UOcLOBHDnbYHZjTQQj_DrjDio-VxDZsIzvjhACg-FRQMw==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXCsBUdrsbP-xtutuwVQS9wGRs6eb2oWrgalhCxRHJvXG44M_vMKIuhk_OGmfeBd0bsQdPbobOCPaU3f1cmzrlecJDwqABwhx7S4OeexOtYCGHLnEyX3ZFY2KF)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpgl_UJ9hD6cxpUTCBnh43Yu5FA8XnnuaPMYgfdWeyxtwboUX2d5_pWiT85wt5g1XYSLbtWYvEpTzoLkzJzkT2KVxZkt_82z2IYRDXqA5ih_D4k0OfIsL_PWu6fqQbjSJSTFqrFmQnlvReEzu9MFadkxZSvqbIT1grwEmxze9iNyJHek6Ki9xWNhlxPRI38UcK8QtyedAD_DiTFw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFhh86LMpDN0UdqV3NCOPHI8tlw5RPtaALOlkcB9v3OnN0JWsbsKU-b51F5UUCmOWcykLU3tT1Qt6no1Kp-pCr74FE35tE7KzYII3M1YIymOe3E2HiCWA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJigw0YWPqYwwzB0rbiUIkf9aC7AgqLpWwxlqPsrDSZfJy4i1ZFe4XQ8IBIWDlF2F3KEPK245xIaEc4YgL-rvI9dR2ijmM37xVmyufm8UQgx8vU7kB39URpxeUHrPHWzptPV4eXa0Dvq-K6L49IY2WKpc2OLduWXlhUXkziw8ScZMG8YWJknnDda78tpspbO1fH9gp_wXEbwouXQ==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFoJhoARmgrq9kmz_iO0KNGCj3ox278xHKB5oHQxqycyLsEcK8dXuBTWkceebV-4UUeftbM4bOugFNb_9QL9EQyZ3HNueb5Xz7SPkT5HirpsjQjrOM4s_nDR2Ta8TAte70W2nERZO4KvE2Ao6Cuw5bkRiSb)
- [scilit.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5wLrGOox1fT_yNwSHpUv5-VEYdNJbUZEOnIPJQ6MoPT4oCTy5Gyi_TMdfJ3-STvof3WvkkE6Bfl_Xjbm-5Kp7h8_GlVJkir5eqvMv1fr8LTXxw2VYMKPtdVtuUbxqpgA37QFwwa18jDvwhHC0efkdziVXUYdQ1isGCw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG1F80qco1fg22hFd69KmJItlClhNt6u1J11aC_UN2716MzEgPFRjOnkWZLcOaFazENCrMSXAR_4hzwpb6GuuuNbE_6S91IgjVQORg_hJtRMMCNXc4caWubP-maqU51jrqO1Kfx7RXRYg0knEBuGbo=)
- [hal.science](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEWmQRUkIl_EIUwpr7Vba7trQJykfiatwll2-9NPRnHyVvV3mKeX7V6F4xV7nqCZoW53eTtuOsFJGOUCSeSSh-vCoJH7Z1gWKGspydAuDcTRjHuv1spQw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4dKrXFNbs_LYEe3nM23zmmCLxKlzzAEhTyRnmtRz6auJMM_LQHBWzvIOXBmwdzj4tSSASosKUX5JuJDd5hMHb8gLgfADP5LzaYtFAZahDR85MSr_i9glHOd8HEIuTXc9tf-WUe0tMAJ2YVoUehdfYMOIQ)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEgPDgRvEcOFTkIBDI6gvjZzs6tqnMwlYen3i0rqdSsoApfWg9Hy6RDn6sHUkTbGZB2-c-ZveVroQSFZ2Z42LyYUX5zUAVJbdF6r3TEHlppqXrUcCqlLbOliNy3eYZW56QEkUFT3ARHX2fVJDzZIwQmBgxDFfV08Ta1h4iKU42a9S8RnIvaatTpQlxMovcoGEHv6rl_yowar9eoRXKDmxHV0hKzbd6pU07eNUc=)
- [piquemalresearch.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG5BGxuXo7JxlFz9GNRB9SbkS0evsZi572QPLG3wh883ROgVDu4lxxKni05WP-UdcFluYm0-XZqbgo90_PxC-GjB2Yvd_w_FscCOWBnYs2mc3iOp_aiZBi_JOKmk0gtfnOLlu_wY6C7V8c9vqT8wwymGIKyxSqGmEfqC7FuqY3IBiGy1dA6ZMqCQ4z57ZdH9Qww_QxBr7mPG4wypNcx0Tnx5edTU4hM84sGMQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHqbGGhLazRK8dCYUXOZm5GHrcrqilXriQUUXbG3vF4DGgOqf_phAs3cPhs0IZT7jCAySfj6reMw2l-sIDMQ-byxmmOWpCIqQuZgkA2JxKdOIajFE_8vg==)
- [bsky.app](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGdyO6lmCmaHjJrrHtw6bJWTpYPr8WnrptCaoJHNYJz5L_FiLdn2K5mpkxSDMr0tpc3Kx77XSVumM6Yl7bwNnXiy581bfDDS9frPsM-lVY0MM2GyQ-6LgacYSDOCdm-XLmwmEA-pABppd_sH6Q=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF_wneh01V4ABbTYYOxU4MPMTuwfYhc0EmJczcd7jpzFd_JfoKo2iXFM40FAIZDaCi9Dz07clTf2ggPqaGtx9FxkQsWdLXA3pZqZjOh2bNvvd4btZC7TctxqQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEU3Q3Db5ND-igFPvOUMfzT4yeiPmCeEm-P4OMIXTrYNuUHeVvaKSVXMdovIbkigXa6uQW9PftmWvvxP_ZkVBiazeMqUSCnpbhJscrmsYVIpKUhvRmhYJhdxA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEEhHzj27G2RGDXpYJXHFZD35ulLo4S2SadhQFWxksp46eb7vnmHLKerN0rimwEc33zdwkuqC8zgJcK8lJOr01Fx1OPFgUuX5Q4q6uPQjQsQ78sA6XhPA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZk-feIr5CLco8NmwQBUX8f_fqCqd4VsqbBiWXTM3_fpmOGwoMJIcCNBhAB7BNlOsRjtv54e14ZQmG2U0HrGHqQKdHr_kVfoXwDIbPHheoxGvoiVE8Tr_-)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFohfpygb-NwATDCoGSffa3bIIbm17ZiyA2fDHS0uyR8T_xkCM2jy5jeg019A05X7PD5wJkMnL4GqVGjpbfSoW1YTBDOSeEZcq4kZDK54aD8VUrHJJpEQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1ta8PDf-Islpso-dwf3xr2l-mbScwPaUV5md3vP99oz6ZQDpYp3Osfjff3o0NVziqCJfxU1EFv2HFY1zoxi3PYa3cD7GtXoOCo6zdrN60Wq5KrlvS)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEeKPPonN9NoK3H-TXlifLCHxLMA91tdY53V4InGS9hta1_on2yBTQ4JeP-qXv1pex8XwuXkqR25R_EIDJqE9M-2LBAbrYUnMJB99veXNbpBKmUJz1tZcsCh5Y=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFdTR6fxbyWlrqq3UaEB4SolVI5_RQi49EbzGtrCT9uUZCQOvEFrypbOdEr-FhB1lS-uXKh8vMt8PsYXcsGZhDSebGff8ncG0AOAZL-Vc1xmVpa0av4V8LUQYt0N5dnHIGNeWIqdkzYtQJuHSdmHvsV-6t9)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGg6UpXHPZNoT1mlubSpar1KK3Ne5mz90r3shBAM3d-wJe8TsDRYOTxwMGoc8_qQxyLlHNm9IoLMPzNdYmnov60Kbs7Nzppaovq6kkZniZoesUq-6g6_qLIMeL24xdwwe7_S4lUHLvxzm17YvZVcAYo1sCuCkIhDz_r9czR4lwzjxtO)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFW7ZQFXG6MZt4PoL9XDZ4iZr68kRt7nPrDiq9ar4U6r6LAHRGOQJXbDMmQJwAQF4ryYlXX0wmujnpahdXKmqR8yLT1mgIsw5cjjNJaCH9dZinZcT_S0HA4w86g_i-CJdxLSKQV9FmskA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQECx7W2P30Ep1FJNNQ12LiqVdK87UFmBcdtEKxgvoc5hTjO-4k5KWZWmlMlET0LuVOatCMJ-xTfJ0yMPyxT0VVEXZ2TiIkwP-f9aTe0PEpnUDk7KZ8q8ePOVQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFAutR02bH5hfjVg9NmqN8Npixk20zph-rmQeNPzKcSQ3RcTjldm4ihT4rfd7nKkah3TVJwhDOT-1GfkpbKKVknSQ0PMoLgEa5E7cOPZQVbMEpQQ_Y4OvNHOO5BqcyyYBatz-ZGTUBN9dCXXCyFJnuFDOb1YmcLwrrNparyY-SzoElfyodjkrZ2XvdaVNUHbvp0FU5HQ9w-2uDn4NrBxw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEG5o8O1H6V4J0bU1ANulkbeFCsvJOW_BPLakRKHshgNxAIzaqlNR0MwEVtSh0Hz3o-7B3TPiUqFZhC96t6bEiPxo1qEnBTuR2HOyyZdc2pFr8_BvWZ6MZf3DN7Xo6n9itB8uh97iSsv_Tjkhdj6WIpzaUhLUc2stk5k5kZBCAk1xvGVOFj-agQK0ukYtkoS4Yf_NWQnMQx1s0R0y4gpMw=)
- [vu.nl](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQ4cnLkZJuiONftYDzw1OaUTqVsrT1_wIh-s4ZH-lnB-Ob3IOfc4m-oielTkHkpb0sB3EOL13uxGvdIdZFUR4Pd3yZpTeeMsWCXh69tkM95v665TcgKeqRgcXH1_f60PqZpaa4p1dtBAdONyg9I1UUhrW624fZfEXxa0WtcAZ2zJsjIWLUURceS_py9LWaegeacm9zRiE3mEKiJIqGhg==)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH5ke-lmEHLPHzjh7xJd6UnNbN1_zChqXI7-JNJe-usly29K7rbyFm-U21uyXW3Jec9-z8xvFpkLiOgCRLb5wGHrOqIhiZ0CSySG5ugVeFg2t5SgfP83rOxEzgBk5Y=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHeU0x_7OpZ6C8nIGFwjtaKzFl6-ekFnr5MkE-PVS-ZzCiiTG136eoyBCB3u1TLQyJ-uDN59ruYrrWjdUWoaJ7tL5KygTB8Iansymt_HJ5IB2qt24KJ)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1uuxkO-CJwlg1RuGcckXmeMX8T3-8FFR1ixGmCbQKWeQ7TXxwfx7wfLcFMIbsAYbGVCRsjZa99HesJBYEqu8DCuyXNA8rZKvo7zRKh9VUgWSgkbwiMyTNzW-m9aQ=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElcfSpQafi_fYcdgFZrasprqnSGcyFUVWTlFfvB5E9S8JpQzTixLHsW_peru5U2gRA8dcS_pB8vq6ZcZ8Du0XJzIwhbiGg-_UyDXGuwMQ4w7f4KFURpgDuqSLf)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHDYpaUF_GrYdhjZFlubic4FjYHHmhTpe9vKxTTSch3yFq05MC7MzNBapxDUo7R8fl3b-hb2yRvYbVnGLhL2QuK5B4qzA2X3LH2KGEaEfSB6xgJXtQ22FtmRg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGqzjYMp1YrR0ZBek8WV2Qkvkbh3cyYMxNTl5TSHD5oA8MwEaq_O4FMDeMwj5qdwzXllPWjLAS-ZPhA3xDFVKy7N9ipt6lz1mJojo8iD3uoq88u8qlufg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHLWVHAcA6lIDkJvQrIs17molkaIf-DCWHdQ0xu_o_fUj_ZfUOHVCUYSPdJvGZTf05mqKLKo1CRFIUWMwlvOdL19KuvPzCCdjnQxtSDIxzTdFwF4BttBN5Jlg==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGxEIYwBZYKzCs3FsCVLuWSIQoISars3FxB9CHdjOGVMKGJMwqpTSvdGixCgK_s4F3i3NylvSSAQ8UIKwUCczV4KY_J0nSekw5K9hRmA7QCEvYC2yH0f_jhsbowHoLBPgpMsHo=)
- [colabfit.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnorIe_fMzZCkFaWnOXkT750xjGqB7UCWynNIb54uuXWIZZBydr5zNRUapSB8YN6687r2ncXJF8WkXziUaToY3LyrrTrniHfKoU-7wtaltl5cWpC6lAJAFypqORNzpALyps2TiH5jeBOI=)
- [https://bytez.com/docs/arxiv/2312.01414/paper](https://bytez.com/docs/arxiv/2312.01414/paper)
- [https://www.osti.gov/pages/servlets/purl/1850785](https://www.osti.gov/pages/servlets/purl/1850785)
- [https://preprints.kavlimeetings.org/2021/07/13/learning-intermolecular-forces-at-liquid-vapor-interfaces/](https://preprints.kavlimeetings.org/2021/07/13/learning-intermolecular-forces-at-liquid-vapor-interfaces/)
- [https://chemrxiv.org/doi/10.26434/chemrxiv-2025-p7r0r](https://chemrxiv.org/doi/10.26434/chemrxiv-2025-p7r0r)
- [https://arxivdaily.com/thread/76901](https://arxivdaily.com/thread/76901)
