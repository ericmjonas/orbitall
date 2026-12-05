# Gemini (gemini-4-carbon): search 3, Long-Range Electrostatics, Polarization, and Dispersion Cutoffs

*Gemini (gemini-4-carbon)'s literature search for area 3 of 13 of [its brainstorm](brainstorm.md), "Long-Range Electrostatics, Polarization, and Dispersion Cutoffs" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 12 min 43 s (59949 input and 30818 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched Google Scholar, arXiv, ChemRxiv, peer-reviewed chemistry/physics journals, machine learning conference proceedings (ICML, NeurIPS/EurIPS workshops), foundation-model benchmark papers, and computational chemistry research blogs from 2019 through December 2026 using queries spanning long-range electrostatics, radial cutoffs, message-passing oversquashing, charge equilibration (QEq) over-polarization, Latent Ewald Summation (LES), pairwise D3/D4 vs. many-body dispersion (MBD), and ion-pairing potentials of mean force (PMFs). Literature coverage of this area has exploded between 2024 and late 2026: finite-cutoff failures across vacuum gaps, active-site cavities, and vapor–liquid interfaces, MPNN oversquashing of polynomial decay tails, QEq metallic over-polarization, and pairwise dispersion errors in supramolecular complexes are all thoroughly documented with quantitative benchmarks. At the same time, major 2025–2026 condensed-phase studies provide important counter-evidence showing that in homogeneous, strongly dielectric-screened aqueous media, short-range equivariant models often match explicit long-range variants on bulk densities, RDFs, and concentrated ion-pair PMFs—while still failing sharply on absolute ion solvation free energies, dilute ion separation, and interfacial polarization. Our search also uncovered three failure modes not listed in the Step 1 brainstorm (spurious polar-solvent "metallization" at interfaces, asymptotic fragment non-additivity $\delta_\infty \neq 0$ at infinite separation, and Hirshfeld partial-charge partitioning underestimation), whereas our suspected failure mode of intermediate-range ($4.5\text{–}7\text{ Å}$) damping-zone ripples skewing condensed-phase salt-bridge CIP/SSIP populations has only indirect gas-phase/Hessian support and no direct condensed-phase PMF study yet.

## Finite Receptive-Field Blindness Across Cavities, Interfaces, and Dissociation Scans

- **When do short-range atomistic machine-learning models fall short?** — Shuwen Yue, Maria Carolina Muniz, Marcos F. Calegari Andrade, et al. (2021), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0031215`; URL: https://doi.org/10.1063/5.0031215.
  - **Claim:** Short-range atomistic ML potentials trained on known reference interactions reproduce condensed bulk liquid properties where long-range electrostatics cancel on average, but fail qualitatively on isolated clusters, vapor-phase energetics, and liquid–vapor coexistence properties. As the abstract states: *"Our analysis shows that while local representations are sufficient for predictions of the condensed liquid phase, the short-range nature of machine-learning models falls short in representing cluster and vapor phase properties."*
  - **What was tested:** Short-range Deep Potential (DeePMD) models benchmarked against an exact flexible SPC/E water reference across bulk liquid, vapor, and isolated water clusters.
  - **Relevance to us:** Gas and liquid phases; directly governs aqueous solvation clusters, droplet-trained molecular datasets, and desolvation/vaporization thermodynamics.
  - **Proposed fix:** Incorporates explicit long-range Ewald/Coulomb electrostatics alongside the short-range neural network (subsequently formalized as Deep Potential Long-Range, DPLR).
  - **Citation certainty:** checked.

- **Learning intermolecular forces at liquid–vapor interfaces** — Samuel P. Niblett, Mirza Galib, and David T. Limmer (2021), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0067565`; arXiv: `2107.06208`; URL: https://doi.org/10.1063/5.0067565.
  - **Claim:** Local-environment NNPs fail at inhomogeneous interfaces because broken translational symmetry prevents the isotropic cancellation of $R^{-1}$ and $R^{-6}$ tails that rescues bulk liquid simulations. Key quote: *"We find that neural network potentials based on local representations of atomic environments are capable of describing some properties of liquid-vapor interfaces, but typically fail for properties that depend on unbalanced long-ranged interactions which build up in the presence of broken translation symmetry."*
  - **What was tested:** Short-range Behler–Parrinello HDNNPs with and without explicit long-range electrostatics on an asymmetric dipolar fluid with exact known long-range forces and on revPBE-D3 ab initio water liquid–vapor slabs.
  - **Relevance to us:** Liquid and gas/interfacial phases; directly applies to water–vapor interfaces, hydrophobic pocket cavities, and membrane–water boundaries in biology.
  - **Proposed fix:** Yes—range-separating the potential so the neural network fits only short-range residuals while explicit slowly varying electrostatic terms handle long-range fields.
  - **Citation certainty:** checked.

- **Latent Ewald summation for machine learning of long-range interactions** — Bingqing Cheng (2025), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-025-01577-7`; arXiv: `2408.15165`; URL: https://doi.org/10.1038/s41524-025-01577-7.
  - **Claim:** Finite-cutoff MLIPs fail to transmit interactions across disconnected molecular dimers or inhomogeneous interfaces even when multi-layer message passing is used. Key quote: *"We demonstrate that in systems including charged, polar, or apolar molecular dimers, bulk water, and water-vapor interface, standard short-ranged MLIPs can lead to unphysical predictions even when employing message passing."*
  - **What was tested:** Short-range local and message-passing MLIPs (including CACE, MACE, and NequIP backbones) tested on charged, polar, and apolar organic dimers, bulk water dielectric response, and water–vapor interfaces against DFT and exact model references.
  - **Relevance to us:** Gas and liquid phases; directly covers organic dimers, charged species, and aqueous interfaces.
  - **Proposed fix:** Yes—Latent Ewald Summation (LES), which predicts hidden environment-dependent variables from local descriptors and passes them through a reciprocal-space Ewald sum trained purely on energies and forces at roughly $2\times$ the cost of a short-range MLIP.
  - **Citation certainty:** checked.

- **The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models** — Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. (2025), *arXiv*.
  - **Identifiers:** arXiv: `2505.08762`; URL: https://arxiv.org/abs/2505.08762.
  - **Claim:** Even when trained on $>100\text{ million}$ $\omega\text{B97M-V/def2-TZVPD}$ DFT calculations with multi-layer equivariant message passing, foundation models suffer an order-of-magnitude jump in error once intermolecular separations cross their ~6 Å radial cutoff. On the OMol25 intermolecular distance-scaling benchmark, `UMA-S-1.1` achieves a short-range ($<6\text{ Å}$) energy MAE of $0.47\text{ kcal/mol}$, which degrades nearly tenfold to $4.49\text{ kcal/mol}$ in the long-range ($>6\text{ Å}$) regime, with similar sharp increases across baseline MPNNs.
  - **What was tested:** `UMA` (`UMA-S`, `UMA-M`) and `eSEN` models evaluated on intermolecular distance-scaling scans partitioned at $6\text{ Å}$ against $\omega\text{B97M-V/def2-TZVPD}$ DFT references.
  - **Relevance to us:** Gas and supramolecular organic/biomolecular complexes; directly quantifies the cutoff wall in OMol25-trained foundation models used for drug-discovery non-covalent interactions.
  - **Proposed fix:** Identifies explicit long-range electrostatic and dispersion heads as a needed architectural extension beyond pure message passing.
  - **Citation certainty:** checked.

- **MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry** — Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2602.19411`; URL: https://arxiv.org/abs/2602.19411.
  - **Claim:** Local foundation MLIPs trained on OMol25 (`MACE-OMOL`) fail severely on electrostatically dominated biomolecular active sites, ionic hydrogen bonds ($3\times$ higher error), and $1/r$ alkali-halide dissociation curves: on the `PLA15` complete protein–ligand active-site benchmark ($259\text{–}584$ atoms), local `MACE` incurs an MAE of $\sim 29.9\text{ kcal/mol}$ versus $\sim 3.5\text{ kcal/mol}$ for `MACE-POLAR-1`. Key quote: *"Accurate modelling of electrostatic interactions and charge transfer is fundamental to computational chemistry, yet most machine learning interatomic potentials (MLIPs) rely on local atomic descriptors that cannot capture long-range electrostatic effects."*
  - **What was tested:** `MACE-POLAR-1` (`M` and `L`) compared against local `MACE-OMOL`, `UMA-S-1P1`/`UMA-M-1P1`, `ORBMOL`, `SO3LR`, `AIMNet2-NSE`, and `g-xTB` across `PLA15` (DLPNO-CCSD(T)), `S30L`, `X23-DMC`, `GSCDB138`, solvated $\text{Fe}^{3+}/\text{Fe}^{2+}$ redox pairs, and $\text{Cl}_2/\text{Cl}^-$ dissociation.
  - **Relevance to us:** Gas, liquid, and solid phases; directly targets protein–ligand active sites (`PLA15`), drug-like host–guest complexes (`S30L`), organic crystals (`X23`), and solvated ions.
  - **Proposed fix:** Yes—extends MACE with Gaussian-basis atomic charge/spin multipole expansions updated via two non-self-consistent polarizable field iterations and global Fukui charge/spin equilibration, learned solely from energy and force labels.
  - **Citation certainty:** checked.

- **Benchmarking Protein–Ligand Interaction Energy** *(Blog)* — Ishaan Ganti (2025), *Rowan Scientific Blog*.
  - **Identifiers:** URL: https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy.
  - **Claim:** In an independent benchmark of protein–ligand active-site interaction energies (`PLA15`, 15 complexes with charged sidechains and ligands), all tested general-purpose NNPs trail the modern semiempirical tight-binding method `g-xTB` ($6.1\%$ mean absolute percent error): OMol25-trained models (`UMA-s`, `UMA-m`, `eSEN-OMol25-sm-conserving`) hover around $\sim 11\%$ error with `UMA-m` systematically overbinding, while `AIMNet2` (tested with both naive Coulomb and damped shifted-force DSF cutoffs) and `Egret-1` exhibit $\sim 25\%$ error and `ANI-2x`/`Orb-v3` perform worse.
  - **What was tested:** `ANI-2x`, `AIMNet2` (naive and DSF), `Egret-1`, `eSEN-OMol25-sm-conserving`, `UMA-s`, `UMA-m`, `Orb-v3`, and `g-xTB` against fragment-based DLPNO-CCSD(T) reference interaction energies on `PLA15`.
  - **Relevance to us:** Biomolecular/medicinal chemistry (protein–ligand active-site complexes with explicit formal charges).
  - **Proposed fix:** Suggests empirical systematic-offset corrections for `UMA-m` or using `g-xTB` until polarizable long-range foundation NNPs mature.
  - **Citation certainty:** checked.

- **Generalization of long-range machine learning potentials in complex chemical spaces** — Michał Sanocki and Julija Zavadlav (2026), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/D5DD00570A`; arXiv: `2512.10989`; URL: https://doi.org/10.1039/D5DD00570A.
  - **Claim:** Standard random train–test splits hide long-range cutoff failures; under biased chemical-space splits designed to probe out-of-distribution generalization across porous coordination environments, short-range MLIPs degrade sharply whereas explicit long-range corrections substantially improve transferability to unseen chemical motifs.
  - **What was tested:** Strictly local, message-passing, and LES/long-range-augmented MLIPs evaluated under biased train–test chemical-space splits on metal–organic frameworks against DFT references.
  - **Relevance to us:** Solid/porous hybrid organic–inorganic phase; demonstrates a general transferability mechanism across cavities and heterogeneous pore environments directly analogous to protein binding pockets and organic solvates.
  - **Proposed fix:** Yes—combining explicit long-range electrostatic modules (such as LES) with biased chemical-space diagnostic splits.
  - **Citation certainty:** checked.

## MPNN Oversquashing, Polynomial Decay Mismatch, and Long-Range Coupling Attenuation

- **Ewald-based Long-Range Message Passing for Molecular Graphs** — Arthur Kosmala, Johannes Gasteiger, Nicholas Gao, and Stephan Günnemann (2023), *Proceedings of the 40th International Conference on Machine Learning (ICML)*.
  - **Identifiers:** arXiv: `2303.04791`; URL: https://proceedings.mlr.press/v202/kosmala23a.html (arXiv URL: https://arxiv.org/abs/2303.04791).
  - **Claim:** Spatial radial cutoffs in standard MPNNs truncate long-range physical interactions in large organic molecules and periodic slabs, while simply enlarging real-space cutoffs causes cubic neighbor-count explosion and message dilution.
  - **What was tested:** `SchNet`, `DimeNet++`, `PaiNN`, and `GemNet-T/dT` with and without Ewald message passing on the `OE62` dataset (large organic crystals/molecules up to 174 atoms) and `OC20` against DFT references.
  - **Relevance to us:** Gas and solid/surface phases; `OE62` consists of diverse medium-to-large organic molecules where intramolecular non-bonded tails matter.
  - **Proposed fix:** Yes—Ewald Message Passing (`EwaldMP`), which passes non-local messages via structure-factor embeddings in Fourier space.
  - **Citation certainty:** checked.

- **Analyzing Atomic Interactions in Molecules as Learned by Neural Networks** — Malte Esders, Thomas Schnake, Jonas Lederer, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01424`; arXiv: `2410.13833`; URL: https://doi.org/10.1021/acs.jctc.4c01424.
  - **Claim:** Higher-order explainable-AI attributions reveal that standard MPNNs (`SchNet`, `PaiNN`) fail to recover the physically correct polynomial distance decay of non-bonded atomic interactions, and models that mislearn this decay produce unstable MD trajectories despite achieving very low test-set energy and force errors. Key quote: *"Models that deviate too far from known physical principles produce unstable MD trajectories, even when they have very high energy and force prediction accuracy."*
  - **What was tested:** `SchNet` and `PaiNN` analyzed via XAI interaction-attribution decompositions across organic molecules and biomolecular fragments against quantum-chemical reference interactions and MD stability tests.
  - **Relevance to us:** Gas-phase organic molecules and flexible peptides; connects mislearned long-range decay tails directly to MD trajectory crashes.
  - **Proposed fix:** Yes—architectural priors enforcing physical polynomial distance decay of interatomic couplings.
  - **Citation certainty:** checked.

- **Machine learning global atomic representations with Euclidean fast attention** — J. Thorben Frank, Stefan Chmiela, Klaus-Robert Müller, and Oliver T. Unke (2026), *Nature Machine Intelligence*.
  - **Identifiers:** arXiv: `2412.08541`; URL: https://arxiv.org/abs/2412.08541.
  - **Claim:** Finite-cutoff MPNNs fail on chemical systems where the relative positions and orientations of distant functional groups govern the potential energy surface, because multi-hop local message passing attenuates directional geometric information across long graph paths or fails outright across empty space. Key quote: *"We empirically demonstrate that EFA effectively captures diverse long-range effects, enabling EFA-equipped MLFFs to describe challenging chemical interactions for which conventional MLFFs yield incorrect results."*
  - **What was tested:** Conventional cutoff-limited MPNNs versus Euclidean Fast Attention (`EFA`)-equipped models on `MD17`, `MD22` (large supramolecular/biomolecular complexes), `3BPA` (drug-like rotor), and the `4G-HDNNP` nonlocal charge-transfer benchmark (`Au2/MgO`, carbon chains).
  - **Relevance to us:** Gas and condensed phases; directly tested on drug-like molecules (`3BPA`) and large biomolecules/supramolecules (`MD22`).
  - **Proposed fix:** Yes—Euclidean Fast Attention (`EFA`) with $\text{SO}(3)$-equivariant Euclidean rotary positional encodings (`ERoPE`), achieving global all-to-all atomic communication at $\mathcal{O}(N)$ linear cost.
  - **Citation certainty:** checked.

