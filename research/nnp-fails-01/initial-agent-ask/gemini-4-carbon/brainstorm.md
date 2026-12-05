# Gemini (gemini-4-carbon): brainstorm of where NNPs might fail

*Gemini (gemini-4-carbon)'s brainstorm of the areas where neural network potentials might fail (step 1 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/brainstorm.txt`, effort `high`, no web search. It took 12 min 27 s (34446 input and 19639 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

## Charge States, Ions, Tautomers, and Electronic States

**Failure modes and mechanisms:**
- **Total charge and spin-state blindness:** Purely geometric architectures take only atomic numbers and nuclear coordinates $\{Z_i, \mathbf{r}_i\}$ as inputs, with no representation of total electron count or spin multiplicity. Species with identical or locally indistinguishable nuclear geometries—such as alkoxide vs. alkoxyl radical ($\text{R–O}^-$ vs. $\text{R–O}^\bullet$), $\text{Fe}^{2+}$ vs. $\text{Fe}^{3+}$, singlet vs. triplet $\text{O}_2$ or carbenes, or dissociated ion pairs ($\text{Na}^+\cdots\text{Cl}^-$) vs. neutral atoms—map to identical energies and forces, while charged drug protomers fall completely out of distribution for models trained solely on neutral closed-shell molecules (such as MACE-OFF).
- **Size-inextensive global charge conditioning and spurious charge delocalization ("where does the charge go?"):** Models that accept global charge $Q$ and spin $S$ inputs (such as AIMNet2, SpookyNet, SO3LR, Nutmeg, and OMol25-trained UMA and eSEN) distribute charge either via $Q/N_{\text{atoms}}$ feature injection or via neural charge equilibration (QEq). In large multi-molecule simulation boxes (e.g., an ionized drug plus counterions in hundreds of explicit waters), $Q/N_{\text{atoms}}$ embeddings dilute toward zero as $N_{\text{atoms}}$ grows, breaking size extensivity. Meanwhile, QEq lacks an electronic band-gap penalty and equalizes chemical potential globally like a conductor, leaking fractional charge onto distant solvent molecules or dissociated fragments instead of localizing integer charges on ions.
- **Tautomer, protomer, and $\text{p}K_a$ basin-offset errors:** Even within neutral closed-shell chemistry, tautomers (keto–enol, lactam–lactim, hydroxypyridine–pyridone, imidazole and tetrazole protomers) and gas- vs. solution-phase zwitterions alter covalent bonding topology and intramolecular charge separation. Force-dominated training losses tightly constrain local slopes within a conformational basin without anchoring relative energy offsets *between* distinct bonding topologies, causing 1.5–5 kcal/mol isomer/tautomer errors that shift $\text{p}K_a$ predictions and dominant physiological protomer ratios by multiple log units.
- **Metalloprotein cofactor and open-shell spin-crossover breakdown:** Bioinorganic centers ubiquitous in drug discovery ($\text{Zn}^{2+}$ in HDACs and carbonic anhydrase, $\text{Mg}^{2+}$ in kinases and polymerases, heme $\text{Fe}^{2+/3+}$ in cytochrome P450s) and redox-active cofactors (flavins, quinones, radical intermediates) exhibit strong ligand-field splitting and multi-reference spin states that scalar spin conditioning or single-reference training labels fail to separate smoothly.
- **Multi-ion charge-competition misallocation in complex formulations *(suspected)*:** When a simulation box simultaneously contains a polyprotic/zwitterionic drug, explicit inorganic or organic counterions ($\text{Na}^+, \text{Cl}^-$, mesylate), and narrow-HOMO–LUMO-gap heterocycles (such as nitroimidazoles, quinones, or cyanine dyes) with only scalar $Q_{\text{total}}$ specified, global charge redistribution may shift partial electron density onto conjugated drug scaffolds rather than maintaining integer ionic charges on counterions.

