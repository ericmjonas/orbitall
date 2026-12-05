# Gemini (gemini-4-carbon): where neural network potentials fail

*Gemini (gemini-4-carbon)'s final report (step 3 of 3), written from [its brainstorm](gemini-4-carbon/brainstorm.md) and its 13 literature searches, which are listed at the end. Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/report.txt`, effort `medium`, no web search. It took 7 min 27 s (435388 input and 37130 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../README.md) says so.*

---

## Areas considered and found

| Area | Source | Papers found | Verdict on evidence strength |
| :--- | :--- | :--- | :--- |
| 1. Charge states, ions, tautomers, and electronic states | Brainstorm | 21 primary (+3 cross-referenced) | **Strong** on charge/spin blindness, QEq delocalization, and $2\text{–}3+\text{ kcal/mol}$ aqueous tautomer/proton-transfer errors; counter-evidence on single-electron organometallic redox and `PCET`. |
| 2. "Electron alchemy" and charged-fragment size-inconsistency | Turned up during search | 2 primary (+3 cross-referenced) | **Strong (2026)** that global-$Q$ models (`UMA`, `MACE-OMol`, `Orb`) form spurious covalent bonds between like-charged anions and violate size consistency at infinite separation. |
| 3. Conformer ranking, torsional profiles, and functional-group geometries | Brainstorm | 17 primary (+6 cross-referenced) | **Strong counter-evidence** that modern 2-layer equivariant NNPs solve neutral torsions, paired with **strong failure evidence** on charged torsions, hypervalent S, heavy halogens, and multi-task heads; **thin** on atropisomers. |
| 4. Gas-phase "self-solvation" collapse and broken solution error cancellation | Turned up during search | 4 primary (+1 cross-referenced) | **Strong** that vacuum NNPs collapse polar/charged ligands into unphysical intramolecular H-bonds/salt bridges and that naive ML/MM can underperform classical MM in water. |
| 5. Long-range electrostatics, polarization, and dispersion cutoffs | Brainstorm | 19 primary (+6 cross-referenced) | **Strong** on $>6\text{ Å}$ cutoff walls, active-site (`PLA15`) errors, polypeptide Hessian oversquashing, and pairwise D3/D4 supramolecular errors; **strong counter-evidence** in dielectric-screened bulk water. |
| 6. Hybrid NNP/MM coupling and alchemical free energy calculations | Brainstorm | 22 primary (+5 cross-referenced) | **Strong** on mechanical-embedding polarization blindness, $\text{MM}\to\text{NNP}$ overlap collapse, and soft-core MPNN non-separability; **strong counter-evidence** for bespoke soft-core $\lambda$-MACE and `EMLE` fixes; **thin** on link atoms. |
| 7. Solvents, solutions, and condensed-phase liquid thermodynamics | Brainstorm | 14 primary (+10 cross-referenced) | **Strong** on 5–20% bulk liquid density drift, cluster-to-bulk artifacts, and single-ion $\Delta G_{\text{solv}}$ underestimation; **strong counter-evidence** on neutral `FreeSolv` hydration ($<1\text{ kcal/mol}$). |
| 8. Sub-meV BSSE, three-body dispersion, and broken QM error cancellation in liquids | Turned up during search | 4 primary | **Strong (2026)** that sub-meV/atom BSSE and missing 3-body ATM dispersion shift organic liquid densities by $\sim 12\%$ and diffusivities by $>200\%$, and that tighter basis sets break DFT water error cancellation. |
| 9. Chemical reactions, transition states, and covalent warhead reactivity | Brainstorm | 20 primary (+6 cross-referenced) | **Strong** on equilibrium-model barrier failures, TS hallucinations, Coulson–Fischer cusps, and DFT barrier ceilings; **thin** on medicinal covalent warheads and photochemical seams. |
| 10. Molecular dynamics stability, PES holes, and unintended reactivity | Brainstorm | 18 primary (+6 cross-referenced) | **Strong** on nanosecond PES-hole crashes uncorrelated with validation MAE, steric-clash/multi-body collapse, and unwanted proton transfers in MD and crystal relaxations. |
| 11. Integration timestep ceilings ($0.5\text{–}2\text{ fs}$ vs. $4\text{ fs}$ classical MM) | Turned up during search | 3 primary | **Moderate-to-strong** that anharmonic NNP stretches forbid $4\text{ fs}$ rigid-bond constraints, capping NNP/MM at $1\text{–}2\text{ fs}$ and multiplying wall-clock MD cost by $2\text{–}4\times$. |
| 12. Non-conservative forces, broken symmetries, and smoothness artifacts | Brainstorm | 19 primary (+3 cross-referenced) | **Strong** on direct-force NVE drift, liquid-water equipartition violation, $\sum \mathbf{F}_i \neq \mathbf{0}$ momentum drift, `max_neighbors` jumps, and GPU `TF32` optimization stalls; **counter-evidence** on learned $\text{SO}(3)$ in bulk liquids. |
| 13. Hessians, vibrational spectra, and thermochemical entropies | Brainstorm | 21 primary (+2 cross-referenced) | **Strong** on curvature softening, universal failure of the Hessian null space at minima, low-mode ($<400\text{ cm}^{-1}$) instability, CELU VPT2 blow-up, and missing charge-flux IR intensities. |
| 14. Organic molecular crystals, polymorphs, and pharmaceutical salts | Brainstorm | 18 primary (+6 cross-referenced) | **Strong** that zero-shot foundation NNPs fail to resolve sub-kJ/mol polymorphs, organic salts/cocrystals, unit-cell volumes, and polymorphic phase transitions; **counter-evidence** after monomer $\Delta$-correction or active fine-tuning. |
| 15. Inherited quantum-chemistry errors and multi-fidelity data flaws | Brainstorm | 18 primary (+6 cross-referenced) | **Strong** on `PBE-D3` solid-state proton-transfer delusions, `ORCA` `RIJCOSX`/grid force noise in major datasets, SCF/IRC label corruption, and multi-dataset stitching seams. |
| 16. Out-of-distribution medicinal chemistry and catastrophic forgetting | Brainstorm | 16 primary (+7 cross-referenced) | **Strong** on structural/connectivity OOD force degradation, naive fine-tuning catastrophic forgetting, and overconfident committee UQ; **very thin** on modern medchem bioisosteres. |
| 17. Benchmarking illusions, data leakage, and extreme-value artifacts | Brainstorm | 12 primary (+14 cross-referenced) | **Strong** on `OMol25` benchmark leakage, intermolecular force masking, unrelaxed clash artifacts, and QM reference confounding; **thin** (with CSP counter-evidence) on medchem "winner's curse". |

**Brainstormed failure modes for which nothing was found:**