- **Machine Learning Multiscale Interactions** — Àlex Solé, Sergio Suárez-Dou, Albert Mosella-Montoro, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2605.25710`; URL: https://arxiv.org/abs/2605.25710.
  - **Claim:** Increasing either the radial cutoff or the number of message-passing layers in local `SO3krates` fails to recover DFT interatomic Hessian couplings across $25\text{–}60\text{ Å}$ in `Ace-Ala15-NMe` polypeptides, with couplings decaying far short of the nominal receptive field $L \times r_c$. Crucially, existing long-range schemes (`Ewald` message passing, `RANGE`, and `SO3LR`) also fail to match the DFT Hessian distance profile, exhibiting *"oscillatory behaviour, anomalous intermediate-distance structure, and unphysical flattening at long range"* because they propagate scalar or coarse global signals without preserving distance-resolved many-body couplings.
  - **What was tested:** `SO3krates`, `MACE`, `PaiNN`, `SO3krates-Ewald`, `RANGE`, `SO3LR`, and `MuSE`-augmented models on $\alpha$-helical and unfolded `Ace-Ala15-NMe` polypeptides (Hessians and coil-to-helix MD folding), `MD22`, and molecule–graphene nanostructures (`TEA2023`) against DFT references.
  - **Relevance to us:** Gas and interfacial phases; directly demonstrates both MPNN oversquashing and long-range-module Hessian artifacts on polypeptide secondary-structure folding (`Ace-Ala15-NMe`) and `MD22` biomolecules.
  - **Proposed fix:** Yes—Multiscale Structural Ensemble (`MuSE`), using smooth Soft Coarse-Graining Pooling across hierarchical spatial scales, reducing energy MAE by $38.0\%$ (`SO3krates`), $10.2\%$ (`PaiNN`), and $43.9\%$ (`MACE`) and accelerating helical H-bond formation.
  - **Citation certainty:** checked.

- **NEMORA: Neural Equivariant Multipole Operators for Long-Range Atomistic Learning** — Jay L. Kaplan, Samuel Varner, Rebecca Willett, and Juan J. de Pablo (2026), *arXiv*.
  - **Identifiers:** arXiv: `2610.10776`; URL: https://arxiv.org/abs/2610.10776.
  - **Claim:** Equivariant GNNs suffer from truncated long-range information flow under finite cutoffs and from oversmoothing and oversquashing when message-passing layers are stacked, while existing analytic or Fourier long-range heads restrict communication to scalars or uncoupled angular channels.
  - **What was tested:** Symmetry-constrained and unconstrained short-range equivariant backbones with and without `NEMORA` and competing long-range extensions across non-local benchmarks up to hundreds of thousands of atoms.
  - **Relevance to us:** General molecular and condensed-phase mechanism directly affecting polar/charged organic and biomolecular simulations at scale.
  - **Proposed fix:** Yes—`NEMORA`, a linear-time $\mathcal{O}(N)$ neural equivariant generalization of the Fast Multipole Method (FMM) that couples angular channels hierarchically, cutting force and energy errors on non-local benchmarks by $>1$ and up to $3$ orders of magnitude over short-range backbones.
  - **Citation certainty:** checked.

## Static Local Charges, Charge-Partitioning Bias, and QEq Metallic Over-Polarization

- **A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer** — Tsz Wai Ko, Jonas A. Finkler, Stefan Goedecker, and Jörg Behler (2021), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-020-20427-2`; arXiv: `2009.06484`; URL: https://doi.org/10.1038/s41467-020-20427-2.
  - **Claim:** Both second-generation (strictly local) and third-generation (locally predicted partial-charge) NNPs fail when distant chemical modifications or global ionization induce non-local charge redistribution across conjugated organic chains or clusters. Key quote: *"Most of the established methods, however, rely on local properties and are thus unable to take global changes in the electronic structure into account, which result from long-range charge transfer or different charge states."*
  - **What was tested:** 2G, 3G, and 4G-HDNNPs tested on conjugated carbon chains ($\text{C}_{10}\text{H}_2$ and protonated $\text{C}_{10}\text{H}_3^+$), $\text{Ag}_3^{+/-}$, $\text{Na}_8/\text{Na}_9^+\text{Cl}_8$, and $\text{Au}_2$ on $\text{MgO}(001)$ against DFT.
  - **Relevance to us:** Gas and solid/interfacial phases; directly demonstrates why locally predicted atomic charges fail for conjugated organic ions and distant substituent/protonation effects.
  - **Proposed fix:** Yes—`4G-HDNNP`, predicting environment-dependent electronegativities solved globally via charge equilibration (QEq) prior to short-range atomic energy evaluation.
  - **Citation certainty:** checked.

- **Incorporating long-range electrostatics in neural network potentials via variational charge equilibration from shortsighted ingredients** — Yusuf Shaidu, Franco Pellegrini, Emine Küçükbenli, et al. (2024), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-024-01225-6`; URL: https://doi.org/10.1038/s41524-024-01225-6.
  - **Claim:** Local-descriptor NNPs completely miss the asymptotic $1/R$ DFT tail of dissociating ion pairs ($\text{Na–Cl}$ dimer) and multi-charge-state PESs, while naive non-variational QEq implementations incur high cost or require arbitrary reference charge targets.
  - **What was tested:** Local-descriptor NNPs (`PANNA`) vs. variational QEq-augmented NNPs on `4G-HDNNP` benchmark sets (organic carbon chains, ionic clusters) and solid, liquid, and gas-phase $\text{NaCl}$ against DFT.
  - **Relevance to us:** Gas, liquid, and solid phases; directly relevant to counterion dissociation ($\text{Na}^+\text{Cl}^-$) and variable-charge organic chains.
  - **Proposed fix:** Yes—a variational QEq formulation built from shortsighted local ingredients that can be trained end-to-end on energies and forces alone without reference partial-charge supervision.
  - **Citation certainty:** checked.

- **Pushing charge equilibration-based machine learning potentials to their limits** — Martin Vondrák, Karsten Reuter, and Johannes T. Margraf (2025), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-025-01791-3`; URL: https://doi.org/10.1038/s41524-025-01791-3.
  - **Claim:** Global QEq layers inside ML potentials inherit the fundamental metallic-polarizability pathology of classical QEq, equalizing chemical potential across insulating gaps or macroscopic lengths without a band-gap penalty. Key quote: *"However, we also find that some pathologies of conventional QEq carry over to the ML variants in the form of spurious charge transfer and overpolarization in the presence of static electric fields."*
  - **What was tested:** Kernel Charge Equilibration (`kQEq`) coupled with local short-range potentials (`GAP`) across prototypical molecular/cluster systems with varying total charges and external static electric fields against DFT.
  - **Relevance to us:** Gas and condensed phases; directly confirms why global QEq heads over-polarize extended biomolecules, zwitterions in pocket electric fields, and separated fragments.
  - **Proposed fix:** Diagnoses the breakdown of unconstrained QEq and motivates constrained/fragment-localized or self-consistent density-response formulations.
  - **Citation certainty:** checked.

- **Long-Range Interactions in High-Dimensional Neural Network Potentials: A Benchmark Study for Small Organic Molecules** *(includes newly found charge-partitioning failure mode)* — Nguyen Thien Phuc Tu, Alexander L. M. Knoll, Jörg Behler, and Christopher N. Rowley (2025), *The Journal of Physical Chemistry B*.
  - **Identifiers:** DOI: `10.1021/acs.jpcb.5c05387`; ChemRxiv: `10.26434/chemrxiv-2025-qt1rr`; URL: https://doi.org/10.1021/acs.jpcb.5c05387.
  - **Claim:** Beyond pure short-range truncation, 3G/4G long-range NNPs trained on DFT partial charges suffer a systematic **charge-partitioning scheme bias** (not in our Step 1 brainstorm): Hirshfeld-derived charges systematically underestimate long-range electrostatic interactions between organic molecules, and dimer curves also fail near the cutoff boundary unless the transition zone is explicitly sampled. Key quote: *"Notably, electrostatic interactions derived from Hirshfeld charges tend to underestimate long-range effects, whereas the minimal basis iterative stockholder (MBIS) charges yield more accurate interaction trends. For reliable modeling of molecular dimers, the training set must capture both the dissociation limit and the transition region near the cutoff radius."*
  - **What was tested:** Local 2G-HDNNPs vs. QEq + MLXDM-augmented HDNNPs (`CombineNet`, using Hirshfeld vs. MBIS charge supervision) evaluated on the `DES370K` gas-phase organic dimer benchmark against CCSD(T)/CBS references (achieving $0.59\text{ kcal/mol}$ MAE with MBIS + MLXDM).
  - **Relevance to us:** Gas-phase non-covalent interactions of drug-like small organic molecules (`DES370K`); explains why older Hirshfeld-supervised NNPs underbind polar organic dimers.
  - **Proposed fix:** Yes—`CombineNet`, pairing MBIS-supervised QEq electrostatics with neural XDM (`MLXDM`) dispersion and sampling both asymptotic and cutoff-transition dimer separations.
  - **Citation certainty:** checked.

- **A Universal Augmentation Framework for Long-Range Electrostatics in Machine Learning Interatomic Potentials** — Dongjin Kim, Xiaoyu Wang, Santiago Vargas, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01400`; arXiv: `2507.14302`; URL: https://doi.org/10.1021/acs.jctc.5c01400.
  - **Claim:** Short-range MLIPs (`MACE-OFF`, `NequIP`, `Allegro`, `CACE`, `CHGNet`, `UMA`) cannot predict molecular dipoles or Born effective charges and underperform on polar dipeptides and bulk organic liquids compared to LES-augmented counterparts trained on identical data (`SPICE`).
  - **What was tested:** `MACE`, `NequIP`, `Allegro`, `CACE`, `CHGNet`, and `UMA` with and without the standalone `LES` library on bulk water, polar dipeptides, $\text{Au}_2/\text{MgO}$, and `MACELES-OFF` vs. `MACE-OFF` on `SPICE` molecules and organic liquids.
  - **Relevance to us:** Gas and liquid phases; directly improves `MACE-OFF` on `SPICE` drug-like molecules, polar dipeptides, and bulk organic liquids.
  - **Proposed fix:** Yes—standalone `LES` plug-in library learning latent Ewald charges directly from $E$ and $\mathbf{F}$ without ambiguous DFT charge labels.
  - **Citation certainty:** checked.

- **Long-range electrostatics for machine learning interatomic potentials is easier than we thought** — Dongjin Kim and Bingqing Cheng (2026), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0316886`; URL: https://doi.org/10.1063/5.0316886.
  - **Claim:** Synthesizes evidence that training MLIPs explicitly on arbitrary DFT partial-charge partitions degrades electrostatic response, and identifies an unresolved **inhomogeneous dielectric-screening limitation** in latent Ewald models: extracting physical Born effective charges and polarization in periodic condensed phases requires a scalar high-frequency dielectric constant $\varepsilon_\infty$, which has no well-defined choice across heterogeneous interfaces (e.g., solid–water or protein–solvent boundaries).
  - **What was tested:** Perspective benchmarking LES-augmented MLIPs (`CACE-LES`, `MACELES-OFF`) against charge-supervised and short-range MLIPs on water, interfaces, polar dipeptides, and `SPICE`.
  - **Relevance to us:** Gas, liquid, and interfacial biomolecular systems; pinpoints both why DFT-charge supervision fails and where latent Ewald screening still faces fundamental limits at heterogeneous biological interfaces.
  - **Proposed fix:** Distills two minimal rules—environment-dependent Coulomb Ewald summation + training solely on $E/\mathbf{F}$ without DFT partial charges—while flagging spatially inhomogeneous $\varepsilon_\infty$ and multi-GPU autograd scaling of global Ewald sums as open challenges.
  - **Citation certainty:** checked.

- **Design Space of Self-Consistent Electrostatic Machine Learning Interatomic Potentials** — William J. Baldwin, Ilyes Batatia, Martin Vondrák, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2603.14700`; URL: https://arxiv.org/abs/2603.14700.
  - **Claim:** Viewing electrostatic MLIPs as coarse-grained Taylor expansions of DFT around a reference density exposes systematic failure conditions across existing designs: local-charge models omit nonlocal induction, truncated fixed-step models (such as 2-step `MACE-POLAR-1`) act as global MPNNs rather than true self-consistent equilibria, and unconstrained QEq models fail when higher-order response or insulating band-gap constraints govern charge redistribution.
  - **What was tested:** Local MACE, `MACE-QEq`, truncated fixed-point models (`MACE-POLAR-1`-style), `FixedPointSCF`, and `EnergyFunctionalSCF` evaluated on metal–water slabs, charged defects in $\text{SiO}_2$, and external electric fields against DFT.
  - **Relevance to us:** Liquid/interfacial water and general molecular electrostatics; clarifies exactly when fast two-step polarizable foundation models (`MACE-POLAR-1`) suffice vs. when full self-consistent multipole convergence is needed.
  - **Proposed fix:** Yes—self-consistent Kohn–Sham-like fixed-point multipole solvers (`FixedPointSCF` / `mace-scf`).
  - **Citation certainty:** checked.

- **Polarizable atomic multipoles for learning long-range electrostatics** — Yoonjae Park, Dongjin Kim, Daniel S. King, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2605.05746`; URL: https://arxiv.org/abs/2605.05746.
  - **Claim:** Isotropic point-charge (monopole-only) long-range heads fail to capture anisotropic permanent electrostatics (such as lone pairs and $\pi$-clouds) and directional polarization at water interfaces without expensive global SCF loops.
  - **What was tested:** `CACE`, `MACE`, `NequIP`, and `Allegro` augmented with latent monopoles, dipoles, and quadrupoles plus linear-response induced charges/dipoles on bulk water, interfacial water, $\text{Na}_{8/9}\text{Cl}_8^+$, $\text{Au}_2/\text{MgO}$, and hybrid organic–inorganic $\text{MAPbI}_3$ perovskite against DFT.
  - **Relevance to us:** Liquid and interfacial water plus organic–inorganic ionic solids; addresses anisotropic multipole electrostatics and linear-response polarization in explicit water.
  - **Proposed fix:** Yes—semi-local equivariant prediction of latent monopoles, dipoles, and quadrupoles combined with non-self-consistent linear-response induction.
  - **Citation certainty:** checked.

## Condensed-Phase Ion Solvation, Ion Separation, and Polar-Solvent Artifacts *(Includes Newly Found Failure Modes)*

- **False Metallization in Short-Ranged Machine Learned Interatomic Potentials** *(newly found failure mode)* — Isaac J. Parker, Mandy J. Hoffmann, William J. Baldwin, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2603.04228`; URL: https://arxiv.org/abs/2603.04228.
  - **Claim:** Uncovers a striking condensed-phase failure mode absent from our Step 1 brainstorm: at interfaces involving polar solvents like water, short-ranged MLIPs miss the macroscopic depolarizing electrostatic restoring force, producing unphysical long-range dipolar alignment far into the liquid and giant total-dipole fluctuations that collapse the electronic band gap of the simulated water layer ("false metallization"). Key quote: *"Here we reveal that neglecting long-ranged physics leads to spurious metallization of the water layer due to artificially large fluctuations of the total solvent dipole, similar to the electron rearrangement observed to prevent polar catastrophes at polar interfaces."*
  - **What was tested:** Short-ranged MACE and foundation MLIPs versus split-charge/long-range electrostatic MACE models and AIMD references on pure water–vapor slabs, $\text{Cu}$–water interfaces, and insulating $\text{TiO}_2$–water interfaces.
  - **Relevance to us:** Liquid/interfacial aqueous phase; directly affects any short-range MLIP simulation of inhomogeneous explicit water slabs, droplets, membranes, or macromolecular interfaces.
  - **Proposed fix:** Yes—explicitly including long-range Ewald/Coulomb electrostatics completely eliminates the spurious dipole fluctuations and restores the insulating water band gap.
  - **Citation certainty:** checked.

- **Can DFT-Trained Neural Network Potentials Reproduce Structure, Solvation, and Water-Exchange Properties in Aqueous Magnesium Solutions?** — Sebastian Falkner, Pablo Montero de Hijes, Christoph Dellago, and Nadine Schwierz (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01270`; arXiv: `2606.20105`; URL: https://doi.org/10.1021/acs.jctc.6c01270.
  - **Claim:** Local `MACE` potentials trained on revPBE-D3 and revPBE0-D3 accurately capture first-shell $\text{Mg}^{2+}$ octahedral hydration structure, diffusion, $\text{Mg–Cl}$ ion pairing, and millisecond-scale dissociative water-exchange rates, **but severely underestimate the experimental ion solvation free energy** due to missing long-range Born/electrostatic polarization tails. Key quote: *"In contrast, the NNP-derived solvation free energy significantly underestimates the experimental value, revealing a limitation of the present local NNP architectures for describing ion solvation thermodynamics."*
  - **What was tested:** Two `MACE` NNPs trained on revPBE-D3/zd and revPBE0-D3/zd DFT for aqueous $\text{MgCl}_2$ solutions evaluated via MD, metadynamics, and transition path/interface sampling against AIMD and experimental structural, kinetic, and thermodynamic data.
  - **Relevance to us:** Liquid aqueous phase with biologically essential $\text{Mg}^{2+}$ and $\text{Cl}^-$ ions (ubiquitous in kinases, polymerases, and RNA folding); shows local NNPs get local coordination and exchange kinetics right while failing on absolute ion hydration free energies.
  - **Proposed fix:** Recommends incorporating explicit long-range electrostatic treatments into the NNP architecture for quantitative ion solvation thermodynamics.
  - **Citation certainty:** checked.