**Evidence that would demonstrate it:**
- Dissociation curves of $\text{NaCl}$, organic salts ($\text{R–NH}_3^+\cdots{}^-\text{OOC–R}'$), and radical cations in vacuum and explicit water, tracking predicted partial charges and energies at infinite separation.
- Size-extensivity tests adding one ion into boxes of $N = 10$ to $2{,}000$ non-interacting or solvating water molecules and checking whether single-ion solvation energy drifts with $N$.
- Tautomer relative free energy and microscopic $\text{p}K_a$ ranking evaluations on experimental solution datasets and blind challenges, alongside ionization potential, electron affinity, and spin-gap benchmarks for transition-metal active sites.

**Literature status (reported vs. suspected):**
- Total charge/spin blindness, QEq fractional charge delocalization at dissociation, size-extensivity failures of global charge embeddings, metalloprotein spin-state errors, and large tautomer/protomer ranking errors are **reported in the literature**.
- Charge-competition misallocation between inorganic counterions and narrow-gap conjugated drug heterocycles inside large explicit-solvent boxes of global-$Q$ foundation models is **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `"total charge" neural network potential failure`, `"charge equilibration" delocalization MLIP`, `"size extensivity" charge conditioning interatomic potential`, `tautomer ranking machine learning potential`, `protonation state pKa NNP`, `spin state transition metal MLIP`
- *Models:* `AIMNet2`, `MACE-OFF23`, `MACE-OFF24`, `ANI-2x`, `SpookyNet`, `SO3LR`, `Nutmeg`, `UMA`, `eSEN`, `FeNNix-Bio1`, `4G-HDNNP`, `Orb`, `MACE-MP-0`
- *Benchmarks & datasets:* `OMol25`, `SPICE`, `SPICE2`, `Tautobase`, `SAMPL6`, `SAMPL7`, `SAMPL8`, `GMTKN55` (`G21IP`, `G21EA`, `PA26`, `TAUT15`), `QMugs`, `TransitionMetal` subsets of `OMol25`

## Conformer Ranking, Torsional Profiles, and Functional-Group Geometries

**Failure modes and mechanisms:**
- **Conjugated torsional barrier distortion and phase shifts:** Rotational profiles of biaryls, heterobiaryls, benzamides, acrylamides, and vinyl/aryl sulfonamides depend on subtle competition between $\pi$-delocalization and ortho steric/electrostatic clash. Because Boltzmann MD and normal-mode training sets sparsely sample dihedral saddle points, regression losses smooth barrier peaks while inherited DFT delocalization bias over-planarizes conjugated rotors. When used to parameterize bespoke classical MM force fields, 1.5–3 kcal/mol barrier or phase errors directly corrupt downstream MD and binding free energy simulations.
- **Sulfonamide/aniline pyramidalization and hypervalent S/P geometry errors:** Medicinal chemistry motifs rich in lone-pair/$\sigma^*$ hyperconjugation—sulfonamides ($-\text{SO}_2\text{NH}-$), anilines, phosphoramidates, sulfoximines, and sulfones—require high angular resolution and balanced $sp^2/sp^3$ hybridization. Models with coarse angular descriptors or small-basis training data over-planarize pyramidal sulfonamide nitrogens, invert lone-pair orientations, or distort $\text{O=S=O}$ and $\text{O=P–O}$ angles.
- **Anisotropic $\sigma$-hole (halogen and chalcogen bond) angular collapse:** Heavy halogens ($\text{Cl, Br, I}$) and sulfur heterocycles exhibit electropositive polar $\sigma$-holes surrounded by electronegative equatorial belts, driving linear ($180^\circ$) $\text{C–X}\cdots\text{O/N}$ medicinal-chemistry interactions. Models relying on isotropic atom-centered monopoles for electrostatics predict purely repulsive head-on $\text{Cl/Br/I}\cdots\text{O}$ contacts unless short-range equivariant message passing fully overrides the monopole error inside the cutoff.
- **Cumulative size-scaling bias in macrocycles, peptides, and PROTACs:** Small systematic per-rotor or intramolecular dispersion biases ($0.05\text{–}0.15\text{ kcal/mol}$) cancel in rigid 25-atom fragments but accumulate coherently in 80–200+ atom chameleonic macrocycles, cyclic peptides, and bifunctional degraders—systematically over-stabilizing collapsed globular conformers over extended polar conformations.
- **Unrelaxed single-point "bond-stiffness noise":** Scoring MMFF94, OpenFF, GFN2-xTB, or mismatched-DFT conformer geometries with single-point NNP energies without NNP geometry relaxation injects 2–6 kcal/mol of spurious strain noise because $0.01\text{–}0.03\text{ Å}$ equilibrium bond-length discrepancies get amplified by stiff stretching force constants ($k \sim 500\text{–}1{,}000\text{ kcal mol}^{-1}\text{ Å}^{-2}$), scrambling relative conformer energies.
- **Atropisomer racemization barriers and chiral P(V)/S(VI) stereoelectronic biases *(suspected)*:** Sterically hindered heterobiaryl atropisomers (common in modern oncology drugs) have $20\text{–}32\text{ kcal/mol}$ planarization barriers featuring severe ortho-group compression almost absent from equilibrium training sets, likely yielding multi-kcal/mol errors in predicted atropisomer half-lives; similarly, subtle Gauche/anomeric preferences around chiral phosphoramidate and phosphorothioate prodrugs are likely under-resolved.

**Evidence that would demonstrate it:**
- 1D and 2D relaxed dihedral scans of drug-like fragments comparing barrier heights, spurious secondary minima, and minimum torsion angles against coupled-cluster or reference DFT profiles.
- Conformer ensemble Spearman rank correlations ($\rho$) and lowest-energy conformer RMSD recovery across rigid small drugs vs. large macrocycles, both before and after NNP geometry relaxation.
- Radial and angular potential scans of $\text{C–Br/I}\cdots\text{O=C}$ halogen bonds, X-ray CSD geometry comparisons for sulfonamide nitrogen pyramidalization, and experimental $\Delta G^\ddagger_{\text{rac}}$ benchmarks for medchem atropisomers.

**Literature status (reported vs. suspected):**
- Conjugated dihedral barrier errors, bespoke MM torsion-fitting propagation errors, sulfonamide geometry distortions, isotropic monopole $\sigma$-hole failures, macrocycle conformer ranking degradation, and unrelaxed single-point bond-mismatch noise are **reported in the literature**.
- Large systematic errors on hindered heterobiaryl atropisomer racemization barriers and chiral P(V)/S(VI) prodrug stereoelectronic conformer preferences are **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `torsion scan benchmark neural network potential`, `bespoke force field dihedral MLIP`, `conformer ranking macrocycle machine learning potential`, `sulfonamide geometry ANI AIMNet MACE`, `halogen bond sigma hole interatomic potential`, `atropisomer barrier NNP`
- *Models:* `MACE-OFF23`, `MACE-OFF24`, `AIMNet2`, `ANI-2x`, `ANI-1ccx`, `Nutmeg`, `SO3LR`, `UMA`, `eSEN`, `Egret`, `Espaloma`, `ViSNet`, `TensorNet`
- *Benchmarks & datasets:* `TorsionNet500`, `OpenFF TorsionDrive`, `MPCONF196`, `LP-Conformer`, `GenBench3D`, `ROT34`, `Wiggle150`, `S66x8`, `X40` (halogen bonding), `GMTKN55` (`ICONF`, `ACONF`, `MCONF`, `PCONF21`), `QMugs`, `SPICE2`, `OMol25`

## Long-Range Electrostatics, Polarization, and Dispersion Cutoffs

**Failure modes and mechanisms:**
- **Finite receptive field blindness and MPNN oversquashing:** Strictly local architectures (ANI, Allegro) have identically zero awareness beyond their radial cutoff $r_c$ ($\sim 5\text{ Å}$). Multi-layer message-passing networks (MACE, eSEN, UMA, Orb) expand the theoretical receptive field to $L \times r_c$, *but only along connected graph hops*: across a vacuum gap, binding-pocket cavity, or vapor interface wider than $r_c$, zero messages pass. Even across contiguous condensed media, fixed-dimension node embeddings suffer from exponential signal attenuation ("oversquashing"), failing to transmit unscreened $R^{-1}$ electrostatic or cumulative $R^{-6}$ dispersion interactions.
- **Static local charges vs. unphysical global polarizability in hybrid long-range heads:** Architectures that augment short-range message passing with analytic Coulomb and D3/D4 tails (AIMNet2, SO3LR, SpookyNet, Nutmeg, FeNNix-Bio1) face a dilemma: if partial charges are predicted from local neighborhoods, they miss mutual long-range induction and bulk dielectric screening; if charges are solved globally via QEq, the lack of electron-localization constraints causes metallic over-polarization across extended biomolecules.
- **Pairwise dispersion overbinding in large biomolecular and supramolecular complexes:** Analytic D3/D4 tails neglect electrodynamic screening and repulsive three-body Axilrod–Teller–Muto dispersion terms. While negligible in 20-atom dimers, missing many-body dispersion (MBD) systematically overbinds large $\pi$-stacked host–guest complexes, protein–ligand interfaces, and folded polypeptide cores by 2–8 kcal/mol as contact area scales up.
- **Intermediate-range (4.5–7 Å) damping-zone force ripples *(suspected)*:** Stitching a highly expressive short-range MPNN ($r < 5\text{–}6\text{ Å}$) onto damped analytic Coulomb and D3/D4 tails ($r > 4\text{ Å}$) creates an overlap region where the neural network partially relearns dispersion/electrostatics on top of the analytic switching function, potentially leaving subtle double-counting wells or oscillatory mean forces that skew contact ion pair (CIP) vs. solvent-separated ion pair (SSIP) equilibria and water-mediated bridging hydrogen bonds.

**Evidence that would demonstrate it:**
- Binding energy curves of ions, zwitterions, salt bridges, and polar dimers separated from $3\text{ Å}$ to $25\text{ Å}$ across both vacuum (disconnected graph) and explicit solvent (connected graph).
- Supramolecular and protein–ligand interaction energy error scaling with atom count on large non-covalent complex benchmarks, comparing pure short-range MPNNs, pairwise D3/D4-augmented MPNNs, and MBD-corrected references.
- Potentials of mean force (PMFs) for $\text{Na}^+\text{Cl}^-$ or $\text{R–NH}_3^+\cdots{}^-\text{OOC–R}'$ ion pairing from $2.5\text{ Å}$ to $12\text{ Å}$ in explicit water inspecting the 4.5–7 Å switching region.

**Literature status (reported vs. suspected):**
- Finite-cutoff blindness across gaps, MPNN oversquashing of long-range electrostatics, local-charge lack of dielectric screening vs. QEq over-polarization, and pairwise dispersion overbinding in large host–guest/protein complexes are **reported in the literature**.
- Intermediate-range damping-zone stitching ripples specifically distorting CIP/SSIP salt-bridge populations and water-mediated pocket bridges in condensed-phase MD are **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `long-range electrostatics machine learning interatomic potential`, `oversquashing message passing potential cutoff`, `many-body dispersion supramolecular MLIP`, `latent Ewald summation neural network potential`, `ion pair PMF machine learning force field`
- *Models:* `SO3LR`, `AIMNet2`, `Nutmeg`, `SpookyNet`, `FeNNix-Bio1`, `MACE-OFF23`, `Allegro`, `NequIP`, `UMA`, `eSEN`, `LES` (Latent Ewald Summation), `LODE`
- *Benchmarks & datasets:* `S30L`, `L7`, `PLA15`, `DES370K`, `DES5M`, `BioFragment` (`BFDB`), `SSI` (sidechain-sidechain interactions), `S66x8`, `IONPI19`, `OMol25`, `SPICE2`

## Hybrid NNP/MM Coupling and Alchemical Free Energy Calculations

**Failure modes and mechanisms:**
- **Mechanical-embedding polarization blindness:** Most production protein–ligand NNP/MM implementations (e.g., OpenMM-ML / TorchMD-Net with AMBER or OpenFF) rely on mechanical embedding: the NNP evaluates the ligand's internal energy *in vacuo*, while protein–ligand electrostatics and sterics are handled entirely by classical fixed MM point charges and Lennard-Jones parameters. Consequently, the ligand's internal PES feels zero polarization from active-site salt bridges, oxyanion holes, or catalytic $\text{Zn}^{2+}/\text{Mg}^{2+}$ ions, decoupling internal tautomer/rotamer strain from pocket electrostatics.
- **Electrostatic-embedding close-contact catastrophe ("ML electron spill-out"):** In architectures extended to accept external MM electric fields or point charges, classical MM hydrogen-bond donors carry bare point charges ($+0.4\,e$) without short-range Pauli exclusion orbitals. When an MM water or serine hydroxyl approaches within $1.6\text{–}1.8\text{ Å}$ of the NNP ligand, out-of-distribution electric field magnitudes and gradients induce runaway polarization and unphysical force spikes—the direct ML analog of QM/MM electron spill-out.
- **Covalent boundary (link-atom) incompatibility:** Unlike QM/MM link-atom or frozen-orbital schemes, general-purpose NNPs cannot cleanly cut across a covalent bond (such as the $\text{C}_\alpha\text{–C}_\beta$ bond of a catalytic cysteine/serine covalently modified by an acrylamide, nitrile, or $\beta$-lactam drug). Introducing a capping hydrogen creates spurious steric clashes with boundary MM atoms and lacks electronic response to adjacent MM backbone charges.
- **MM $\to$ NNP/MM end-state bookending phase-space overlap collapse:** Because running full alchemical FEP trajectories with an NNP is computationally expensive, practitioners compute classical MM $\Delta\Delta G_{\text{bind}}$ and apply end-state free-energy perturbation ($\text{MM} \to \text{NNP/MM}$). Tiny discrepancies ($0.015\text{ Å}$) in stiff equilibrium bond lengths, bond angles, or preferred sulfonamide/amide dihedral basins between MM and the NNP ruin configuration-space overlap, yielding near-zero Bennett Acceptance Ratio (BAR/MBAR) overlap and multi-kcal/mol variance or hysteresis.
- **Non-separability of many-body MPNNs under soft-core alchemical $\lambda$-scaling:** Pairwise MM cleanly decouples vanishing atoms via $\lambda$-scaled soft-core LJ potentials. Inside a multi-layer MPNN, scaling an atom's interactions alters neighbors' multi-body node features nonlinearly across several hops; naive linear energy interpolation diverges at $\lambda \to 0$ steric overlaps, preventing direct single-topology/dual-topology alchemical transformations without custom architecture redesign.
- **Hidden bimodal H-bond hysteresis in rapid non-equilibrium ML/MM switching *(suspected)*:** During short ($50\text{–}200\text{ ps}$) non-equilibrium $\text{MM} \to \text{mechanical-embedding NNP/MM}$ switching trajectories in polar pockets, the gas-phase-evaluated NNP favors collapsed intramolecular ligand H-bonds while MM favors extended ligand–protein salt bridges, creating bimodal work distributions that pass naive variance diagnostics while introducing systematic 1–2 kcal/mol binding free energy bias.

**Evidence that would demonstrate it:**
- Protein–ligand relative and absolute binding free energy (RBFE/ABFE) benchmarks comparing pure MM, mechanical-embedding NNP/MM, electrostatic-embedding NNP/MM, and non-equilibrium bookending against isothermal titration calorimetry (ITC) data.
- Forward vs. reverse Crooks work-distribution overlap diagnostics and stiff-degree-of-freedom decomposition during $\text{MM} \to \text{NNP}$ switching.
- Point-charge scan tests probing NNP force stability as $+0.5\,e$ MM charges approach $1.4\text{–}3.0\text{ Å}$, and cluster cleavage tests cutting covalent warhead–protein complexes at $\text{C}_\alpha\text{–C}_\beta$ vs. $\text{C}_\beta\text{–S}_\gamma$.

**Literature status (reported vs. suspected):**
- Mechanical-embedding polarization blindness, electrostatic-embedding close-contact over-polarization, covalent boundary link-atom limitations, $\text{MM} \to \text{NNP}$ end-state overlap failure, and many-body soft-core alchemical incompatibility are **reported in the literature**.
- Hidden bimodal intramolecular-vs.-intermolecular H-bond hysteresis during short non-equilibrium ML/MM switching and systematic truncation errors when rescoring capped covalent-inhibitor complexes are **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `"ML/MM" binding free energy mechanical embedding`, `electrostatic embedding neural network potential polarization`, `"bookending" MM to MLIP phase space overlap`, `alchemical free energy perturbation machine learning potential`, `link atom QM/MM ML/MM covalent inhibitor`
- *Models:* `ANI-2x`, `MACE-OFF23`, `MACE-OFF24`, `AIMNet2`, `Nutmeg`, `FeNNix-Bio1`, `TorchMD-Net`, `OpenMM-ML`, `UMA`, `eSEN`, `PhysNet`
- *Benchmarks & datasets:* `Schrödinger JACS RBFE benchmark`, `OpenFreeEnergy` (`OpenFE`) protein-ligand benchmark (`Tyk2`, `MCL1`, `CDK2`, `BACE`, `Thrombin`, `PTP1B`), `PLBench`, `SAMPL` host-guest benchmarks

## Solvents, Solutions, and Condensed-Phase Liquid Thermodynamics

**Failure modes and mechanisms:**
- **Missing virial/stress supervision and bulk liquid density drift:** Molecular foundation datasets (`ANI`, `SPICE`, `QMugs`, `OMol25`) consist exclusively of non-periodic vacuum clusters with zero stress-tensor labels. When deployed in periodic NPT simulations, tiny systematic attractive or repulsive biases at $4\text{–}8\text{ Å}$ get weighted by $4\pi r^2 g(r)$ in the virial integral, producing kilobar-level internal pressure errors that cause liquid water and common organic solvents (DMSO, acetonitrile, methanol, dichloromethane, THF) to compress or expand by 5–20%, cavitate into vapor, or vitrify.
- **Vacuum-cluster vs. bulk dielectric screening mismatch:** Solvated clusters in molecular datasets have high surface-to-volume ratios dominated by uncompensated vacuum–water surface potentials and under-coordinated surface molecules. Models trained on droplets mislearn bulk H-bond cooperativity, bulk dielectric constants ($\varepsilon_0$), water anomalies, and ion–ion Debye screening in concentrated buffers.
- **Hydration/solvation free energy ($\Delta G_{\text{solv}}$) and $\log P / \log D$ errors:** Errors in solute polarization and truncated long-range solute–solvent dispersion tails accumulate into 1.5–4 kcal/mol errors in hydration and organic-solvent transfer free energies for polar polyfunctional drug-like solutes, translating to 1–3 log-unit errors in water–octanol or water–cyclohexane partition coefficients.
- **Implicit-vs.-explicit solvation double counting:** Models trained or fine-tuned on continuum-solvation DFT labels (SMD, CPCM, COSMO) bake reaction-field stabilization directly into intramolecular energies; placing such an NNP inside an explicit water box double-counts dielectric screening and artificially over-stabilizes charge-separated states.
- **Artificial cosolvent demixing and preferential-solvation bias in binary assay media *(suspected)*:** Drug discovery assays and chromatography rely on binary aqueous–organic mixtures (water/DMSO stock dilutions, water/MeCN, water/MeOH). Slight imbalances between water–water, cosolvent–cosolvent, and drug–cosolvent dispersion/polarization in foundation NNPs likely drive unphysical micro-phase separation or excessive DMSO aggregation around lipophilic drugs, corrupting simulated kinetic solubility and $\log D$.

**Evidence that would demonstrate it:**
- Periodic NPT benchmarks across water and diverse organic solvents comparing equilibrium densities, enthalpies of vaporization ($\Delta H_{\text{vap}}$), radial distribution functions $g(r)$, self-diffusion coefficients, viscosities, and static dielectric constants against experiment.
- Explicit-solvent alchemical or ML/MM hydration and transfer free energy benchmarks on drug-like small molecules.
- Kirkwood–Buff integral and radial preferential-solvation analyses of water/DMSO and water/MeCN mixtures across mole fractions.

**Literature status (reported vs. suspected):**
- Bulk water and organic liquid density/pressure errors in cluster-trained models (ANI, AIMNet2, MACE-OFF, OMol25 models) and GGA crystal models (MACE-MP-0), bulk water dynamical/structural anomalies, FreeSolv hydration free energy errors, and implicit/explicit solvation double counting are **reported in the literature**.
- Artificial cosolvent micro-phase separation and preferential-solvation artifacts around drug solutes in binary water/DMSO and water/MeCN mixtures are **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `liquid water density machine learning potential NPT`, `organic solvent benchmark neural network potential`, `hydration free energy FreeSolv MLIP`, `virial stress molecular foundation model periodic`, `electrolyte solution machine learning force field`
- *Models:* `MACE-OFF23`, `MACE-OFF24`, `MACE-MP-0`, `AIMNet2`, `SO3LR`, `ANI-2x`, `UMA`, `eSEN`, `MatterSim`, `Orb`, `FeNNix-Bio1`, `DPA-2`
- *Benchmarks & datasets:* `FreeSolv`, `MNSol`, `CompSol`, `LiquidBench` / organic liquid density & $\Delta H_{\text{vap}}$ sets (`ThermoML`), `SPICE`, `SPICE2`, `OMol25`, `AquaMLB`

## Chemical Reactions, Transition States, and Covalent Warhead Reactivity

**Failure modes and mechanisms:**
- **Transition-state barrier errors and L2 "barrier flattening":** Equilibrium datasets almost never visit saddle points where covalent bonds are half-broken; even when reactive configurations are present, mean-squared-error loss functions weight rare barrier tops lightly and smooth sharp curvature transitions, causing 3–15 kcal/mol errors in activation energies ($\Delta E^\ddagger$) for general-purpose models.
- **Homolytic bond cleavage and Coulson–Fischer cusp breakdown:** Stretching a single bond homolytically ($\text{R–X} \to \text{R}^\bullet + \text{X}^\bullet$) crosses from a closed-shell singlet near equilibrium to an open-shell diradical at dissociation. Spin-restricted reference DFT diverges to an unphysical ionic/mixed asymptote, while unrestricted broken-symmetry DFT produces a sharp derivative cusp at the Coulson–Fischer point that smooth spin-blind NNPs round off or extrapolate erratically.
- **Spurious intermediate wells and shifted saddle points along IRCs:** High-order polynomial/spherical-harmonic basis oscillations across under-sampled reactive coordinates create artificial shallow minima right where a single transition state should sit (turning concerted cycloadditions or transfers into fake stepwise mechanisms) or shift early/late TS geometries along flat reaction valleys.
- **Condensed-phase ionic and covalent-warhead reactivity gaps:** Medicinal and biological reactions—thiolate ($\text{Cys–S}^-$) conjugate addition to acrylamides or chloroacetamides, serine acylation, $\text{S}_\text{N}2$ substitutions, and water-wire proton shuttles—involve anionic nucleophiles, $\text{S/Cl/P/B}$ heteroatoms, and strong solvent stabilization of charge-separated transition states. Reactive datasets built from small neutral gas-phase $\text{C, H, N, O}$ isomers (such as Transition1x) fail to generalize to ionic, heteroatom-rich, solvent-assisted reaction paths.
- **Asymmetric-catalysis $\Delta\Delta G^\ddagger$ washout and photochemical seam artifacts *(suspected)*:** Enantio- and regioselectivity in organocatalysis or P450 metabolism hinge on $0.5\text{–}1.5\text{ kcal/mol}$ differences between competing diastereomeric transition states controlled by weak $\text{CH–}\pi$ and lone-pair interactions at stretched bond distances, where NNP barrier smoothing erases selectivity; additionally, driving ground-state NNPs near $E/Z$ alkene or azobenzene conical intersections hits multi-reference seams where single-surface potentials behave unphysically.

**Evidence that would demonstrate it:**
- Reaction barrier height and reaction energy MAEs across organic reaction classes, comparing general foundation models against reactive-trained models and coupled-cluster references.
- Nudged elastic band (NEB) and intrinsic reaction coordinate (IRC) energy/force profiles checking for spurious wells, TS geometry RMSD, and correct reactant/product connectivity.
- Full homolytic vs. heterolytic bond dissociation curves ($0.7\,r_{\text{eq}}$ to $6.0\,r_{\text{eq}}$), explicit-water $\text{S}_\text{N}2$ / Cys–acrylamide Michael addition free-energy barriers, and experimental enantiomeric excess ($\Delta\Delta G^\ddagger$) benchmarks.

**Literature status (reported vs. suspected):**
- Severe barrier height errors in equilibrium-trained NNPs, homolytic BDE dissociation failures, spurious minima/cusps along NEB/IRC profiles, and poor transfer of gas-phase $\text{C, H, N, O}$ reactive potentials to condensed-phase ionic/heteroatom reactions are **reported in the literature**.
- Systematic washout of sub-kcal/mol diastereomeric TS selectivity ($\Delta\Delta G^\ddagger$) in asymmetric catalysis and conical-intersection seam artifacts in photoswitchable drugs are **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `transition state search machine learning interatomic potential`, `reaction barrier height benchmark NNP`, `bond dissociation energy homolytic MLIP`, `intrinsic reaction coordinate spurious minima neural network potential`, `covalent inhibitor warhead ML/MM reaction`
- *Models:* `AIMNet2`, `AIMNet2-rxn`, `MACE-OFF23`, `ANI-1xnr`, `UMA`, `eSEN`, `Orb`, `EquiformerV2`, `PaiNN`, `NequIP`
- *Benchmarks & datasets:* `Transition1x`, `RGD1`, `RDB7`, `BH9`, `GMTKN55` (`BH76`, `BHPERI`, `BHDIV10`, `PX13`, `INV24`), `BDE-db`, `Green1x`, `ReactBench`, `OMol25`

## Molecular Dynamics Stability, PES Holes, and Unintended Reactivity

**Failure modes and mechanisms:**
- **Short-range repulsive wall collapse ("nuclear fusion"):** Unless an analytical repulsive core (such as a Ziegler–Biersack–Littmark ZBL or $r^{-p}$ potential) is explicitly enforced, NNPs infer Pauli repulsion purely from training examples near equilibrium ($r \gtrsim 0.75\,r_{\text{eq}}$). If an unminimized docking pose, solvent insertion, or thermal spike pushes two atoms closer than the training floor, flexible basis functions can turn over toward $E \to -\infty$, collapsing nuclei onto one another and exploding the simulation.
- **Nanosecond-timescale PES "holes" invisible to static test metrics:** High-dimensional PESs inevitably harbor sparse, out-of-distribution pockets (simultaneously stretched bonds, acute valence angles, and close non-bonded contacts). A model with $<10\text{ meV/Å}$ test force MAE can run cleanly for $50\text{ ps}$ yet encounter a pathological low-energy sink after $2\text{–}50\text{ ns}$, causing sudden bond disintegration or temperature spikes.
- **Unwanted bond breaking and proton transfer in non-reactive MD:** Because NNPs have no fixed harmonic covalent topology, standard biomolecular or solution MD runs can accidentally undergo autoionization, tautomerization, salt-bridge neutralization ($\text{R–NH}_3^+ + {}^-\text{OOC–R}' \to \text{R–NH}_2 + \text{HOOC–R}'$), or covalent bond scission—silently changing the simulated chemical species mid-trajectory.
- **Silent stereochemical erosion ($sp^3$ racemization and $E/Z$ isomerization) in enhanced sampling *(suspected)*:** Classical force fields prevent accidental chirality inversion via stiff improper-dihedral terms. In metadynamics, replica-exchange (REST2), or high-temperature ($500\text{–}800\text{ K}$) conformer exploration, topology-free NNPs with slightly softened inversion or rotational barriers may transiently invert labile $\alpha$-chiral carbonyls, pyramidal sulfoxides, or push–pull alkenes *without crashing MD*, contaminating free energy landscapes with the wrong enantiomer or geometric isomer.
- **Wall-clock throughput starvation:** Equivariant message-passing models remain $10^3\text{–}10^4\times$ slower per step than GPU classical MM, restricting routine sampling from microseconds to nanoseconds and trading force-field accuracy gains for large statistical variance across slow biomolecular degrees of freedom (pocket gating, buried water exchange, macrocycle interconversion).

**Evidence that would demonstrate it:**
- MD time-to-failure survival benchmarks across $10\text{–}100\text{ ns}$ trajectories at $300\text{–}600\text{ K}$ for drug-like molecules, peptides, and solvated boxes, paired against static force MAE.
- Diatomic scans from $0.1\text{ Å}$ to $3.0\text{ Å}$ checking monotonicity of the repulsive wall.
- Automated bond-graph and Cahn–Ingold–Prelog ($R/S, E/Z$) stereochemical audits along enhanced-sampling and high-temperature NNP trajectories.

**Literature status (reported vs. suspected):**
- Short-range nuclear collapse without ZBL/repulsive priors, multi-nanosecond PES-hole crashes uncorrelated with validation MAE, unintended proton transfer/reactivity in equilibrium MD, and throughput-induced sampling starvation are **reported in the literature**.
- Silent cryptic $R/S$ racemization and $E/Z$ isomerization contaminating enhanced-sampling drug trajectories without triggering crash diagnostics is **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `"molecular dynamics stability" machine learning potential`, `"holes" potential energy surface MLIP crash`, `ZBL short-range repulsion neural network potential`, `time to failure MD benchmark force MAE`, `unintended proton transfer MLFF`
- *Models:* `MACE-OFF23`, `MACE-MP-0`, `ANI-2x`, `AIMNet2`, `SO3LR`, `Orb`, `MatterSim`, `UMA`, `eSEN`, `NequIP`, `Allegro`, `SchNet`
- *Benchmarks & datasets:* `MD17`, `rMD17`, `MD22`, `Fu et al.`-style MD stability benchmarks (`Benchmarking MLFFs for MD`), `SPICE`, `AQM` (`Aquamarine`), `Chignolin` / `Alanine dipeptide` long-timescale MD benchmarks

## Non-Conservative Forces, Broken Symmetries, and Smoothness Artifacts

**Failure modes and mechanisms:**
- **Non-conservative direct-force prediction ($\nabla \times \mathbf{F} \neq 0$):** To avoid the $2\text{–}3\times$ memory and runtime overhead of backpropagating $-\nabla_{\mathbf{r}} E$, several architectures (`Orb`, `ForceNet`, and direct-force heads of `EquiformerV2`, `eSEN`, and `UMA`) output force vectors directly. Because $\nabla \times \mathbf{F} \neq 0$, closed configurational loops perform non-zero net work: NVE trajectories exhibit secular heating/energy drift; NVT thermostats continuously remove non-conservative work, violating the fluctuation–dissipation theorem and distorting canonical Boltzmann populations; and L-BFGS/BFGS geometry optimizers stall or fail line searches because forces contradict energy differences.
- **Broken $\text{SO}(3)$ rotational invariance/equivariance ("rotational jitter"):** Architectures that learn rotational symmetry approximately via data augmentation rather than strict equivariant tensor operations (`Orb` and unconstrained graph transformers) exhibit millielectronvolt-scale energy ripples and slight force misalignment under rigid 3D rotation—breaking angular momentum conservation in droplets/gas phase and preventing tight gradient convergence.
- **Hard neighbor-list (`max_neighbors`) and radial-cutoff discontinuities:** Many GNN implementations cap edges per atom at `max_neighbors` ($k$). In dense liquids, crystals, or crowded pockets where $>k$ atoms lie inside $r_c$, distance-rank swapping abruptly drops and adds edges where radial basis functions are still non-zero, injecting $C^0$ jumps into $E$ and $\mathbf{F}$. Similarly, envelope functions lacking $C^2$ continuity at $r_c$ create jumps in forces or Hessians whenever atoms cross the cutoff sphere.
- **Low-precision (`float32`/`tf32`/`bf16`) optimization floors and GPU scatter non-determinism *(partially reported; HMC/reweighting impact suspected)*:** Evaluating deep MPNNs in 32-bit or tensor-core mixed precision introduces $\sim 10^{-4}\text{ eV}$ accumulation noise and non-deterministic parallel atomic-add rounding, causing tight geometry/TS optimizations (`fmax < 1e-4` eV/Å) to chatter indefinitely and potentially violating exact detailed balance in Metropolized Hybrid Monte Carlo (HMC) or multi-state free energy reweighting.

**Evidence that would demonstrate it:**
- NVE total-energy drift slopes, closed-loop path integrals $\oint \mathbf{F}\cdot d\mathbf{r}$, and NVT kinetic-vs.-configurational temperature discrepancy tests comparing conservative ($-\nabla E$) vs. direct-force heads of the same backbone.
- Rigid Euler-angle rotation sweeps measuring energy variance and net torque $\sum_i \mathbf{r}_i \times \mathbf{F}_i$.
- Tight L-BFGS convergence-rate benchmarks (`fmax` down to $10^{-5}\text{ eV/Å}$) across `max_neighbors` settings and `float32` vs. `float64` precision.

**Literature status (reported vs. suspected):**
- Non-conservative direct-force NVE drift, canonical-ensemble thermostat corruption, and L-BFGS line-search stalls; rotational jitter in non-equivariant models; `max_neighbors` truncation jumps; and `float32` tight-optimization stalls are **reported in the literature** (several demonstrated first in inorganic/universal benchmarks via general mathematical mechanisms that equally hit organic molecules and liquids).
- Detailed-balance corruption in Metropolized HMC and multi-state FEP reweighting specifically caused by GPU `tf32`/`bf16` scatter non-determinism is **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `"non-conservative forces" machine learning potential MD`, `direct force prediction vs conservative gradient MLIP`, `rotational equivariance data augmentation energy drift`, `max_neighbors discontinuity GNN interatomic potential`, `float32 float64 geometry optimization convergence MLIP`
- *Models:* `Orb`, `Orb-v2`, `Orb-v3`, `eSEN`, `UMA`, `EquiformerV2`, `GemNet-OC`, `ForceNet`, `MACE-MP-0`, `MACE-OFF23`, `MatterSim`, `SevenNet`
- *Benchmarks & datasets:* `Matbench Discovery` (general architectural conservation/smoothness findings), `OMol25`, `MD17`, `Wiggle150`, `S66x8`

## Hessians, Vibrational Spectra, and Thermochemical Entropies

**Failure modes and mechanisms:**
- **Untrained second-derivative curvature softening and amplification noise:** Nearly all foundation models train solely on $E$ and $\mathbf{F} = -\nabla E$, leaving the Hessian $\mathbf{H} = \nabla^2 E$ unconstrained. Smooth neural interpolation systematically underpredicts local curvature ("universal PES softening," shifting vibrational modes to lower wavenumbers), while minor high-frequency interpolation ripples get differentiated twice into large second-derivative errors.
- **Spurious soft imaginary frequencies breaking RRHO entropies and TS optimizers:** Cutoff boundary kinks, rotational non-invariance, or flat torsional PES ripples generate spurious imaginary modes ($5i\text{–}80i\text{ cm}^{-1}$) even after geometry relaxation. Standard rigid-rotor harmonic-oscillator (RRHO) free-energy formulas discard or choke on imaginary/near-zero modes, injecting 1–3 kcal/mol noise into $T\Delta S$ and $\Delta G$, while eigenvector-following TS algorithms (`Sella`, `Berny`, P-RFO) track the wrong negative curvature mode.
- **Asymmetric Jacobians from direct-force architectures:** Differentiating a non-conservative force head yields a non-symmetric force-constant matrix ($\partial F_{i\alpha}/\partial r_{j\beta} \neq \partial F_{j\beta}/\partial r_{i\alpha}$) with potentially complex eigenvalues, invalidating harmonic normal-mode analysis unless artificially symmetrized.
- **Missing charge-flux and polarizability derivatives for IR/Raman intensities:** Pure PES models predict no molecular dipole $\boldsymbol{\mu}(\mathbf{r})$ or polarizability tensor $\boldsymbol{\alpha}(\mathbf{r})$; computing IR spectra by combining NNP trajectories with fixed partial charges ($\sum_i q_i \mathbf{r}_i$) omits geometry-dependent intramolecular charge flux ($\sum_i \mathbf{r}_i \partial q_i/\partial \mathbf{r}_j$), severely mispredicting $\text{C=O}$, $\text{O–H}$, and $\text{N–H}$ stretching intensities.
- **Deuterated-drug kinetic isotope effect (KIE) corruption *(suspected)*:** Medicinal chemistry uses selective deuteration to slow cytochrome P450 oxidative metabolism ("deuterium switching"). Primary $k_{\text{H}}/k_{\text{D}}$ KIEs depend exponentially on zero-point vibrational energy (ZPVE) differences between $\text{C–H}$ and $\text{C–D}$ stretches/bends at reactant minima and H-abstraction transition states, where $30\text{–}100\text{ cm}^{-1}$ NNP harmonic/anharmonic frequency biases produce large relative KIE errors.

**Evidence that would demonstrate it:**
- Analytical autograd Hessian MAE, harmonic vibrational frequency RMSDs, ZPVE errors, and RRHO entropy errors benchmarked against analytical DFT Hessians on organic molecules and transition states.
- Counts of residual imaginary frequencies at converged minima and TS optimization success rates using exact NNP Hessians vs. DFT Hessians.
- Gas- and liquid-phase IR/Raman lineshape and intensity comparisons, plus $k_{\text{H}}/k_{\text{D}}$ KIE benchmarks on benzylic/alkyl C–H hydroxylation reactions.

**Literature status (reported vs. suspected):**
- Systematic PES/phonon curvature softening, noisy untrained Hessians, Hessian fine-tuning needs, spurious imaginary frequencies corrupting TS searches and RRHO thermochemistry, asymmetric Jacobians in direct-force models, and missing charge-flux IR intensity errors are **reported in the literature**.
- Quantitative failure on deuterium-switching metabolic KIEs ($k_{\text{H}}/k_{\text{D}}$) for deuterated drug candidates is **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `Hessian accuracy machine learning interatomic potential`, `vibrational frequency ZPVE entropy NNP`, `"phonon softening" universal machine learning potential`, `spurious imaginary frequencies transition state Sella MLIP`, `infrared spectrum dipole charge flux neural network potential`, `kinetic isotope effect MLIP`
- *Models:* `MACE-OFF23`, `MACE-MP-0`, `AIMNet2`, `ANI-2x`, `UMA`, `eSEN`, `Orb`, `MatterSim`, `SchNet`, `FieldSchNet`, `SpookyNet`
- *Benchmarks & datasets:* `QM9` (thermochemistry/frequencies), `Hessian` subsets of `Transition1x` / `RGD1`, `NablaDFT`, `OMol25`, `SPICE2`, `Sella` TS benchmark

## Organic Molecular Crystals, Polymorphs, and Pharmaceutical Salts

**Failure modes and mechanisms:**
- **Sub-kcal/mol polymorph mis-ranking from pairwise dispersion and truncated lattice sums:** Over 90% of organic polymorph pairs differ in lattice energy by $<0.5\text{–}1.0\text{ kcal/mol}$ per molecule. Finite-cutoff NNPs and pairwise D3/D4 corrections miss collective many-body dispersion (MBD) electrodynamic screening inside dense molecular crystals as well as long-range Ewald multipole lattice sums, scrambling stability rankings across polymorphs of aspirin, paracetamol, oxalic acid, and ice.
- **Conformational polymorph "delusion" (intramolecular vs. packing cancellation failure):** Flexible pharmaceutical polymorphs (epitomized by ROY and flexible drug candidates in crystal structure prediction blind tests) trade $1\text{–}4\text{ kcal/mol}$ of intramolecular torsional penalty for tighter crystal packing. Inherited DFT delocalization bias combined with NNP torsional errors over-stabilizes planar conjugated conformers relative to twisted polymorphs, inverting relative polymorph stabilities.
- **Systematic unit-cell volume drift under variable-cell relaxation:** Gas-phase-trained molecular potentials (`MACE-OFF`, `ANI-2x`, `AIMNet2`, `OMol25` models) have never seen periodic stress tensors under compression/expansion, while GGA-trained crystal potentials (`MACE-MP-0`, `Orb`, `MatterSim`) inherit PBE-D3 overbinding or softening—causing full cell relaxations to shrink or swell organic unit-cell volumes by 3–12% and distort intermolecular hydrogen-bond lengths.
- **Pharmaceutical salt, cocrystal, and proton-transfer failures:** More than half of marketed oral small-molecule drugs are crystalline salts ($\text{HCl}$, mesylate, tosylate, maleate, $\text{Na}^+$, $\text{Ca}^{2+}$) or cocrystals. Models lacking periodic ionic electrostatics, counterion elements, or accurate condensed-phase acid–base energetics misplace protons along $\text{N}^+\text{–H}\cdots\text{O}^-$ hydrogen bonds (blurring the salt–cocrystal continuum) and fail on ionic lattice energies.
- **Channel-hydrate dehydration phase boundaries and amorphous solid dispersion ($T_g$) biases *(suspected)*:** Predicting critical water activity for non-stoichiometric pharmaceutical channel hydrates or drug–polymer miscibility and glass-transition temperatures ($T_g$) in amorphous solid dispersions (e.g., drug formulated in PVPVA or HPMC-AS) requires balanced chemical potentials simultaneously across gas-phase vapor, crystalline channels, and entangled glassy polymers—a cross-phase regime where foundation NNPs likely exhibit large systematic offsets.

**Evidence that would demonstrate it:**
- 0 K lattice energies, equilibrium unit-cell volumes, and quasi-harmonic room-temperature free-energy rankings on X23, DMC-ICE13, ROY polymorphs, and CCDC Crystal Structure Prediction (CSP) Blind Test targets (including salts, hydrates, and flexible drug-like targets).
- Neutron/X-ray diffraction proton-position relaxation tests across the pharmaceutical salt–cocrystal $\Delta\text{p}K_a$ boundary.
- Grand-canonical hydrate water-sorption isotherms and simulated cooling-rate $T_g$ determinations for amorphous drug–excipient blends.

**Literature status (reported vs. suspected):**
- Sub-kcal/mol polymorph ranking errors, pairwise D3 vs. MBD failures, conformational polymorph mis-ranking (ROY and CSP blind tests), unit-cell volume errors in variable-cell relaxation, and multicomponent ionic crystal difficulties are **reported in the literature**.
- Systematic failure on pharmaceutical channel-hydrate critical water-activity boundaries and amorphous solid dispersion miscibility/$T_g$ predictions is **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `organic molecular crystal polymorph machine learning potential`, `crystal structure prediction CSP blind test MLIP`, `X23 lattice energy MACE-OFF MACE-MP`, `ROY conformational polymorphs dispersion`, `salt cocrystal proton transfer neural network potential`
- *Models:* `MACE-OFF23`, `MACE-OFF24`, `MACE-MP-0`, `AIMNet2`, `ANI-2x`, `SO3LR`, `MatterSim`, `Orb`, `UMA`, `eSEN`, `DPA-2`, `Grace`
- *Benchmarks & datasets:* `X23`, `X23b`, `DMC-ICE13`, `ROY` polymorphs, `CCDC CSP Blind Test` (`Sixth Blind Test`, `Seventh Blind Test`), `CSPBench`, `OMC25` (Organic Molecular Crystals), `OCelot`

## Inherited Quantum-Chemistry Errors and Multi-Fidelity Data Flaws

**Failure modes and mechanisms:**
- **Inherited DFT delocalization (self-interaction) error:** An NNP cannot transcend the systematic physics errors of its training functional (`PBE` in `MACE-MP`/`MatterSim`/`Orb`; `ωB97X-D`/`B97-3c`/`ωB97M-D3BJ`/`ωB97M-V` in `ANI-2x`/`AIMNet2`/`MACE-OFF`/`OMol25`). GGA and even global/range-separated hybrids retain residual self-interaction error that over-stabilizes delocalized $\pi$-systems, underestimates pericyclic and proton-transfer barriers, and promotes spurious fractional charge transfer across hydrogen bonds and ion pairs.
- **Small-basis-set anion and hypervalent geometry errors (missing diffuse/polarization functions):** Datasets computed with compact basis sets lacking diffuse functions—most notably `6-31G*` in `ANI-1x` and `ANI-2x`—poorly bind excess electron density on carboxylates, alkoxides, and halides, introduce severe intramolecular and intermolecular basis-set superposition error (BSSE), and distort hypervalent $\text{S(IV)/S(VI)}$ and $\text{P(V)}$ bond lengths and angles due to inadequate $d/f$ polarization functions.
- **Oxidation-state blindness in DFT-D3 training labels:** Models trained on `DFT-D3(BJ)` inherit D3's purely coordination-number-based $C_6$ dispersion coefficients, which ignore atomic charge and oxidation state—assigning unphysically large neutral-atom-like dispersion attraction to bare metal cations ($\text{Na}^+, \text{Mg}^{2+}, \text{Zn}^{2+}$) and mis-scaled polarizabilities to organic anions (partially remedied only in `D4` or non-local `VV10`).
- **DFT integration grid noise and wrong-state SCF outliers in $10^8$-scale datasets:** High-throughput DFT pipelines using meta-GGA functionals and non-local `VV10` correlation (`ωB97M-V`) on finite numerical integration grids exhibit subtle grid-orientation force noise along soft torsional/intermolecular modes; moreover, automated calculations on stretched bonds, radicals, and metal complexes occasionally converge onto excited or spin-contaminated SCF saddle solutions, injecting discontinuous label outliers into the training PES.
- **Multi-dataset / multi-fidelity stitching seams:** Combining sub-datasets computed with slightly different functionals, basis sets, relativistic pseudopotentials, or SCF convergence thresholds without explicit fidelity conditioning forces the NNP to learn compromise forces across dataset boundaries.

**Evidence that would demonstrate it:**
- Three-way error decompositions (`NNP vs. training DFT`, `training DFT vs. CCSD(T)/CBS or DMC`, and `NNP vs. CCSD(T)/CBS`) across thermochemical, barrier, anion, and non-covalent benchmarks, alongside transfer-learning gains from coupled-cluster fine-tuning (such as `ANI-1x` vs. `ANI-1ccx` or `AIMNet2-B973c` vs. `AIMNet2-wb97m`).
- Rigid-rotation scans of raw reference DFT forces testing numerical grid anisotropy, and dataset outlier audits identifying unconverged or wrong-root SCF points.

**Literature status (reported vs. suspected):**
- Inherited DFT delocalization errors, `6-31G*` anion/sulfonamide/BSSE pathologies, D3 cation polarizability errors, SCF outlier contamination in massive high-throughput datasets, and multi-fidelity stitching issues are **reported in the literature**; subtle `VV10` numerical grid-anisotropy imprinting as a limiting noise floor in sub-meV/Å equivariant models trained on `OMol25`-scale datasets is **partially reported and suspected** to limit ultra-tight harmonic/torsional precision.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `delocalization error machine learning potential DFT`, `basis set incompleteness 6-31G* ANI anion sulfonamide`, `D3 dispersion cation polarizability artifact`, `SCF convergence outliers MLIP dataset cleaning`, `multi-fidelity transfer learning CCSD(T) neural network potential`, `DFT grid noise MLFF`
- *Models:* `ANI-1x`, `ANI-2x`, `ANI-1ccx`, `AIMNet2`, `MACE-OFF23`, `MACE-MP-0`, `UMA`, `eSEN`, `MatterSim`, `Orb`, `DPA-2`
- *Benchmarks & datasets:* `GMTKN55` (`SIE4x4`, `AHB21`, `IL16`, `G21EA`), `OMol25`, `SPICE`, `SPICE2`, `MPtrj`, `Alexandria`, `QCML`, `NablaDFT`

## Out-of-Distribution Medicinal Chemistry and Catastrophic Forgetting

**Failure modes and mechanisms:**
- **Underrepresented modern medchem elements and bioisosteres:** Contemporary drug discovery relies heavily on covalent boron warheads (boronic acids, oxaboroles forming tetrahedral $\text{R–B(OH)}_3^-$ adducts), silicon switches, selenium, pentafluorosulfanyl ($-\text{SF}_5$), sulfoximines, sulfondiimines, strained cage bioisosteres (bicyclo[1.1.1]pentanes, cubanes, spiro-oxetanes), and $\text{Pt/Ru/Au}$ metallodrugs. Earlier models omit $\text{B, Si, P, Br, I}$, or metals outright (`ANI-1x/2x`, `MACE-OFF23` omits $\text{B, Si}$, metals), and even broad-periodic-table models suffer high errors in poorly sampled valence states like anionic tetrahedral boronates or hypervalent $-\text{SF}_5$.
- **Catastrophic forgetting during bespoke ligand fine-tuning:** When medicinal chemists fine-tune a foundation model on $500\text{–}2{,}000$ DFT structures of a proprietary lead series using naive gradient descent, shared message-passing weights shift to fit the series and overwrite general chemical representations—degrading water–water, ion–water, or protein-sidechain interaction accuracy by several kcal/mol unless replay buffers, elastic weight consolidation, or parameter-efficient multi-head/LoRA adapters are employed.
- **Overconfident ensemble uncertainty quantification (UQ) on OOD scaffolds:** Active learning and virtual screening pipelines routinely use committee disagreement (ensemble force/energy standard deviation) or latent-space distance to flag out-of-distribution structures. Because committee members share identical architectural cutoffs, symmetry biases, and training data blind spots, they frequently agree with high confidence on severely wrong energies for unseen functional groups, novel charge states, or long-range interactions.
- **Ternary-complex interface biases in PROTACs and molecular glues *(suspected)*:** Targeted protein degraders induce neo-protein–protein interfaces bridged by large heterobifunctional ligands featuring partially desolvated polar linkers, trapped interfacial waters, and high intramolecular strain—a crowded multicomponent chemical environment underrepresented in monomer/dimer training corpora.

**Evidence that would demonstrate it:**
- Stratified zero-shot force, geometry, and conformer energy benchmarks partitioned specifically by exotic medchem chemotypes (boronic acids/boronates, $-\text{SF}_5$, sulfoximines, BCPs, cubanes, phosphorothioates).
- Pre- vs. post-fine-tuning regression suites measuring retention of bulk water density, S66x8 dimer curves, and general SPICE test accuracy with and without co-training replay.
- UQ calibration plots (reliability diagrams, Spearman rank correlation between ensemble variance and true DFT error, false-confident outlier rates) across strict scaffold-split and charge-split OOD sets.

**Literature status (reported vs. suspected):**
- Missing/high-error performance on exotic medchem elements and strained/hypervalent motifs, catastrophic forgetting during naive foundation-model fine-tuning, and poorly calibrated overconfident ensemble UQ on OOD chemistry are **reported in the literature**.
- Specific breakdown on anionic tetrahedral boronate covalent-warhead adducts and PROTAC ternary-complex cooperativity energetics in `OMol25`-era foundation models is **suspected**.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `catastrophic forgetting fine-tuning foundation MLIP`, `replay buffer LoRA machine learning interatomic potential`, `uncertainty quantification calibration ensemble neural network potential OOD`, `bioisostere boronic acid sulfoximine SF5 MLIP`, `chemical space coverage medicinal chemistry potential`
- *Models:* `MACE-OFF23`, `MACE-OFF24`, `MACE-MP-0`, `AIMNet2`, `ANI-2x`, `SO3LR`, `UMA`, `eSEN`, `DPA-2`, `MatterSim`, `SevenNet`
- *Benchmarks & datasets:* `OMol25`, `SPICE2`, `QMugs`, `ChEMBL` / `DrugBank` exotic-motif subsets, `BespokeFit` industrial torsion sets

## Benchmarking Illusions, Data Leakage, and Extreme-Value Artifacts

**Failure modes and mechanisms:**
- **Disconnect between IID validation MAE and downstream chemical observables:** Standard ML papers highlight aggregate energy/force MAE on random holdout splits sampled from the same trajectories or molecular graphs as the training set. Because near-equilibrium thermal vibrations dominate sample counts, a model can achieve $<0.5\text{ kcal/mol}$ energy MAE and $<10\text{ meV/Å}$ force MAE while failing qualitatively on conformer rank ordering, torsional barriers, bulk liquid density, reaction selectivity, or nanosecond MD survival.
- **Training-to-benchmark data leakage in $10^8$-scale foundation datasets:** Massive foundation training sets (`OMol25`, `SPICE2`, `QMugs`, `QCML`, `ANI-2x`) ingest millions of structures sourced from PubChem, ChEMBL, ZINC, PDB ligands, and older quantum-chemistry databases—directly overlapping exact molecules, stereoisomers, or close structural analogs inside community benchmarks (`GMTKN55`, `TorsionNet500`, `FreeSolv`, `Tautobase`, `S66x8`, `X23` monomers). Apparent "zero-shot generalization" frequently measures memorization/interpolation rather than transferability to novel proprietary drug scaffolds.
- **Confounding NNP approximation error with QM reference error:** Benchmarking an NNP solely against its own training DFT hides intrinsic functional errors of $2\text{–}5\text{ kcal/mol}$ relative to experiment or $\text{CCSD(T)/CBS}$; conversely, benchmarking a DFT-trained NNP directly against $\text{CCSD(T)}$ or experimental $\Delta G_{\text{bind}}$ without computing the reference DFT on the same structures misattributes electronic-structure error (or classical protein-sampling error) to the neural network architecture.
- **Extreme-value selection bias ("Optimizer's Winner's Curse") in virtual screening *(partially reported in inorganic crystal discovery; strongly suspected in medchem conformer, pose, and organic CSP screening)*:** Even if an NNP exhibits zero mean bias and a respectable $0.5\text{ kcal/mol}$ Gaussian RMSE on single structures, generating and minimizing $10^4\text{–}10^5$ conformers, docked poses, or crystal packings and sorting by lowest predicted energy systematically selects outliers from the $-3\sigma$ to $-4\sigma$ negative error tail ($1.5\text{–}2.5\text{ kcal/mol}$ artificial over-stabilization)—enriching unphysical artifacts at rank #1.

**Evidence that would demonstrate it:**
- Meta-benchmark correlation matrices plotting random-split force/energy MAE against downstream task performance (MD survival time, FreeSolv RMSE, TorsionNet barrier MAE, X23 polymorph ranking).
- Exact InChIKey and Morgan-fingerprint Tanimoto similarity audits quantifying overlap between `OMol25`/`SPICE2`/`QMugs` training sets and downstream chemical benchmarks, comparing leaked vs. strictly deduplicated scaffold splits.
- Top-$k$ re-evaluation studies in large-scale conformer generation, ligand pose rescoring, and organic CSP where the top 50 NNP-ranked minima are recomputed with reference DFT to measure false-positive "winner's curse" error inflation relative to random conformers.

**Literature status (reported vs. suspected):**
- Poor correlation between static IID force/energy MAE and MD stability or macroscopic properties, reference-DFT vs. coupled-cluster confounding, and training-set overlap/leakage concerns in foundation models are **reported in the literature**.
- Severe extreme-value "winner's curse" false-positive enrichment specifically degrading large-scale pharmaceutical conformer ranking, covalent/non-covalent pose rescoring, and organic polymorph top-$k$ filtering is **partially reported in inorganic structure discovery and strongly suspected** in medicinal chemistry virtual screening.

**Search phrases, models, benchmarks, and datasets:**
- *Search phrases:* `"force MAE" not enough machine learning potential benchmark`, `data leakage foundation model interatomic potential benchmark`, `scaffold split out-of-distribution MLIP evaluation`, `winner's curse energy ranking structure prediction MLIP`, `NNP error vs DFT error CCSD(T) benchmark`
- *Models:* `UMA`, `eSEN`, `MACE-OFF23`, `MACE-OFF24`, `MACE-MP-0`, `AIMNet2`, `SO3LR`, `Orb`, `MatterSim`, `ANI-2x`
- *Benchmarks & datasets:* `OMol25`, `SPICE2`, `QMugs`, `QCML`, `GMTKN55`, `TorsionNet500`, `Matbench Discovery`, `Tartarus`, `Polaris` benchmarks

```json
[
  {
    "slug": "charge-ions-and-tautomers",
    "name": "Charge States, Ions, Tautomers, and Electronic States",
    "failure_modes": [
      "Purely geometric models lack total charge and spin inputs, conflating ions, radicals, and redox or spin states with identical nuclear coordinates.",
      "Global charge conditioning and neural charge equilibration break size extensivity in large boxes or leak fractional charge across solvent and dissociated fragments.",
      "Force-dominated training fails to anchor relative energy offsets between distinct bonding topologies, corrupting tautomer ratios, zwitterions, and pKa predictions.",
      "Scalar spin conditioning and single-reference labels fail on open-shell cofactors and multi-configurational metalloprotein active sites (Zn2+, Mg2+, heme Fe).",
      "Suspected: global charge redistribution in complex multi-ion formulations misallocates partial electron density onto narrow-gap conjugated drug heterocycles."
    ],
    "search_terms": [
      "\"total charge\" neural network potential failure",
      "\"charge equilibration\" delocalization MLIP",
      "\"size extensivity\" charge conditioning interatomic potential",
      "tautomer ranking machine learning potential",
      "protonation state pKa NNP",
      "spin state transition metal MLIP",
      "AIMNet2",
      "MACE-OFF23",
      "MACE-OFF24",
      "ANI-2x",
      "SpookyNet",
      "SO3LR",
      "Nutmeg",
      "UMA",
      "eSEN",
      "FeNNix-Bio1",
      "4G-HDNNP",
      "Orb",
      "MACE-MP-0",
      "OMol25",
      "SPICE",
      "SPICE2",
      "Tautobase",
      "SAMPL6",
      "SAMPL7",
      "SAMPL8",
      "GMTKN55",
      "G21IP",
      "G21EA",
      "PA26",
      "TAUT15",
      "QMugs"
    ]
  },
  {
    "slug": "conformers-torsions-and-geometries",
    "name": "Conformer Ranking, Torsional Profiles, and Functional-Group Geometries",
    "failure_modes": [
      "Sparse saddle-point sampling and inherited delocalization bias distort conjugated biaryl and amide torsional barriers and corrupt bespoke MM dihedral fits.",
      "Insufficient angular resolution or small-basis training data flattens pyramidal sulfonamide and aniline nitrogens and distorts hypervalent S/P geometries.",
      "Isotropic atom-centered monopoles miss electropositive halogen and chalcogen sigma-holes, collapsing linear C-X...O/N interactions.",
      "Small per-rotor and intramolecular dispersion biases accumulate in macrocycles, peptides, and PROTACs to over-stabilize collapsed conformations.",
      "Evaluating NNP single-point energies on unrelaxed MM or mismatched-DFT geometries injects multi-kcal/mol stiff bond-stretching strain noise.",
      "Suspected: hindered heterobiaryl atropisomer racemization barriers and chiral P(V)/S(VI) prodrug stereoelectronic preferences suffer systematic errors."
    ],
    "search_terms": [
      "torsion scan benchmark neural network potential",
      "bespoke force field dihedral MLIP",
      "conformer ranking macrocycle machine learning potential",
      "sulfonamide geometry ANI AIMNet MACE",
      "halogen bond sigma hole interatomic potential",
      "atropisomer barrier NNP",
      "MACE-OFF23",
      "MACE-OFF24",
      "AIMNet2",
      "ANI-2x",
      "ANI-1ccx",
      "Nutmeg",
      "SO3LR",
      "UMA",
      "eSEN",
      "Egret",
      "Espaloma",
      "ViSNet",
      "TensorNet",
      "TorsionNet500",
      "OpenFF TorsionDrive",
      "MPCONF196",
      "LP-Conformer",
      "GenBench3D",
      "ROT34",
      "Wiggle150",
      "S66x8",
      "X40",
      "GMTKN55",
      "ICONF",
      "ACONF",
      "MCONF",
      "PCONF21",
      "QMugs",
      "SPICE2",
      "OMol25"
    ]
  },
  {
    "slug": "long-range-electrostatics-and-dispersion",
    "name": "Long-Range Electrostatics, Polarization, and Dispersion Cutoffs",
    "failure_modes": [
      "Finite radial cutoffs sever interactions across vacuum or pocket gaps wider than rc, while message-passing oversquashing attenuates long-range electrostatics.",
      "Hybrid long-range heads either miss bulk dielectric screening with static local charges or over-polarize biomolecules like conductors under global QEq.",
      "Pairwise additive D3/D4 dispersion tails omit many-body dispersion screening, systematically overbinding large supramolecular and protein-ligand complexes.",
      "Suspected: short-to-long-range damping overlap at 4.5-7 A introduces subtle double-counting force ripples that skew ion-pair and bridging-water equilibria."
    ],
    "search_terms": [
      "long-range electrostatics machine learning interatomic potential",
      "oversquashing message passing potential cutoff",
      "many-body dispersion supramolecular MLIP",
      "latent Ewald summation neural network potential",
      "ion pair PMF machine learning force field",
      "SO3LR",
      "AIMNet2",
      "Nutmeg",
      "SpookyNet",
      "FeNNix-Bio1",
      "MACE-OFF23",
      "Allegro",
      "NequIP",
      "UMA",
      "eSEN",
      "LES",
      "LODE",
      "S30L",
      "L7",
      "PLA15",
      "DES370K",
      "DES5M",
      "BFDB",
      "SSI",
      "S66x8",
      "IONPI19",
      "OMol25",
      "SPICE2"
    ]
  },
  {
    "slug": "hybrid-nnp-mm-and-free-energies",
    "name": "Hybrid NNP/MM Coupling and Alchemical Free Energy Calculations",
    "failure_modes": [
      "Mechanical-embedding NNP/MM evaluates the ligand in vacuum, leaving internal conformer and tautomer energetics blind to protein-pocket electric fields.",
      "Electrostatic-embedding schemes suffer runaway over-polarization and force spikes when bare MM point charges approach close H-bonding distances without Pauli repulsion.",
      "General-purpose NNPs lack link-atom boundary treatments, preventing clean covalent-bond cuts for covalent inhibitors or enzyme-substrate ML/MM.",
      "End-state MM-to-NNP/MM free energy perturbation (bookending) suffers severe phase-space overlap collapse from tiny bond, angle, and rotamer mismatches.",
      "Many-body message passing cannot be cleanly scaled with pairwise soft-core alchemical lambda schedules without bespoke architectural modifications.",
      "Suspected: short non-equilibrium MM-to-mechanical-ML/MM switching creates hidden bimodal H-bond work hysteresis in polar binding pockets."
    ],
    "search_terms": [
      "\"ML/MM\" binding free energy mechanical embedding",
      "electrostatic embedding neural network potential polarization",
      "\"bookending\" MM to MLIP phase space overlap",
      "alchemical free energy perturbation machine learning potential",
      "link atom QM/MM ML/MM covalent inhibitor",
      "ANI-2x",
      "MACE-OFF23",
      "MACE-OFF24",
      "AIMNet2",
      "Nutmeg",
      "FeNNix-Bio1",
      "TorchMD-Net",
      "OpenMM-ML",
      "UMA",
      "eSEN",
      "PhysNet",
      "Schrodinger JACS RBFE benchmark",
      "OpenFreeEnergy",
      "OpenFE",
      "Tyk2",
      "MCL1",
      "CDK2",
      "BACE",
      "Thrombin",
      "PTP1B",
      "PLBench",
      "SAMPL"
    ]
  },
  {
    "slug": "solvents-and-condensed-liquids",
    "name": "Solvents, Solutions, and Condensed-Phase Liquid Thermodynamics",
    "failure_modes": [
      "Cluster-trained models lack periodic stress supervision, producing kilobar internal pressure biases and 5-20% bulk density errors in NPT water and organic solvents.",
      "Training on high-surface-area vacuum droplets misrepresents bulk periodic dielectric screening, H-bond cooperativity, and concentrated electrolyte atmospheres.",
      "Truncated dispersion tails and solute polarization errors yield multi-kcal/mol errors in hydration free energies and logP/logD partition coefficients.",
      "Placing models trained on implicit continuum-solvation DFT into explicit water boxes double-counts dielectric stabilization.",
      "Suspected: unbalanced hetero-molecular interactions in binary pharmaceutical media (water/DMSO, water/MeCN) cause artificial cosolvent demixing and preferential solvation."
    ],
    "search_terms": [
      "liquid water density machine learning potential NPT",
      "organic solvent benchmark neural network potential",
      "hydration free energy FreeSolv MLIP",
      "virial stress molecular foundation model periodic",
      "electrolyte solution machine learning force field",
      "MACE-OFF23",
      "MACE-OFF24",
      "MACE-MP-0",
      "AIMNet2",
      "SO3LR",
      "ANI-2x",
      "UMA",
      "eSEN",
      "MatterSim",
      "Orb",
      "FeNNix-Bio1",
      "DPA-2",
      "FreeSolv",
      "MNSol",
      "CompSol",
      "LiquidBench",
      "ThermoML",
      "SPICE",
      "SPICE2",
      "OMol25",
      "AquaMLB"
    ]
  },
  {
    "slug": "reactions-and-transition-states",
    "name": "Chemical Reactions, Transition States, and Covalent Warhead Reactivity",
    "failure_modes": [
      "Equilibrium sampling bias and L2 regression smoothing cause multi-kcal/mol activation barrier errors in non-specialized foundation potentials.",
      "Homolytic bond cleavage crosses closed-to-open-shell regimes and Coulson-Fischer cusps where spin-blind or single-reference potentials fail.",
      "Basis oscillations across sparse reactive coordinates introduce spurious intermediate minima at transition states or shift early/late saddle-point geometries.",
      "Gas-phase neutral C,H,N,O reactive datasets fail to transfer to solvent-stabilized ionic SN2 paths and anionic Cys/Ser covalent-warhead additions.",
      "Suspected: sub-kcal/mol diastereomeric TS selectivity in asymmetric catalysis gets washed out, and photoswitchable drugs hit unphysical multi-reference seams."
    ],
    "search_terms": [
      "transition state search machine learning interatomic potential",
      "reaction barrier height benchmark NNP",
      "bond dissociation energy homolytic MLIP",
      "intrinsic reaction coordinate spurious minima neural network potential",
      "covalent inhibitor warhead ML/MM reaction",
      "AIMNet2",
      "AIMNet2-rxn",
      "MACE-OFF23",
      "ANI-1xnr",
      "UMA",
      "eSEN",
      "Orb",
      "EquiformerV2",
      "PaiNN",
      "NequIP",
      "Transition1x",
      "RGD1",
      "RDB7",
      "BH9",
      "GMTKN55",
      "BH76",
      "BHPERI",
      "BHDIV10",
      "PX13",
      "INV24",
      "BDE-db",
      "Green1x",
      "ReactBench",
      "OMol25"
    ]
  },
  {
    "slug": "md-stability-and-unintended-reactivity",
    "name": "Molecular Dynamics Stability, PES Holes, and Unintended Reactivity",
    "failure_modes": [
      "Models without explicit ZBL or core repulsive priors extrapolate toward minus-infinity energy at close steric clashes, causing nuclear collapse.",
      "Rare high-dimensional PES holes cause catastrophic trajectory blow-ups after nanoseconds of MD even when validation force MAE is below 10 meV/A.",
      "Topology-free potentials undergo unwanted proton transfers, tautomerizations, or bond cleavages during intended non-reactive biomolecular MD.",
      "Suspected: softened inversion barriers and absent improper restraints allow silent sp3 racemization or E/Z isomerization during metadynamics and REST2.",
      "High per-step inference cost restricts trajectories to nanoseconds, trading classical force-field bias for severe slow-mode sampling variance."
    ],
    "search_terms": [
      "\"molecular dynamics stability\" machine learning potential",
      "\"holes\" potential energy surface MLIP crash",
      "ZBL short-range repulsion neural network potential",
      "time to failure MD benchmark force MAE",
      "unintended proton transfer MLFF",
      "MACE-OFF23",
      "MACE-MP-0",
      "ANI-2x",
      "AIMNet2",
      "SO3LR",
      "Orb",
      "MatterSim",
      "UMA",
      "eSEN",
      "NequIP",
      "Allegro",
      "SchNet",
      "MD17",
      "rMD17",
      "MD22",
      "Benchmarking MLFFs for MD",
      "SPICE",
      "AQM",
      "Chignolin",
      "Alanine dipeptide"
    ]
  },
  {
    "slug": "conservation-symmetry-and-smoothness",
    "name": "Non-Conservative Forces, Broken Symmetries, and Smoothness Artifacts",
    "failure_modes": [
      "Direct force heads have non-zero curl, causing NVE heating, thermostat corruption of Boltzmann ensembles, and BFGS line-search stalls.",
      "Non-equivariant architectures trained with rotational augmentation exhibit rotational energy jitter, angular momentum drift, and optimizer chatter.",
      "Hard max_neighbors caps and non-C2 radial envelopes inject discontinuities into energies, forces, or Hessians during neighbor-list swaps.",
      "Float32/TF32/BF16 numerical noise stalls tight optimizations and is suspected of subtly breaking detailed balance in HMC and multi-state reweighting."
    ],
    "search_terms": [
      "\"non-conservative forces\" machine learning potential MD",
      "direct force prediction vs conservative gradient MLIP",
      "rotational equivariance data augmentation energy drift",
      "max_neighbors discontinuity GNN interatomic potential",
      "float32 float64 geometry optimization convergence MLIP",
      "Orb",
      "Orb-v2",
      "Orb-v3",
      "eSEN",
      "UMA",
      "EquiformerV2",
      "GemNet-OC",
      "ForceNet",
      "MACE-MP-0",
      "MACE-OFF23",
      "MatterSim",
      "SevenNet",
      "Matbench Discovery",
      "OMol25",
      "MD17",
      "Wiggle150",
      "S66x8"
    ]
  },
  {
    "slug": "hessians-vibrations-and-entropy",
    "name": "Hessians, Vibrational Spectra, and Thermochemical Entropies",
    "failure_modes": [
      "Lack of second-derivative supervision causes systematic curvature softening and noisy Hessians despite accurate first-derivative forces.",
      "Tiny PES ripples produce spurious soft imaginary modes that break RRHO vibrational entropies and misdirect eigenvector-following TS searches.",
      "Differentiating non-conservative direct force heads yields asymmetric force-constant matrices with invalid or complex normal modes.",
      "Energy-only models lack charge-flux dipole and polarizability derivatives, distorting IR and Raman intensities.",
      "Suspected: systematic C-H/C-D stretching and bending curvature biases corrupt quantitative metabolic kinetic isotope effects (kH/kD) in deuterated drugs."
    ],
    "search_terms": [
      "Hessian accuracy machine learning interatomic potential",
      "vibrational frequency ZPVE entropy NNP",
      "\"phonon softening\" universal machine learning potential",
      "spurious imaginary frequencies transition state Sella MLIP",
      "infrared spectrum dipole charge flux neural network potential",
      "kinetic isotope effect MLIP",
      "MACE-OFF23",
      "MACE-MP-0",
      "AIMNet2",
      "ANI-2x",
      "UMA",
      "eSEN",
      "Orb",
      "MatterSim",
      "SchNet",
      "FieldSchNet",
      "SpookyNet",
      "QM9",
      "Transition1x",
      "RGD1",
      "NablaDFT",
      "OMol25",
      "SPICE2",
      "Sella"
    ]
  },
  {
    "slug": "organic-crystals-and-polymorphs",
    "name": "Organic Molecular Crystals, Polymorphs, and Pharmaceutical Salts",
    "failure_modes": [
      "Pairwise D3/D4 dispersion and finite cutoffs miss many-body dispersion screening and periodic Ewald sums needed for sub-kcal/mol polymorph ranking.",
      "Inherited delocalization error and torsional biases scramble conformational polymorph stabilities (such as ROY) where intramolecular strain trades against packing.",
      "Absent periodic stress training in molecular models and GGA overbinding in materials models cause 3-12% unit-cell volume drift during cell relaxation.",
      "Inadequate periodic ionic electrostatics and proton-transfer accuracy misplace protons across pharmaceutical salt-vs.-cocrystal boundaries.",
      "Suspected: cross-phase chemical-potential offsets corrupt channel-hydrate dehydration water-activity boundaries and amorphous solid dispersion Tg predictions."
    ],
    "search_terms": [
      "organic molecular crystal polymorph machine learning potential",
      "crystal structure prediction CSP blind test MLIP",
      "X23 lattice energy MACE-OFF MACE-MP",
      "ROY conformational polymorphs dispersion",
      "salt cocrystal proton transfer neural network potential",
      "MACE-OFF23",
      "MACE-OFF24",
      "MACE-MP-0",
      "AIMNet2",
      "ANI-2x",
      "SO3LR",
      "MatterSim",
      "Orb",
      "UMA",
      "eSEN",
      "DPA-2",
      "Grace",
      "X23",
      "X23b",
      "DMC-ICE13",
      "ROY",
      "CCDC CSP Blind Test",
      "Sixth Blind Test",
      "Seventh Blind Test",
      "CSPBench",
      "OMC25",
      "OCelot"
    ]
  },
  {
    "slug": "inherited-qm-and-dataset-pathologies",
    "name": "Inherited Quantum-Chemistry Errors and Multi-Fidelity Data Flaws",
    "failure_modes": [
      "NNPs faithfully reproduce reference DFT self-interaction/delocalization errors, over-stabilizing conjugation, lowering barriers, and leaking charge.",
      "Small basis sets lacking diffuse functions (such as 6-31G* in ANI) poorly describe organic anions, introduce BSSE, and distort hypervalent S/P motifs.",
      "Models trained on DFT-D3 inherit oxidation-state-blind C6 coefficients that assign unphysical dispersion attraction to bare metal cations and anions.",
      "Massive high-throughput DFT datasets contain meta-GGA/VV10 integration-grid anisotropy noise (partially suspected floor) and excited/spin-contaminated SCF outliers.",
      "Stitching datasets with mismatched functionals, basis sets, or convergence settings without fidelity conditioning creates artificial PES seams."
    ],
    "search_terms": [
      "delocalization error machine learning potential DFT",
      "basis set incompleteness 6-31G* ANI anion sulfonamide",
      "D3 dispersion cation polarizability artifact",
      "SCF convergence outliers MLIP dataset cleaning",
      "multi-fidelity transfer learning CCSD(T) neural network potential",
      "DFT grid noise MLFF",
      "ANI-1x",
      "ANI-2x",
      "ANI-1ccx",
      "AIMNet2",
      "MACE-OFF23",
      "MACE-MP-0",
      "UMA",
      "eSEN",
      "MatterSim",
      "Orb",
      "DPA-2",
      "GMTKN55",
      "SIE4x4",
      "AHB21",
      "IL16",
      "G21EA",
      "OMol25",
      "SPICE",
      "SPICE2",
      "MPtrj",
      "Alexandria",
      "QCML",
      "NablaDFT"
    ]
  },
  {
    "slug": "ood-medchem-and-forgetting",
    "name": "Out-of-Distribution Medicinal Chemistry and Catastrophic Forgetting",
    "failure_modes": [
      "Exotic medicinal-chemistry elements and motifs (boronic acids, SF5, sulfoximines,Si/Se switches, BCPs, cubanes, metallodrugs) are absent or sparsely sampled.",
      "Naive fine-tuning on a proprietary ligand series causes catastrophic forgetting of solvent, ion, and protein interactions unless replay or adapters are used.",
      "Shared architectural biases cause ensemble committees to agree confidently on wrong predictions for out-of-distribution scaffolds and charge states.",
      "Suspected: tetrahedral anionic boronate warhead adducts and PROTAC ternary-complex interfaces suffer systematic zero-shot errors."
    ],
    "search_terms": [
      "catastrophic forgetting fine-tuning foundation MLIP",
      "replay buffer LoRA machine learning interatomic potential",
      "uncertainty quantification calibration ensemble neural network potential OOD",
      "bioisostere boronic acid sulfoximine SF5 MLIP",
      "chemical space coverage medicinal chemistry potential",
      "MACE-OFF23",
      "MACE-OFF24",
      "MACE-MP-0",
      "AIMNet2",
      "ANI-2x",
      "SO3LR",
      "UMA",
      "eSEN",
      "DPA-2",
      "MatterSim",
      "SevenNet",
      "OMol25",
      "SPICE2",
      "QMugs",
      "ChEMBL",
      "DrugBank",
      "BespokeFit"
    ]
  },
  {
    "slug": "benchmarking-illusions-and-leakage",
    "name": "Benchmarking Illusions, Data Leakage, and Extreme-Value Artifacts",
    "failure_modes": [
      "Low IID validation force and energy MAEs fail to predict downstream conformer ranking, barrier accuracy, bulk liquid properties, or nanosecond MD stability.",
      "Massive training sets (OMol25, SPICE2, QMugs) overlap molecules and scaffolds in standard benchmarks, inflating apparent zero-shot generalization.",
      "Evaluating against training DFT hides functional errors, while evaluating against CCSD(T)/experiment without DFT controls misattributes QM error to the NNP.",
      "Partially reported / suspected in medchem: minimizing across 10^4+ conformers, poses, or crystal packings triggers an extreme-value winner's curse that enriches false-positive outliers at rank #1."
    ],
    "search_terms": [
      "\"force MAE\" not enough machine learning potential benchmark",
      "data leakage foundation model interatomic potential benchmark",
      "scaffold split out-of-distribution MLIP evaluation",
      "winner's curse energy ranking structure prediction MLIP",
      "NNP error vs DFT error CCSD(T) benchmark",
      "UMA",
      "eSEN",
      "MACE-OFF23",
      "MACE-OFF24",
      "MACE-MP-0",
      "AIMNet2",
      "SO3LR",
      "Orb",
      "MatterSim",
      "ANI-2x",
      "OMol25",
      "SPICE2",
      "QMugs",
      "QCML",
      "GMTKN55",
      "TorsionNet500",
      "Matbench Discovery",
      "Tartarus",
      "Polaris"
    ]
  }
]
```