- **Multi-ion charge competition in realistic drug formulations:** No study tests boxes combining a polyprotic/zwitterionic drug, explicit counterions ($\text{Na}^+, \text{Cl}^-$, mesylate), and narrow-HOMO–LUMO-gap heterocycles in water to see whether global-$Q$ or QEq models leak counterion electron density onto conjugated drug scaffolds.
- **Explicit water-box size-extensivity curves ($N = 10 \to 2{,}000$ waters) for global-$Q$ embeddings:** No published scaling curve tracks single-ion solvation energy or forces vs. water count $N_{\text{atoms}}$ in `UMA`, `eSEN`, or `MACE-OMol`.
- **Spin-state splitting inside full metalloprotein pockets:** No benchmark tests foundation NNPs on high-spin/low-spin or broken-symmetry energetics of metalloenzyme cofactors (such as cytochrome P450 heme $\text{Fe}^{2+/3+}$) inside full protein environments (`PDB-TM` only evaluates single-state forces/energies).
- **Sulfonamide/aniline pyramidalization and chiral $\text{P(V)/S(VI)}$ prodrug conformers:** No study directly benchmarks sulfonamide or aniline nitrogen pyramidalization angles/inversion barriers against X-ray CSD or coupled-cluster geometries, nor Gauche/anomeric preferences of chiral phosphoramidate/phosphorothioate prodrugs or sulfoximines.
- **Full-length PROTAC conformers and ternary-complex interfaces:** No benchmark evaluates all-atom NNPs on $80\text{–}150+$ heavy-atom PROTAC conformational ensembles or E3–degrader–target ternary-complex cooperativity and interfacial water networks.
- **Condensed-phase $4.5\text{–}7\text{ Å}$ damping-zone ripples in organic salt-bridge PMFs:** Despite indirect evidence in gas-phase polypeptide Hessians and carbonate battery electrolytes, no study directly tests whether short-range/long-range stitching ripples skew organic salt-bridge ($\text{R–NH}_3^+\cdots{}^-\text{OOC–R}'$) CIP/SSIP populations in water.
- **Medicinal covalent-warhead link-atom cuts and non-Michael warhead barriers:** No ML/MM boundary benchmark quantifies link-atom cleavage errors on covalent warheads attached to catalytic Cys/Ser, nor do systematic NNP barrier benchmarks exist for boronic acids/oxaboroles, reversible nitriles, chloroacetamides, or SuFEx warheads.
- **Hidden bimodal H-bond hysteresis in rapid protein-pocket NEQ switching:** No study demonstrates bimodal Crooks work distributions from competing intramolecular ligand H-bonds vs. pocket salt bridges during short $\text{MM}\to\text{NNP/MM}$ switching in proteins, nor are production RBFE/ABFE benchmarks reported yet for `UMA`, `eSEN`, `SO3LR`, or `Orb`.
- **Binary pharmaceutical assay cosolvents, $\log D_{7.4}$, and implicit-in-explicit double-counting tests:** No benchmarks test cosolvent demixing or preferential solvation in water/DMSO, water/MeCN, or water/MeOH mixtures, end-to-end pH-dependent $\log D_{7.4}$ for ionizable drugs, or empirical error magnitudes when an SMD/CPCM-trained NNP is run inside explicit water.
- **Photochemical $S_1/S_0$ conical intersections and systematic fake-intermediate IRC statistics:** No audit drives 2025–2026 `OMol25` ground-state models directly onto $S_1/S_0$ conical-intersection seams or counts how often concerted cycloadditions split into fake stepwise wells along IRCs.
- **Silent $sp^3$ ($R/S$) racemization in all-atom enhanced sampling:** No report documents silent tetrahedral stereocenter inversion contaminating all-atom metadynamics or `REST2` drug trajectories without crashing MD.
- **GPU `atomicAdd` non-determinism breaking HMC or BAR/MBAR detailed balance:** No empirical test measures Metropolis acceptance bias or free-energy hysteresis from parallel GPU scatter-add rounding.
- **Deuterated-drug metabolic kinetic isotope effects ($k_{\text{H}}/k_{\text{D}}$):** No benchmark evaluates foundation NNPs against coupled-cluster or experimental primary/secondary KIEs for C–H hydroxylation ("deuterium switching").
- **Pharmaceutical channel hydrates and amorphous solid dispersions (ASDs):** No study tests critical water activity ($a_w$) of non-stoichiometric channel hydrates or drug–polymer miscibility and $T_g$ in PVPVA/HPMC-AS solid dispersions.
- **Isolated `6-31G*` $d/f$-polarization angle errors and `VV10` grid-anisotropy floors:** No study isolates `6-31G*` hypervalent $\text{S/P}$ angle distortions from NNP fitting error or shows residual `VV10` grid anisotropy limiting `OMol25` models (which used dense `(99,590)` grids).
- **Stratified bioisostere/metallodrug benchmarks and medchem "winner's curse" audits:** No stratified benchmarks exist for $-\text{SF}_5$, bicyclopentanes, cubanes, or $\text{Pt/Ru/Au}$ metallodrug DNA/protein adducts; no study measures water/protein degradation after naive fine-tuning on a single lead series; and no formal order-statistics audit recomputes DFT energies on the top-$k$ of $10^4\text{–}10^5$ NNP-minimized drug conformers or docked poses.

---

## Summary

Modern neural network potentials have genuinely solved several problems that plagued classical medicinal-chemistry force fields—most notably neutral gas-phase biaryl and fragment dihedral scans (`MACE-OFF23/24`, `Egret-1`, `UMA`, `eSEN`, `AIMNet2`) and bespoke classical torsion parameterization (`presto`, `Torsionator`). Yet across gas, liquid, and solid phases, a low held-out force or energy MAE ($<0.5\text{ kcal/mol}$, $<10\text{ meV/Å}$) routinely coexists with qualitative chemical failures. Before trusting an NNP in drug discovery or chemical biology, an organic chemist should check six failure axes:

1. **Charge, spin, and protomer physics are still fragile.** Coordinate-only and neutral-trained models (`ANI-2x`, `MACE-OFF23/24`) cannot represent ionized drugs, zwitterions, or radicals. Newer foundation models that inject total charge $Q$ globally into node features (`UMA`, `MACE-OMol`, `Orb`) avoid Coulomb solvers at a steep price: they commit **"electron alchemy"**—binding two $\text{Cl}^-$ ions into a neutral-like $\text{Cl}_2$ covalent minimum at short range—crash in explicit-solvent redox MD, and violate size consistency for separated ions. Conversely, models built on global quadratic charge equilibration (QEq) leak fractional charge across insulating solvent boxes and over-polarize in pocket electric fields. Even top models retain $2\text{–}3+\text{ kcal/mol}$ errors on aqueous drug-like tautomer ratios and biochemical proton transfers, mis-ranking nearly 1 in 4 close tautomer pairs.
2. **Vacuum potentials distort polar conformers, and naive ML/MM rarely helps.** Optimizing polar, zwitterionic, or charged ligands with a gas-phase NNP causes unscreened electrostatics to fold the molecule into artificial intramolecular H-bonds or salt bridges ("self-solvation"), inflating bioactive strain estimates. Dropping a gas-phase NNP into a classical protein/water box via mechanical embedding misses pocket polarization and breaks intra- vs. intermolecular error cancellation—yielding no RBFE improvement over modern OpenFF/GAFF2 on most targets and *doubling* conformational free-energy errors for protonated amines in water unless polarizable electrostatic embedding (`EMLE`) is used.
3. **Cluster-trained models drift in bulk liquids and struggle with polymorphs and salts.** Potentials trained on vacuum clusters (`SPICE`, `OMol25`) overestimate organic solvent and water densities by 5–20%—driven heavily by sub-meV/atom BSSE and missing repulsive three-body dispersion—and local cutoffs ($\le 6\text{ Å}$) underestimate divalent ion ($\text{Mg}^{2+}$) hydration free energies and jump $10\times$ in error across $>6\text{ Å}$ gaps. In the solid state, zero-shot foundation models (`UMA-OMC`, `MACE-OFF`, `MACE-MH-1`, `Orb`) cannot resolve $<1\text{ kJ/mol}$ pharmaceutical polymorphs, fail on organic salts and cocrystals, and inherit spurious `PBE-D3` intermolecular proton transfers from `OMC25`.
4. **Reactivity has sharp scope traps and an inherited DFT ceiling.** Equilibrium models (`MACE-OFF`, `ANI-2x`) fail on covalent barriers; reactive `AIMNet2-rxn` silently returns undefined numbers if handed `F, P, S,` or `Cl`; gas-phase NNPs predict barrierless thiolate Michael additions without implicit water; and `UMA` hallucinates non-existent stationary points while hitting a $\sim 2\text{ kcal/mol}$ DFT barrier ceiling relative to coupled-cluster (`PARC`).
5. **Architecture and precision shortcuts silently corrupt dynamics and Hessians.** Non-conservative direct-force heads (`Orb`, direct `EquiformerV2`/`eSEN`) violate equipartition in thermostatted water (heating H to $336\text{ K}$ while cooling O to $230\text{ K}$) and produce asymmetric Jacobians. GPU `TF32` tensor-core defaults stall drug-molecule geometry optimizations, `float32` corrupts Hessians and `MACE` conformer searches, and *none* of 64 tested pretrained MLIPs preserve a clean Hessian null space at their own minima.
6. **Uncertainty and benchmarks flatter foundation models.** Standard 4-model ensembles agree overconfidently on OOD failures—especially **hypervalent sulfur** and **heavy halogens ($\text{Br, I}$)**—while `OMol25` training data partially overlap standard non-covalent and `Transition1x` reactivity benchmarks, inflating apparent zero-shot generalization.

---

## Findings by area

### 1. Charge states, ions, tautomers, and electronic states

Literature evidence here is **strong** across 2021–2026, tempered by notable counter-evidence on single-molecule node conditioning and proton-coupled electron transfer.

- **Coordinate-only and neutral-trained NNPs (`ANI-1x/2x`, `MACE-OFF23/24`) suffer exact input degeneracy on different charge or spin states and fail on ionized drugs, zwitterions, and open-shell radicals.** Even when net charge is added via neural charge equilibration (`AIMNet2`), CSD conformer recovery drops from 81.4% on neutrals to 70.9% on charged drug-like molecules, with $3.33\text{–}5.71\text{ kcal/mol}$ MAEs on `PA26` proton affinities.
  - Tsz Wai Ko et al. (2021), A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer, *Nature Communications*, `10.1038/s41467-020-20427-2`
  - Roman Zubatyuk et al. (2021), Teaching a neural network to attach and detach electrons from molecules, *Nature Communications*, `10.1038/s41467-021-24904-0`
  - Oliver T. Unke et al. (2021), SpookyNet: Learning force fields with electronic degrees of freedom and nonlocal effects, *Nature Communications*, `10.1038/s41467-021-27504-0`
  - Dylan M. Anstine et al. (2025), AIMNet2: a neural network potential to meet your neutral, charged, organic, and elemental-organic needs, *Chemical Science*, `10.1039/D4SC08572H`
  - Chiheb Ben Mahmoud et al. (2025), Assessing zero-shot generalisation behaviour in graph-neural-network interatomic potentials, *Digital Discovery*, `10.1039/D5DD00103J`
  - Bhupalee Kalita et al. (2026), AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry, *Angewandte Chemie International Edition*, `10.1002/anie.202516763`
  - Rick Oerder et al. (2025), ConfRank+: Extending Conformer Ranking to Charged Molecules, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c01259`

- **Counter-evidence on isolated molecules and equilibrium forces—with sharp limits at high charge ($|Q|>10$).** Injecting scalar $Q$ and $S$ directly into node features (`TensorNet`, `UMA`, `eSEN`) resolves electronic degeneracy on *single* molecules at zero extra cost, and across 15 pretrained MLIPs on `SPICE`, model size and dataset scale outweigh explicit Coulomb terms for near-equilibrium forces (where `AceFF-1.1` and `FeNNix-Bio1` still show elevated charged-to-neutral error ratios). However, `UMA` encodes discrete $(Q,S)$ via separate lookup embeddings that cannot generalize to unseen high charges (e.g., polyionic biologics with $|Q|>10$).
  - Guillem Simeon et al. (2025), Broadening the Scope of Neural Network Potentials through Direct Inclusion of Additional Molecular Attributes, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01625`
  - Peter Eastman et al. (2026), Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00130`
  - Brandon M. Wood et al. (2025), UMA: A Family of Universal Models for Atoms, *Advances in Neural Information Processing Systems (NeurIPS 2025)*, `2506.23971`

- **Global quadratic Charge Equilibration (QEq) behaves like a zero-band-gap conductor, leaking fractional charge across disconnected solvent/fragments, over-polarizing in static electric fields, and collapsing distinct charge states as supercell size grows.** *(Vondrák et al. (2026) and Peeketi et al. (2026) include solid/interfacial testbeds alongside water/electrolytes because the quadratic QEq size-collapse and chemical-potential equalization mathematically hit any large solvated drug/protein box.)*
  - Martin Vondrák et al. (2025), Pushing charge equilibration-based machine learning potentials to their limits, *npj Computational Materials*, `10.1038/s41524-025-01791-3`
  - Martin Vondrák et al. (2026), Integrating Charge Equilibration with Equivariant Machine-Learning Interatomic Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00553`
  - Akhil Reddy Peeketi et al. (2026), Fragment-Constrained Charge Equilibration for Charge-Aware Machine Learning Potentials at Electrochemical Interfaces, *arXiv*, `2604.27910`
  - Da Bean Han and Hyun Woo Kim (2026), A Charge-Consistent Long-Range Machine-Learned Interatomic Potential Compatible with Quantum Linear System Algorithms, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01621`

- **Aqueous tautomer ranking, $\text{p}K_a$ basin offsets, and biochemical proton transfers remain $2\text{–}6+\text{ kcal/mol}$ failure zones for standalone NNPs, and co-training across inorganic + organic domains degrades tautomer accuracy nearly sevenfold.** Out-of-the-box `ANI-1ccx` and `ANI-2x` yield $3.15\text{–}6.7\text{ kcal/mol}$ RMSEs on aqueous `Tautobase` (with `ANI-2x` showing non-repeatable explicit-water runs), `MACE-OFF23(S)` still leaves $\sim 3\text{ kcal/mol}$ RMSE in explicit water, `AIMNet2 + CPCM-X` mis-ranks 23% of near-isoenergetic ($|\Delta G_{\text{exp}}| < 3\text{ kcal/mol}$) drug-like tautomer pairs and requires linear empirical scaling for $\text{p}K_a$, standalone MLIPs (`ANI`, `MACE-OFF23/24`, `Orb-v2/v3`) fail on biochemical proton transfers compared to $\Delta$-learned `PM6-ML`/`QDπ`, and merging inorganic crystals with organics in `Hybrid MPNICE` inflates `Tautobase` MAE from $0.49$ to $3.36\text{ kcal/mol}$.
  - Marcus Wieder et al. (2021), Fitting quantum machine learning potentials to experimental free energy data: predicting tautomer ratios in solution, *Chemical Science*, `10.1039/D1SC01185E`
  - Jinzhe Zeng et al. (2023), Modern semiempirical electronic structure methods and machine learning potentials for drug discovery: Conformers, tautomers, and protonation states, *The Journal of Chemical Physics*, `10.1063/5.0139281`
  - Corin Wagen and Arien Wagen (2024), Efficient and Accurate pKa Prediction Enabled by Pre-Trained Machine-Learned Interatomic Potentials, *ChemRxiv*, `10.26434/chemrxiv-2024-8489b`
  - Rowan Scientific (2024), Tautomer and Conformer Workflows Now Available / Tautomer Search Benchmarks *(Blog / Technical Benchmark Report)*, *Rowan Newsletter & Documentation*, `https://docs.rowansci.com`
  - Xiaolin Pan et al. (2025), Fast and Accurate Prediction of Tautomer Ratios in Aqueous Solution via a Siamese Neural Network, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00041`
  - John L. Weber et al. (2025), Efficient Long-Range Machine Learning Force Fields for Liquid and Materials Properties, *arXiv*, `2505.06462`
  - Guilherme M. Arantes and Jan Řezáč (2025), Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00690`
  - *(See also Sara Tkaczyk et al. (2026) in Area 6.)*

- **Even at `OMol25` scale ($>100\text{M}$ DFT points), ionization energies, electron affinities, spin gaps, pure electron-transfer (`ET`) redox ions, and explicit-solvent redox MD fail without explicit spin/charge physics.** `OMol25` baselines (`eSEN`) incur $200\text{–}500\text{ meV}$ ($4.6\text{–}11.5\text{ kcal/mol}$) errors on IP/EA and spin gaps; `MACE-OMol` and `UMA-S-1p1` crash catastrophically during explicit-solvent redox equilibration (fixed by polarizable `MACE-POLAR-1`); `UMA`/`MACE-OMol-0` rival DFT on charge-neutral `PCET` (quinones) but degrade on net-charge-changing multielectron `ET`; and geometry-only universal models (`MACE-MP-0`, `Orb`, `MatterSim`) average over conflicting local spin/SCF states in transition metals. *(Zhu et al. (2026) and Deng et al. (2026) use solid/84-element datasets, included because spin-crossover SCF discontinuities and magnetic ambiguity directly poison $\text{Fe/Mn/Co/Cu}$ bioinorganic cofactors.)* As partial counter-evidence, `eSEN-S` and `UMA` match low-cost DFT on 1-electron organometallic reduction potentials, though `UMA-M`/`eSEN-S` still suffer $>1\text{ V}$ ($>23\text{ kcal/mol}$) RMSE outliers on main-group redox sets *(see Sawyer VanZanten and Corin C. Wagen (2025) in Area 16)*.
  - Daniel S. Levine et al. (2025), The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models, *arXiv*, `2505.08762`
  - Corin Wagen and Ari Wagen (2025), Exploring Meta's Open Molecules 2025 (OMol25) & Universal Models for Atoms (UMA) *(Blog)*, *Rowan Scientific Blog*, `https://www.rowansci.com/blog/exploring-omol25`
  - Ilyes Batatia et al. (2026), MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry, *arXiv*, `2602.19411`
  - Yicheng Chen et al. (2026), Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials, *Precision Chemistry*, `10.1021/prechem.5c00258`
  - Yuri Cho et al. (2026), Benchmarking physics-inspired machine learning models for transition metal complexes with diverse charge and spin states, *Digital Discovery*, `10.1039/D5DD00571J`
  - Zhenyu Zhu et al. (2026), Role of spin-crossover phenomena in DFT training data for robust machine-learning interatomic potentials, *Physical Review B*, `10.1103/q6gr-35vw`
  - Yanhao Deng et al. (2026), When Is Magnetic Information Needed in Machine-Learning Interatomic Potentials?, *arXiv*, `2611.39387`

---

### 2. "Electron alchemy" and charged-fragment size-inconsistency

Turned up during the 2025–2026 search with **strong, quantitative evidence**.

- **"Electron alchemy": global-charge-conditioned foundation models (`UMA`, `MACE-OMol`, `Orb`) cannot localize atomic charges, transmuting two like-charged halide anions ($\text{Cl}^- + \text{Cl}^-$) into a spurious covalent $\text{Cl}_2$-like bond minimum at short range and artificially dissociating covalent $\text{Cl}_2$ in water when two distant $\text{Cl}^-$ ions coexist beyond the cutoff.** Explicit atomic charge equilibration + Coulomb repulsion (`AIMNet2`, `MACE-POLAR-1`) eliminates the spurious like-ion bond.
  - Ericka Roy Miller et al. (2026), Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00719`
  - *(See also Ilyes Batatia et al. (2026) `MACE-POLAR-1` in Area 1.)*

- **Asymptotic size-inconsistency ($\delta_\infty = E_{AB}(\infty) - E_A - E_B \neq 0$) for charged dimers and supermolecules.** Even past all interaction cutoffs, global-$Q$ embeddings and global QEq couple disconnected fragments: on `SAPT10k`, `UMA` shows large non-additivity offsets even on like-charge pairs, `AIMNet2` and `MACE-POLAR` show their largest residuals on opposite-charge ion pairs, and `SO3LR Tauri`—while exact for neutral pairs—retains finite residuals for charged fragments (requiring separated-supermolecule $E_{AB}(\infty)$ references in binding/alchemical cycles).
  - Adil Kabylda et al. (2026), SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table, *arXiv*, `2611.06237`
  - *(See also Thomas Plé et al. (2025) `FeNNix-Bio1` in Area 7.)*

---

### 3. Conformer ranking, torsional profiles, and functional-group geometries

Evidence is **strong**—featuring clear **counter-evidence** on neutral torsions alongside **strong failure evidence** on charged rotors, shallow/inorganic models, hypervalent S, and heavy halogens, and **thin counter-evidence** on atropisomers.

- **Counter-evidence on neutral rotors, paired with sharp failures on charged torsions, multi-task charge/energy heads, 1-layer cutoffs, and inorganic-pretrained models.** Two-layer equivariant organic models (`MACE-OFF23(M/L)`, `Egret-1`, `GRACE-OFF (2L)`, `UMA`) achieve $\sim 0.25\text{ kcal/mol}$ barrier errors on `TorsionNet-500`, surpass composite DFT on `ROT34` rotational constants, and cut bespoke SMIRNOFF torsion errors $3\times$ vs. OpenFF Sage (`presto`, `Torsionator`). However: (1) neutral-trained `MACE-OFF23` and `AceFF-1.0` spike in error on charged medchem rotors (deprotonated sulfonamides, protonated amines), and charged species remain the largest outliers even for `UMA-s-1.2`, `OrbMol`, and `AceFF-2`; (2) co-training `AceFF-2-RESP-1` to jointly predict RESP charges and energies regresses torsional accuracy back toward `ANI-2x`; (3) 1-layer `GRACE-OFF (1L)` and inorganic `MACE-MP`/`Orb-v3` perform poorly on `TorsionNet`; and (4) `MLIPAudit` shows top models still score only $0.65\text{–}0.71$ across full 500-molecule dihedral audits.
  - Shae-Lynn J. Lahey et al. (2020), Benchmarking Force Field and the ANI Neural Network Potentials for the Torsional Potential Energy Surface of Biaryl Drug Fragments, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.0c00904`
  - Pavan Kumar Behara et al. (2024), Benchmarking Quantum Mechanical Levels of Theory for Valence Parametrization in Force Fields, *The Journal of Physical Chemistry B*, `10.1021/acs.jpcb.4c03167`
  - Dávid Péter Kovács et al. (2025), MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules, *Journal of the American Chemical Society*, `10.1021/jacs.4c07099`
  - Elias L. Mann et al. (2025), Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation, *arXiv*, `2504.20955`
  - Leon Wehrhan et al. (2025), MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials, *arXiv* / *NeurIPS 2026*, `2511.20487`
  - Stephen E. Farr et al. (2026), AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules, *arXiv*, `2601.00581`
  - Anna Katharina Picha et al. (2026), GRACE-OFF: A Machine-Learned Interatomic Potential for Organic Liquids Using the GRACE Architecture, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01169`
  - Finlay Clark et al. (2026), Fast training of bespoke SMIRNOFF-format molecular mechanics force fields using machine learning potentials, *ChemRxiv*, `10.26434/chemrxiv.15004169`
  - Giorgia Brosio et al. (2026), Torsionator: Dihedral Parameterization and Conformer Search Made Easy, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01006`
  - *(See also Stephen E. Farr and Gianni De Fabritiis (2026) in Area 6.)*

- **Zero-shot conformer ranking degrades on therapeutic macrocyclic peptides, bulky multi-rotor ligands, strained non-equilibrium conformers (`ANI-2x`, `MACE-OFF23(S)`), and unrelaxed MM geometries.** Scoring `MMFF94`/`UFF` geometries without NNP relaxation scrambles conformer energies (`Folmsbee`); `ANI-2x` can stall at nonsmooth saddle points far from equilibrium (`DeepConf`) and jumps to $4.41\text{ kcal/mol}$ MAE on strained `Wiggle150` drug conformers, while `MACE-OFF23(S)` hits $75.6\text{ kcal/mol}$ RMSE on large normal-mode displacements (`CUT400`); `MACE-OMol` suffers `float32` conformer-optimization instabilities on large complexes (`MARS`); `UMA` drops below $\rho = 0.6$ Spearman correlation on flexible bisphosphine catalyst conformers; and baseline `AIMNet2` trails on `CREMP` macrocycles and cyclosporine A until continual co-training (`AIMNet2-macro`).
  - Dakota Folmsbee and Geoffrey Hutchison (2021), Assessing conformer energies using electronic structure and machine learning methods, *International Journal of Quantum Chemistry*, `10.1002/qua.26381`
  - Omer Tayfuroglu et al. (2025), DeepConf: Leveraging ANI-ML Potentials for Exploring Local Minima with Application to Bioactive Conformations, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.4c02053`
  - Rebecca R. Brew et al. (2025), Wiggle150: Benchmarking Density Functionals and Neural Network Potentials on Highly Strained Conformers, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00015`
  - Runtian Gao et al. (2026), Extending AIMNet2 to Macrocyclic Peptides through Data-Efficient Continual Training, *The Journal of Physical Chemistry A*, `10.1021/acs.jpca.6c06253`
  - Sergio Suárez-Dou et al. (2026), MARS: Machine-Learned Force Field Framework for Automated Conformational Sampling, Vibrational Spectroscopy, and Microsolvation, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01588`
  - Adarsh V. Kalikadien and Evgeny A. Pidko (2026), Performance of Meta's Universal Model for Atoms across the Conformational and Configurational Space of Diverse Transition-Metal Catalysts, *The Journal of Physical Chemistry A*, `10.1021/acs.jpca.5c07061`
  - *(See also Kavindri Ranasinghe et al. (2025) in Area 10 and Ari Wagen and Corin Wagen (2025) in Area 12.)*

- **Isotropic atom-centered monopoles miss anisotropic halogen $\sigma$-holes and lone pairs, and both `AIMNet2` and `MACE` show elevated per-molecule failure rates on hypervalent sulfur and heavy halogens ($\text{Br, I}$).** Off-center virtual sites (`DCM-net`, `PENNe`), atomic multipoles, electron-density prediction (`PET-rho-OMol25`), or targeted 3.8M-dimer pretraining (`AIMNet2(2025)`) are required to capture directional $\sigma$-hole interactions.
  - Moritz Thürlemann et al. (2022), Learning Atomic Multipoles: Prediction of the Electrostatic Potential with Equivariant Graph Neural Networks, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.1c01021`
  - Eric D. Boittier and Markus Meuwly (2026), Efficient, Equivariant Predictions of Distributed Charge Models, *arXiv*, `2602.07234`
  - Paolo Pegolo et al. (2026), A general-purpose electron density model for molecular chemistry, *arXiv*, `2611.34732`
  - *(See also Shams Mehdi et al. (2026) in Area 16, Kamal Singh Nayal et al. (2026) in Area 17, and Sebastian Dick et al. (2026) `PENNe` in Area 7.)*

- **Counter-evidence (thin—two 2026 studies) on hindered $sp^2\text{–}sp^2$ atropisomer barriers.** Contrary to suspected catastrophic failure on compressed ortho-clashes, `QRNN-TB` TS searches + DFT single points reach $2.0\text{ kcal/mol}$ RMSE across 65 drug-like molecules (`>90%` class accuracy vs. $5.4\text{ kcal/mol}$ RMSE for `OPLS4`), and `UMA//GFN2-xTB` achieves $1.2\text{ kcal/mol}$ MAE ($1.6\text{ kcal/mol}$ RMSE) against experimental atropisomer barriers—though errors still misclassify borderline $18\text{–}22\text{ kcal/mol}$ Class 1/2/3 switches and $sp^3$ atropisomers remain untested.
  - Ty Balduf et al. (2026), Prediction of Atropisomerism for Drug-like Molecules, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c02720`
  - Nils van Staalduinen and Christoph Bannwarth (2026), Automated Classification and Representation of $\text{sp}^2\text{–sp}^2$ Atropisomers in the MolBar Identifier, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.6c00688`

---

### 4. Gas-phase "self-solvation" collapse and broken solution error cancellation

Turned up during the search with **strong evidence** for drug-discovery conformer and ligand-strain workflows.

- **Evaluating bioactive ligand strain with vacuum MLIPs (`ANI`, `MACE`, gas-phase `AIMNet2`) fails for polar, zwitterionic, and charged PDB ligands because unscreened gas-phase electrostatics collapse unbound conformers into artificial intramolecular H-bonds and salt bridges.** Even on neutral `LigBoundConf 2.0` ligands, end-to-end global search strain errors in vacuum `StrainRelief` reach $3.56\text{–}4.83\text{ kcal/mol}$ (vs. $1.4\text{ kcal/mol}$ on matched conformers); continuum-solvated `AIMNet2-CPCM` fixes the collapse across 7,887 PDB ligands.
  - Hatice Gokcan and Olexandr Isayev (2026), Efficient and Accurate Ligand Strain Calculations in Solution with the AIMNet2 Neural Network Potential, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.6c02468`
  - Ewan R. S. Wallace et al. (2025), Strain Problems Got You in a Twist? Try StrainRelief: A Quantum-Accurate Tool for Ligand Strain Calculations, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c00586`

- **Naively substituting a gas-phase NNP for a solute's internal energy inside explicit fixed-charge MM solvent breaks intra- vs. intermolecular error cancellation and can perform *worse* than classical MM alone.** In explicit water metadynamics of protonated 2-phenylethylamine drugs, standard ML/MM doubles conformational $\Delta G$ MAE from $0.9\text{ kcal/mol}$ (GAFF) to $1.9\text{ kcal/mol}$ (cured only by pairing solvent-scaled ML charges with polarizable `SWM3` water); similarly, `ANI-2x`/MM over-stabilizes intramolecular $\text{O–H}\cdots\text{F}$ H-bonds in $\gamma$-fluorohydrins in $\text{CHCl}_3$.
  - Christopher D. Williams et al. (2026), Prediction of Charged Small Molecule Conformations in Solution Using a Balanced ML/MM Potential, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c02706`
  - João Morado et al. (2023), Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.2c01510`

---

### 5. Long-range electrostatics, polarization, and dispersion cutoffs

Evidence is **strong** across gas, interfacial, pocket, and condensed phases, featuring a well-characterized split between unscreened/interfacial failures and **bulk aqueous counter-evidence**.

- **Finite radial cutoffs ($\sim 5\text{–}6\text{ Å}$) cause a $10\times$ error jump past $6\text{ Å}$ (`UMA-S-1.1`: $0.47 \to 4.49\text{ kcal/mol}$), $11\text{–}30\text{ kcal/mol}$ errors on charged `PLA15` protein–ligand active sites (where all tested NNPs trail `g-xTB`), and "false metallization" (giant dipole fluctuations collapsing the electronic band gap) at polar water interfaces.** *(Sanocki and Zavadlav (2026) test porous MOFs, included because pore-cavity OOD cutoff breakdown mirrors protein binding cavities.)*
  - Shuwen Yue et al. (2021), When do short-range atomistic machine-learning models fall short?, *The Journal of Chemical Physics*, `10.1063/5.0031215`
  - Samuel P. Niblett et al. (2021), Learning intermolecular forces at liquid–vapor interfaces, *The Journal of Chemical Physics*, `10.1063/5.0067565`
  - Bingqing Cheng (2025), Latent Ewald summation for machine learning of long-range interactions, *npj Computational Materials*, `10.1038/s41524-025-01577-7`
  - Ishaan Ganti (2025), Benchmarking Protein–Ligand Interaction Energy *(Blog)*, *Rowan Scientific Blog*, `https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy`
  - Isaac J. Parker et al. (2026), False Metallization in Short-Ranged Machine Learned Interatomic Potentials, *arXiv*, `2603.04228`
  - Michał Sanocki and Julija Zavadlav (2026), Generalization of long-range machine learning potentials in complex chemical spaces, *Digital Discovery*, `10.1039/D5DD00570A`
  - *(See also Daniel S. Levine et al. (2025) and Ilyes Batatia et al. (2026) `MACE-POLAR-1` in Area 1.)*

- **Stacking message-passing layers fails to recover $25\text{–}60\text{ Å}$ polypeptide Hessian couplings due to oversquashing, mislearned polynomial decay tails trigger MD crashes, and scalar/pairwise long-range heads (`SO3LR`, `Ewald`, `RANGE`) introduce oscillatory intermediate-distance Hessian artifacts.**
  - Arthur Kosmala et al. (2023), Ewald-based Long-Range Message Passing for Molecular Graphs, *Proceedings of the 40th International Conference on Machine Learning (ICML)*, `2303.04791`
  - Malte Esders et al. (2025), Analyzing Atomic Interactions in Molecules as Learned by Neural Networks, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01424`
  - J. Thorben Frank et al. (2026), Machine learning global atomic representations with Euclidean fast attention, *Nature Machine Intelligence*, `2412.08541`
  - Àlex Solé et al. (2026), Machine Learning Multiscale Interactions, *arXiv*, `2605.25710`
  - Jay L. Kaplan et al. (2026), NEMORA: Neural Equivariant Multipole Operators for Long-Range Atomistic Learning, *arXiv*, `2610.10776`

- **Supervising long-range heads on Hirshfeld partial charges systematically underestimates organic dimer electrostatics (vs. MBIS or energy/force-only Latent Ewald Summation), while `LES` still lacks a well-defined scalar $\varepsilon_\infty$ across heterogeneous interfaces and early `LODE` descriptors suffered short-range overlap contamination.**
  - Yusuf Shaidu et al. (2024), Incorporating long-range electrostatics in neural network potentials via variational charge equilibration from shortsighted ingredients, *npj Computational Materials*, `10.1038/s41524-024-01225-6`
  - Nguyen Thien Phuc Tu et al. (2025), Long-Range Interactions in High-Dimensional Neural Network Potentials: A Benchmark Study for Small Organic Molecules, *The Journal of Physical Chemistry B*, `10.1021/acs.jpcb.5c05387`
  - Philip Loche et al. (2025), Fast and flexible long-range models for atomistic machine learning, *The Journal of Chemical Physics*, `10.1063/5.0251713`
  - Dongjin Kim et al. (2025), A Universal Augmentation Framework for Long-Range Electrostatics in Machine Learning Interatomic Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01400`
  - Dongjin Kim and Bingqing Cheng (2026), Long-range electrostatics for machine learning interatomic potentials is easier than we thought, *The Journal of Chemical Physics*, `10.1063/5.0316886`
  - William J. Baldwin et al. (2026), Design Space of Self-Consistent Electrostatic Machine Learning Interatomic Potentials, *arXiv*, `2603.14700`
  - Yoonjae Park et al. (2026), Polarizable atomic multipoles for learning long-range electrostatics, *arXiv*, `2605.05746`

- **Pairwise `D3/D4` dispersion omits collective screening and 3-body terms, leaving large outlier errors across all universal MLIPs (`AIMNet2(2025)`, `MACE-OMol`, `UMA-S-OMol`) on extended `S12L` and `L7` supramolecular host–guest complexes and $3\text{–}350$ atom biomolecules.**
  - Oliver T. Unke et al. (2024), Biomolecular dynamics with machine-learned quantum-mechanical force fields trained on diverse chemical fragments, *Science Advances*, `10.1126/sciadv.adn4397`
  - Adil Kabylda et al. (2025), Molecular Simulations with a Pretrained Neural Network and Universal Pairwise Force Fields, *Journal of the American Chemical Society*, `10.1021/jacs.5c09558`
  - Evgeny Moerman et al. (2026), MBD-ML: Many-Body Dispersion from Machine Learning for Molecules and Materials, *PRX Intelligence*, `10.1103/pv86-l9h7`
  - Kamal Singh Nayal et al. (2026), Benchmarking Universal Machine-learned Interatomic Potentials for Intermolecular and Noncovalent Interactions, *ChemRxiv*, `10.26434/chemrxiv.15000203/v1`
  - *(See also Sebastian Dick et al. (2026) `PENNe` in Area 7.)*

- **Counter-evidence in strongly screened bulk water ($\varepsilon \approx 80$) vs. dilute/absolute ion thermodynamics.** In bulk water, concentrated $\text{NaCl}$, `Ala3`, `Trp-cage`, and `Crambin`, two-layer short-range MPNNs match explicit Ewald/D4 models on RDFs and concentrated $\text{Na}^+\text{Cl}^-$ CIP/SSIP PMFs (`<0.2 kcal/mol` deviation, though a 1-layer $8\text{ Å}$ model distorts CIP/SSIP and crashes at $3.15\text{ ns}$). However, short-range models still **severely underestimate absolute $\text{Mg}^{2+}$ solvation free energies** and corrupt dilute $\text{H}_3\text{O}^+/\text{OH}^-$ separation PMFs ($\text{p}K_w$) beyond $3\text{ Å}$ despite identical force MAEs.
  - Viktor Zaverkin et al. (2026), Performance of Universal Machine-Learned Potentials with Explicit Long-Range Interactions in Biomolecular Simulations, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01828`
  - Lisa Hetzel and Christopher J. Stein (2026), Short-Range Machine-Learning Potentials for Aqueous Electrolyte Solutions, *ChemPhysChem*, `10.1002/cphc.70385`
  - Corin Wagen (2025), Long-Range Forces and Neural Network Potentials *(Blog)*, *Corin Wagen's Blog*, `10.59350/cwagen.171145466`
  - Sebastian Falkner et al. (2026), Can DFT-Trained Neural Network Potentials Reproduce Structure, Solvation, and Water-Exchange Properties in Aqueous Magnesium Solutions?, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01270`
  - Samuel Varner et al. (2026), Fortuitous Cancellation of Competing Effects in the Free Energy of Water Autoionization: Long-Range Electrostatics, System Size, and Nuclear Quantum Effects, *arXiv*, `2611.08874`

---

### 6. Hybrid NNP/MM coupling and alchemical free energy calculations

Evidence is **strong** on mechanical-embedding blind spots, bookending overlap collapse, and soft-core MPNN non-separability, with **strong counter-evidence** when full-$\lambda$ soft-core or multipolar electrostatic embedding is used, and **thin** evidence on covalent link atoms.

- **Mechanical-embedding ML/MM omits ligand polarization by active-site charges, failing to improve `FreeSolv` hydration (589 solutes) or 108 RBFE edges over `OpenFF 2.2.0` (while inflating error bars $1.2\text{–}9\times$), failing badly on polar `PTP1B`, and underestimating enzymatic barriers for polar mutants.** *Counter-evidence:* Direct equilibrium multi-$\lambda$ ATM mechanical embedding (`ANI-2x`/MM, `AceFF-1.0`/MM) does beat `GAFF2` when internal ligand torsional strain is the dominant error.
  - Kirill Zinovjev et al. (2024), emle-engine: A Flexible Electrostatic Machine Learning Embedding Package for Multiscale Molecular Dynamics Simulations, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c00248`
  - Juan S. Grassano et al. (2024), Assessment of Embedding Schemes in a Hybrid Machine Learning/Classical Potentials (ML/MM) Approach, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.4c00478`
  - Johannes Karwounopoulos et al. (2024), Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential, *The Journal of Physical Chemistry B*, `10.1021/acs.jpcb.4c01417`
  - Johannes Karwounopoulos et al. (2025), Evaluation of Machine Learning/Molecular Mechanics End-State Corrections with Mechanical Embedding to Calculate Relative Protein–Ligand Binding Free Energies, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01427`
  - Zichen Sun et al. (2026), Evaluating Mechanical-Embedding ML/MM for Predicting Mutation Effects in Chorismate Mutase Catalysis, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00761`
  - Valentin Gradisteanu et al. (2026), Simulating enzyme catalysis with electrostatically embedded machine learning potentials, *Chemical Science*, `10.1039/d6sc01156j`
  - Chenchen Wang et al. (2026), An OpenMM-Based ML/MM–MMGBSA Workflow for End-point Protein–Ligand Binding Energy Ranking, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.6c01539`
  - Francesc Sabanés Zariquiey et al. (2025), QuantumBind-RBFE: Accurate Relative Binding Free Energy Calculations Using Neural Network Potentials, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c00033`
  - *(See also Francesc Sabanés Zariquiey et al. (2024) in Area 11.)*

- **Electrostatic-embedding ML/MM faces close-contact electron spill-out/over-polarization without Thole damping, environment non-transferability across homologs/water, electric-field symmetry blind spots, and an irreducible $>1\text{ kcal/mol}$ error if spherical monopoles omit static atomic dipoles (`EMLE–MACE`); in RBFE, dynamic RESP embedding (`AceFF-2-RESP-1`) halves `TYK2` error ($0.86 \to 0.45\text{ kcal/mol}$) but gives zero gain on `CDK2`, `Thrombin`, `p38`, and `JNK1`.** *Counter-evidence:* Multipolar `AMP-BMS/MM` trained on `BMS25` runs $23\text{ }\mu\text{s}$ of stable protein/enzyme ML/MM MD without close-contact blow-ups.
  - Lennard Böselt et al. (2021), Machine Learning in QM/MM Molecular Dynamics Simulations of Condensed-Phase Systems, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.0c01112`
  - Abdul Raafik Arattu Thodika et al. (2025), Machine Learning Quantum Mechanical/Molecular Mechanical Potentials: Evaluating Transferability in Dihydrofolate Reductase-Catalyzed Reactions, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01487`
  - João Morado et al. (2025), Enhancing Electrostatic Embedding for ML/MM Free Energy Calculations, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01464`
  - Moritz Thürlemann et al. (2026), Biomolecular Multiscale Simulation (BMS25) Dataset to Train Neural Network Potentials for QM/MM Settings with Electrostatic Embedding, *Scientific Data*, `10.1038/s41597-026-08138-7`
  - Moritz Thürlemann et al. (2026), Multiscale Neural Network Potential with Anisotropic Message Passing for the Fast and Accurate Simulation of Protein Dynamics and Enzymatic Reactions, *Journal of the American Chemical Society*, `10.1021/jacs.6c00217`
  - Xinhu Sha et al. (2026), Enhancing Machine-Learned Electrostatic Models with Linear Response Theory for Multiscale Simulations in Enzymes, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00900`
  - Stephen E. Farr and Gianni De Fabritiis (2026), Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations, *arXiv*, `2608.13355`
  - Acellera (2026), Does better electrostatics improve RBFE? *(Blog)*, *Acellera News*, `no DOI/URL`
  - Laetitia Kantin et al. (2026), Improved electrostatic machine learning embedding ML/MM scheme for a phosphoryl transfer reaction, *ChemRxiv*, `10.26434/chemrxiv.15010047/v1`
  - Raphael T. Husistein et al. (2026), A Hybrid Message-Passing and Electric-Field Representation for Electrostatic QM/MM Embedding with Machine Learning Interatomic Potentials, *arXiv*, `2610.41523`

- **Standard MD interfaces (`GROMACS nnpot`, `OpenMM-ML`) cannot cut covalent bonds without OOD forces on dangling atoms, while buffer/link-atom wrappers (`BuRNN`, `ML/MM toolkit` with `UMA`) require explicit H-capping for reliable UQ and Hessian mode-flattening to suppress spurious imaginary modes.**
  - Bettina Lier et al. (2022), BuRNN: Buffer Region Neural Network Approach for Polarizable-Embedding Neural Network/Molecular Mechanics Simulations, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.2c00654`
  - Takuto Ohmura et al. (2025), ML/MM toolkit – Towards Accelerated Mechanistic Investigation of Enzymatic Reactions, *ChemRxiv*, `10.26434/chemrxiv-2025-jft1k`
  - Michael Caspary et al. (2026), Buffer Region Embedding for Hybrid Machine-Learned/Molecular-Mechanical Simulations in Complex Environments, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.6c00924`
  - Lukas Müllender et al. (2026), Enabling Biomolecular Simulations with Neural Network Potentials in GROMACS, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00808`

- **Single-step $\text{MM}\to\text{ANI-2x}$ bookending collapses in phase-space overlap (limited overlap in 12/18 `HiPen` drugs, *zero* overlap in 6/18, up to $9.7\text{ kcal/mol}$ variance, and sulfonate bond scission in `hp22`), requiring bidirectional Crooks NEQ switching or normalizing-flow TFEP.**
  - Dominic A. Rufa et al. (2020), Towards chemical accuracy for alchemical free energy calculations with hybrid physics-based machine learning / molecular mechanics potentials, *bioRxiv*, `10.1101/2020.07.29.227959`
  - Andrea Rizzi et al. (2023), Free energies at QM accuracy from force fields via multimap targeted estimation, *Proceedings of the National Academy of Sciences*, `10.1073/pnas.2304308120`
  - Sara Tkaczyk et al. (2024), Reweighting from Molecular Mechanics Force Fields to the ANI-2x Neural Network Potential, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.3c01274`

- **Unmodified many-body MPNNs diverge at $r\to 0$ steric overlaps and corrupt neighbor embeddings under naive alchemical $\lambda$-scaling, while `ANI-2x` causes non-repeatable explicit-water free energies by slowing water and trapping solutes.** *(Nam et al. (2025) test solid solutions, included because multi-hop MPNN message corruption identically governs dual-topology drug alchemy.)* *Counter-evidence:* Asymmetric edge $\lambda$-scaling, neighbor-list distance offsets, or soft-core two-body $\lambda$-MACE achieve $\le 0.11\text{ kcal/mol}$ cycle closure and experimental hydration/solubility accuracy.
  - Juno Nam et al. (2025), Interpolation and differentiation of alchemical degrees of freedom in machine learning interatomic potentials, *Nature Communications*, `10.1038/s41467-025-59543-2`
  - Xujian Wang et al. (2025), Accurate Free Energy Calculation via Multiscale Simulations Driven by Hybrid Machine Learning and Molecular Mechanics Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00598`
  - Anna Katharina Picha et al. (2025), Architecture-Independent Absolute Solvation Free Energy Calculations with Neural Network Potentials, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.5c02980`
  - Anna Katharina Picha and Stefan Boresch (2026), Dual-Coordinate Relative Free Energy Simulations Using Machine-Learned Interatomic Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00824`
  - Sara Tkaczyk et al. (2026), Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01774`
  - *(See also J. Harry Moore et al. (2026) `10.1021/jacs.5c10940`, J. Harry Moore et al. (2026) `2611.33408`, and Xiaowei Xie et al. (2026) in Area 7.)*

---

### 7. Solvents, solutions, and condensed-phase liquid thermodynamics

Evidence is **strong** on pure-liquid density drift, cluster-vs.-periodic truncation, and electrolyte trade-offs, paired with **strong 2025–2026 counter-evidence** on neutral `FreeSolv` hydration free energies.

- **Off-the-shelf cluster-trained and universal potentials exhibit 5–20% bulk liquid density errors, sluggish/overstructured water (`ANI-2x`), vapor cavitation (`Nutmeg-small`, `MACE-MP-0` ethanol and organic carbonates), and a 6.3% solvent density MRE even in 148M-structure PME-enabled `SO3LR Tauri` (vs. 2.4% for `OPLS4`).** Specifically, `MACE-OFF23(M)` overestimates water density by ~20%, `MACE-OFF24(M)` still over-densifies organic liquids by 5–15% with a steep temperature slope (beaten by 2-layer `GRACE-OFF`), `UMA-OMol` matches synchrotron X-ray solvation structure in $\text{Na}^+$ glyme/organic electrolytes yet overestimates densities by ~8.5%, and adding empirical dispersion to `r2SCAN` *degrades* $21\text{ m}$ aqueous $\text{LiTFSI}$ structure.
  - Peter Eastman et al. (2024), Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c00794`
  - Anna Katharina Picha et al. (2025), Transferable Neural Network Potentials and Condensed Phase Properties, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c01355`
  - Ilyes Batatia et al. (2025), A foundation model for atomistic materials chemistry, *The Journal of Chemical Physics*, `10.1063/5.0297006`
  - Samuel P. Niblett et al. (2025), Transferability of Data Sets between Machine-Learned Interatomic Potential Algorithms, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00272`
  - Viktor Svahn et al. (2026), Limitations of Cluster-Trained MLIPs for Liquid Density and Diffusivity, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c02043`
  - Nitesh Kumar et al. (2026), Prediction and Experimental Verification of Electrolyte Solvation Structure from an OMol25-Trained Interatomic Potential, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.6c01037`
  - Luca Brugnoli et al. (2026), Overcoming Sampling Limitations Using Machine-Learned Interatomic Potentials: The Case of Water-in-Salt Electrolytes, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00579`
  - *(See also Viktor Zaverkin et al. (2022) as early cluster-water counter-evidence: Predicting properties of periodic systems from cluster data: A case study of liquid water, The Journal of Chemical Physics, `10.1063/5.0078983`; Atul C. Thakur et al. (2026), Dielectric Response of Short and Long Range Models of Nonuniform Liquids and Implications for Machine Learned Interatomic Potentials, arXiv, `2610.04224`; Ishan Amin et al. (2026), Distilling Large-Scale Machine Learning Interatomic Potentials to Predict Long-Timescale Electrolyte Transport Properties, arXiv, `2610.39513`; and Dávid Péter Kovács et al. (2025), Anna Katharina Picha et al. (2026) `GRACE-OFF`, and Adil Kabylda et al. (2026) `SO3LR Tauri` above.)*

- **Strong counter-evidence on neutral hydration/octanol free energies (`FreeSolv` $<1\text{ kcal/mol}$) when soft-core alchemy, long-range charges, or coupled-cluster/MBD physics (`PENNe`, `ByteFF-Pol`) are used.**
  - J. Harry Moore et al. (2026), Computing Solvation Free Energies of Small Molecules with Experimental Accuracy, *Journal of the American Chemical Society*, `10.1021/jacs.5c10940`
  - J. Harry Moore et al. (2026), Computing hydration free energies and crystalline solubility of drug-like molecules with MACE, *arXiv*, `2611.33408`
  - Xiaowei Xie et al. (2026), Accurate Hydration Free Energy Calculations for Diverse Organic Molecules With a Machine Learning Force Field, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c02019`
  - Thomas Plé et al. (2025), A Foundation Model for Accurate Atomistic Simulations in Drug Design, *ChemRxiv*, `10.26434/chemrxiv-2025-f1hgn-v4`
  - Sebastian Dick et al. (2026), PENNe: Enabling Quantum-Mechanical Accuracy at Biomolecular Scale, *arXiv*, `2612.04288`
  - Tianze Zheng et al. (2026), Bridging quantum mechanics to liquid properties via a universal organic force field, *Nature Communications*, `10.1038/s41467-026-73566-3`

- **Continuum-trained implicit-solvent GNNs (`COSMO-RS`, `AnySolv`/`DFT-SMD`) miss explicit H-bonds, show larger relative errors on neutral/singly charged drug-like solutes than multiply charged ions, and must never be added unmodified to explicit-solvent MD (double counting).**
  - Dario Baum et al. (2026), Can Machine Learning Predict Solvation Effects on Energies and Geometries of Highly Charged Molecules?, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00804`
  - Anton Z. Ni and Joonho Lee (2026), Solvating machine-learning interatomic potentials for solution-phase chemistry, *arXiv*, `2610.17226`

---

### 8. Sub-meV BSSE, three-body dispersion, and broken QM error cancellation in liquids

Turned up during the 2026 search with **strong, eye-opening evidence**.

- **Tiny per-atom electronic-structure omissions ($\sim 0.2\text{ meV/atom}$ counterpoise BSSE and $\sim 0.2\text{ meV/atom}$ repulsive 3-body Axilrod–Teller–Muto dispersion at the `OMol25` $\omega\text{B97M-V/def2-TZVPD}$ level) lower organic liquid densities by $-11.93\%$, lower $\Delta H_{\text{vap}}$ by $-18.32\%$, and increase self-diffusivity by $+230.36\%$ across 39 organic liquids.** Similarly, $\omega\text{B97M-V/def2-TZVPPD}$ itself overbinds large host–guest complexes by $3.66\text{ kcal/mol}$ MAE vs. coupled cluster (`PENNe`).
  - Haihui Wang et al. (2026), Subtle Energy Corrections Reshape Condensed-Phase Property Predictions from a Machine-Learning Interatomic Potential, *arXiv*, `2611.06109`
  - *(See also Sebastian Dick et al. (2026) `PENNe` in Area 7.)*

- **Tightening QM basis-set and cutoff convergence *worsens* standard `revPBE0-D3` liquid-water agreement with experiment by breaking fortuitous error cancellation, while `TZV2P`/`def2-TZVPD` basis incompleteness explains why prior `revPBE-D3` water studies disagreed by 10% in density and >20% in diffusivity.**
  - Hubert Beck and Ondrej Marsalek (2026), More Converged, Less Accurate? Reassessing Standard Choices for Ab Initio Water Using Machine Learning Potentials, *The Journal of Physical Chemistry B*, `10.1021/acs.jpcb.6c02917`
  - Niamh O'Neill et al. (2026), How reproducible are first-principles simulations of liquid water?, *arXiv*, `2605.28798`
  - *(See also Alfonso Ferretti et al. (2025), Accurate Simulations of Water and Aqueous Solutions through Fine-Tuned Dispersion-Corrected Density Functional Theory and Machine-Learning Interatomic Potentials, Journal of Chemical Information and Modeling, `10.1021/acs.jcim.5c02079`, showing coupled-cluster `D4` tuning is required for $\text{Mg}^{2+}$ second-shell hydration.)*

---

### 9. Chemical reactions, transition states, and covalent warhead reactivity

Evidence is **strong** on gas-phase barriers, TS searches, homolysis, and enzymatic catalysis, **moderate** on asymmetric $\Delta\Delta G^\ddagger$, and **thin** on covalent drug warheads and photochemistry.

- **Equilibrium-trained models (`ANI-1x/2x`, `MACE-OFF`, `AIMNet2`) fail by $3\text{–}15+\text{ kcal/mol}$ on covalent reaction barriers (with `ANI-1x` extrapolating artificially *high* rather than flattening); reactive `AIMNet2-rxn` silently outputs undefined numbers on non-CHNO heteroatoms (`F, P, S, Cl`); and even `UMA` hits a $\sim 1.9+\text{ kcal/mol}$ DFT barrier ceiling (>2.6$\times$ worse than `CCSD(T)`-tuned `PARC`).** Furthermore, pretraining reactive MLIPs on `GFN2-xTB` does not reliably improve—and can worsen—DFT force RMSEs (`RXN-MFBench`).
  - Mathias Schreiner et al. (2022), NeuralNEB—neural networks can find reaction paths fast, *Machine Learning: Science and Technology*, `10.1088/2632-2153/aca23e`
  - Mathias Schreiner et al. (2022), Transition1x - a dataset for building generalizable reactive machine learning potentials, *Scientific Data*, `10.1038/s41597-022-01870-w`
  - Ross James Urquhart et al. (2025), Application of neural network potentials to modelling transition states, *Chemical Communications*, `10.1039/D5CC02090E`
  - Shuhao Zhang et al. (2025), ANI-1xBB: An ANI-Based Reactive Potential for Small Organic Molecules, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00347`
  - Dylan M. Anstine et al. (2026), AIMNet2-rxn: A machine-learned potential for generalized reaction modeling on a millions-of-pathways scale, *Science Advances*, `10.1126/sciadv.aea1557`
  - Xinyi Wu et al. (2026), Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy, *arXiv*, `2612.05372`
  - Omar Rodríguez-López et al. (2026), Efficient Machine Learning Barrier Height and Reaction Enthalpy Corrections for Low- and Midlevel Quantum Mechanical Calculations, *Small Structures*, `10.1002/sstr.70504`
  - Bowen Li et al. (2026), A Systematic Benchmark of Multifidelity Training Strategies for Reactive Machine Learning Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01789`
  - *(See also Dylan M. Anstine et al. (2025) `AIMNet2` in Area 1 and Leon Wehrhan et al. (2025) `MLIPAudit` in Area 3.)*

- **Automated TS searches fail in pre-`OMol25` models (`ReactBench`) and produce "hallucinated" wells/TSs and doubled triplet errors in `UMA` (`KinBot`), while `OMol25` models (`MACE-OMol25` 96.6% TS success, `eSEN-sm-cons` geodesics) and analytical `NewtonNet` Hessians provide strong counter-evidence when paired with final 3–4 step DFT polishing.**
  - Qiyuan Zhao et al. (2025), Harnessing Machine Learning to Enhance Transition State Search with Interatomic Potentials and Generative Models, *Advanced Science*, `10.1002/advs.202506240`
  - Daniel T. Kendall and Judit Zádor (2026), Benchmarking the UMA Foundation Interatomic Potential for Gas-Phase Chemical Kinetics, *Journal of Physical Chemistry A*, `10.1021/acs.jpca.6c01748`
  - Jonah Marks et al. (2026), Reliable and Efficient Automated Transition-State Searches with Machine-Learned Interatomic Potentials, *arXiv*, `2604.00405`
  - Diptarka Hait et al. (2025), Locating Ab Initio Transition States via Approximate Geodesics on Machine Learned Potential Energy Surfaces, *Journal of Chemical Theory and Computation*, `2507.17968`
  - *(See also Eric C.-Y. Yuan et al. (2024) and Taoyong Cui et al. (2025) in Area 13.)*

- **Spin-blind models (`ANI-2x`, `ANI-1xnr`) cannot separate homolytic vs. heterolytic cleavage or produce $>30\text{ kcal/mol}$ BDE errors and artificial dissociation barriers, while unrestricted QM labels introduce singular force cusps at the Coulson–Fischer point.** *Counter-evidence:* Spin-aware `AIMNet2-NSE`, unrestricted-DFT `MACE` ($1.37\text{ kcal/mol}$ RMSE on `CYP 3A4` drug C–H BDEs), and spin-conditioned `eSEN Conserving Small` ($3.6\text{ kcal/mol}$ RMSE on `ExpBDE54`) resolve open-shell BDEs.
  - Alice E. A. Allen et al. (2026), Reactive Chemistry at the Unrestricted Coupled Cluster Level: High-Throughput Calculations for Training Machine Learning Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00247`
  - Luan G. F. dos Santos et al. (2025), Improving Bond Dissociations of Reactive Machine Learning Potentials through Physics-Constrained Data Augmentation, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.4c01847`
  - Shuhao Zhang et al. (2025), Including Physics-Informed Atomization Constraints in Neural Networks for Reactive Chemistry, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c00341`
  - Elena Gelžinytė et al. (2024), Transferable Machine Learning Interatomic Potential for Bond Dissociation Energy Prediction of Drug-like Molecules, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.3c00710`
  - Jonathon E. Vandezande and Corin C. Wagen (2025), ExpBDE54: A Slim Experimental Benchmark for Exploring the Pareto Frontier of Bond-Dissociation-Enthalpy-Prediction Methods, *ChemRxiv*, `10.26434/chemrxiv-2025-4s082`
  - *(See also Bhupalee Kalita et al. (2026) in Area 1 and Ericka Roy Miller et al. (2026) in Area 2.)*

- **Condensed-phase ionic/covalent-warhead reactions fail in gas-phase NNPs (barrierless thia-Michael thiolate addition without implicit solvent), off-pathway ML/MM fluctuations trigger $\text{C–H}$ blow-ups in aqueous Michael addition, and short-range `Enerzyme-MACE` incurs $5.9\text{ kcal/mol}$ errors on 545-atom methyltransferase clusters.** *Counter-evidence:* `EMLE` ML/MM predicts meropenem $\beta$-lactamase deacylation within $1\text{ kcal/mol}$ across four enzymes without retraining, and distributed all-atom `eSEN-omol` simulates full 54,000-atom solvated enzymes (`PETase`, `NDPK`) zero-shot.
  - Corin Wagen (2025), Using Implicit Solvent With Neural Network Potentials *(Blog)*, *Rowan Scientific Blog*, `https://www.rowansci.com/blog/using-implicit-solvent-with-nnps`
  - Shuhao Zhang et al. (2024), Exploring the frontiers of condensed-phase chemistry with a general reactive machine learning potential, *Nature Chemistry*, `10.1038/s41557-023-01427-3`
  - Yao-Kun Lei et al. (2025), Efficient Training of Neural Network Potentials for Chemical and Enzymatic Reactions by Continual Learning, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01393`
  - Weiliang Luo and Heather J. Kulik (2026), Enerzyme: An Efficient Reactive Neural Network Potential Training Framework for Enzyme Cluster Models with Application to Methyltransferases, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01330`
  - Elliot W. Chan et al. (2026), Chemical Accuracy for Carbapenem Breakdown by Class A beta-Lactamases Using a Transferable Embedded Machine-Learned Potential, *ChemRxiv*, `10.26434/chemrxiv.15008538/v1`
  - Meng Gao et al. (2026), Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential, *arXiv*, `2609.09293`

- **Selectivity ($\Delta\Delta G^\ddagger$) and photoswitches:** `AIMNet2-rxn` captures CHNO cyclization selectivity and `UMA` tracks asymmetric catalysis stereoinduction trends, *but* `UMA`'s $1\text{–}2\text{ kcal/mol}$ residual errors rival the sub-kcal/mol $\Delta\Delta G^\ddagger$ gaps governing high *ee* (with unstable metathesis structures and imaginary modes also noted in homogeneous catalysis), while single-reference NNPs (`HIP-NN-TS`, `ANI-1x`) fail on azobenzene *cis–trans* rotation near its multi-reference seam (addressed via multi-state `OMNI-P3x`).
  - Soumik Das et al. (2026), Universal Model for Atoms (UMA) in Computational Asymmetric Catalysis: Comparing Enantioselectivity Predictions, *ChemRxiv*, `10.26434/chemrxiv.15009465/v1`
  - Kevin P. Quirion et al. (2026), Density Functional Theory Surrogate Enables Fast and Broad Computational Evaluation of Homogeneous Transition Metal Catalytic Energy Landscapes, *ACS Catalysis*, `10.1021/acscatal.5c09093`
  - Nicholas Casetti et al. (2025), Anticipating the Selectivity of Intramolecular Cyclization Reaction Pathways with Neural Network Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01161`
  - Nikita Fedik et al. (2025), Challenges and opportunities for machine learning potentials in transition path sampling: alanine dipeptide and azobenzene studies, *Digital Discovery*, `10.1039/D4DD00265B`
  - Mikołaj Martyka et al. (2026), OMNI-P3x universal neural network potential for large-scale computational photochemistry workflows, *arXiv*, `2611.32133`

---

### 10. Molecular dynamics stability, PES holes, and unintended reactivity

Evidence is **strong and extensive** across gas, liquid, and solid phases.

- **Without analytical ZBL repulsion AND higher-body regularity priors, NNPs suffer steric-clash collapse—even when 2-body dimer curves look repulsive.** `MACE-OFF23` models behave poorly on close steric clashes, `ANI-1ccx` freezes liquid water into a distorted solid, initial `MACE-MP-0` required ZBL (`0b3`) fixes, and linear ACE proves mathematically on compressed Si *(included because the exact multi-body basis mechanism governs `MACE-OFF` and `GRACE-OFF`)* that deep multi-atom holes (-100s of eV/atom) still form even when dimer curves are repulsive.
  - Hao Wang et al. (2019), Deep learning inter-atomic potential model for accurate irradiation damage simulations, *Applied Physics Letters*, `10.1063/1.5098061` *(solid Al, included as the foundational ZBL-interpolation fix adopted in `Nutmeg`, `SO3LR`, and `MACE-MP-0b`)*
  - Kavindri Ranasinghe et al. (2025), Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c01150`
  - Yuan Chiang et al. (2025), MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform, *Advances in Neural Information Processing Systems (NeurIPS 2025 Datasets and Benchmarks Track)*, `2509.20630`
  - James P. Darby et al. (2026), Regularity priors for the linear atomic cluster expansion, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ae55fa`
  - Qianyu Zheng and Victor Fung (2026), Improving Reliability of Machine Learning Interatomic Potentials with Physics-Informed Pretraining, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.6c00826`
  - *(See also Peter Eastman et al. (2024) `Nutmeg` in Area 7, Ilyes Batatia et al. (2025) `MACE-MP-0` in Area 7, and Adil Kabylda et al. (2025) `SO3LR` as ZBL counter-evidence in Area 5.)*

- **Low static test-set force MAE ($\sim\text{meV/Å}$) fails to predict MD survival: trajectories routinely hit sparse PES holes after hundreds of picoseconds to nanoseconds, and naive fine-tuning can improve test MAE while degrading the surface until MD crashes.**
  - Daniel Schwalbe-Koda et al. (2021), Differentiable sampling of molecular geometries with uncertainty-based adversarial attacks, *Nature Communications*, `10.1038/s41467-021-25342-8`
  - Sina Stocker et al. (2022), How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ac9955`
  - Xiang Fu et al. (2023), Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations, *Transactions on Machine Learning Research*, `2210.07237`
  - Maksim Kulichenko et al. (2023), Uncertainty-driven dynamics for active learning of interatomic potentials, *Nature Computational Science*, `10.1038/s43588-023-00406-5`
  - Vaibhav Bihani et al. (2024), EGraFFBench: evaluation of equivariant graph neural network force fields for atomistic simulations, *Digital Discovery*, `10.1039/d4dd00027g`
  - Igor Poltavsky et al. (2025), Crash testing machine learning force fields for molecules, materials, and interfaces: model analysis in the TEA Challenge 2023, *Chemical Science*, `10.1039/d4sc06529h`
  - Sanjeev Raja et al. (2025), Stability-Aware Training of Machine Learning Force Fields with Differentiable Boltzmann Estimators, *Transactions on Machine Learning Research*, `2402.13984`
  - Hendrik Kraß et al. (2025), MOFSimBench: Evaluating Universal Machine Learning Interatomic Potentials in Metal–Organic Framework Molecular Modeling, *npj Computational Materials*, `2507.11806`
  - Junbao Hu et al. (2026), Physical Embedding Machine Learning Force Fields for Organic Systems, *CCS Chemistry*, `10.31635/ccschem.025.202506780`
  - *(See also Joe D. Morrow et al. (2023) in Area 17 and Jonas Hänseroth and Christian Dreßler (2026) in Area 12.)*

- **Topology-free NNPs undergo unintended intramolecular proton transfers in `ANI-2x/AMOEBA` ligand FEP, charged-peptide proton transfers in `FENNIX` (fixed in `FeNNix-Bio1` and absent in 1 ns `MACE-OFF24(M)` Crambin MD), and covalent connectivity scission when relaxing strained trial organic crystals (`MACE-MP`, `MACE-OFF`, `UMA`).** Meanwhile, biasing chirality-preserving alanine MLPs along the $C_\alpha$ improper dihedral in metadynamics crashes above $18\text{ kcal/mol}$ rather than silently racemizing (spontaneous L/D switching occurs only in coarse-grained models omitting $C_\beta$).
  - Théo Jaffrelot Inizan et al. (2023), Scalable hybrid deep neural networks/polarizable potentials biomolecular simulations including long-range effects, *Chemical Science*, `10.1039/d2sc04815a`
  - Thomas Plé et al. (2023), Force-field-enhanced neural network interactions: from local equivariant embedding to atom-in-molecule properties and long-range effects, *Chemical Science*, `10.1039/d3sc02581k`
  - Musiha Mahfuza Mukta et al. (2026), Benchmarking machine learning force fields for geometry optimization of high-energy molecular crystals, *RSC Advances*, `10.1039/d6ra08562h`
  - Franz Görlich and Julija Zavadlav (2026), Mapping Still Matters: Coarse-Graining with Machine Learning Potentials, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.5c03035`
  - *(See also Thomas Plé et al. (2025) `FeNNix-Bio1` in Area 7 and Dávid Péter Kovács et al. (2025) in Area 3.)*

- **Wall-clock throughput starvation ($0.014\text{–}8.6\text{ ns/day}$ for all-atom biomolecular/water runs on `UMA-m-1.1`, `Orb-v3-omol`, `MACE-OFF24`, and 5,120-GPU `Allegro`, plus `AIMNet2` $O(N^2)$ CUDA-graph OOM above 1,500 atoms) restricts convergence of slow pocket/solvent modes unless distillation, multiple-time-stepping (`DMTS`), or tabulated 1-hop `DPA4C` kernels are used.**
  - Boris Kozinsky et al. (2023), Scaling the Leading Accuracy of Deep Equivariant Models to Biomolecular Simulations of Realistic Size, *Proceedings of the International Conference for High Performance Computing, Networking, Storage and Analysis (SC '23)*, `10.1145/3581784.3627041`
  - Peter Eastman et al. (2024), OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials, *The Journal of Physical Chemistry B*, `10.1021/acs.jpcb.3c06662`
  - Côme Cattin et al. (2026), Accelerating Molecular Dynamics Simulations with Foundation Neural Network Models Using Multiple Time Steps and Distillation, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.5c03720`
  - Tiancheng Li et al. (2026), Universal Machine-learning Molecular Dynamics at the Speed of Empirical Potentials, *arXiv preprint*, `2608.19041`

---

### 11. Integration timestep ceilings ($0.5\text{–}2\text{ fs}$ vs. $4\text{ fs}$ classical MM)

Turned up during the search with **moderate-to-strong practical evidence** across pharmaceutical NNP/MM platforms.

- **Because anharmonic NNP $\text{X–H}$ bonds cannot use classical rigid `SHAKE`/`LINCS` + HMR $4\text{ fs}$ schemes, production NNP/MM RBFE and MD runs destabilize above $1\text{ fs}$ (`ANI-2x`) or $2\text{ fs}$ (`AceFF-2`), imposing an immediate $2\text{–}4\times$ step-count penalty on top of per-step neural evaluation cost.**
  - Raimondas Galvelis et al. (2023), NNP/MM: Accelerating Molecular Dynamics Simulations with Machine Learning Potentials and Molecular Mechanics, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.3c00773`
  - Francesc Sabanés Zariquiey et al. (2024), Enhancing Protein–Ligand Binding Affinity Predictions Using Neural Network Potentials, *Journal of Chemical Information and Modeling*, `10.1021/acs.jcim.3c02031`
  - *(See also Stephen E. Farr et al. (2026) `AceFF` in Area 3.)*

---

### 12. Non-conservative forces, broken symmetries, and smoothness artifacts

Evidence is **strong** on non-conservative heads, `max_neighbors` cutoffs, and GPU `TF32` precision, with nuanced **counter-evidence** on learned $\text{SO}(3)$ symmetry in bulk condensed phases.

- **Non-conservative direct-force heads ($\nabla \times \mathbf{F} \neq \mathbf{0}$ and $\sum_i \mathbf{F}_i \neq \mathbf{0}$ in `Orb`, `EquiformerV2`, `ForceNet`, direct `PET`/`eSEN`) cause NVE secular heating, up to $10^6\times$ larger center-of-mass drift, L-BFGS stalls, HMC incompatibility, and severe NVT equipartition violations in 300 K liquid water (`Orb` holds H at $336\text{ K}$ and O at $230\text{ K}$, or damps water diffusion $5\times$ under strong Langevin coupling).** *(Orb-v3 provides partial counter-evidence that regularized direct models still capture many finite-difference crystal properties at $>10\times$ lower latency, while releasing conservative checkpoints for smooth MD/optimization.)*
  - Stefan Chmiela et al. (2017), Machine learning of accurate energy-conserving molecular force fields, *Science Advances*, `10.1126/sciadv.1603015`
  - Adeesh Kolluru et al. (2022), Open Challenges in Developing Generalizable Large-Scale Machine-Learning Models for Catalyst Discovery, *ACS Catalysis*, `10.1021/acscatal.2c02291`
  - Mark Neumann et al. (2024), Orb: A Fast, Scalable Neural Network Potential, *arXiv preprint*, `2410.22570`
  - Benjamin Rhodes et al. (2025), Orb-v3: atomistic simulation at scale, *arXiv preprint*, `2504.06231`
  - Filippo Bigi et al. (2025), The dark side of the forces: assessing non-conservative force models for atomistic machine learning, *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, `2412.11569`
  - Jonas Hänseroth and Christian Dreßler (2026), Reference-free certification of machine-learning interatomic potentials, *arXiv preprint*, `2610.00585`
  - Arthur Kosmala et al. (2026), Speculative Sampling For Faster Molecular Dynamics, *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*, `2606.02455`
  - *(See also Yuan Chiang et al. (2025) `MLIP Arena` in Area 10 and Brandon M. Wood et al. (2025) `UMA` in Area 1.)*

- **Learned vs. exact rotational and parity symmetries:** Conservative unconstrained models (`PET`) show negligible symmetry defects in bulk liquid water (**counter-evidence**), *but* exhibit rotational jitter/torque in gas-phase clusters, runaway NVE heating on larger organics when non-conservative (`MD-ET`), discontinuity jumps under naive principal-axis frame averaging, and broken $(R)/(S)$ enantiomer parity ($\text{SE}(3)$ vs. $\text{E}(3)$) unless inversion augmentation is enforced (`UPET`).
  - Sergey N. Pozdnyakov and Michele Ceriotti (2023), Smooth, exact rotational symmetrization for deep learning on point clouds, *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, `10.52202/075280-3478`
  - Marcel F. Langer et al. (2024), Probing the effects of broken symmetries in machine learning, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ad86a0`
  - Eric Qu and Aditi S. Krishnapriyan (2024), The Importance of Being Scalable: Improving the Speed and Accuracy of Neural Network Interatomic Potentials Across Chemical Domains, *Advances in Neural Information Processing Systems 37 (NeurIPS 2024)*, `10.52202/079017-4412`
  - Ahmed A. Elhag et al. (2025), Learning Inter-Atomic Potentials without Explicit Equivariance, *arXiv preprint*, `2510.00027`
  - Max Eissler et al. (2026), How simple can you go? An off-the-shelf transformer approach to molecular dynamics, *The Journal of Chemical Physics*, `10.1063/5.0295035`
  - Filippo Bigi et al. (2026), Pushing the limits of unconstrained machine-learned interatomic potentials, *arXiv preprint*, `2601.16195`

- **Capping `max_neighbors` ($k$-NN rank swapping), spherical-grid activations (`S2Activation` in `EquiformerV2`), non-$C^2$ radial envelopes, and `ReLU` kinks inject step discontinuities and spurious local minima along `SPICE` heteroatom bond stretches (`BSCT-SPICE`).**
  - Kristof T. Schütt et al. (2017), SchNet: A continuous-filter convolutional neural network for modeling quantum interactions, *Advances in Neural Information Processing Systems 30 (NeurIPS 2017)*, `1706.08566`
  - Johannes Gasteiger et al. (2020), Directional Message Passing for Molecular Graphs, *International Conference on Learning Representations (ICLR 2020)*, `2003.03123`
  - Xiang Fu et al. (2025), Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction, *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, `2502.12147`
  - Ryan Liu et al. (2026), From Evaluation to Design: Using Potential Energy Surface Smoothness Metrics to Guide Machine Learning Interatomic Potential Architectures, *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*, `2602.04861`
  - Kevin Han et al. (2026), Smooth Dynamic Cutoffs for Machine Learning Interatomic Potentials, *Proceedings of the 43rd International Conference on Machine Learning (ICML 2026)*, `2601.21147`

- **Reduced GPU precision (`TF32` and `float32`) stalls geometry optimizations and corrupts higher derivatives.** Default `TF32` (`"float32-high"` in `OrbMol`) caused Cartesian `Sella` optimizations of 25 drug-like molecules to fail completely within 250 steps, stalled 1,000-step `PET` relaxations, and inflated NVE energy drift $15\times$ in `FACTO` *(Si cell, general 10-bit mantissa truncation mechanism)*; even true `float32` breaks finite-difference Hessians and tunneling splittings on $\text{H}_2\text{CO}$/malonaldehyde (requiring `float64` or multi-pass `TF32x3`/`BF16x9` emulation).
  - Silvan Käser and Markus Meuwly (2024), Numerical Accuracy Matters: Applications of Machine Learned Potential Energy Surfaces, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.3c03405`
  - Ari Wagen and Corin Wagen (2025), Which Optimizer Should You Use With NNPs? *(Blog)*, *Rowan Scientific Blog*, `https://rowansci.com/blog/which-optimizer-should-you-use-with-nnps`
  - Anoushka Bhutani et al. (2026), Unlocking Tensor Core Performance for Machine Learning Interatomic Potentials *(Blog)*, *NVIDIA Technical Blog*, `https://developer.nvidia.com/blog/unlocking-tensor-core-performance-for-machine-learning-interatomic-potentials/`
  - Siyuan Liu et al. (2026), FACTO: fast atom-centered tensor operator for accurate and efficient foundational machine-learned interatomic potentials, *arXiv preprint*, `2611.03276`
  - *(See also Peter Eastman et al. (2026) in Area 1 and Sergio Suárez-Dou et al. (2026) in Area 3.)*

---

### 13. Hessians, vibrational spectra, and thermochemical entropies

Evidence is **strong** across gas, solvated-cluster, and organic-crystal phases, with targeted **counter-evidence** on `UMA` solvatochromic carbonyl shifts and periodic crystal phonons.

- **Energy/force-trained MLIPs systematically soften PES curvature; all tested uMLIPs (`MACE-MP-0`, `SevenNet`, `Orb OMat`) trail `GFN2-xTB` on 300 K `OMOL-1k-MD` vibrational power spectra and vibrational free energies; adding equilibrium-only data (`Egret-1e`) *worsens* frequencies; and force MAE fails to predict H/D isotopologue frequency shifts.** *(Deng et al. (2025) demonstrate curvature softening on inorganic phonons, directly explaining the molecular softening mechanism.)* *Counter-evidence:* `UMA` numerical Hessians capture ester $\text{C=O}$ solvent shifts, and crystal-aware `UMA omc`/`MACE-MH omat` match DFT THz phonons on ethosuximide polymorphs (where `ANI-2x` and short-range `MACE-OFF` lag).
  - Bowen Deng et al. (2025), Systematic softening in universal machine learning interatomic potentials, *npj Computational Materials*, `10.1038/s41524-024-01500-6`
  - Maximilian Bechtel and Julien Steffen (2026), Vibrational power spectra as a tool to benchmark universal machine-learning interatomic potentials for molecular systems: the OMOL-1k-MD data set, *npj Computational Materials*, `10.1038/s41524-026-02286-5`
  - Austin Rodriguez et al. (2025), Does Hessian Data Improve the Performance of Machine Learning Potentials?, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c00402`
  - Austin Rodriguez et al. (2026), Projected Hessian Learning: Fast Curvature Supervision for Accurate Machine-Learning Interatomic Potentials, *Machine Learning: Science and Technology*, `10.1088/2632-2153/aeac9b`
  - Bangchen Yin et al. (2026), Hessian-informed machine learning interatomic potential towards bridging theory and experiments, *arXiv*, `2603.25373`
  - Yihao Wen et al. (2026), Paired-Isotopologue Hessian Benchmarking for Second-Order Validation of Machine-Learned Water Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01692`
  - Chloe B. Starkey et al. (2025), Machine learning potentials accurately reproduce vibrational dynamics in complex environments, *The Journal of Chemical Physics*, `10.1063/5.0306072`
  - Maria Petrov et al. (2026), Accurate and Rapid Vibrational Spectra of Molecular Crystals from Machine-Learned Interatomic Potentials, *ChemRxiv*, `10.26434/chemrxiv.15011775/v1`
  - *(See also Elias L. Mann et al. (2025) `Egret-1` in Area 3.)*

- **Not one of 64 pretrained MLIPs satisfies the exact Hessian rotational/translational null space at its own relaxed minimum (`pescert`), `ANI-2x` fails to yield usable harmonic Gibbs free energies for $\text{p}K_a$, direct-force models yield asymmetric Jacobians ($\mathbf{J} \neq \mathbf{J}^\top$), and even explicit Hessian fine-tuning (`Hessian QM9`) fails to fix low-frequency ($<400\text{ cm}^{-1}$) bending/torsional modes that dominate RRHO entropy.**
  - Nicholas J. Williams et al. (2025), Hessian QM9: A quantum chemistry database of molecular Hessians in implicit solvents, *Scientific Data*, `10.1038/s41597-024-04361-2`
  - Taoyong Cui et al. (2025), A Large Scale Molecular Hessian Database for Optimizing Reactive Machine Learning Interatomic Potentials, *Scientific Data*, `10.1038/s41597-025-06350-5`
  - Andreas Burger et al. (2026), HIP: Hessian Interatomic Potentials without derivatives, *Nature Computational Science*, `10.1038/s43588-026-01066-x`
  - Eric C.-Y. Yuan et al. (2024), Analytical ab initio hessian from a deep learning potential for transition state optimization, *Nature Communications*, `10.1038/s41467-024-52481-5`
  - Guanchen Wu et al. (2026), Machine-Learned Leftmost Hessian Eigenvectors for Robust Transition State Finding, *arXiv*, `2603.21323`
  - Ross James Urquhart et al. (2024), ANI neural network potentials for small molecule pKa prediction, *Physical Chemistry Chemical Physics*, `10.1039/D4CP01982B`
  - Brook Wander et al. (2025), Accessing Numerical Energy Hessians with Graph Neural Network Potentials and Their Application in Heterogeneous Catalysis, *The Journal of Physical Chemistry C*, `10.1021/acs.jpcc.4c07477`
  - Corin Wagen (2025), Eliminating Imaginary Frequencies *(Blog)*, *Rowan Scientific Blog*, `https://www.rowansci.com/blog/imaginary-frequencies`
  - *(See also Jonas Hänseroth and Christian Dreßler (2026) and Filippo Bigi et al. (2025) in Area 12.)*

- **`ANI-1ccx`'s piecewise `CELU` activation blows up VPT2 anharmonic frequencies to $\sim 1{,}500\text{ cm}^{-1}$ MAE with negative modes (fixed by `GELU`), finite-difference Hessians inject step-size imaginary modes vs. `float64` `autograd`, and harmonic crystal Hessians miss $>1\text{ kJ/mol}$ of anharmonic configurational entropy across 40% of `X23` organic crystals.**
  - Seyedeh Fatemeh Alavi et al. (2025), ANI-1ccx-gelu Universal Interatomic Potential and Its Fine-Tuning: Toward Accurate and Efficient Anharmonic Vibrational Frequencies, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.4c03031`
  - Nils Gönnheimer et al. (2025), Beyond Numerical Hessians: Higher-Order Derivatives for Machine Learning Interatomic Potentials via Automatic Differentiation, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01790`
  - Saikiran Kotaru et al. (2026), VPT2 Meets MLPs: IR and Raman Spectroscopy of Eight Molecules, Including 74-Atom Cholesterol, Using MACE-OFF and MACE-MDP, *The Journal of Physical Chemistry A*, `10.1021/acs.jpca.6c05583`
  - Harveen Kaur et al. (2026), Anharmonic Lattice Free Energies of Molecular Crystals from Normalizing Flows and Fine-Tuned Machine Learning Interatomic Potentials, *arXiv*, `2612.05888`

- **Pure PES models lack dipole derivatives, static Coulomb charges cannot be differentiated as dynamic Born effective charges without screening/charge-flux errors, and unattended tight IR relaxations (`fmax = 5e-4` eV/Å) failed on 4,484 of 6,517 NIST organic molecules with `AIMNet2` (whereas `SO3LR` and `MACE4IRmol` converged 100%).**
  - Michael Gastegger et al. (2017), Machine learning molecular dynamics for the simulation of infrared spectra, *Chemical Science*, `10.1039/C7SC02267K`
  - Philipp Schienbein (2023), Spectroscopy from Machine Learning by Accurately Representing the Atomic Polar Tensor, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.2c00788`
  - Philipp Pracht et al. (2024), Efficient Composite Infrared Spectroscopy: Combining the Double-Harmonic Approximation with Machine Learning Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.4c01157`
  - Philipp Stärk et al. (2026), Simultaneous learning of static and dynamic charges, *Physical Chemistry Chemical Physics*, `10.1039/D6CP00911E`
  - Nitik Bhatia et al. (2026), Benchmarking machine-learned interatomic potentials for molecular infrared spectroscopy, *arXiv*, `2605.22367`
  - Giulio Benedini et al. (2026), PineIR: 3D molecular structures from an infrared spectrum alone, *arXiv*, `2611.34334`

---

### 14. Organic molecular crystals, polymorphs, and pharmaceutical salts

Evidence is **strong** for neutral organic polymorphs, conformational polymorphs, unit-cell drift, and salt/cocrystal limitations, while channel hydrates and amorphous dispersions are absent.

- **Zero-shot foundation models (`MACE-MP-0`, `MACE-OFF23`, `MACE-MH-1 (omol)`, `UMA-OMC`, `Orb-d3-v2`, `Egret-1`) fail to resolve sub-kJ/mol pharmaceutical polymorphs (`CPOSS209`, niacinamide, pyrazinamide, isonicotinamide, acridine), and scaling `UMA` from Small to Medium gives zero CSP ranking gain.** *Counter-evidence:* Polarizable `MACE-POLAR-1` reaches sub-kcal/mol formation energy MAE on `X23-DMC`, and active fine-tuning (`MolCryst-MLIPs`, `MACE-MP-0b3` on ~200 frames, or `AIMNet2` on celecoxib/$n$-mers) resolves polymorph stabilities.
  - Simon Wengert et al. (2021), Data-efficient machine learning for molecular crystal structure prediction, *Chemical Science*, `10.1039/d0sc05765g`
  - Louise S. Price et al. (2025), One Size Fits All? Development of the CPOSS209 Data Set of Experimental and Hypothetical Polymorphs for Testing Computational Modeling Methods, *Crystal Growth & Design*, `10.1021/acs.cgd.5c00255`
  - Harveen Kaur et al. (2025), Data-efficient fine-tuning of foundational models for first-principles quality sublimation enthalpies, *Faraday Discussions*, `10.1039/d4fd00107a`
  - Flaviano Della Pia et al. (2025), Accurate and efficient machine learning interatomic potentials for finite temperature modelling of molecular crystals, *Chemical Science*, `10.1039/d5sc01325a`
  - Zachary L. Glick et al. (2025), Toward Routine CSP of Pharmaceuticals: A Fully Automated Protocol Using Neural Network Potentials, *arXiv*, `2507.16218`
  - Adam Lahouari et al. (2026), MolCryst-MLIPs: A Machine-Learned Interatomic Potentials Database for Molecular Crystals, *Journal of Chemical Theory and Computation* / *arXiv*, `10.1021/acs.jctc.6c00735`
  - Adam Lahouari et al. (2026), The Acridine Polymorph Landscape: Characterization and Selective Control by Additives, *arXiv*, `2610.37597`
  - Peikun Zheng et al. (2026), Exploring celecoxib polymorph landscape using AIMNet2 machine learning interatomic potential, *Chemical Science*, `10.1039/d5sc09784c`

- **Single-head models face an intramolecular-vs.-packing dilemma on conformational polymorphs (ROY) and solid-state NMR:** crystal-trained `UMA-OMC` (`PBE+D3`) misranks ROY and distorts covalent bond lengths ($^{13}\text{C}$/`^{15}\text{N}` NMR errors $2.3\text{–}7.2\text{ ppm}$), whereas gas-phase hybrid-DFT `MACE-POLAR-1`/`UMA-OMol` improve intramolecular conformers and NMR shifts ($1.78\text{ ppm}$) but lack crystal intermolecular accuracy until combined via monomer $\Delta$-correction (`FastCSP`) or intra/inter decomposition (`CSP-MACE-Å`, `PET-MOLS`).
  - Vahe Gharakhanyan et al. (2025), FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms, *arXiv*, `2508.02641`
  - Laurence I. Midgley et al. (2026), DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials, *arXiv*, `2605.28905`
  - Matthias Kellner et al. (2026), Machine-Learned NMR Shieldings in Molecular Solids with Built-In Hybrid-Functional Molecular Corrections, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.6c02955`
  - Shubha S. Gunaga et al. (2026), Accessible hybrid DFT-quality NMR crystallography via gas-phase machine learning interatomic potentials, *Chemical Science*, `10.1039/d6sc04941a`

- **Variable-cell relaxations expose missing stresses (`ANI-2x`), 18.52% cell-volume drift in zero-shot `AIMNet2` on `X23b`, larger volume drift in `UMA-OMC` (4.79%) than `UMA-OMol` (2.70%), excessive cell-compression crashes, and deceptive energy-only cluster-to-crystal transfer artifacts.**
  - Rowan Scientific (2025), NNP Arena: X23b Periodic Molecular-Crystal Benchmark *(Blog / Benchmark Report)*, *Rowan Benchmarks*, `https://www.rowansci.com/benchmarks`
  - Mikołaj J. Gawkowski et al. (2026), The good, the bad, and the ugly of atomistic learning for 'clusters-to-bulk' generalization, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ae3c57`
  - *(See also Dávid Péter Kovács et al. (2025) and Elias L. Mann et al. (2025) in Area 3, and Musiha Mahfuza Mukta et al. (2026) in Area 10.)*

- **Pharmaceutical salts, cocrystals, $Z'>1$ packings, hydrates, and $>4{,}000\text{ Å}^3$ cells fall outside `OMC25` (`UMA-OMC`/`eSEN-OMC`) and break `MACE-OFF23(M)`, while 0 K optimizations misplace short acid–base protons without path-integral quantum nuclear sampling and all zero-shot foundation models fail on reversible solid-state polymorphic phase transitions.** *(Target-specific `AIMNet2` $n$-mers and pathway-trained `SO3krates` provide counter-evidence when bespoke training is affordable.)*
  - Simon Wengert et al. (2022), A Hybrid Machine Learning Approach for Structure Stability Prediction in Molecular Co-crystal Screenings, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.2c00343`
  - Venkat Kapil and Edgar A. Engel (2022), A complete description of thermodynamic stabilities of molecular crystals, *Proceedings of the National Academy of Sciences*, `10.1073/pnas.2111769119`
  - Lily M. Hunnisett et al. (2024), The seventh blind test of crystal structure prediction: structure ranking methods, *Acta Crystallographica Section B: Structural Science, Crystal Engineering and Materials*, `10.1107/S2052520624008679`
  - Patrick W. V. Butler et al. (2024), Machine-Learned Potentials by Active Learning from Organic Crystal Structure Prediction Landscapes, *The Journal of Physical Chemistry A*, `10.1021/acs.jpca.3c07129`
  - Cameron J. Nickerson and Erin R. Johnson (2025), Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs, *Physical Chemistry Chemical Physics*, `10.1039/d5cp00593k`
  - Yi Yang et al. (2025), Genarris 3.0: Generating Close-Packed Molecular Crystal Structures with Rigid Press, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01080`
  - Kamal Singh Nayal et al. (2025), Efficient Molecular Crystal Structure Prediction and Stability Assessment with AIMNet2 Neural Network Potentials, *Crystal Growth & Design*, `10.1021/acs.cgd.5c01001`
  - Muyu Lu et al. (2025), Efficient fine-tuning of foundation atomistic models for reversible polymorphic phase transitions in organic molecular crystals, *ChemRxiv*, `10.26434/chemrxiv-2025-499st`
  - Vahe Gharakhanyan et al. (2026), Open Molecular Crystals 2025 (OMC25) dataset and models, *Scientific Data*, `10.1038/s41597-026-06628-2`
  - Muyu Lu et al. (2026), OMC-bench and AtomBit-OMC: task-aligned benchmarks and robust, interpretable machine-learned interatomic potentials for organic molecular crystals, *npj Computational Materials*, `10.1038/s41524-026-02315-3`
  - Matthias Kellner et al. (2026), Quantum-corrected NMR crystallography at scale, *arXiv*, `2603.06236`
  - Roohollah Hafizi et al. (2026), Towards Foundation Models Trained from Crystal Structure Prediction of the Organic Molecular Solid State, *ChemRxiv*, `10.26434/chemrxiv.15000584/v1`
  - Natalia Goncharova et al. (2026), Accuracy of Vibrational Properties of Machine-Learning Force Fields for Molecular Crystal Transformations, *arXiv*, `2610.13902`
  - *(See also Michal Hušák et al. (2026) in Area 15.)*

---

### 15. Inherited quantum-chemistry errors and multi-fidelity data flaws

Evidence is **strong and comprehensive** across datasets and functionals.

- **NNPs faithfully inherit DFT delocalization (self-interaction) errors:** `OMC25`-trained `UMA` triggers spurious intermolecular proton transfers (and 1,867 bond-pattern changes across 216,919 CSD crystals) inherited directly from `PBE-D3`; GGA `revPBE-D3` MLIPs predict a qualitatively wrong dissociation-first aqueous $\text{CaCO}_3$ ion-pairing pathway vs. `CCSD(T)`/hybrid MLIPs; and `B3LYP-D3/6-31G*` underestimates organic barriers by $\sim 3\text{ kcal/mol}$ (remedied via `CCSD(T)*/CBS` transfer/$\Delta$-learning in `ANI-1ccx` and `AIQM2`).
  - Justin S. Smith et al. (2019), Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning, *Nature Communications*, `10.1038/s41467-019-10827-4`
  - Niamh O'Neill et al. (2024), To Pair or not to Pair? Machine-Learned Explicitly-Correlated Electronic Structure for NaCl in Water, *The Journal of Physical Chemistry Letters*, `10.1021/acs.jpclett.4c01030`
  - Yuxinxin Chen and Pavlo O. Dral (2025), AIQM2: organic reaction simulations beyond DFT, *Chemical Science*, `10.1039/D5SC02802G`
  - Niamh O'Neill et al. (2026), From Accurate Quantum Chemistry to Converged Thermodynamics for Ion Pairing in Solution, *Journal of the American Chemical Society*, `10.1021/jacs.6c20276`
  - Michal Hušák et al. (2026), The use of machine learning interatomic potentials for the verification of experimental molecular crystal structures, *IUCrJ*, `10.1107/S2052252526006949`

- **Compact basis sets lacking diffuse functions (`ωB97X/6-31G*` in `ANI-1x/2x`, differing from `ωB97M-D3(BJ)/def2-TZVPPD` by $>2\text{ (kcal mol}^{-1}\text{ Å}^{-1})^2$ force MSE, and even `def2-TZVPP` in `AIMNet2` vs. `def2-TZVPPD`) shift alkoxide/anion energetics and intramolecularly H-bonded conformers ($0.3\text{–}0.8\text{ kcal/mol}$), while empirical `D3/D4` dispersion produces 3,000–4,000 atomic force outliers and oxidation-state errors on metals/pnictogens (though simply deleting `D3` on $\text{Zn}^{2+}$ fails to beat meta-GGA `SCAN`).**
  - Jinzhe Zeng et al. (2023), QDπ: A Quantum Deep Potential Interaction Model for Drug Discovery, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.2c01172`
  - Jinzhe Zeng et al. (2025), The QDπ dataset, training data for drug-like molecules and biopolymer fragments and their interactions, *Scientific Data*, `10.1038/s41597-025-04972-3`
  - Nguyen Thien Phuc Tu et al. (2024), Modeling Intermolecular Interactions with Exchange-Hole Dipole Moment Dispersion Corrections to Neural Network Potentials, *The Journal of Physical Chemistry B*, `10.1021/acs.jpcb.4c02882`
  - Junhan Chen et al. (2026), Concentration-Dependent Speciation in ZnCl2 Electrolyte Solutions: Transferability of Machine-Learning Interatomic Potentials and Speciation Sensitivity of EXAFS, *arXiv*, `2610.30513`
  - *(See also Runtian Gao et al. (2026) in Area 3 and Evgeny Moerman et al. (2026) in Area 5.)*

- **Major molecular training corpora contain unexpected numerical DFT force noise and SCF/IRC corruption:** `ANI-1x` (`33.2 meV/Å`), `AIMNet2` (`4.80 meV/Å`), `Transition1x` (`4.01 meV/Å`), and `SPICE` (`1.73 meV/Å`) exhibit nonzero net forces and force discrepancies from legacy `ORCA 4/5` `RIJCOSX` grids and `ORCA`-vs.-`Psi4` `D3` gradient mismatches; hidden unconverged outliers in `SPICE` inflate foundation energy errors up to $3\times$; spin-unrestricted SCF frequently fails on doublet organic anions/radicals or high-energy IRCs (`>70 kcal/mol`); and 73% of the 100 worst-predicted `RGD1` transition states actually connect the wrong reaction upon DFT IRC auditing.
  - Corin Wagen (2024), Common Errors in Density-Functional Theory *(Blog)*, *Rowan Scientific Blog*, `https://www.rowansci.com/blog/dft-errors`
  - Domantas Kuryla et al. (2025), How accurate are DFT forces? Unexpectedly large uncertainties in molecular datasets, *The Journal of Chemical Physics*, `10.1063/5.0296997`
  - Terry C. W. Lam et al. (2026), Noise-resilient training of machine learning interatomic potentials, *The Journal of Chemical Physics*, `10.1063/5.0327092`
  - Omar Rodríguez-López et al. (2026), Enhancing the Efficiency and Flexibility of AutoMeKin: Integrating ORCA and Machine-Learning Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c01565`
  - Lechen Dong and Fang Liu (2026), Early Detection and Recovery of SCF Convergence Failures in Automated Quantum Chemistry Workflows via Time-Series Learning, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00928`
  - Dinesh Kumar Sain (2026), Are we measuring the right thing? Evaluation practice for machine-learned transition states and reaction barriers, *ChemRxiv*, `10.26434/chemrxiv.15009215/v1`

- **Pooling multi-functional datasets without explicit task/head conditioning creates compromise seams—exemplified by selective Hubbard $+U$ (`MPtrj`/`OMat24`) inducing unphysical repulsion whenever $\text{Fe/Mn/Co/Ni}$ coordinate $\text{O}$ or $\text{F}$ *(solid-surface testbed, directly affecting universal models on fluorinated/oxygenated ligands at $3d$ bioinorganic centers)*—while explicit $\Delta$-learning inherits baseline `GFN2-xTB` SCC crashes (`IDLe`) and poor `GFN2-xTB` IR dipole derivatives (`AIQM3`).**
  - Stephan Thaler et al. (2024), Implicit Delta Learning of High Fidelity Neural Network Potentials, *arXiv*, `2412.06064`
  - Ilyes Batatia et al. (2025), Cross Learning between Electronic Structure Theories for Unifying Molecular, Surface, and Inorganic Crystal Foundation Force Fields, *arXiv*, `2510.25380`
  - Thomas Warford et al. (2026), Better without U: impact of selective Hubbard U correction on foundational MLIPs, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ae6be5`
  - Jaesun Kim et al. (2026), Optimizing cross-domain transfer for universal machine learning interatomic potentials, *Nature Communications*, `10.1038/s41467-026-70195-8`
  - Cesare Malosso et al. (2026), High-quality, high-information datasets for universal atomistic machine learning, *arXiv*, `2603.02089`
  - Yuxinxin Chen et al. (2026), AIQM3: Targeting Coupled-Cluster Accuracy with Semi-Empirical Speed across Seven Main-Group Elements, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01794`

---

### 16. Out-of-distribution medicinal chemistry and catastrophic forgetting

Evidence is **strong** on structural OOD shifts, fine-tuning forgetting, and committee UQ miscalibration, **moderate** on element exclusions, and **nearly absent** on specific modern bioisosteres.

- **Elemental exclusions (`B, Si, P, Br, I` in `ANI-2x`; `B, Si`, metals, and ions in `MACE-OFF23`) are largely closed by 14-element `AIMNet2` and 83–85 element `OMol25`/`SO3LR Tauri`, *yet* structural distribution shifts (unseen graph connectivity, heteroatom/carbon ratios, or pocket size) still inflate `MACE-OFF` and `eSEN` force errors up to $10\times$ and cause `UMA`/`OrbMol`/`eSEN` to overbind 283–584 atom `PLA15` pockets by $-6\%$ to $-10\%$.**
  - Christian Devereux et al. (2020), Extending the Applicability of the ANI Deep Learning Molecular Potential to Sulfur and Halogens, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.0c00121`
  - Sawyer VanZanten and Corin C. Wagen (2025), Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data, *ChemRxiv*, `10.26434/chemrxiv-2025-3stpx`
  - Tobias Kreiman and Aditi S. Krishnapriyan (2026), Understanding and mitigating distribution shifts for universal machine learning interatomic potentials, *Digital Discovery*, `10.1039/D5DD00260E`
  - *(See also Dylan M. Anstine et al. (2025) and Daniel S. Levine et al. (2025) in Area 1, Stephen E. Farr et al. (2026) in Area 3, and Weiliang Luo and Heather J. Kulik (2026) in Area 9.)*

- **Naive full-parameter fine-tuning induces catastrophic forgetting (raising `UMA-S-1.2` `OC20` error $10\times$, eroding `CONFORGE` drug conformers in 9/10 `AIMNet2` fine-tuning runs, and introducing OOD short-range PES holes in `MACE`), while generating fine-tuning frames via parallel zero-shot MD traps models in pretraining-biased subspaces.** *(Kim et al. (2025) test `SevenNet-0` on $\text{Li}_6\text{PS}_5\text{Cl}$, included for its general equivariant weight-overwriting mechanism.)* Multihead/pseudolabeled replay (`MACE` v0.3.15+) with proper $E_0$ reestimation or equivariant/task-gated LoRA (`ELoRA`) prevents forgetting.
  - Marco Eckhoff and Markus Reiher (2023), Lifelong Machine Learning Potentials, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.3c00279`
  - Marco Eckhoff and Markus Reiher (2025), Lifelong Machine Learning Potentials for Chemical Reaction Network Explorations, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.5c01127`
  - Jisu Kim et al. (2025), An efficient forgetting-aware fine-tuning framework for pretrained universal machine-learning interatomic potentials, *arXiv*, `2506.15223`
  - Chen Wang et al. (2025), ELoRA: Low-Rank Adaptation for Equivariant GNNs, *Proceedings of the 42nd International Conference on Machine Learning (ICML)*, `https://proceedings.mlr.press/v267/wang25al.html`
  - Dejan Azul Ultamar (2026), Adapting UMA to spin-polarized AQCat25 without catastrophic forgetting with task-gated LoRA, *ChemRxiv*, `10.26434/chemrxiv.15010987/v1`
  - Tamás Lajos Tompa et al. (2026), Fine-tuning MLIP foundation models: strategies for accuracy and transferability, *arXiv*, `2606.12704`
  - Nicolas H. Wong and Julia H. Yang (2026), Bias in Universal Machine-Learned Interatomic Potentials and Its Effects on Fine-Tuning, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.6c00425`

- **Standard homogeneous NNP ensembles are systematically overconfident on OOD chemistry—correlating weakly with per-molecule error on `AIMNet2`/`MACE`, inverting on groups like $-\text{NO}_2$, and even plateauing or *decreasing* in variance as OOD errors grow—whereas Deep Evidential Regression (DER) fails broadly.** Post-hoc embedding classifiers (`PROBE`), cross-architecture heterogeneous ensembles, or conformal-recalibrated multi-head committees substantially improve reliability detection. *(Kurniawan et al. (2026) use carbon allotropes, included because feature-space saturation collapsing ensemble variance is a general neural pathology.)*
  - Leonid Kahle and Federico Zipoli (2022), Quality of uncertainty estimates from neural network potential ensembles, *Physical Review E*, `10.1103/PhysRevE.105.015311`
  - Luis Itza Vazquez-Salazar et al. (2022), Uncertainty quantification for predictions of atomistic neural networks, *Chemical Science*, `10.1039/d2sc04056e`
  - Aik Rui Tan et al. (2023), Single-model uncertainty quantification in neural network potentials does not consistently outperform model ensembles, *npj Computational Materials*, `10.1038/s41524-023-01180-8`
  - Luis Itza Vazquez-Salazar et al. (2025), Outlier-detection for reactive machine learned potential energy surfaces, *npj Computational Materials*, `10.1038/s41524-024-01473-6`
  - Hubert Beck et al. (2025), Multi-head committees enable direct uncertainty prediction for atomistic foundation models, *The Journal of Chemical Physics*, `10.1063/5.0302097`
  - Yonatan Kurniawan et al. (2026), Comparative study of ensemble-based uncertainty quantification methods for neural network interatomic potentials, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ae9fb4`
  - Nicholas T. Wimer et al. (2026), Benchmarking the performance of uncertainty quantification methods for neural network-based interatomic potentials, *Journal of Cheminformatics*, `10.1186/s13321-026-01193-7`
  - Fei Shuang et al. (2026), Model accuracy and data heterogeneity shape uncertainty quantification in machine learning interatomic potentials, *Machine Learning: Science and Technology*, `10.1088/2632-2153/ae3d80`
  - Shams Mehdi et al. (2026), Knowing when to trust machine-learned interatomic potentials, *arXiv*, `2605.00640`
  - Kai Liu et al. (2026), Heterogeneous ensemble enables a universal uncertainty metric for atomistic foundation models, *npj Computational Materials*, `10.1038/s41524-025-01905-x`
  - Stefan P. Schmid et al. (2026), Towards Out-of-Distribution Uncertainty Quantification for Machine-Learned Interatomic Potentials via Pre-Training, *Advances in Neural Information Processing Systems (NeurIPS 2026)*, `2610.41801`

---

### 17. Benchmarking illusions, data leakage, and extreme-value artifacts

Evidence is **strong** on static-MAE disconnects, intermolecular force masking, `OMol25` benchmark overlap, and unrelaxed clash traps; **thin** (with organic CSP counter-evidence) on extreme-value screening tails.

- **IID validation MAE/RMSE fails to predict temperature/compositional extrapolation (`3BPA` 1200 K, $10\times$ OOD jump on fragment fusion/linking), masks 5–10%+ relative errors in weak intermolecular liquid forces behind stiff covalent stretches, and breaks down when reference labels contain numerical grid noise (`MD17` vs. `rMD17`), temporal frame leakage (`xxMD`), or `MMFF94`-vs.-`GFN2-xTB` PES mismatches (`GEOM-drugs`).** *(Morrow et al. (2023) demonstrate $1/\sqrt{N}$ per-atom RMSE shrinkage and `AIRSS` false minima on elemental phases, directly applicable to organic conformer/crystal pools.)*
  - Anders S. Christensen and O. Anatole von Lilienfeld (2020), On the role of gradients for machine learning of molecular energies and forces, *Machine Learning: Science and Technology*, `10.1088/2632-2153/abba6f`
  - Dávid Péter Kovács et al. (2021), Linear Atomic Cluster Expansion Force Fields for Organic Molecules: Beyond RMSE, *Journal of Chemical Theory and Computation*, `10.1021/acs.jctc.1c00647`
  - Joe D. Morrow et al. (2023), How to validate machine-learned interatomic potentials, *The Journal of Chemical Physics*, `10.1063/5.0139611`
  - Joshua A. Vita and Daniel Schwalbe-Koda (2023), Data efficiency and extrapolation trends in neural network interatomic potentials, *Machine Learning: Science and Technology*, `10.1088/2632-2153/acf115`
  - Ioan-Bogdan Magdău et al. (2023), Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent, *npj Computational Materials*, `10.1038/s41524-023-01100-w`
  - Zihan Pengmei et al. (2024), Beyond MD17: the reactive xxMD dataset, *Scientific Data*, `10.1038/s41597-024-03019-3`
  - Tristan Maxson et al. (2024), Enhancing the Quality and Reliability of Machine Learning Interatomic Potentials through Better Reporting Practices, *The Journal of Physical Chemistry C*, `10.1021/acs.jpcc.4c00028`
  - Anyang Peng et al. (2025), LAMBench: A Benchmark for Large Atomistic Models, *arXiv*, `2504.19578`
  - Filipp Nikitin et al. (2025), GEOM-drugs revisited: toward more chemically accurate benchmarks for 3D molecule generation, *Digital Discovery*, `10.1039/d5dd00206k`
  - Chengxi Zhao et al. (2026), Integrating machine learning interatomic potentials with batched optimization for crystal structure prediction, *Digital Discovery*, `10.1039/d6dd00016a`
  - Amir Masoud Nourollah et al. (2026), Benchmarking Compositional Generalisation for Machine Learning Interatomic Potentials, *Advances in Neural Information Processing Systems 39 (NeurIPS 2026)*, `2605.08988`

- **Systematic overlap detection across 21 $\text{CCSD(T)/CBS}$ non-covalent datasets proves that training-to-benchmark leakage inflates apparent accuracy—most strongly for `OMol25`-trained models (`UMA` also ingests `Transition1x` in full)—while unrelaxed $>1\text{ Å}$ pocket clashes invert protein–ligand affinity correlations (`CDK2`: $-0.27 \to +0.43$ after local relaxation) and `eSEN` ($r=0.41$) vs. `UMA` ($r=-0.01$) diverge sharply on `BACE` despite identical small-molecule scores.**
  - Kamal Singh Nayal et al. (2026), Critical benchmarking of machine-learned interatomic potentials for intermolecular and noncovalent interactions, *Machine Learning: Science and Technology*, `10.1088/2632-2153/aea39f`
  - Zachary Fried (2026), Testing Binding-Affinity Prediction in Rowan *(Technical Blog)*, *Rowan Scientific Blog*, `https://www.rowansci.com/blog/testing-binding-affinity-prediction-in-rowan`

- **Extreme-value ("winner's curse") false positives:** Sorting ~257,000 minimized candidates by lowest predicted energy enriches negative-error false positives on inorganic stability hulls *(Riebesell et al. (2025), included because top-$k$ order-statistics selection operates identically in conformer/pose virtual screening)*; however, `FastCSP` (`UMA`), `AIMNet2` $n$-mers, and `CSP-MACE-Å` provide **counter-evidence** on in-distribution organic crystal pools, avoiding false-minimum domination at rank #1.
  - Janosh Riebesell et al. (2025), A framework to evaluate machine learning crystal stability predictions, *Nature Machine Intelligence*, `10.1038/s42256-025-01055-1`

---

## Papers to read first

1. **Daniel S. Levine et al. (2025)**, *The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models*, arXiv (`2505.08762`) — Essential baseline showing where $>100\text{M}$ hybrid-DFT calculations succeed and where $200\text{–}500\text{ meV}$ IP/EA, spin-gap, and $>6\text{ Å}$ distance-scaling errors persist.
2. **Ericka Roy Miller et al. (2026)**, *Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves*, Journal of Chemical Theory and Computation (`10.1021/acs.jctc.6c00719`) — Exposes "electron alchemy" ($\text{Cl}^- + \text{Cl}^- \to \text{Cl}_2$ spurious bonding) in global-charge foundation models (`UMA`, `MACE-OMol`, `Orb`).
3. **Ilyes Batatia et al. (2026)**, *MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry*, arXiv (`2602.19411`) — Quantifies `MACE-OMol`/`UMA` crashes in explicit-solvent redox MD and $\sim 30\text{ kcal/mol}$ local-model errors on `PLA15` protein–ligand pockets, and fixes both via polarizable multipoles.
4. **Adil Kabylda et al. (2026)**, *SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table*, arXiv (`2611.06237`) — Reveals charged-fragment size-inconsistency ($\delta_\infty \neq 0$) across `UMA`, `AIMNet2`, `MACE-POLAR`, and `SO3LR Tauri`, plus persistent 6.3% organic solvent density errors.
5. **Hatice Gokcan and Olexandr Isayev (2026)**, *Efficient and Accurate Ligand Strain Calculations in Solution with the AIMNet2 Neural Network Potential*, Journal of Chemical Information and Modeling (`10.1021/acs.jcim.6c02468`) — Shows across 7,887 PDB ligands why gas-phase NNPs collapse polar/charged ligands into unphysical intramolecular H-bonds/salt bridges.
6. **Christopher D. Williams et al. (2026)**, *Prediction of Charged Small Molecule Conformations in Solution Using a Balanced ML/MM Potential*, Journal of Chemical Information and Modeling (`10.1021/acs.jcim.5c02706`) — Proves that naive gas-phase-NNP/MM in water breaks error cancellation and doubles conformational $\Delta G$ error relative to GAFF on protonated drugs.
7. **Johannes Karwounopoulos et al. (2025)**, *Evaluation of Machine Learning/Molecular Mechanics End-State Corrections with Mechanical Embedding to Calculate Relative Protein–Ligand Binding Free Energies*, Journal of Chemical Theory and Computation (`10.1021/acs.jctc.4c01427`) — Demonstrates across 108 RBFE edges that mechanical-embedding ML/MM end-state bookending inflates variance $1.2\text{–}9\times$ without beating `OpenFF 2.2.0` or NNP-refitted MM torsions.
8. **Stephen E. Farr and Gianni De Fabritiis (2026)**, *Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations*, arXiv (`2608.13355`) — Reveals both the multi-task RESP/torsion degradation trade-off and why dynamic electrostatic embedding halves RBFE error on `TYK2` yet yields no gain on four other targets.
9. **Sara Tkaczyk et al. (2026)**, *Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23*, Journal of Chemical Theory and Computation (`10.1021/acs.jctc.5c01774`) — Uncovers run-to-run non-repeatability and inverted aqueous tautomer rankings under `ANI-2x` alongside residual $\sim 3\text{ kcal/mol}$ tautomer errors in `MACE-OFF23`.
10. **Guilherme M. Arantes and Jan Řezáč (2025)**, *Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions*, Journal of Chemical Theory and Computation (`10.1021/acs.jctc.5c00690`) — Shows standalone MLIPs (`ANI`, `MACE-OFF`, `Orb-v2/v3`) fail broadly on biochemical proton transfers compared to $\Delta$-learned `PM6-ML`.
11. **Haihui Wang et al. (2026)**, *Subtle Energy Corrections Reshape Condensed-Phase Property Predictions from a Machine-Learning Interatomic Potential*, arXiv (`2611.06109`) — Explains condensed-phase over-densification: $0.2\text{ meV/atom}$ BSSE + 3-body ATM dispersion shifts 39 organic liquid densities by $\sim 12\%$ and diffusivities by $>230\%$.
12. **Viktor Zaverkin et al. (2026)**, *Performance of Universal Machine-Learned Potentials with Explicit Long-Range Interactions in Biomolecular Simulations*, Journal of Chemical Theory and Computation (`10.1021/acs.jctc.5c01828`) — Crucial counter-evidence showing explicit Ewald/D4 tails give no systematic gain in bulk water, $\text{NaCl}$, or solvated peptides when `SPICE-v2` data biases dominate.
13. **Daniel T. Kendall and Judit Zádor (2026)**, *Benchmarking the UMA Foundation Interatomic Potential for Gas-Phase Chemical Kinetics*, The Journal of Physical Chemistry A (`10.1021/acs.jpca.6c01748`) — Documents stationary-point "hallucinations" and doubled triplet errors across 1,659 stationary points explored with `UMA`.
14. **Xinyi Wu et al. (2026)**, *Fast Reaction Energetics and Pathway Ranking at Coupled-Cluster Accuracy*, arXiv (`2612.05372`) — Quantifies the DFT barrier-height accuracy ceiling of pretrained `UMA` and breaks it $>2.6\times$ via coupled-cluster fine-tuning (`PARC`).
15. **Xiang Fu et al. (2023)**, *Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations*, Transactions on Machine Learning Research (`2210.07237`) — The foundational paper proving low static force MAE fails to predict MD survival time or condensed-phase observables.
16. **Kavindri Ranasinghe et al. (2025)**, *Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery*, Journal of Chemical Information and Modeling (`10.1021/acs.jcim.5c01150`) — Practical drug-discovery pre-flight suite exposing `MACE-OFF23(S)` normal-mode blow-ups, steric-clash flaws, and `ANI-1ccx` water freezing.
17. **Filippo Bigi et al. (2025)**, *The dark side of the forces: assessing non-conservative force models for atomistic machine learning*, Proceedings of the 42nd International Conference on Machine Learning (ICML 2025) (`2412.11569`) — Demonstrates `Orb` and direct-force failures in geometry optimization and 300 K liquid water ($336\text{ K}$ H vs. $230\text{ K}$ O equipartition breakdown).
18. **Jonas Hänseroth and Christian Dreßler (2026)**, *Reference-free certification of machine-learning interatomic potentials*, arXiv (`2610.00585`) — Audits 64 pretrained MLIPs, proving *zero* models preserve a clean Hessian null space at their own minima and catching fine-tuning-induced MD collapse.
19. **Domantas Kuryla et al. (2025)**, *How accurate are DFT forces? Unexpectedly large uncertainties in molecular datasets*, The Journal of Chemical Physics (`10.1063/5.0296997`) — Exposes $1.7\text{–}33.2\text{ meV/Å}$ DFT force noise and nonzero net forces from `ORCA` `RIJCOSX`/grids across `ANI-1x`, `AIMNet2`, `Transition1x`, and `SPICE`.
20. **Adam Lahouari et al. (2026)**, *MolCryst-MLIPs: A Machine-Learned Interatomic Potentials Database for Molecular Crystals*, Journal of Chemical Theory and Computation / arXiv (`10.1021/acs.jctc.6c00735`) — Proves zero-shot `UMA (omc)`, `MACE-MH-1 (omol)`, and `Orb` fail to resolve pharmaceutical polymorph landscapes without system-specific fine-tuning.
21. **Shams Mehdi et al. (2026)**, *Knowing when to trust machine-learned interatomic potentials*, arXiv (`2605.00640`) — Audits 3.76M molecules to show ensemble disagreement correlates weakly with error while isolating **hypervalent sulfur** and **heavy halogens ($\text{Br, I}$)** as systematic `AIMNet2`/`MACE` failure motifs.
22. **Kamal Singh Nayal et al. (2026)**, *Critical benchmarking of machine-learned interatomic potentials for intermolecular and noncovalent interactions*, Machine Learning: Science and Technology (`10.1088/2632-2153/aea39f`) — Quantifies `OMol25` training-to-benchmark data leakage, DFT reference error floors, and persistent universal-MLIP failures on `S12L`/`L7` supramolecular complexes.

---

## Gaps and open questions

1. **Real-world medicinal covalent warheads and modern bioisosteres:** Outside generic Michael acceptors and meropenem $\beta$-lactamase deacylation, we still lack zero-shot and ML/MM benchmarks on reversible covalent **boronic acids/oxaboroles** (anionic tetrahedral $\text{Ser–O–B}^-$ adducts), **Cys–nitrile** thioimidates, **chloroacetamides**, and **SuFEx** warheads, as well as stratified conformer/torsion audits on **$-\text{SF}_5$**, **sulfoximines**, **chiral $\text{P(V)}$ phosphoramidates/phosphorothioates**, **bicyclo[1.1.1]pentanes**, **cubanes**, and **sulfonamide/aniline nitrogen pyramidalization**.
2. **Pharmaceutical formulations, binary assay cosolvents, salts, hydrates, and ASDs:** Drug discovery operates in water/DMSO and water/MeCN mixtures and formulates >50% of oral drugs as crystalline salts, solvates/channel hydrates, or polymer amorphous solid dispersions (PVPVA, HPMC-AS). None of these multi-component liquid or solid regimes—cosolvent demixing, multi-ion charge competition around narrow-gap heterocycles, pH-dependent $\log D_{7.4}$, channel-hydrate critical water activity ($a_w$), or ASD $T_g$/miscibility—have been benchmarked with modern NNPs.
3. **Production RBFE/ABFE, PROTACs, and metalloenzymes with `OMol25`-era models:** Full alchemical protein–ligand binding free-energy benchmarks have not yet been published for `UMA`, `eSEN`, `SO3LR Tauri`, or `MACE-POLAR-1`; full-length PROTAC chameleonic conformers and ternary-complex interfaces remain untested; and high-spin/low-spin energetics of cytochrome P450 heme or $\text{Pt/Ru/Au}$ metallodrugs inside explicit protein pockets are unbenchmarked.
4. **Subtle dynamical, isotopic, and statistical-screening corruptions:** We do not know whether enhanced sampling (`REST2`, metadynamics) silently racemizes labile $sp^3$ drug stereocenters without crashing, whether $4.5\text{–}7\text{ Å}$ hybrid damping zones skew organic salt-bridge CIP/SSIP ratios in water, whether GPU `atomicAdd` non-determinism biases HMC or BAR/MBAR reweighting, how badly NNP Hessian errors corrupt **deuterated-drug metabolic KIEs ($k_{\text{H}}/k_{\text{D}}$)**, or how severely extreme-value ("winner's curse") error tails enrich false positives when screening $10^5$ drug conformers or docked poses—nor how `TorsionNet500`, `Tautobase`, and `FreeSolv` leaderboards shift once `OMol25`/`SPICE2` scaffold leakage is strictly removed.

---

The pages this report was written from:

- [Brainstorm](gemini-4-carbon/brainstorm.md)
- [Search 1: Charge States, Ions, Tautomers, and Electronic States](gemini-4-carbon/search-01-charge-ions-and-tautomers.md)
- [Search 2: Conformer Ranking, Torsional Profiles, and Functional-Group Geometries](gemini-4-carbon/search-02-conformers-torsions-and-geometries.md)
- [Search 3: Long-Range Electrostatics, Polarization, and Dispersion Cutoffs](gemini-4-carbon/search-03-long-range-electrostatics-and-dispersion.md)
- [Search 4: Hybrid NNP/MM Coupling and Alchemical Free Energy Calculations](gemini-4-carbon/search-04-hybrid-nnp-mm-and-free-energies.md)
- [Search 5: Solvents, Solutions, and Condensed-Phase Liquid Thermodynamics](gemini-4-carbon/search-05-solvents-and-condensed-liquids.md)
- [Search 6: Chemical Reactions, Transition States, and Covalent Warhead Reactivity](gemini-4-carbon/search-06-reactions-and-transition-states.md)
- [Search 7: Molecular Dynamics Stability, PES Holes, and Unintended Reactivity](gemini-4-carbon/search-07-md-stability-and-unintended-reactivity.md)
- [Search 8: Non-Conservative Forces, Broken Symmetries, and Smoothness Artifacts](gemini-4-carbon/search-08-conservation-symmetry-and-smoothness.md)
- [Search 9: Hessians, Vibrational Spectra, and Thermochemical Entropies](gemini-4-carbon/search-09-hessians-vibrations-and-entropy.md)
- [Search 10: Organic Molecular Crystals, Polymorphs, and Pharmaceutical Salts](gemini-4-carbon/search-10-organic-crystals-and-polymorphs.md)
- [Search 11: Inherited Quantum-Chemistry Errors and Multi-Fidelity Data Flaws](gemini-4-carbon/search-11-inherited-qm-and-dataset-pathologies.md)
- [Search 12: Out-of-Distribution Medicinal Chemistry and Catastrophic Forgetting](gemini-4-carbon/search-12-ood-medchem-and-forgetting.md)
- [Search 13: Benchmarking Illusions, Data Leakage, and Extreme-Value Artifacts](gemini-4-carbon/search-13-benchmarking-illusions-and-leakage.md)

---

Sources the model reported:

- [https://archive.aps.org/smt/2025/mar-l50/6/](https://archive.aps.org/smt/2025/mar-l50/6/)