- **Fortuitous Cancellation of Competing Effects in the Free Energy of Water Autoionization: Long-Range Electrostatics, System Size, and Nuclear Quantum Effects** — Samuel Varner, Yinan Xu, Yezhi Jin, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2611.08874`; URL: https://arxiv.org/abs/2611.08874.
  - **Claim:** In aqueous proton-transfer reactions generating separated $\text{H}_3\text{O}^+$ and $\text{OH}^-$ ions along hydrogen-bonded water wires, omitting explicit long-range electrostatics corrupts the potential of mean force beyond contact separation even when validation force errors look identical. Key quote: *"Long-range electrostatics raise the free energy at ion separations beyond 3 Å. Models with comparable force errors give substantially different free energy profiles in this region."*
  - **What was tested:** Deep Potential Short-Range (`DPSR`) vs. Wannier-based Deep Potential Long-Range (`DPLR`) combined with spectral adaptive biasing force enhanced sampling and path-integral NQEs on liquid $\text{H}_2\text{O}$ and $\text{D}_2\text{O}$ autoionization ($\text{p}K_w$).
  - **Relevance to us:** Liquid aqueous phase and acid–base/water-wire chemistry; directly demonstrates that static force MAE hides multi-$k_BT$ PMF errors whenever ions separate past $3\text{ Å}$ in water ($\text{p}K_a/\text{p}K_w$ simulations).
  - **Proposed fix:** Yes—using explicit Wannier-center long-range electrostatics (`DPLR`) alongside finite-size and nuclear quantum corrections.
  - **Citation certainty:** checked.

- **Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves** — Ericka Roy Miller, Vignesh Sathyaseelan, Dylan M. Gilley, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00719`; URL: https://doi.org/10.1021/acs.jctc.6c00719.
  - **Claim:** Foundation models lacking explicit atomic partial-charge resolution (`UMA`, `Orb`, `MACE`) fail catastrophically in electrostatically/repulsively dominated dissociation regimes—predicting spurious stable covalent bonds between two like-charged $\text{Cl}^-$ anions rather than $1/R$ Coulomb repulsion—whereas QEq-equipped `AIMNet2` recovers repulsion but still exhibits secondary asymptotic electrostatic and rDFT/uDFT spin-reference inconsistencies.
  - **What was tested:** `UMA`, `Orb`, `MACE`, and `AIMNet2` benchmarked against unrestricted and restricted DFT bond and ion dissociation curves.
  - **Relevance to us:** Gas-phase and ionic dissociation; directly relevant to halide counterions, leaving groups, and charged reactive intermediates in medicinal chemistry.
  - **Proposed fix:** Shows that explicit atomic partial-charge equilibration + physical Coulomb priors repair asymptotic ionic repulsion, though local charge/spin disambiguation requires architectural state variables beyond scalar global $Q$.
  - **Citation certainty:** checked.

- **SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table** *(newly found asymptotic non-additivity failure mode)* — Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2611.06237`; URL: https://arxiv.org/abs/2611.06237.
  - **Claim:** Exposes a critical **asymptotic size-consistency failure ($\delta_\infty = E_{AB}(\infty) - E_A - E_B \neq 0$)** across modern long-range and charge-conditioned foundation models: even when two molecular fragments are separated to infinity beyond all cutoffs, global charge equilibration or global $Q$ conditioning couples the disconnected fragments. On `SAPT10k`, `MACE-POLAR` and `AIMNet2` exhibit their largest non-zero asymptotic energy residuals on opposite-charge ion pairs, `UMA` exhibits large offsets even on like-charge pairs, and `SO3LR-T-M` is strictly additive for neutral pairs but retains finite residuals for charged fragments.
  - **What was tested:** `SO3LR-Tauri` (`S`, `M`, `L`), `MACE-POLAR`, `AIMNet2`, and `UMA` evaluated for size consistency on neutral and charged `SAPT10k` dimers, plus `PLA15`, `TorsionNet500`, organic reactions, pentapeptide $\text{p}K_a$, solvated proteins, lipid bilayers, and cisplatin–DNA crosslinks.
  - **Relevance to us:** Gas and condensed biomolecular phases; means naive binding/interaction energies computed as $E_{\text{complex}} - E_{\text{protein}} - E_{\text{ligand}}$ for ionized drugs and charged pockets carry systematic asymptotic offsets unless referenced against a separated supermolecule $E_{AB}(\infty)$.
  - **Proposed fix:** Recommends evaluating interaction energies using a separated-supermolecule reference ($E_{AB}(R) - E_{AB}(\infty)$) rather than isolated monomers when fragments carry net charge.
  - **Citation certainty:** checked.

## Pairwise Dispersion Overbinding vs. Many-Body Dispersion in Biomolecules and Supramolecules

- **Biomolecular dynamics with machine-learned quantum-mechanical force fields trained on diverse chemical fragments** — Oliver T. Unke, Martin Stöhr, Stefan Ganscha, et al. (2024), *Science Advances*.
  - **Identifiers:** DOI: `10.1126/sciadv.adn4397`; URL: https://doi.org/10.1126/sciadv.adn4397.
  - **Claim:** MLFFs trained solely on small "bottom-up" organic monomers and dimers fail to capture the collective long-range electrostatic and many-body van der Waals interactions that stabilize secondary and tertiary biomolecular folds in large peptides and solvated proteins. Key quote: *"Machine-learned force fields (MLFFs) offer similar accuracy as ab initio methods at orders-of-magnitude speedup, but struggle to model long-range interactions in large molecules."*
  - **What was tested:** `SpookyNet`-based `GEMS` models (with explicit Coulomb + dispersion tails) trained with vs. without large "top-down" solvated protein fragments at the `PBE0+MBD` level on polyalanine folding (`Ace-Ala15-NMe`), solvated `Crambin` ($>25{,}000$ atoms), and vibrational spectra.
  - **Relevance to us:** Gas and explicit-water biomolecular phases; shows both long-range functional forms and `PBE0+MBD` many-body dispersion supervision on larger fragments are needed to prevent helix/protein unfolding artifacts.
  - **Proposed fix:** Yes—combining explicit long-range electrostatics/dispersion in `SpookyNet` with multiscale "top-down" fragment sampling computed at `PBE0+MBD` (`GEMS`).
  - **Citation certainty:** checked.

- **Molecular Simulations with a Pretrained Neural Network and Universal Pairwise Force Fields** — Adil Kabylda, J. Thorben Frank, Sergio Suárez-Dou, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.5c09558`; ChemRxiv: `10.26434/chemrxiv-2024-bdfr0`; URL: https://doi.org/10.1021/jacs.5c09558.
  - **Claim:** Semi-local neural networks (`SO3krates`) require explicit long-range electrostatics and dispersion tails trained against many-body dispersion (`PBE0+MBD`) references to scale stably and accurately to solvated proteins, glycoproteins, and lipid bilayers ($200{,}000$ atoms) without bespoke system-specific `GEMS` retraining. (Note: subsequent analysis in Solé et al. 2026 showed `SO3LR`'s pairwise long-range tail still leaves qualitative oscillations in $25\text{–}60\text{ Å}$ polypeptide Hessians.)
  - **What was tested:** `SO3LR` evaluated on `QM7b` dipoles, `AlphaML` polarizabilities, neutral and charged `SAPT10k` dimers, polypeptide folding, and explicit-water MD of a protein, glycoprotein, and lipid bilayer against `PBE0+MBD` and experiment.
  - **Relevance to us:** Gas and condensed biological phases (peptides, proteins, glycoproteins, membranes, neutral/charged organic complexes).
  - **Proposed fix:** Yes—`SO3LR`, coupling semi-local `SO3krates` ($r_c = 4.5\text{ Å}$) with universal pairwise ZBL short-range repulsion, damped Coulomb electrostatics, and `PBE0+MBD`-trained dispersion.
  - **Citation certainty:** checked.

- **Benchmarking Universal Machine-learned Interatomic Potentials for Intermolecular and Noncovalent Interactions** — Kamal Singh Nayal, Ilkwon Cho, and Olexandr Isayev (2026), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv.15000203/v1`; URL: https://doi.org/10.26434/chemrxiv.15000203/v1.
  - **Claim:** Across 21 noncovalent interaction datasets referenced to CCSD(T)/CBS, continually training `AIMNet2` on 3.8 million additional dimers (`AIMNet2(2025)`) or scaling to `MACE-OMol` and `UMA-S-OMol` improves small-dimer H-bonding and $\sigma$-hole accuracy, **yet all five universal MLIPs still exhibit large errors on the extended supramolecular `S12L` and `L7` benchmarks**. Key quote: *"Nevertheless, the supramolecular S12L and L7 benchmarks show only marginal improvement, with all evaluated MLIPs exhibiting large errors driven by a small number of pathological complexes."*
  - **What was tested:** `AIMNet2(2023)`, `AIMNet2(2025)`, `MACE-OFF23(M)`, `MACE-OMol`, and `UMA-S-OMol` across 21 noncovalent datasets (including `S12L` and `L7` large $\pi$-stacked/host–guest complexes) against CCSD(T)/CBS.
  - **Relevance to us:** Gas/supramolecular organic complexes (`S12L`, `L7`) directly modeling large $\pi$-stacked drug–receptor and host–guest interfaces; also highlights how DFT dispersion reference floors (`D3BJ` vs. `VV10`) cap MLIP accuracy against CCSD(T).
  - **Proposed fix:** Partial—continual pretraining on 3.8M curated NCI dimers (`AIMNet2(2025)`) fixes short-range repulsive and $\sigma$-hole regimes, but does not resolve the `S12L`/`L7` large-complex dispersion/size-scaling errors.
  - **Citation certainty:** checked.

- **MBD-ML: Many-Body Dispersion from Machine Learning for Molecules and Materials** — Evgeny Moerman, Adil Kabylda, Almaz Khabibrakhmanov, and Alexandre Tkatchenko (2026), *PRX Intelligence*.
  - **Identifiers:** DOI: `10.1103/pv86-l9h7`; arXiv: `2602.22086`; URL: https://doi.org/10.1103/pv86-l9h7.
  - **Claim:** Pairwise `DFT-D3` and `DFT-D4` dispersion corrections commonly bolted onto MLIPs exhibit large, size-dependent force and energy deviations relative to non-local many-body dispersion (`MBD-NL`) across 825 `OMol25` organic molecules spanning 3 to 350 atoms and organic molecular crystals, because pairwise sums omit collective electrodynamic screening and high-order Axilrod–Teller–Muto terms. Key quote: *"The substantial deviations of DFT-D methods from MBD-NL, particularly for larger forces where accuracy is most critical, underscore the importance of many-body dispersion effects that pairwise approaches fundamentally cannot capture."*
  - **What was tested:** `MBD-ML` versus pairwise `D3` and `D4` dispersion corrections across 825 `OMol25` molecules ($3\text{–}350$ atoms) and organic molecular crystals against first-principles `MBD-NL` references.
  - **Relevance to us:** Gas-phase large drug-like/biomolecular structures (up to 350 atoms in `OMol25`) and organic molecular crystals (polymorphs).
  - **Proposed fix:** Yes—`MBD-ML`, a pretrained MPNN that predicts environment-dependent atomic $C_6$ coefficients and static polarizabilities directly from coordinates and feeds them into `libMBD` for full many-body dispersion energies, forces, and stresses.
  - **Citation certainty:** checked.

- **PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale** — Sebastian Dick, Peter Skopp, Alexander G. Donchev, et al. (2026), *arXiv*.
  - **Identifiers:** arXiv: `2612.04288`; URL: https://arxiv.org/abs/2612.04288.
  - **Claim:** External general-purpose MLIPs tested by D. E. Shaw Research fail to extrapolate interaction energies accurately from small training dimers to larger host–guest complexes and protein–ligand binding-site cutouts, exhibiting interaction-energy errors several times larger than `PENNe` relative to local coupled-cluster benchmarks.
  - **What was tested:** `PENNe` compared against DFT, MP2, and external pretrained MLIPs on large supramolecular host–guest complexes, protein–ligand cutouts (against local coupled-cluster references), bulk water, organic liquid densities, small-molecule hydration free energies, and unbiased folding of `CLN025`.
  - **Relevance to us:** Gas and explicit-solvent drug-discovery systems (host–guest complexes, protein–ligand cutouts, organic liquids, hydration free energies, miniprotein folding).
  - **Proposed fix:** Yes—`PENNe`, combining a short-range neural network with explicit physically motivated long-range electrostatic/dispersion functional forms trained directly on coupled-cluster and QM-derived data, scaling to $\sim 100{,}000$ atoms on one GPU.
  - **Citation certainty:** checked.

## Counter-Evidence: Where Short-Range Models Succeed or Explicit Long-Range Heads Show No Gain

- **MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules** — Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. (2025), *Journal of the American Chemical Society*.
  - **Identifiers:** DOI: `10.1021/jacs.4c07099`; URL: https://doi.org/10.1021/jacs.4c07099.
  - **Claim:** Purely short-range, neutral-molecule higher-order equivariant potentials (`MACE-OFF23` with $r_c = 5\text{ Å}$ / $10\text{ Å}$ receptive field, and `MACE-OFF24(M)` with extended $r_c = 6\text{ Å}$ / $12\text{ Å}$ receptive field) accurately predict condensed-phase organic liquid densities, heats of vaporization (where extending the cutoff from $5\text{ Å}$ to $6\text{ Å}$ lowers $\Delta H_{\text{vap}}$ MAE only modestly from $2.18$ to $1.75\text{ kcal/mol}$), molecular crystal lattice energies, `Ala3` explicit-water free-energy surfaces, and solvated protein dynamics without any explicit long-range Coulomb or dispersion tail. Remaining liquid-density outliers are traced to functional-group underrepresentation in `SPICE` rather than cutoff truncation.
  - **What was tested:** `MACE-OFF23(S/M/L)` and extended-cutoff `MACE-OFF24(M)` across torsion scans, organic liquids (densities and $\Delta H_{\text{vap}}$), organic crystals, explicit-water `Ala3`, peptide folding, and a solvated protein against $\omega\text{B97M-D3(BJ)}$ DFT and experiment.
  - **Relevance to us:** Gas, liquid, and solid phases of neutral drug-like organic molecules and peptides; shows $10\text{–}12\text{ Å}$ effective cutoffs capture homogeneous neutral condensed phases well (while remaining inapplicable to net-charged ions or unscreened cavities).
  - **Proposed fix:** Extended local cutoff (`MACE-OFF24`, $6\text{ Å}$ per layer) and expanded non-bonded cluster sampling (later superseded for charged/polar active sites by `MACE-POLAR-1`).
  - **Citation certainty:** checked.

- **Performance of Universal Machine-Learned Potentials with Explicit Long-Range Interactions in Biomolecular Simulations** — Viktor Zaverkin, Matheus Ferraz, Francesco Alesiani, and Mathias Niepert (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01828`; arXiv: `2508.10841`; URL: https://doi.org/10.1021/acs.jctc.5c01828.
  - **Claim:** Provides crucial counter-evidence (and a sobering benchmark warning): when equivariant Cartesian-tensor MPNNs (`ICTP`, ~10 Å effective cutoff) are trained on `SPICE-v2` with and without explicit Ewald/SPME electrostatics and two-body D4 dispersion, adding explicit long-range physics improves static OOD test benchmarks **but produces no systematic accuracy improvement in condensed-phase MD observables** across pure water, aqueous $\text{NaCl}$, `Ala3`, `Trp-cage`, and `Crambin`. Key quote: *"Long-range electrostatics show no systematic impact across systems. However, for Trp-cage, their inclusion yields increased conformational variability. Our results suggest that imbalanced data sets and immature evaluation practices currently challenge the applicability of universal machine-learned potentials to biomolecular simulations."*
  - **What was tested:** Equivariant `ICTP` models of varying capacity trained on `SPICE-v2` subsets with vs. without explicit Coulomb (Ewald/SPME) and D4 dispersion, tested on static benchmarks and MD of liquid water, aqueous $\text{NaCl}$, `Ala3`, `Trp-cage`, and `Crambin`.
  - **Relevance to us:** Explicit-solvent aqueous electrolytes and biomolecules (`Ala3`, `Trp-cage`, `Crambin`); shows that in bulk water where dielectric screening is strong ($\varepsilon \approx 80$), `SPICE-v2` dataset composition biases currently outweigh explicit $1/r$ tails for structural observables.
  - **Proposed fix:** Calls for balanced condensed-phase biomolecular training datasets and simulation-based benchmarks rather than relying on static test MAE or naive analytic pair tails alone.
  - **Citation certainty:** checked.

- **Short-Range Machine-Learning Potentials for Aqueous Electrolyte Solutions** — Lisa Hetzel and Christopher J. Stein (2026), *ChemPhysChem*.
  - **Identifiers:** DOI: `10.1002/cphc.70385`; ChemRxiv: `10.26434/chemrxiv-2025-2jdsh`; URL: https://doi.org/10.1002/cphc.70385.
  - **Claim:** Counter-evidence for concentrated aqueous ion pairing: compact short-range `MACE` potentials reproduce DFT solvation-shell RDFs and $\text{Na}^+/\text{Cl}^-$ cation–anion potentials of mean force (covering both the contact ion pair CIP and solvent-separated ion pair SSIP) across model sizes with deviations typically $<0.2\text{ kcal/mol}$—except for an overly aggressive single-layer/$8\text{ Å}$ zero-message-passing variant (`8-0`) that predicts a shallower CIP well, a higher CIP$\to$SSIP barrier, and crashes at $3.15\text{ ns}$.
  - **What was tested:** System-specific short-range `MACE` architectures of varying cutoff and layer depth benchmarked on aqueous $\text{NaCl}$ electrolyte solutions against reference DFT AIMD and experimental RDFs.
  - **Relevance to us:** Liquid aqueous salt solutions ($\text{NaCl}$ buffer); shows that at moderate/high ionic strength in bulk water, ionic and dielectric screening allow two-layer short-range `MACE` models to capture CIP/SSIP PMFs accurately (contrasting with dilute water autoionization in Varner et al. 2026 and absolute single-ion $\Delta G_{\text{solv}}$ in Falkner et al. 2026).
  - **Proposed fix:** Uses two-layer equivariant message passing rather than single-layer local descriptors to maintain both CIP/SSIP accuracy and $5\text{ ns}$ MD stability.
  - **Citation certainty:** checked.

- **Fast and flexible long-range models for atomistic machine learning** — Philip Loche, Kevin K. Huguenin-Dumittan, Melika Honarmand, et al. (2025), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0251713`; arXiv: `2412.03281`; URL: https://doi.org/10.1063/5.0251713.
  - **Claim:** Proves mathematically that earlier long-range descriptor formulations (`LODE`) suffered from redundant channels containing zero true long-range information as well as short-range contamination in the overlap region, and demonstrates that properly range-separated PME/Ewald implementations (`torch-pme`, `jax-pme`) eliminate both the short-range contamination and the computational bottleneck of long-range MLIPs.
  - **What was tested:** Range-separated Ewald, PME, and P3M models (`torch-pme`/`jax-pme`) benchmarked on point charges, organic/ionic benchmarks, and NVE liquid water MD.
  - **Relevance to us:** Liquid water and general periodic biomolecular simulations; diagnoses mathematical overlap contamination in early LODE descriptors and removes the speed penalty of PME in PyTorch/JAX NNPs.
  - **Proposed fix:** Yes—clean range separation via non-redundant potential/field projections in `torch-pme` and `jax-pme`.
  - **Citation certainty:** checked.

- **Long-Range Forces and Neural Network Potentials** *(Blog)* — Corin Wagen (2025), *Corin Wagen's Blog*.
  - **Identifiers:** DOI: `10.59350/cwagen.171145466`; URL: https://corinwagen.github.io/public/blog/20250816_long_range_forces_and_nnps.html.
  - **Claim:** Synthesizes architectural trade-offs across `MACE-OFF23/24`, `eSEN-OMol25` (noting `eSEN-OMol25-md` and `-lg` reach nominal $60\text{ Å}$ and $192\text{ Å}$ graph receptive fields yet cannot bridge vacuum gaps), `Nutmeg` (noting its precomputed Gasteiger/asteiger-like static charges prevent reactivity and perform poorly in bulk condensed phases), `AIMNet2`, and `Zaverkin et al.` (2025), highlighting the empirical paradox that explicit long-range heads clearly fix gas-phase ion/dimer curves yet repeatedly fail to beat short-range models on bulk water, `Ala3`, and `Crambin` MD observables due to dielectric screening.
  - **What was tested:** Critical technical synthesis comparing published and internal Rowan observations on `MACE-OFF23/24`, `Nutmeg`, `AIMNet2`, `eSEN-OMol25`, and `ICTP` across gas-phase dimers, bulk liquids, `Ala3`, and `Crambin`.
  - **Relevance to us:** Drug-discovery and biomolecular practitioners choosing between short-range (`MACE-OFF`, `eSEN`) and hybrid (`AIMNet2`, `Nutmeg`, `SO3LR`) models across gas vs. aqueous phases.
  - **Proposed fix:** None (analytical review framing when dielectric screening masks cutoff errors vs. when low-dielectric pockets and gas-phase ions expose them).
  - **Citation certainty:** checked.

## Not found

- **Intermediate-range (4.5–7 Å) damping-zone force ripples skewing condensed-phase salt-bridge CIP/SSIP equilibria and water-mediated pocket bridges:** We found **no published paper** directly measuring oscillatory mean-force ripples in the $4.5\text{–}7\text{ Å}$ switching/damping overlap zone of hybrid MPNN + Coulomb/D3/D4 potentials that distort contact ion pair (CIP) vs. solvent-separated ion pair (SSIP) populations of organic salt bridges ($\text{R–NH}_3^+\cdots{}^-\text{OOC–R}'$) or $\text{Na}^+\text{Cl}^-$ in explicit water. What the literature *does* contain is indirect gas-phase and latent-partition evidence pointing toward this seam:
  1. **Solé et al. (2026, `arXiv:2605.25710`)** observed *"oscillatory behaviour, anomalous intermediate-distance structure"* in gas-phase `Ace-Ala15-NMe` Hessian distance profiles of `SO3LR`, `Ewald`, and `RANGE`;
  2. **Tu et al. (2025, `10.1021/acs.jpcb.5c05387`)** reported that gas-phase organic dimer curves require dense training data in *"the transition region near the cutoff radius"* to prevent stitching artifacts;
  3. **Loche et al. (2025, `10.1063/5.0251713`)** proved mathematically that naive `LODE` features suffer *"short-range contamination"*; and
  4. A brand-new battery-electrolyte study (**Abibat Adekoya-Olowofela et al., Nov 2026, `arXiv:2611.37847`**) showed that in $\text{LiPF}_6/\text{EC}/\text{EMC}$ carbonate solutions, `MTP-LES` hides large opposing shifts of $-0.5\text{ eV}$ (long-range LES) and $+0.9\text{ eV}$ (short-range NN) between CIP and SSIP ensembles that cancel in the total energy. Whether imperfect cancellation in that $4.5\text{–}7\text{ Å}$ overlap zone systematically biases biomolecular salt-bridge PMFs or water-mediated ligand–pocket bridges remains an open, untested question.

```json
[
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
      "finite cutoff blindness in clusters and vapor phase"
    ],
    "claim": "Short-range ML potentials accurately reproduce condensed bulk liquid water where long-range electrostatics cancel isotropically, but fail on isolated water clusters and vapor-phase properties.",
    "evidence": "mixed",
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
      "finite cutoff failure at liquid-vapor interfaces",
      "unbalanced long-range forces under broken translational symmetry"
    ],
    "claim": "Local neural network potentials capture homogeneous bulk liquid properties but fail at dipolar fluid and ab initio water liquid–vapor interfaces where broken translational symmetry prevents cancellation of long-range interactions.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Latent Ewald summation for machine learning of long-range interactions",
    "authors": [
      "Bingqing Cheng"
    ],
    "year": 2025,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-025-01577-7",
    "arxiv": "2408.15165",
    "url": "https://doi.org/10.1038/s41524-025-01577-7",
    "kind": "journal",
    "failure_modes": [
      "finite receptive field blindness across molecular dimers and interfaces",
      "message passing failure across vacuum gaps"
    ],
    "claim": "Standard short-ranged MLIPs produce unphysical predictions for charged, polar, and apolar molecular dimers, bulk water dielectric response, and water–vapor interfaces even when employing message passing, which Latent Ewald Summation eliminates.",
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
    "doi": null,
    "arxiv": "2505.08762",
    "url": "https://arxiv.org/abs/2505.08762",
    "kind": "preprint",
    "failure_modes": [
      "intermolecular distance-scaling error jump beyond 6 Å cutoff"
    ],
    "claim": "On intermolecular distance-scaling scans split around a typical 6 Å cutoff, UMA-S-1.1's energy MAE rises nearly tenfold from 0.47 kcal/mol at short range to 4.49 kcal/mol at long range, with comparable degradation across baseline MPNNs.",
    "evidence": "failure",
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
      "local MPNN failure on charged protein-ligand active sites",
      "missing 1/r ionic dissociation tail",
      "supramolecular host-guest interaction errors"
    ],
    "claim": "Local MACE foundation models fail on complete protein–ligand active sites (PLA15 MAE ~29.9 kcal/mol) and 1/r alkali-halide dissociation tails, whereas adding polarizable long-range electrostatics in MACE-POLAR-1 cuts PLA15 error to ~3.5 kcal/mol and improves S30L host–guest MAE by 40%.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Protein–Ligand Interaction Energy",
    "authors": [
      "Ishaan Ganti"
    ],
    "year": 2025,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy",
    "kind": "blog",
    "failure_modes": [
      "protein-ligand active-site interaction energy errors",
      "systematic overbinding in OMol25 models",
      "poor accuracy of DSF/naive Coulomb charges in AIMNet2 on PLA15"
    ],
    "claim": "On the PLA15 protein–ligand benchmark against DLPNO-CCSD(T), all tested NNPs trail semiempirical g-xTB (6.1% MAPE), with OMol25 models around ~11% (with UMA-medium systematically overbinding) and AIMNet2 and Egret-1 around ~25%.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Generalization of long-range machine learning potentials in complex chemical spaces",
    "authors": [
      "Michał Sanocki",
      "Julija Zavadlav"
    ],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/D5DD00570A",
    "arxiv": "2512.10989",
    "url": "https://doi.org/10.1039/D5DD00570A",
    "kind": "journal",
    "failure_modes": [
      "poor out-of-distribution chemical-space transferability without long-range electrostatics"
    ],
    "claim": "Biased chemical-space train–test splits reveal that omitting explicit long-range interactions severely degrades out-of-distribution transferability across porous coordination environments compared to long-range-augmented MLIPs.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Ewald-based Long-Range Message Passing for Molecular Graphs",
    "authors": [
      "Arthur Kosmala",
      "Johannes Gasteiger",
      "Nicholas Gao",
      "Stephan Günnemann"
    ],
    "year": 2023,
    "venue": "Proceedings of the 40th International Conference on Machine Learning (ICML)",
    "doi": null,
    "arxiv": "2303.04791",
    "url": "https://arxiv.org/abs/2303.04791",
    "kind": "conference",
    "failure_modes": [
      "spatial cutoff truncation in MPNNs on large organic molecules"
    ],
    "claim": "Spatial radial cutoffs hamper standard MPNNs (SchNet, DimeNet++, PaiNN, GemNet) from learning long-range interactions in large organic molecules (OE62) and surfaces (OC20), which Fourier-space Ewald message passing mitigates.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Analyzing Atomic Interactions in Molecules as Learned by Neural Networks",
    "authors": [
      "Malte Esders",
      "Thomas Schnake",
      "Jonas Lederer",
      "Adil Kabylda",
      "Grégoire Montavon",
      "Alexandre Tkatchenko",
      "Klaus-Robert Müller"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01424",
    "arxiv": "2410.13833",
    "url": "https://doi.org/10.1021/acs.jctc.4c01424",
    "kind": "journal",
    "failure_modes": [
      "mislearned polynomial distance decay of atomic interactions",
      "MD instability despite low force MAE"
    ],
    "claim": "Explainable-AI interaction attributions show that SchNet and PaiNN often fail to learn the true polynomial distance decay of non-bonded interactions, leading to unstable MD trajectories despite high static energy and force accuracy.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Machine learning global atomic representations with Euclidean fast attention",
    "authors": [
      "J. Thorben Frank",
      "Stefan Chmiela",
      "Klaus-Robert Müller",
      "Oliver T. Unke"
    ],
    "year": 2026,
    "venue": "Nature Machine Intelligence",
    "doi": null,
    "arxiv": "2412.08541",
    "url": "https://arxiv.org/abs/2412.08541",
    "kind": "journal",
    "failure_modes": [
      "MPNN cutoff blindness and attenuation of distant orientational couplings"
    ],
    "claim": "Conventional cutoff-limited MPNNs yield incorrect predictions when distant relative atomic positions and orientations govern energetics across large molecules and nonlocal charge-transfer systems, whereas linear-scaling Euclidean Fast Attention recovers these effects.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Machine Learning Multiscale Interactions",
    "authors": [
      "Àlex Solé",
      "Sergio Suárez-Dou",
      "Albert Mosella-Montoro",
      "Silvia Gómez-Coca",
      "Eliseo Ruiz",
      "Alexandre Tkatchenko",
      "Javier Ruiz-Hidalgo"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2605.25710",
    "url": "https://arxiv.org/abs/2605.25710",
    "kind": "preprint",
    "failure_modes": [
      "MPNN oversquashing of long-range polypeptide Hessian couplings",
      "oscillatory intermediate- and long-range Hessian artifacts in Ewald, RANGE, and SO3LR"
    ],
    "claim": "On 25–60 Å Ace-Ala15-NMe polypeptide conformers, enlarging cutoffs or layers in local SO3krates fails to recover DFT long-range Hessian couplings, while Ewald, RANGE, and SO3LR introduce oscillatory intermediate-distance artifacts and unphysical long-range flattening.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "NEMORA: Neural Equivariant Multipole Operators for Long-Range Atomistic Learning",
    "authors": [
      "Jay L. Kaplan",
      "Samuel Varner",
      "Rebecca Willett",
      "Juan J. de Pablo"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.10776",
    "url": "https://arxiv.org/abs/2610.10776",
    "kind": "preprint",
    "failure_modes": [
      "MPNN oversquashing and oversmoothing at large layer depths",
      "scalar-only channel restriction in analytic long-range heads"
    ],
    "claim": "Equivariant GNNs truncate long-range interactions via finite cutoffs and suffer oversmoothing and oversquashing when stacked deep, whereas hierarchical Fast-Multipole-inspired NEMORA operators cut non-local force and energy errors by one to three orders of magnitude.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer",
    "authors": [
      "Tsz Wai Ko",
      "Jonas A. Finkler",
      "Stefan Goedecker",
      "Jörg Behler"
    ],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-020-20427-2",
    "arxiv": "2009.06484",
    "url": "https://doi.org/10.1038/s41467-020-20427-2",
    "kind": "journal",
    "failure_modes": [
      "local-charge blindness to nonlocal charge redistribution"
    ],
    "claim": "Both strictly local (2G) and locally predicted atomic-charge (3G) neural network potentials fail to capture global charge redistribution in protonated conjugated organic chains and doped clusters, motivating global QEq in 4G-HDNNPs.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Incorporating long-range electrostatics in neural network potentials via variational charge equilibration from shortsighted ingredients",
    "authors": [
      "Yusuf Shaidu",
      "Franco Pellegrini",
      "Emine Küçükbenli",
      "Ruggero Lot",
      "Stefano de Gironcoli"
    ],
    "year": 2024,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-024-01225-6",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-024-01225-6",
    "kind": "journal",
    "failure_modes": [
      "missing 1/R dissociation tail in local descriptor models"
    ],
    "claim": "Local descriptor-based NNPs fail to reproduce the long-range DFT tail of dissociating Na–Cl dimers and multi-charge-state PESs, whereas variational charge equilibration from shortsighted ingredients captures both gas-phase tails and condensed phases without charge targets.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Pushing charge equilibration-based machine learning potentials to their limits",
    "authors": [
      "Martin Vondrák",
      "Karsten Reuter",
      "Johannes T. Margraf"
    ],
    "year": 2025,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-025-01791-3",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-025-01791-3",
    "kind": "journal",
    "failure_modes": [
      "QEq metallic over-polarization under electric fields",
      "spurious nonlocal charge transfer in QEq MLIPs"
    ],
    "claim": "Machine-learned charge-equilibration potentials (kQEq) inherit the pathologies of classical QEq, exhibiting spurious nonlocal charge transfer and unphysical metallic over-polarization in static electric fields.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Long-Range Interactions in High-Dimensional Neural Network Potentials: A Benchmark Study for Small Organic Molecules",
    "authors": [
      "Nguyen Thien Phuc Tu",
      "Alexander L. M. Knoll",
      "Jörg Behler",
      "Christopher N. Rowley"
    ],
    "year": 2025,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.5c05387",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpcb.5c05387",
    "kind": "journal",
    "failure_modes": [
      "Hirshfeld partial-charge underestimation of long-range electrostatics",
      "cutoff transition-zone dimer artifacts when undersampled"
    ],
    "claim": "On DES370K small organic dimers against CCSD(T)/CBS, long-range HDNNPs supervised on Hirshfeld partial charges systematically underestimate long-range electrostatics compared to MBIS charges, and require explicit sampling of the cutoff transition region.",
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
      "inability of short-range MACE-OFF and MPNNs to capture dipoles, Born effective charges, and polar dipeptide electrostatics"
    ],
    "claim": "Augmenting short-range MLIPs with Latent Ewald Summation (including MACELES-OFF vs. MACE-OFF on SPICE) improves accuracy on polar dipeptides, bulk organic liquids, and dipole/Born effective charge predictions without training on explicit partial charges.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Long-range electrostatics for machine learning interatomic potentials is easier than we thought",
    "authors": [
      "Dongjin Kim",
      "Bingqing Cheng"
    ],
    "year": 2026,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0316886",
    "arxiv": null,
    "url": "https://doi.org/10.1063/5.0316886",
    "kind": "journal",
    "failure_modes": [
      "degradation from supervising on ambiguous DFT partial charges",
      "undefined inhomogeneous dielectric screening across interfaces in latent Ewald models"
    ],
    "claim": "Explicitly training on ambiguous DFT partial charges degrades long-range MLIPs relative to energy/force-only Latent Ewald Summation, while inhomogeneous high-frequency dielectric screening across interfaces remains an unsolved limitation of LES response extraction.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Design Space of Self-Consistent Electrostatic Machine Learning Interatomic Potentials",
    "authors": [
      "William J. Baldwin",
      "Ilyes Batatia",
      "Martin Vondrák",
      "Johannes T. Margraf",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.14700",
    "url": "https://arxiv.org/abs/2603.14700",
    "kind": "preprint",
    "failure_modes": [
      "incomplete polarization convergence in fixed-step electrostatic MLIPs",
      "higher-order response breakdown in coarse-grained electrostatic approximations"
    ],
    "claim": "Formulating electrostatic MLIPs as coarse-grained Taylor expansions of DFT reveals why local-charge, QEq, and truncated fixed-step models (like two-step MACE-POLAR-1) break down when self-consistent polarization or higher-order density response dominates.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Polarizable atomic multipoles for learning long-range electrostatics",
    "authors": [
      "Yoonjae Park",
      "Dongjin Kim",
      "Daniel S. King",
      "Nam H. Đào",
      "Roya Savoj",
      "Sebastien Hamel",
      "Xiaoyu Wang",
      "Bingqing Cheng"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2605.05746",
    "url": "https://arxiv.org/abs/2605.05746",
    "kind": "preprint",
    "failure_modes": [
      "isotropic monopole-only electrostatic limitations in interfacial water and polar media"
    ],
    "claim": "Isotropic monopole-only long-range schemes miss directional electrostatics and induction in interfacial water and hybrid perovskites, which semi-local latent monopoles, dipoles, and quadrupoles with linear-response polarization resolve.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "False Metallization in Short-Ranged Machine Learned Interatomic Potentials",
    "authors": [
      "Isaac J. Parker",
      "Mandy J. Hoffmann",
      "William J. Baldwin",
      "Shuang Han",
      "Srishti Gupta",
      "Kara D. Fong",
      "Angelos Michaelides",
      "Christoph Schran",
      "Sandip De",
      "Gábor Csányi"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.04228",
    "url": "https://arxiv.org/abs/2603.04228",
    "kind": "preprint",
    "failure_modes": [
      "unphysical long-distance dipolar alignment in interfacial water",
      "false electronic metallization of polar solvent slabs"
    ],
    "claim": "At polar-solvent interfaces, short-ranged MLIPs lack macroscopic depolarizing fields and drive unphysical long-distance water dipole alignment and giant total-dipole fluctuations that collapse the water electronic band gap ('false metallization').",
    "evidence": "failure",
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
      "severe underestimation of ion solvation free energy by local MACE potentials"
    ],
    "claim": "Local DFT-trained MACE potentials accurately reproduce Mg2+ first-shell octahedral hydration, diffusion, ion pairing, and rare-event water-exchange kinetics in aqueous MgCl2, but significantly underestimate experimental ion solvation free energies due to missing explicit long-range electrostatics.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Fortuitous Cancellation of Competing Effects in the Free Energy of Water Autoionization: Long-Range Electrostatics, System Size, and Nuclear Quantum Effects",
    "authors": [
      "Samuel Varner",
      "Yinan Xu",
      "Yezhi Jin",
      "Gustavo R. Pérez-Lemus",
      "Pablo F. Zubieta Rico",
      "Zhiying Yi",
      "Joan M. Montes de Oca",
      "Paul F. Nealey",
      "Seth B. Darling",
      "Zhen-Gang Wang",
      "Juan J. de Pablo"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2611.08874",
    "url": "https://arxiv.org/abs/2611.08874",
    "kind": "preprint",
    "failure_modes": [
      "underestimated ion-separation free energy beyond 3 Å in short-range MLIPs",
      "disconnect between force MAE and ion-separation PMFs"
    ],
    "claim": "In aqueous autoionization along water wires beyond the solvent-separated ion pair, explicit long-range electrostatics raise free energies at ion separations beyond 3 Å, causing short- and long-range MLIPs with comparable force errors to predict substantially different PMFs.",
    "evidence": "failure",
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
      "spurious attraction between like-charged anions without atomic charge resolution",
      "inconsistent asymptotic electrostatic dissociation curves"
    ],
    "claim": "Foundation models without explicit atomic partial-charge resolution (UMA, Orb, MACE) fail asymptotic Coulomb repulsion and predict spurious stable bonds between two Cl- anions, whereas QEq-based AIMNet2 restores repulsion.",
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
      "asymptotic non-additivity (size-consistency violation) at infinite fragment separation"
    ],
    "claim": "Evaluated on separated SAPT10k supermolecules at infinite distance, MACE-POLAR, AIMNet2, UMA, and SO3LR-T-M all violate strict size consistency for charged fragment pairs due to global charge conditioning or charge equilibration coupling.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Biomolecular dynamics with machine-learned quantum-mechanical force fields trained on diverse chemical fragments",
    "authors": [
      "Oliver T. Unke",
      "Martin Stöhr",
      "Stefan Ganscha",
      "Thomas Unterthiner",
      "Hartmut Maennel",
      "Sergii Kashubin",
      "Daniel Ahlin",
      "Michael Gastegger",
      "Leonardo Medrano Sandonas",
      "Joshua T. Berryman",
      "Alexandre Tkatchenko",
      "Klaus-Robert Müller"
    ],
    "year": 2024,
    "venue": "Science Advances",
    "doi": "10.1126/sciadv.adn4397",
    "arxiv": null,
    "url": "https://doi.org/10.1126/sciadv.adn4397",
    "kind": "journal",
    "failure_modes": [
      "failure of bottom-up local fragment MLFFs to capture long-range electrostatics and MBD in protein dynamics"
    ],
    "claim": "MLFFs trained only on small bottom-up fragments struggle to capture collective long-range electrostatics and many-body dispersion governing polypeptide and solvated Crambin dynamics unless augmented with long-range physics and top-down PBE0+MBD fragments.",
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
      "need for explicit long-range electrostatic and dispersion tails in semi-local biomolecular NNPs"
    ],
    "claim": "Coupling a semi-local SO3krates network with universal pairwise short-range repulsion, long-range electrostatics, and PBE0+MBD-trained dispersion in SO3LR enables transferable explicit-solvent dynamics of polypeptides, proteins, glycoproteins, and lipid bilayers up to 200,000 atoms.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Universal Machine-learned Interatomic Potentials for Intermolecular and Noncovalent Interactions",
    "authors": [
      "Kamal Singh Nayal",
      "Ilkwon Cho",
      "Olexandr Isayev"
    ],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15000203/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15000203/v1",
    "kind": "preprint",
    "failure_modes": [
      "large persistent interaction-energy errors on S12L and L7 supramolecular complexes"
    ],
    "claim": "Across 21 CCSD(T)/CBS noncovalent datasets, AIMNet2(2023), AIMNet2(2025), MACE-OFF23(M), MACE-OMol, and UMA-S-OMol all exhibit large persistent errors on the extended supramolecular S12L and L7 benchmarks despite large-scale NCI training.",
    "evidence": "failure",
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
    "doi": "10.1103/pv86-l9h7",
    "arxiv": "2602.22086",
    "url": "https://doi.org/10.1103/pv86-l9h7",
    "kind": "journal",
    "failure_modes": [
      "pairwise D3/D4 dispersion force and energy errors scaling with molecular size"
    ],
    "claim": "Across 825 OMol25 organic molecules up to 350 atoms and organic molecular crystals, pairwise D3 and D4 corrections exhibit substantial force and energy deviations from non-local many-body dispersion (MBD-NL) that MBD-ML accurately eliminates.",
    "evidence": "failure",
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
      "poor extrapolation of existing MLIPs to larger host-guest complexes and protein-ligand cutouts"
    ],
    "claim": "External pretrained MLIPs incur interaction-energy errors several times larger than PENNe (a short-range NN paired with explicit physical long-range functions trained on coupled-cluster data) when extrapolating to large host–guest complexes and protein–ligand cutouts.",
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
    "arxiv": null,
    "url": "https://doi.org/10.1021/jacs.4c07099",
    "kind": "journal",
    "failure_modes": [
      "sufficiency of 10-12 Å short-range receptive fields for neutral condensed-phase organics"
    ],
    "claim": "Short-range MACE-OFF models (10–12 Å receptive field) accurately predict neutral organic liquid densities, vaporization enthalpies (extending cutoff from 5 to 6 Å lowers MAE modestly from 2.18 to 1.75 kcal/mol), crystal lattice energies, and solvated peptide dynamics without explicit long-range terms.",
    "evidence": "counter-evidence",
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
      "lack of systematic condensed-phase MD improvement from explicit long-range electrostatics on SPICE-v2"
    ],
    "claim": "Adding explicit Ewald/SPME electrostatics and D4 dispersion to equivariant MPNNs trained on SPICE-v2 yields no systematic improvement in simulated observables of bulk water, aqueous NaCl, Ala3, Trp-cage, or Crambin, pointing instead to training-set imbalance as the dominant bottleneck.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Short-Range Machine-Learning Potentials for Aqueous Electrolyte Solutions",
    "authors": [
      "Lisa Hetzel",
      "Christopher J. Stein"
    ],
    "year": 2026,
    "venue": "ChemPhysChem",
    "doi": "10.1002/cphc.70385",
    "arxiv": null,
    "url": "https://doi.org/10.1002/cphc.70385",
    "kind": "journal",
    "failure_modes": [
      "single-layer non-MPNN CIP/SSIP barrier error vs two-layer short-range accuracy in screened aqueous NaCl"
    ],
    "claim": "In concentrated aqueous NaCl solutions, compact two-layer short-range MACE potentials reproduce DFT solvation RDFs and cation–anion CIP/SSIP potentials of mean force within 0.2 kcal/mol, whereas a zero-message-passing 8 Å model distorts the CIP/SSIP barrier and crashes early.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Fast and flexible long-range models for atomistic machine learning",
    "authors": [
      "Philip Loche",
      "Kevin K. Huguenin-Dumittan",
      "Melika Honarmand",
      "Qianjun Xu",
      "Egor Rumiantsev",
      "Wei Bin How",
      "Marcel F. Langer",
      "Michele Ceriotti"
    ],
    "year": 2025,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0251713",
    "arxiv": "2412.03281",
    "url": "https://doi.org/10.1063/5.0251713",
    "kind": "journal",
    "failure_modes": [
      "short-range contamination and redundant channels in naive LODE long-range descriptors"
    ],
    "claim": "Mathematical analysis proves that naive LODE long-range features suffer from redundant non-long-range channels and short-range overlap contamination, which clean range-separated PME/Ewald projections in torch-pme and jax-pme resolve efficiently.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Long-Range Forces and Neural Network Potentials",
    "authors": [
      "Corin Wagen"
    ],
    "year": 2025,
    "venue": "Corin Wagen's Blog",
    "doi": "10.59350/cwagen.171145466",
    "arxiv": null,
    "url": "https://corinwagen.github.io/public/blog/20250816_long_range_forces_and_nnps.html",
    "kind": "blog",
    "failure_modes": [
      "vacuum-gap blindness of deep eSEN/MPNN models",
      "static-charge bulk-phase limitations in Nutmeg",
      "dielectric screening masking cutoff errors in bulk water MD"
    ],
    "claim": "Compares MACE-OFF, Nutmeg, AIMNet2, eSEN-OMol25, and ICTP to explain why deep MPNNs still fail across vacuum gaps and why dielectric screening masks explicit long-range electrostatic gains in bulk aqueous MD while leaving low-dielectric pockets and gas-phase ions vulnerable.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1nNIZz0Om4PGAN6smFA9-43bn_KjK-VU_5HXytfpeBiPs2PqmDbc88k3-gjln5I9pse66C80EdFGm3fls7EGaxqFLYRZ4ZYu2siNtSuXMZLxUVcq_Z7tX-QDfC-qc)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHbubnP3FANF0YLapGeqe61igfSLsWXL2BeM7di_cbnV0iVEZ2tdRP1654TdgWkpPa1mGosewIWqujtjI6kLhCKgue-46Idz0-ldNyOb2vxzbfX_6Py2QTPI_1YQiZ6kmOxhX8YCAStRAngoDm4s_w_n4H3H7yI47RWa7SdHYH1rTPp6xv8Xyh9Cpqc-0Lc4lzTBrU=)
- [uni.lu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQERFBFSMsC2g7tn7gQL6oteVrNnpneehCtR9lY-fH2BlLKhG-LQ4Qb2NXyNB6P8KLMPlGDCxclGDCizsM-kbMH5c2SDrvjWz2TPcXJwWr8Zy7VTXFuS1esHTFpE-rw-)
- [escholarship.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFCP1kMh1COEFtM5T_tKEpkOQI7Oel7GJaO5F7wyTGMAYLEWLq5WVNdcgz_5KoMLxhbmVqLfN1ceqxm5qKLWrxwjmHhMeH5lI0kGqPLgjKT5CX-KwTspjdozcm_hZ15A7D2gffK3TC2rkkTXjBwRO_32ARIfKc=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEs4qVurW0hACStf-v45XSez7fsi5tQhEUo0nwMXlOeMVcvpl6jtfHhNLi6xXOXQwbcYSAnVohSzZg1ayvxWjntDtCRLJqpcz87Fm46lS2BoCRwfochhg==)
- [kab.ac.ug](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEw6MKNWdSckf3CCeHLc6tfsHFmM0FX0sNPf_I5yk14dcxDDkHp_Q27KOVw4Wgu_AJ6lgKcf2vIaqBO-0QJ392z0BLZogPWCEGmDcAQMSL321AhTo5_qKznsUr2qlq2-s2D6jUA2rdH42MgPCUDdgilZF1zHdUj5MhwhJdVu2brAfjXUOQ=)
- [universityofcalifornia.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEFBjoySm63hSn8HXXwdDB6CXYpP2zHl0kF7k_i9t6hygLnfo0RF6IIP37kGUUiaB8bkgJccOyA8TOFuM72-QiQPHi6wA3Dduawrua3mr2m5jpHgCY1FsjTYIxETSVgZ2owPnjI1nLaTcG06BkZnVPnXfyABg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1qMQG6IsSZv68MOW8dpjINypwtXdx1C364Yl9-md7pVkKYlvamurmUAvs-BDLNXLN7_x_JZQVLaQQ9mu8OLPoDMCd7GjZ3nbNcH9tl6U9xV0o30cj9A==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmSIVm9B3VSOZRYWHD7gnPjU2mtsUSYaAX4PY51hlhqTY-GEPDfe0ne9OQpn5THxx_CJvEfwxFewWkAf2zeCFn8Nio_0z_FZG2cYPnp0Vv0NHckoJXYTG3tuQykNdepzGG_Fzb33Yj24AQZWSdqQf8PbXX0Eki7NwDGnnYg5WHwwj_rdnW0gyyJE_8l4OZb9EKhV4VzWRViX5qEyJGRhGneZdVZ5ZN8_OZ0USBoMhI)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPHWh53bMk2YsUkPO7JePxbvjwytLcnPQf8GDixcEbawZpeutlmM9y-WWb3-xZdxvkSEusGpWS6Cn_YoY9gNbfZPygjhj-aXTyvFFS3jrhnYXwJnySlzVBwQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGG5G-f6zjwQchJzpdR7ct1W9VfkN91WmntADRFQz_TlPMahOQIVcviR5PUyj6foBFjTaHOcXn9_GmAjaOtFbMU2l-mJgAsrpKC-6Gd3HG-FtEhaOzi)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8tWtq2GgxfrPn1l27ZNO3nw6mfI_F48hd1UHYvqW53rXIjcj8hRW6Qf41RC6vZN5Mt8PpQdCkJAxzIxAZH3PlNLl91e3NgJn4KGd-3RVlq8P1u-_hs5za)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGZZk0AVL735jDa6pN6-_mhlWFHPQGd4X9Hf7aA-dnmsOW9oBc9Rdda035Zo1cshUd_GEiB_HWx1T_P7noJ-Uc1PMAa9s9tR1qHOblFj8N_3sDTi4Fwk0ZiH7FwGA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYu398n7Pfje7zjy1nXDw89Buoozz_kTiHqtXQIFP8avL_jsUBpLs7s__Iw-vAj8YrpYZ-mdoxX9_M3za7GoxI_sP92lAUxdN6nXAatAe2oUgto5HGEepNxeg1gx9Ia0D6Tvlpr1gh)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGJ3hIjUnnTi-EVpWeFGkPdir2BbJBVXwkl8AMBX6vV9M9eaoONf80jTKMNGgHF7tEcQ0btDISdFrN7jgyjLhfsyT8FS1Ofg4GMtRCiMYjiZ5paZ6VxQCiymg==)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHzMxYT3z4DIlmpmKr1Ik5nB2AxF2rR7lIXq8zB0dJQ6JSbJG_UJn7ui9wdugPi5gbGva7r7KB1MSkEQN_6GA-8yS8pasaj7PY16DFB25g2jjSr7cpZ-e9UZkQ=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGRmWgwfzEAddPEdIV_qn8wCUROsdh_mZ7nyaHC724wGxJdmUxwrnygkF_VruGpXUTKqUrdilSNEG4SIKq9gYEy4mGe3hGm14C6_jGeamxyJzmjBOfjtQ==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFjxQXQGrQA4GfrTmHQYDEtvwKTHsYvCkudgTaPDjWELVSPyNMA9Bu7cmimELPrVts5z19YGzSTW5HzqAiEmUzoOUcb05HoVFCHbu80cV3vQHGlSlzO7K6Xz_mP9g==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGNX47Dx5UKO97uRvQ3ux32O-GWF2iHhoR6X-J0gOpB8-VH4scz6CKF3uGQVN-xkkBktKCbz2B_ZI2vZUHfaFYn_qJYpBk9kbekaL6rN1yNDGeoC2Kv61v0CA==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG0sOc_yGzo5_ASVygeBZh2gtrD83vJoF0qvmM_CD4uyEvb9C2Dc3nLR9TOTWOZb6XlaFoEsd-qtZA6mLuG5-BCHPxEZrIBqzjFcXh-n6XtJtgiTq6PYvThOitJnY-pPbY=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUt4Bay5HNJsLzkbVVZBrdBAi2gbBxnU0VaNmAfeuXhFl3jBdWmpFlyYYuJi4d7VR_vnHnNLBJLUmbC06tt866No7Jp33haRf5OpRVCXyOUYZ9zMNg)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5t2ie3HlRDSJ23xeNdhv5VAOuO1Fpsn2eGMfs6RP2RkkTTsQNlTq7NNcUYebWmNFyYmo7W_paawqzig5Ns3bi8WyUpema_J6zzcfz8psUbbWAAO_wokcO)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH9R4GfK5brtwKDHi3Rt-sr1XDvajqPRHmCsMoTnXSRO6SSd2ckf-OqAk0ftV2qk1uUma27Ir6rSwXMPpwX7a-exTzAjJgBWxAe9IjQDhzF6V_svzK3GSbhZVQu5I34bxyAOGkrzHWI5NgZ)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGnLQFJq7IE6SdKyQCGbNCi3RwWsbQeMU4z6CVLXayzJLpWxzdQsGGQdBcL8hLXqLAZC61xtsaygnypXhMo804H0qFESdR1ZPEh1Y93wiVrLB5fdQ2u8Ho27fSRhHuHDTjQu5ktaD15EQDp1maDG5g8xin_aV8xDA5j5pOuw2WX_lS3)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLkS1ZS7HicuWMESvyXavibI-FIoWb1w5jbtc6RsVT8mXcqeqxxyVn1L_TOeJBnd1PhGLy3rqFt5OQ3IhOrHdn-SRJIziIHvO9XACNIhLnoEpLcQqP8Yhl5dIrg7wi17n9xYFG_t10VAgTSu95UQu0Bwp1_UDaQ2THUpJ64yVzclI=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJwYXQCgGJHOFcfVbuBFRXDcLtJOZp6AtH4b9b9xGpJ-16QiBIHS5i9X2rAE9rn6UGKYHFh4WXpyLReKF2iBPnSqrsdwaXIUqu2B5nWDgripjz6mXQxt2ZAkAzEUyzNrMmSgpm_TZ8zGBKhFhcGViBzMwEcwMf-EJekEijYe1RGLrUt5XBkbH52Xz56zRDVqxS8XZt)
- [tum.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHuKhU1KRaLsYB_ITlUCYu__V5R3-a2FvGR8xdektbOdrENutqrIclK-hVSVUdvnvA-E2GqCyXSAkcsk0Ytmk4txvzZV4lbheOqWgQu9nzBVi5udtyPNyyJNIP7idOuMEzJGq50AebMm_wzcgI5FlGOlV34nuzUu37oBYxy3qlmAWWbwen2ummLmsE6sehScdGVaPDTbOQCtbgsbKmt1wq-2Es=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFN_Zy4Ne_6tA17nQ7CKm7zuVMwBcDtGck7Pvo1xEhWLXrjHWb6haB8UdL8I5PpkBDzRbqR84hyfi0hizvvOeaBf1oKXCfish-kasD2RIlSgS5C5M7dZg==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEg1zvY3NWAFCpNS63xPkRrVfLQeLMzE6B7zOlLllYRiaOpfEErqydlhF2jicfpNt7B3AQau9kWYNpV0nbKrN_aTTxozJMstUyd2ZCBbWqnC2pcudKWdZLq_df0R2M6kGr4covpYgge5taBYIFmuTHZaFfmshS9S2k_ALe_TMZNB7yNsXtd81oduPWEilUihDQGEkBh)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH3UJlRKtraBwpC4oRg8Aw4OH5PDvfR5FV6KmNRgXxmM2PYOm5CGVlRLaeyMVrbJX0SeC6IYtg6RICgdVb5PM-THohT5z23NuxYvy5Gr80lIWQhgnhuQbthDynKBTy6QHssesjZLKcx)
- [mlr.press](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHD_1A3KPnAxY0ODblAdgN3QXY_EC5kPseOUMp1-M4X39gcC9y4kqcKdvGlve4WGcvvo1n0rzCJHWycdHNJp7XfYTuhd0fsiDXHOHwTexA2BVg_dhiDyELAX6g1NgshMEkxQc3RUVPnvA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFx5lF745uzJRN9obvUOEgAiApB45pgRkk-2VlsLnAjOn-n-1m6T8vgP0j-03hsTkRy2P8os3GQBANrlET7ZgSkX6bCklR5GmXJhymW_zLZfm9-5Kqft7HIEw==)
- [mlr.press](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFiozWLtde9ulro5zgyPVUud3pFAdQL2NmSMmClfAOJ_DxivVAAy-mgExmtn_jlwOAFm9_8iSV7YrDCQ423wiiL6c9OflMg-t-IeAktEXrleDwKLWuG_JGM-8_KwIypW6j2_Q9KUxzMPdJ5Ndoclt-mQhw=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkgqrM3SBluzidVtcMO-7cvWFxQpRMj5z1UcfC126D__f5A84JUNaQZy1LM6Mh8qbCQsztMmPJY8j_9IXMgG21P4ljwHFpfu0kbmsFVYBH00aa10QYBDe1870EqV-l)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGImXTj3VpBjjeutSp5EU4f2NmhUh5SZ2zOzYnK3AgVadVR_pWiZkyB6ebnw0nO4KaYj1xWVsMrRXra7cE5PnaUJr4H_ilU7cpRpLjl4oN_uVo89P0V4xlqNmIUL4q75O8H26PHReFWfOnj9FPlxsMXI8i)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGZzEja09sD07ussyumrJPiGhPosTT8aLCYG_R5kZ74UgfUK8DDjPv-oHaBdesEiajzm7vcdjguB7qyCkmkgJg5vl1lUNh8kGDkEUV7XOmi_R_xPv9qhw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEmeywYgq5GwOhUK_SYZ5HTCmrCCT5bikySxf8pDj_57zMz3pYM2U2NAkEHI0_mVmf0e1HRPSfGyJibTQhGyZYxYfyP3YDRdWkhZawvDlgRD2aS6Wz8U4fgTA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEU3T7il7CVuZuLdBRXXkSDV87u6uiB4DiaYR60aMocwzIsXAfKSrK3zji2BOkBmGc2pLT7Y0t1q4LgDhNi83Kt-qG_vBvPyXiKblVSUXG3xvfyUAwtu3zk8w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-b0MAgRHFjVuEpfE3p_WbC8gna2Ga536w1AU0TVKek6s9TChfb21cOrF3e4xW1yEFs6Wct_4zkG5TrtaQfq8EGl4iRczl0lVyTwhpJIQ3o376t2wOZaK55A==)
- [korea.ac.kr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH_iEt5aWpkZ6f1ZBizrPJPeKGd4NFhCeIHH-36CmFdKjhHQp9_fDU9WyiYc7FeCor0bqPYbhr1CZJkhC20tA94iAdK9XHvBVfsIaoGw-M4eyG5TkkzV7cYhg7u1xRFDuEeEmYkTUhm4P-JtD6x8_8-jrlPbkeDmbtEFI7nO7HMYs4jjoEDIkUHt2yYnMT1E0V--UahKOGTvvs80BcFRvcdLw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJ9d_djWGAAuR0l3sZP-OnA199_-7ZNwE9x0d8laz-O350vrieG8CIkA2XQuzqz03O0Vti0-O4VlDuOBxsn8onbTnk4p_ThYyE181db-ejGCJAvikbHg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEqYfNS2rRZrMWlmsSzFZ8_9lr1X3KPLhYWsBzT1Yt5xwfJBFXr8fQZ9UwIFfnLFU2pdQW7VburcniiShqfnoIoMTAPjOifS5-TTGVv9vtVoxg9b_pRlbpnTw==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVpN1c9HCDOq3ou26SLGot-YpDDnoSn5ki2AB8NapSLEBkAuJXyDl0vAfNqNUZFSyMgyBuwlm5geD7OVHzOtr0KjiGuUmyAN4I-qxVEfH_Ci_g0v8jzCfJY4t7Uq_qXtXHa3jBxPvintueo97Dt9E=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEiCW5cMGL8D6gVjPMY9OjdlRgmLDFjAjn4pYVQ0PCxa9U7a0TCHt0mnamWhH2u7mMikW6TQ4unCAbtCSeVlIfSlNVcc2qLiYPjvis64KRb9JR41gSLvBIVzn9qheM=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFCj0WMGw02nKkdQ0D5FV4a6XdDu1EEuiwokoVYcMRfkfGap3Hwndchk5Kq9Go00RqSSELf3K3hf13gF7JacZbdwU9FAZPNwQ_yDWHfsZPdryMFOCJ_Zw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFptz3rIlbRVSbLTSm_sU_F6oKo-BXIEXExo3j1jeQRvbyV7vu4aTeR6zw7d7KVkymcItgwl1kwaEdLGt0hqDAtmHktBz9XVvCg16ssMVvS2rv_aGJ_qMLYXQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3ahuRq9w7K5fRUTLcch7IbmwLE9MtTXdVSmqFV4bYDqJHGeqVOHifU-ULjVNawy3IZlXdLPgPOrEdkIN0TmbuYJhorMBcA4zsIasYVRDP94DuBDbHnlWTzQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEM-po67R3QM1ZIGgI_HN2JVVSXkrRFT9UAP_SAzRzMVYba27OJD6n7uuRyG6t6I_KY8SAKjqqd9XEyOlchCrkV97pkzMncL1LRbKhIqgy5HZm-ENRMUg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJ8o5Dw-x-YfwO6BOwKua150-gBF8xetCluMDZOLBMCZklPwmRh-Urp4Wvrs4pzc6E7tYL5TT9-B0MTDx8G-toQESsPmrdXf6n0UK5xBm_e9_63hbUMQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOrA8qBypdeWytyB5HuEG15XTdyPgpibsA2eXL9-XqLtdZbe2QaBJxTcz3ErElxRXiQvVbee9IBwH2CDsE28fLa54brqE054gHN5jlm6DxAPpK66q8pXMwTlDLVJUAMiG3oNHc3yiKFTDiw1ngWfZRp5Vh-nPB_veWeaEkHyqkUNdfaVRDC-sERYwQl9Zu9vVT9xKJi0Es5Z9iGlkFMTD_Nqo8pgqg6JbOELBtD3UFDtNtW3OYFjBMYDi30NXQKjwnG3IQHlfUF7jTBa7d7KY04l3PYxqAttRUqyceW4BvSIPlDZ7VW6zc)
- [aau.dk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFfqjVSyGljfpHP4LTUitGNON7eY-pE644oDhv6SaOLX4Wz6DeTDrEI-A88piIpXkn4sVtRq9dYb029HuQiHCthWs4gh83hfgHtBq6Exg-gErxBhQsdC_4kU5sTEIccBR3589jzMjL-_DHy2meyLh6BXW4pz2kx2r94T_nS9foexaIhvH85wwFpVsaFJJUwAx_A2aFW7CYYsweoZw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH1PAW36KU0R1I48mZ0C0045KM-UuQXJBWj_mefUvgaHX9H4w7TWqXrzd7r9oNHp7T7bEe7IYhggUBgaL8xzoVsKSdcjYIXwlOkBOuONbNYxqdHWuvwnQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHp_lnDIJH-le4UPASACo8r7v-8FA-U_N5Mu6Seq6E3v96c_RXKpcGY_K0CUmSE5Tp3CHYYlUKytysKIZIx8RvFcxhOsN7TUS7_3a_bK1aoFqGDrG4dcMxaJA==)
- [cnr.it](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-Fig0Y7wwU8zdFJnG4uLfJdkuzYfO4XnEXadLVkrD9NERNIMFu5-FR9hbecHgHPF-z9NBmAQKyQw4mhbPMldmhNr7Xxt59DVkYQMJt4MkTOFokNeOsSYvevcyG9XIJEVqbGQ=)
- [dbpia.co.kr](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4_OxVf3gzATR1GpXWW8Ir9-fHqcAjv1GggeEGxKo1vWfSN4VaAVEQ0F5nkACw5qQbmlEPKCTBTtUT3TNB6LWBehzSW07QeRMozFYCIobGOkmG0B76Gb38NyrPEEDBHL6vJclpEAGc61M6fL0AfzGOrbzeyW4=)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEMPtPH097JzS1E64IbnvrZqhzbKWoNmmkXfl8Am8ZA36BWlo6STjMUsSKgJMaans9ufL2k7iFZQBirFYAQvXsZ4zJUlcDknnk0AJNyHaUFnNqNQ0fwfQBxcmaTuKHqbRJl9yvY0fp8VIwTqW_ecWpXW32q4ofVUpIPwd1epXgI1zS-PUX8ltSoJXA8nwsoD0knVwtevLY4LWiS9Q2LDFLHXCPUO50lXkVEawz1Yg==)
- [mpg.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFbkXCmO12UeQ--BA2do1rFbo0C4AW-C9G3ArFceDZ7qjeV54rv-yTQ4fIPqjjH4hcWej_GXDstTkxeOOXBRhLsJ456Wdo8V2PZSR9JoWIImRhLAPjMfglhang=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVdMqp34GyzW8rWyp1oMFHvLAOOE_-RcEqNfmDOJPgqonpZoGlPIX2BMbgR_hTZ4ZykvlzZd0IwtDrtO4zoVeYEWEdSO4TMne-v4GC2fJkIkfwmv9LjDKmrIclcgM7ZGpsUejIqudn-DBlqyz-NGir7GbLf1G6CEMt-g1t_23qvGVeDKWgwxjJpTRix91nyJtd1CTrdgdm58VuuOtc6Hw-4OdWaIEmVjNlKbc6jNodRoahFLN8ZE0=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFDAgpEpx11rqHG7IoeT4Px5hNCYmiDGzCFNDEC2u7ryRbpB0eNftZAgUdBnqsbe96Dr4Y3qejhL3iwVQBLVtLZ7VFKIaM6W1zRyi6AecEGzH-L6q9kQUg7sfirMeE=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEao9uOFtkD1yyxLgk-RiaHtYJ9Pr3x3TQU6nwj3iQla8HO6zg3cBlNtVk5UI7doiI3brWUB_lX9PCp-Wwe02U_LIF6LEj5oMd_2DJREAjWrij6unzKSBM9a84hEZhzgQT7T9qLJMBtQkU7InWHtl620htZ_28ZwrEWoz0RNEa8M39ScE-1GpjvuSYqHvyEUiQL0av27sIsaq1G541vrLHzMg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8629ZoNljsSNJoiRPiiUiO_FYtAvQSt9BJ1i-BTmUNBIdAkfq736xX-wNJLigOE5ZnRvFz_LK_RlJk8iNBbvcc8fgPCiu9lI3cbMYTyY_KmSe9NEmx6Z6yfBnQ5Koxw==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHHYWxTZqJVNMO0yjGvQnEc7RIULBJoRudo4Gom0UyE2fPBAb_QzNnqR7JI5vtB2wj3uNhusKiVI9H5we32Tquh_X9ASJ0_KRBBZVVM3q7I9zb7T60dk7apZBjh)
- [ista.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGHqnszLXK62laCC2seDNg9SiwMuJgSq_Z7uPP4RlHLqEDz60TGcrT9xqIydyJ6-FGOBdK6VMMWv8gTkxbCYouPhcvcACe9uzEBQThRdEAwPOpKBzNX6uB8pz0tUStzfWhZq0okib5L)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEnStIULFgiCHyzKpypXgkE434KM0OVyvH0ojXKlA0QxlzwINIOWtwsxfGMJSRgipKD1CnRYgDF3bM9R8Ae6cMhPRYyYFZBZcjnfUv-Ep_uW2ZJCfK1Yg==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFlape1KwmAcOgkTlndo-v4wbNANxgfesfpKxHrDxqARhjxPQLYkWD9jHEkCtPcI_LwoFcyzBin1oS02rglBtrCxYfYwxjmZT_YIToVjDfEjRSEhGkEgaQ_Z9L4ij7CZ9fA9HpnbiD0sL1rZJLQwRMs8-iDzFJWRYs=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG6yTguxKpWkqeM2pspnsOUSdzAFp7X8G0z_IEkaG34BOlvGr8iOu3qdDI0TsulrbPweJ6Qf5va1MzDA9dKR3HdFfmRx8IlmwgvPK95ll0I04zZRV4N2KLtrcKIDFjlhQ==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-OMIWSyj5XaA9fh6KIHeJbtxZofPidYj_ZP29h7E-o9O7uiqetU1q-QJ0OW3bd9swOGbjwzFBWbBH3Qmk_aVrn8aPu5czI6fFnYSNzYb2MVZjtmnRqFXHDe6SGKoknn4Oc2FjlpxQd9sbH2_47niglmaY7oudCzo4HcVeJrCOYdBfMR6NoWdi9B6519F_GX7GR4taE0Cm10uAim-Y_w==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF3xc7ruuunJ73rRwOYTUV3AKuafP-3gVCoVMGz3CBtjsolDgtKbfoHUYbL8df1Z3kJ0D4x2kgiZYtBL6F9_S40yyOvnhwdeWOQPDHo0mbLpEZAGTOtpDNy-7-xaEE9cXFudLYI5wRxNn20QMpuM-dMH4ab_88TdqFOvHQ23Tiqit-tpirC9G4RkCInWXt_4HEMBpNRrsxhWgcQkhos)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGBTeLrN1uFIEw0rMEu1qIWkavISjI9tzycBSkZhVOIjCgtuuKeThAI7bRXF8u0ZWXaA2VBo7K_UiyBRCstYNMdBNDwY1rm-uRjs7MpbAbzbXhpNrim0w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF11yXaPk5YWFdnjceYIiQ3KdkWV4FXpwLeVfbapb-l7Y6Dm4Mk6bc3wGfhGu_ywdhYhgfxu9mdhwta-DKtjF7acvoeDt9QvbGP0Syx66CbmYftlquV919rEA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS1LyRvzHBU4_U7_jCLE4rfrMXWzY6abmIwcr6dJHHxZ5e1VSnI_Pl_67snsWT2QcNFRmqtUe0i90u75ET2I2I-TXwfw8627CajHj44cThKbq3YgIYOIXJVg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhulSOEmu1achOwYMH6glMj9FuwTaHdfd7QNQ4VjM-srDmZyPnwRQF0ZNq7KdhIH3MhUwz9O4_yIsXd4HWUAe1On3nd-I7N2zdO2vvauxhq6sG8tw4uMd3)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF3XE7aO-8yyUJoWmYpH3v2YtrePwoIK3kSTBgyYUzGe7b33xSoT16GkzgCqg6URbX5DMgYWzKacvCXIpO107NEUkkT2RNxdt4YYwejN-NWWPNIddo4GHZBhs_SPGfZnyWHCVlE66FBHfb0YKeL)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE6q2n6JDW5xVSbKMs4BHgM64sbZMoloysjy9uk0ISWhdsFRs8nYMZb8tlEiqXCYq93K1xpymS1bbkdWbdElvQxIMPBuWpWVokBL-jXKsC9nKBCC9s8BxnBM_Ha6uog5e7cN1jW74gFL1E9Rg9-QlexjGE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVL9_GpF89kXwZ02fjnIUSe6tm8NoLvj1pBdymMxpUF8MH7gmPOyLPzWqI9ccexkSaMyTrLQEFZtTvRKbWKkQNRjW8PpFJwA9D_7HbrTnG4gS4_dS2hQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGYqkSMSutQxy-lVo8S9897YRq1PCMqpiIQtmW2XWoPeCKqDp9W6Id7zuZ9u0sBIIIMKSbVWx11ZQXpWGFBkB5jgos3IwKTAsXODdGi9p0sYHYE4BgUyRpx1w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEF-A8x9rHrw1n_b9n2qU_iKozgZRP6JB3hGTv5gVX7mXGcHPu9UtQWLYtePHv-zUNanxJJph2FVj8hvldwhhmW5pVhSi2uY1ioUZrgjaGcGz_NIrcRUQ==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEvIaj8_BBRS2LnzmPtVdQIHVSYAXGebGRb2Uwc4o3gq_m_FtgNfmo0HImmlnRuBJ5AKJvERRA-z9j2MZfn58uHsMyljeNdO8h4QWYNtti19d2XpnVV0lsPnXXHsf4=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFWDyqUjhfkM7T5_yTLOw9z2AK7o1uK6cM1ku8rZFybzmXT60klj6AG0KsvKCm4CCPkcxtEylEzCdr4jQVrNG5FqgL71JV7xxWHDlClyNpuavyXXZQ2wuYQMQ==)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFbUZFM2HNrCSZ08L7eMRc4SMCoP6v7Si69wDY6GYk5XgjMDzzKunGNTwds4Y1qx1GFD1v2Ms1eMGD6FNhSIIu8dGeYoy08VRfiKfRcZc1WLGsLTSjDrNaPzEX97GHjkO7xdr_eP67L6QfM163Kh6mjZt_gEHfH2rLZ9762rhTmRdigH9PacDt-LexvZaBqLc-Bj24DqZgoEGrz7rdqHiicd7TvWviA-nAj)
- [univie.ac.at](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOiCGimOdbFLGO0V6cRCN1AGifXJfrSCuF3rM7X_F-r8stigEBKZ00_dHS29wzCd3SXpuaPl7C52AiHYv_-j1_Ep6AUMCwa76tHQopHr5IeH7QmDS3AkeYdgWWPzvP7gcXGfEa9P0A1jhIT5-PF9VM1hDgDFMA3MA-ETem9QUCHboYBB0qBeAuLt_a5IytK-gMUG_d1RCiQXWt72xiAct7MyXWTpUhM69B)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHVjNmFYAw1ED4OD_s2fBfCPZzJdZN_p9dW9UY5WE7b7zYQxH6VtcjaRPMs543BczT5oI1RspLJZBqpJbxriWvTPT9STRiizFDrhf36AWc9pSk399bBGg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-GhZdq-1C1HKEkYsaQtDY8foIUOrsHNYoHQ7PBzDyCzz2DX3MuN52SeWTsnCAVa2EunnCbXkp62J0o-U7w5d8Hb_MF-IXgBid5TikCdqxvD3qyYqqzzoEVQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFeGeO0jQciIPNDFTFJNc4BTe0ZKDPd0Dp1s-mm-PKkEoiC1fyVprC5Sylkc21gbp_RQYl4JjDpXh1MTSMizJ6RD4S0bHWaN5R5oKT71Yk8eWLqHlrx9XsPyA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHmZRl25RM_KXwNMAYxXShEqhVHvcYCoSdR9ZeEqXpTUs3BrQ-N3O7DhufQwIchALrXTKtUCAQuE3368gBN3QhfOF6JLOxsNno8rduai7-qc3h-WtYoBj4ZPUkBMkE90ctjoTTqU-hRfliwis0=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGiOeZa77mGHTqJPiZzgTtzgKedlRukHJZYIK_CP-W9aBnKqCNuWhHmYfTe_LntcHdp0ZyvXwPkt-9fVQwa7A9zv54bmqgpbVDx4hO3m3nE01tSaVjDDeAwpg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGcSNYk6jQH2-e_p21u5vDCHrBy9CCaYooaDD68gGAweeRPW7H0-lnEDhtX4XlimMih5owr5qyTHZhP5Mq1iGRTTYjl8Nb0D8cB7wsNvbXw3-TAnDjXnZQhGYSVkLgAcstovMcQmHohRf4IEjuPhbfAHhb8jNSSU4Egbv-Ky-ql9qfy-Mmwrow0OCPYwZeJ_SWu6YXqOFksxWYgkFs0)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEgcrP8dFpnfFHBFPji_byODWKgYJ8z_W4tUlVziiQHer7JrWrrRdALcQwslmG_xRJAhBqM-Wq_pCQDPhlPZ8wgm8Zmd1ar-drNtZ-HSD-nKFZSEpPaNGDte7RfQjTY)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkADlvoue34FXCpbxW7zUmnLlwyG9RsUSMvvw87Ntr4f8luztPpiWSwElp8kDptTSd44r1S9OoqVN0Y4uL1jzTgn5U2KkcqnqLet-oqkj-y15ndnDXNeLw-YDRq49CyELfq7CbxeUmA-E2)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHXUuz0sG5lVqJ3L82LnFqcjBdIZdRu82mMviDUCyL9p9BSfrn90mRToSA8jFXTscfTGfFdmWLmf7WOdNTW9m_5_gWrtxvRl2FAKy_c-PrCnbLB2_RA0w==)
- [bifold.berlin](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEB093bm4RArRN2r3RBnipqC5CVGBU-wHbP2Jd90wPKsT9mpgs7yQqSQcX7n6b95rZVZdMb5BfSSysbIHyvC-uZHWqLLhtuxBmJBee3b9yYosObKA-dM6cBstJ5py7Vqj4nQlUhKAh_nxFBXXyA)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFYP9YbciJnblED6i4j16HTbrSDCwz7_iMnYqnQV9kZ5YAJ5ST9WXkzhCI6APL64jGp4Xr4-JcRUqm7AhVFl6gJBsaX4cYULBKOH2Ch3dYEgJQ6RuK8X0Zu)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHrID5_FKDvIYm9NQpCU0Qr3OCnVeo8IAnc-qfrt2qDVz65a6coZ_qOdWba-9P4wr7cBtFMeh1_y9bGV1hFxo8pYIYz4EskDMSn7NRcQQJIpAz9uh56U40eJQ==)
- [zenodo.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZFY1aIRAJ3BHmtnyRQvVATcdP6ZU60BNzfE2BpuuyK95PCN0Ly-EUmOjCiUDpnFqOO_wn_4YVmzGxsB9V5KUynGE7LkefYlmYB8Pg65F8bYDJo5xkQjg4WQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJxtehvqfwNZ8p4fdhsYNDDYOFVXizux3hYKpvCMO-QkGGvwEX4LbuvXB_J74TudtZoBAZc4bAgx9f-tL2Jq1Mebg1VTftv6jdxy-JM3RZXDpxMoWpW92WI7-tH2mr9g==)
- [deepmind.google](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEiehdZuYYN_obBSiqzFYAs4KtxLqgG51BiJyf_sT0oVWk7j4ASxUYpjsP0kpD0dCXpR2Z4E1fmSXgtmoXM6cygqbx1Twr4PoYUW51PKsUrXvbtJ0lb7j4nrP8uDpTk2mmzB1zFPqj4tdEP)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-fyAQ00UkU8Z-RRgfWLRd0xAdE4OGZHSD09oAN4G4p7AhpLEzh49P_iIaXLMBhnz0TGEgn3H9l2nsfql7w4UEyv3xPWEhzmw9-HjOcMgsZ5E4Szoszvw0cJA0sPkKn1J_3XjnXmJXog==)
- [cbirt.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRlb4uVwup5KqicZJjAyl1U1ELLC1TLfhLtUo2p7wGw1QojsbGShb65LH4pTPbxJhhLncTIi-AoZIJWKwASzdlyaU6AYhHrYgx4-LyVsMHac_BRZvcylcBVtIXrpVMsi0l8TBQXEMp_TZOBKpixtZtiUFayZ125yM48wd-hQbQPOuIK0IuCGes8N4dNolZmWoZbSkC7mgQJCI8RmO4sPAStge8WijuCQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUHNQknlHtqvwtfekIrYU8mGmQVoPuy5muW8HOm88jEDtwTd2iLBy5rN5-Q-8dWLGdj85BvOLLldvpAfuBHYnsWvHtmb77FP5vQV9P43-JWXlk3Uz7lOMyhIP2XGfmXw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEOjRKMeCr-wxVon7im-M_ABGXa0F-mEm7O2cEPV1KixS3xf1VBdxPn0_n3fvOC7o03NjoTSFCaMmccdhgjBoRNPnC8l1RCwaH7vc3nUctpRWUw0afKA5KQUsf0gH_2boTxKNgvYDXjZY9JrRS5X1BL2jaBmvMbeY-4shcYPS9xKajbraf_JaKXSs9GvIK7NzafhRUsUYo6PtH3_U0tDEBzbm9IhY4tbkX5oqvtAryuVG499vfz0xk-F2DWAlHx4ApWTGtG)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGSFQgJ2n38revgc122wqWli_Uz2VmdUo1OuaUkYpQdYx94CDYR-wdX_4QfayWmhDrKnyF9hIBgwn_JeLUZXjL38SuEefeC1bBcc4GH6FxUmm-dQIfJybZvokXHeYbNLj5fG4spfd9_kawEGBTEzwvOwbH_JyDHi19NSzr_SbjLL6w-guymqUmGOzBLugo2pHKCfGc-Q-XzgxcjEFgm)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUh1sBDZYzDGSZM70cKTzqHRKY-rbGh_ezWXDRUNOswoEtfv68s0PSmb3ZwEratzX-QKdR1yXNyQCRX6Z0LXuBs7VVfWGA6zSX2bCceooMDEvcqO28swrZeq7EmJ4nlL_JF9-qiEulWjYuVE9DGogntwPDdFsaYO69kKDVLf3cy-5l8cZdePmE_xstKgukYOVKJEFVXi37TVMk4JvA0vSaQ3wPUQG9TroM_IQwTwlYta40flo1hyvv5GXgqp0=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElQqpBpjSZ-RZTWSMy8bleqpLjLLCc203Zm6U8XiqvZ9cjMCa9_jRLVaj_Z4sUtk13b9NeopSIcYUKRWJVdOk7O0OPLRjqtVsByRLaOH9QVrenSPj6kSw3xF0l_TaDyf3QrbHjCisQ8vA=)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF2Dg6C96r_Qbg5HUpbK-Z_NjeNXQ2OtuOnjUyx-9QEKwpsOzR4LJjS3XjzfhtjplZenkn-ldWmSkLBQljYD46IYAg2tyzsTlaK64NT_eFmJetitP4Md1bi0Hsr)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFgfYurS_m6XRUcVVow4GKMt4NhjQyPaRF5eCTMfkaT5zbatMSbwIDcHd_6ooDIxUaPHHLt5g3mNMZDHuuXvxW5tj_xgk3nqXhI2z9wVM4hYcxJ8ygRKwpVVA6NXEn6ZnSqZfjjkl23xxc00hfg6JREAWuBQSoi7chLZ_dwBTpjvLnoK8u__kZxKGzVETf-1dw=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEe9GWvZRqQrLfuCgoaeVsIWfe92YVPTqqdAahUekgmPe8J41zCy4sTUsBZg-dNutwpG8Ln2VLabOC2eBlQHSgcgoomabxYhOtdFvADyx32LVFWQuUhDeU7G4pwa2qRnl1DTK35hG_q8Q==)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGhR47W69SkfFyDtRQ2QGJ75jBiQRopfA0WVx86PcX58oS_3W4RRCYgnQ3JDcBRfoGMx_fgL-zErnn7XlaWF2fF9N2iiqCslMuZDc2lKXG-Gh2Eov2LM1e5Se9z-MopAQ==)
- [google.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHryD3Mu1BqRZ77bQiayDBP-L9xY8F8BW4sQQT32GsDKFIUjWRsRAZynwbFlbdLtehGTnTMYTQF4_gHjCrJtNW-gVEC04dnNfHVNJBHPkvZ4x-vUjFKllUEIchhv6elQ7hlhCGMpQxKXkJzqyLPpazjww==)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPaoewONOGTgZFMcuUrmrpdoTcbuiA_y2xUt8QBOGkeSURX_pQuCyKMpCIO10dVoppZWUp72RQuvRLMf1paRJDv3rKBOVFyV4uHcPmvvTN4goD3szW92MqX5AikpBeqQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAx4lUYR0DYzF6bgndF8A4ZnBG5EGZT9ZNANFMGfWs3kK5THQ0zkrNzjkv9vRnPSGadYLZL-kPKIUvRsXojj3eMJHuE-HE8cfPWURN08xaFSaxXi9MeQ==)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFzTZ2WxD2MFt6McuVpwxYPZ452pkFxfUFJkTfJIiLFn_cOiPRn8OhoPuCwaG5XDQMGkpuZemYPE8-EX7Srh55_Ta9Dd4K5XaHntsu28WQ5MdzLU3uugE9-ed45oc-PPvo=)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF0K7i0C2q-zSbN4-x71da0McwFJpHqtXG-bvj7y61vvMgnzAB9vMFeY4eTrBrTa0zmPDN0kuC0PuixAkkolUK9lMEMi3TjT9t_y6c2YuWVm-ZBkf3DeRUWoNVtqFxWggw=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGq9C8yfIWBFqvzRf9-yoExjohl3JjzlYAxtDzhCM92VcFpAVOZHbuNBjPjob9dLFMBMBGxhLaOeAXq6FMEoJF8gq68ALoLZqBxdqbCtcGAt5jbwE9kSg==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHIq98QiunJWHpKU9w8b0bykGiYKpi1-uVX3RSvLw-e1b5pNf7UAQyhyTSltFLyuBV2EUzv86HxVUSknTtam6ceR13n8wTq0SriISUitEQBlTahlTPyxQQ0VA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHlGWn1pERxjED47xaeBJ3rRE4A1XZPEJU1oIwK4B3Sucyc5nkpmj9Ue6xtdXE1zA32Gt9WMMPSlD6gdrL0rsMwogtBc9Lg9nBI52w2calP-9LBaxEecxFNiXoYRcjMRg==)
- [sci-hub.box](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQkGDsba5rteA2gRYA9VuH-Y1kf5PlfYG8r3To2ZEYs9mvYVfwBtsBOxmFtXdKaRib7bX7KTom9sofI4JYiyFV3axoNolyuxyOsTOu_DrRkkAyqf1ht3s0Uia3kuEN)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEypSKnRfTapnu_F67QpfMZ-jK6Kr3-AEFtV8_bRYWniGRNxaswAol7ISHSFBflfnnB30JMkKabga36dtHssF6fx6NbZHK91n4wcqj3yfvPWI8LyM2QYRjW2CmNrtL_afF_xGVzzz-HQbvb3JBEfEayMUDM0qVM2wuEyoOrTaZlBxs=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE6ebAaupnkEoeHQf3zkpuxCBC4VoQybGAdcI-u8tmgxpnleTAl3Ex2w10F6w4m2wHIUf7XACjJQ1Rk30S0b9Q56cgwS54roXj4gq7eGk8c1dwtlvlCsRrQ5diC2u-yXWwY2U7naGRlxBRQikzF-l-JOZqc1600Ru9Y2MskvujdyRzX)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF3abhhxrF33sKyq9gWPE_2oEpLRBXx10P5SWmydq-RydtIGTTpIJbG0MPMuI4ju7EMT-22pEBglVxWoDWDuPj4-KXmpOwv1rADh_PPoBqNpC-8kgC9ZFGf5x8Nij_nEg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFt88cfRIOekg0oVyXPq0viN6PbmwBTPW3mcdkZ6uwuwkheXlz0q9dYGJHEXuRJfUholp4rHwThHqwwa-yHyShHwX2_s4cOfM-a6CABnMn1Ab1ZLF-fTqzuy3NkNQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF02F3idKxsA1LYebDfPhM7xT0HPpohuKYsNp_UyS798L-iA5doagEwcsCfOIIQcz77zvaXdPdS7G5dWnfGqWaUSR-e6RI5zwB7Z4zGJ_-eBMUBkVVPHA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGt1yYDfkjTzywNfux0NwRyl-ors6WqlGaOKItWRZKc0NQZg5KyxNORgi7Xo66opjn5HvKfDh80HMSBD3GJDa-rNWMeGsb56cvcHtfcnTdMVZkBg5BxjMPWPQ==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQElXt-JzmtpIKCAXFylCtnNptQk9b36v9mvXO4mEcluHQaKYOD9fHKZTsuOzJuVbYX86eC4i02QNRav9bY9WdvS2bxHhfc-poo8pqtB69-ubjwyqXTQPhrkWDUAF6Oojb_TlMp31w4gk5NqhMlk90opZotMCggT257dJ9UH0llOgLM7ouBQoxI=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEUF4S8sWnmNdyyRHUHCYI_6cLFDAvPo8Jg-nckxiKL4D4q7oDcGbq4OVT1nbJ-3P-sMzofboECl3F5AGBISOeT1G_f7101moFRRqg4-p8erghrsDkbYGiQfLgCraONBw==)
- [tum.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHm0jCGKF_LCOQq_iAY3Ksos3u3BXElVVGYsmPImqRP1Y-GtHNoU7FjuzZtrnXQYHxHSawJvyU1bOZvYlVs4YT-jC5vqmBVLBWWV6iJJ6oCYJWMfsAjWJktynEx_n975z2E)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEF3S2010XsAp4Ykbc0iSZnHQ78v95COjLlgGANTG0XISnNZrRdMJB0k4Y__aokeNwmhZ31zFspOCZKAaV1gGUzKJiGc8nOdJAxBG6cmyesBivg8RqU8WpnBkfi)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEMbdnGgArCo4uL41wNiXFOy7l_iM7zwE8wIF50h8RPc5xCf26UDHjLzzoQG2Eftxr1Cy7u8Je7PEbBZRuJGqUHxDtdVL7kTkxZuw7HhmAn6BPONa2oMcAYpt5N30dmSuAM8fSPXprfgmqpxDQKj1kb5GX6L7_cOpQ9TtUP3v1P1SBeS2eSJOu2MjfWxcbdWo7GiDE2qR5u3ZBvC-i3z0BHCWPHlYtYhzdqVwNZ8qqJwL04)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGAX0QrOTVwsoRkJDIh8_7SuVbNKApdYaEDnmSfqXJP6S2aqCQukip6YMLy9eF3Fxq2GB9BQR7lyF4e0BLI9Tn8b7CBkmkUveyhvc1vsoDFgHhi-VPrQA==)
- [marcel.science](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFnJUGmzsjg1OT5k4BjRlIZ8-6HqQrMOEr73eQNZKG-XEEiwo-AxfSlnrvXgj8EixZqCjPBAyzszfWL0UgL_fGrVnd8URpLxZ4QVKI2-w==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMNpfNR5aqjfCdeEBwSciZrCaQQPDFyQP1T6ogZuG4Bq5-iaKCccOgExbxnZI1MZfG-QcVYMkTLdGMG6iIFpSe3nyK2wmOPxs2kTIJppcOxOa9GUmNKYNIKw==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGn5i-krlssHFwHV0GjFu46ZsbTpvln78k1jjSts9I0OF_zxkVP2ZGV5QodKY6U7Xw00w6YwyOk8JYaaY0O4NhpUI4WLHBuh5j60zPEf2cf2kSPmePA9ytNl_RoLGnCbQv24fPSSS7UG35KCaNiUMyY6U6icaEDOvZV0G-zrn0bVv8HxX3azg==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEN9XY43fpAzU2t2VrefUP0pbJ09B_R49eR6Ma0PAFJ8Dig9dAvSwVB_1fv9_V5Glsy4lUFDS9YhOvWww1RSbv8cX_9KgLHrEyfy3CELYb6ILg9RolSEOO3LaM=)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFyvKs6T9JLclb0zGi82S7B4eW0HUU2VY7tpQsVDFbE0E3M3oCtg4-oChxAZuUJjjhUEC8F2RD3duMYXGyiqlvEqg7sLMYRHHbqkYgzP0MFKJePFH2UXZTxD9tGyUponM-pwe5TB8Z2Oh-Jn70iLsMQNS-ZdjxBpgM=)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHcxPSpwYld03lbfY-JbbMR4Cmq-OSDHKULzqmV7Tz7ZBAmNmMSK_v3Cc7o7fssCM7v2x12nqGiM-ukFsUfFtzd0EykHxTJ13y-BgvM7UO2spiW-Tw03FHRfNJjZt3xDgFJ97PRSZ-l7ilJuPkYZ-YYyRRJJ1GDKQ==)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHttWaVRO7rSwSsl-nMuLv8o_cJRD2jN506U7pNhkwVz3ZJ5qIjuMDigAFnRZhI-1NRi8OdD0r5CIWwLjcdH0_HWNxRpUKwzCBSkBg0xSmzFR6gahvvBL2k1w==)
- [https://www.osti.gov/pages/servlets/purl/1850785](https://www.osti.gov/pages/servlets/purl/1850785)
- [https://preprints.kavlimeetings.org/2021/07/13/learning-intermolecular-forces-at-liquid-vapor-interfaces/](https://preprints.kavlimeetings.org/2021/07/13/learning-intermolecular-forces-at-liquid-vapor-interfaces/)
- [https://arxivdaily.com/thread/58829](https://arxivdaily.com/thread/58829)
- [https://arxivdaily.com/thread/76901](https://arxivdaily.com/thread/76901)
- [https://www.arxivdaily.com/thread/62324](https://www.arxivdaily.com/thread/62324)
- [https://paperity.org/p/273920080/a-fourth-generation-high-dimensional-neural-network-potential-with-accurate](https://paperity.org/p/273920080/a-fourth-generation-high-dimensional-neural-network-potential-with-accurate)
- [https://chemrxiv.org/doi/abs/10.26434/chemrxiv-2025-qt1rr](https://chemrxiv.org/doi/abs/10.26434/chemrxiv-2025-qt1rr)
- [https://arxiv.org/abs/2603.04228](https://arxiv.org/abs/2603.04228)
- [https://arxiv.org/html/2602.22086v1](https://arxiv.org/html/2602.22086v1)
- [https://note.com/handsomemaskot/n/n2181067b91f6](https://note.com/handsomemaskot/n/n2181067b91f6)
- [https://github.com/imichaelen/imichaelen.github.io](https://github.com/imichaelen/imichaelen.github.io)
