# Gemini (gemini-4-carbon): search 1, Charge States, Ions, Tautomers, and Electronic States

*Gemini (gemini-4-carbon)'s literature search for area 1 of 13 of [its brainstorm](brainstorm.md), "Charge States, Ions, Tautomers, and Electronic States" (step 2 of 3). Model `gemini-4-carbon`, asked on 2026-12-05 with `prompts/search.txt`, effort `high`, web search allowed. It took 14 min 38 s (15290 input and 31318 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

We searched peer-reviewed journals, arXiv, ChemRxiv, ML conference proceedings (NeurIPS), foundation-model dataset and architecture papers, and technical benchmark reports using queries targeting net-charge and spin blindness, global charge embeddings, size extensivity and size consistency of charged fragments, charge equilibration (QEq) fractional charge delocalization, tautomer and protomer ranking (`Tautobase`, `TAUT15`, `SAMPL`), $\text{p}K_a$ and biochemical proton transfer, open-shell radicals, redox potentials, and transition-metal spin states across models from `ANI-1x/2x` through `AIMNet2`, `AIMNet2-NSE`, `MACE-OFF23/24`, `MACE-MP-0`, `MACE-OMol-0`, `MACE-POLAR-1`, `SO3LR`/`SO3LR Tauri`, `Orb`, `FeNNix-Bio1`, `AceFF`, `Egret-1`, `eSEN`, and `UMA`. Literature coverage of this area is **strong and rapidly maturing (especially in 2025–2026)**: total charge/spin blindness, QEq charge-delocalization collapse, tautomer and proton-transfer errors, and large ionization/spin-gap errors in `OMol25`-scale models are thoroughly quantified, and 2026 studies uncovered concrete new pathologies—most notably **"electron alchemy"** (spurious covalent bonding between like-charged anions under global charge conditioning) and **non-zero size-consistency residuals** for separated ions. Conversely, complex multi-ion charge competition in realistic drug formulations and metalloprotein spin-state energetics inside full protein pockets remain largely untested.

---

## Total Charge and Spin-State Blindness in Coordinate-Only and Neutral-Trained Models

- **A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer** — Tsz Wai Ko, Jonas A. Finkler, Stefan Goedecker, et al. (2021), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-020-20427-2` | arXiv: `2009.06484` | URL: https://doi.org/10.1038/s41467-020-20427-2
  - **Claim:** Established second- and third-generation local MLIPs depend strictly on local nuclear neighborhoods and therefore fail qualitatively when global total charge changes or long-range charge transfer occurs. As the abstract states: *"Most of the established methods, however, rely on local properties and are thus unable to take global changes in the electronic structure into account, which result from long-range charge transfer or different charge states."*
  - **Tested:** 2G-HDNNP, local-charge 3G-HDNNP, and 4G-HDNNP on doped/charged organic carbon chains ($\text{C}_{10}\text{H}_2$ vs. protonated $\text{C}_{10}\text{H}_3^+$), $\text{Ag}_3^{+/-}$ clusters, $\text{NaCl}$ clusters, and surfaces against DFT reference calculations.
  - **Relevance to us:** Gas-phase and cluster chemistry including conjugated organic chains and ions; foundational demonstration of why coordinate-only and strictly local-charge models fail on ionized organic species.
  - **Proposed fix:** Yes — introduces 4G-HDNNP, combining environment-dependent atomic electronegativities with global charge equilibration (QEq) to enforce total charge and redistribute partial charges before predicting atomic energies.
  - **Citation certainty:** checked.

- **Teaching a neural network to attach and detach electrons from molecules** — Roman Zubatyuk, Justin S. Smith, Benjamin T. Nebgen, et al. (2021), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-021-24904-0` | URL: https://doi.org/10.1038/s41467-021-24904-0
  - **Claim:** Standard molecular NNPs such as ANI-1x cannot model electron attachment/detachment, open-shell radical ions, or multiple charge/spin states due to coordinate-only architectural inputs. Quote: *"Most DNN potentials were parametrized for neutral molecules or closed-shell ions due to architectural limitations."*
  - **Tested:** ANI-style architectures vs. AIMNet-NSE on small- and medium-sized organic molecules across neutral, radical cation, and radical anion states against DFT reference energies, vertical/adiabatic ionization potentials (IPs), electron affinities (EAs), and spin charges.
  - **Relevance to us:** Gas-phase organic molecules, radical ions, and electrophilic aromatic substitution regioselectivity directly relevant to medicinal chemistry metabolism and reactivity.
  - **Proposed fix:** Yes — introduces Neural Spin Equilibration (`AIMNet-NSE`), iteratively equilibrating spin-resolved ($\alpha/\beta$) atomic charges under global charge and multiplicity constraints, achieving 2–3 kcal/mol energy errors and $\sim 0.01\,e$ spin-charge errors.
  - **Citation certainty:** checked.

- **SpookyNet: Learning force fields with electronic degrees of freedom and nonlocal effects** — Oliver T. Unke, Stefan Chmiela, Michael Gastegger, et al. (2021), *Nature Communications*.
  - **Identifiers:** DOI: `10.1038/s41467-021-27504-0` | arXiv: `2105.00304` | URL: https://doi.org/10.1038/s41467-021-27504-0
  - **Claim:** Conventional MLFFs suffer from exact input degeneracy whenever distinct electronic states (such as singlet vs. triplet carbenes or cations vs. anions) share nuclear coordinates, collapsing distinct potential energy surfaces onto a single compromised surface. Quote: *"However, current ML-FFs typically ignore electronic degrees of freedom, such as the total charge or spin state, and assume chemical locality, which is problematic when molecules have inconsistent electronic states, or when nonlocal effects play a significant role."*
  - **Tested:** Local GNN baselines vs. SpookyNet on singlet/triplet carbenes ($\text{CH}_2$), charged clusters ($\text{Ag}_3^+/\text{Ag}_3^-$), ionized organic molecules, and conjugated nonlocal spin/charge transfer benchmarks against QM references.
  - **Relevance to us:** Gas-phase organic molecules, carbenes, ions, and conjugated systems.
  - **Proposed fix:** Yes — embeds total charge and spin multiplicity into nuclear features alongside nonlocal self-attention and explicit electrostatic/dispersion energy terms.
  - **Citation certainty:** checked.

- **AIMNet2: a neural network potential to meet your neutral, charged, organic, and elemental-organic needs** — Dylan M. Anstine, Roman Zubatyuk, and Olexandr Isayev (2025), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/D4SC08572H` | ChemRxiv: `chemrxiv-2023-296ch` (`10.26434/chemrxiv-2023-296ch`) | URL: https://doi.org/10.1039/D4SC08572H
  - **Claim:** First-generation transferable organic NNPs (such as ANI-1x and ANI-2x) are restricted to neutral closed-shell C/H/N/O/S/F/Cl chemistry and fail on anions, cations, zwitterions, and protonation-affinity tasks where net charge and long-range electrostatics govern conformational and reaction energetics. Even with AIMNet2's charge-equilibration architecture, CSD conformer recovery ($\text{RMSD} < 0.5\text{ Å}$ and $\Delta E < 2\text{ kcal/mol}$) drops from 81.4% on neutral molecules to 70.9% on charged molecules, and GMTKN55 proton affinities (`PA26`) retain 3.33–5.71 kcal/mol MAEs.
  - **Tested:** AIMNet2 (`B97-3c` and `ωB97M-D3`), ANI-2x, OrbNet Denali, and GFN2-xTB on 20M neutral/charged DFT structures (14 elements), CSD neutral/charged drug-like crystal conformers, and GMTKN55 subsets (`PA26`, `TAUT15`).
  - **Relevance to us:** Gas-phase and crystal-derived drug-like organic molecules, ions, and zwitterions covering >90% of medicinal chemistry element space.
  - **Proposed fix:** Yes — introduces Neural Charge Equilibration (NQE) redistributing partial charges under net-charge conservation coupled to explicit damped Coulomb and D3 dispersion terms.
  - **Citation certainty:** checked.

- **Broadening the Scope of Neural Network Potentials through Direct Inclusion of Additional Molecular Attributes** — Guillem Simeon, Antonio Mirarchi, Raul P. Pelaez, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.4c01625` | arXiv: `2403.15073` | URL: https://doi.org/10.1021/acs.jctc.4c01625
  - **Claim:** *(Mixed: demonstrates failure of coordinate-only models, plus counter-evidence against needing explicit QEq on single molecules.)* Coordinate-only equivariant NNPs suffer severe errors on multi-charge/multi-spin datasets due to input degeneracy, where *"different molecular states, distinguishable only by their charge or spin, are represented by identical inputs for the model"*. However, as counter-evidence to the assumption that explicit Coulomb/QEq solvers are always required, simply injecting scalar total charge and spin multiplicity into TensorNet node embeddings resolves this degeneracy on isolated molecular benchmarks at zero extra runtime cost.
  - **Tested:** Standard TensorNet vs. charge/spin-attributed TensorNet across custom and public multi-charge and multi-spin molecular datasets (including SPICE/QM spin-charge sets) against DFT references.
  - **Relevance to us:** Gas-phase organic and drug-like ions and spin states.
  - **Proposed fix:** Yes — direct node-level conditioning on molecular charge and spin state without explicit QEq or physics tails (the same paradigm later adopted by `eSEN` and `UMA`).
  - **Citation certainty:** checked.

- **ConfRank+: Extending Conformer Ranking to Charged Molecules** — Rick Oerder, Christian Hölzer, and Jan Hamaekers (2025), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c01259` | ChemRxiv: `chemrxiv-2025-xkwk6` (`10.26434/chemrxiv-2025-xkwk6`) | URL: https://doi.org/10.1021/acs.jcim.5c01259
  - **Claim:** Pairwise ML conformer-ranking models (`ConfRank`) and neutral-only MLIPs (`MACE-OFF23`, `MACE-OFF24`) cannot natively rank conformer ensembles of charged drug-like molecules and zwitterions because they omit net-charge conditioning and charged training ensembles. Even after conditioning on EEQ partial charges, the `r2SCAN-3c` variant still shows WTMAD-2 deviations around 3.7 kcal/mol on challenging benchmarks, though the `ωB97M-D3` variant matches AIMNet2 and MACE-OFF23(L).
  - **Tested:** ConfRank+, AIMNet2, GFN2-xTB, and (on neutral subsets) MACE-OFF23(M/L) and MACE-OFF24(M) across charged conformer ensembles and zwitterionic molecules from `Drug20` and `Confclean` against DFT and DLPNO-CCSD(T)/CBS references.
  - **Relevance to us:** Gas- and solution-derived conformer ensembles of charged and zwitterionic drug-like molecules.
  - **Proposed fix:** Yes — conditions the ML architecture on classical electronegativity-equilibration (EEQ) partial charges and expands pairwise training to charged molecular ensembles.
  - **Citation certainty:** checked.

- **Assessing zero-shot generalisation behaviour in graph-neural-network interatomic potentials** — Chiheb Ben Mahmoud, Zakariya El-Machachi, Krystian A. Gierczak, et al. (2025), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/D5DD00103J` | arXiv: `2502.21317` | URL: https://doi.org/10.1039/D5DD00103J
  - **Claim:** Spin-blind, closed-shell organic MLIPs (`MACE-OFF23(L)` and `MACE-OFF24(M)`) as well as `GO-MACE-23` fail when chemical reactions generate open-shell radical species. Specifically, *"these MLIPs were not able to reproduce the energy of the isolated radicals,"* because closed-shell SPICE training data and spin-unaware GNN inputs cannot represent unpaired-electron electronic states.
  - **Tested:** MACE-OFF23(L), MACE-OFF24(M), and GO-MACE-23 on small organic molecules (`rMD17`, `QM7-X`), fullerenes, and radical-forming bond-dissociation/reaction pathways against DFT references.
  - **Relevance to us:** Gas-phase organic molecules and homolytic/radical reaction intermediates.
  - **Proposed fix:** Notes that modeling open-shell radicals and isomerizations requires open-shell/multireference training data and spin-state-aware architectures rather than closed-shell GNNs.
  - **Citation certainty:** checked.

- **AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry** — Bhupalee Kalita, Roman Zubatyuk, Dylan M. Anstine, et al. (2026), *Angewandte Chemie International Edition*.
  - **Identifiers:** DOI: `10.1002/anie.202516763` | ChemRxiv: `chemrxiv-2025-kdg6n` (`10.26434/chemrxiv-2025-kdg6n`) | URL: https://doi.org/10.1002/anie.202516763
  - **Claim:** Standard closed-shell MLIPs—including closed-shell `AIMNet2`, `ANI`, and `MACE-OFF`—cannot distinguish spin multiplicities or represent partial radical character during homolytic bond breaking. Quote: *"Most of the current machine learning interatomic potentials do not distinguish between different spin states, making them unsuitable for open-shell reactive chemistry."*
  - **Tested:** AIMNet2-NSE vs. closed-shell MLIP baselines on 13M open-shell radical configurations, 200k radical reaction profiles, the industrial `BASChem19` benchmark, and radical polymerization pathways against hybrid DFT.
  - **Relevance to us:** Gas- and condensed-phase organic radicals, triplet states, and bond-dissociation pathways relevant to covalent/radical drug mechanisms and oxidative metabolism.
  - **Proposed fix:** Yes — extends AIMNet2 with two-channel ($\alpha/\beta$) Neural Spin-Charge Equilibration (`AIMNet2-NSE`) trained across arbitrary charge and spin multiplicities.
  - **Citation certainty:** checked.

- **Prediction of Charged Small Molecule Conformations in Solution Using a Balanced ML/MM Potential** — Christopher D. Williams, Neil A. Burton, and Richard A. Bryce (2026), *Journal of Chemical Information and Modeling*.
  - **Identifiers:** DOI: `10.1021/acs.jcim.5c02706` | ChemRxiv: `chemrxiv-2025-9hps8` (`10.26434/chemrxiv-2025-9hps8`) | URL: https://doi.org/10.1021/acs.jcim.5c02706
  - **Claim:** Pretrained general-purpose organic MLIPs (`ANI-2x` and `MACE-OFF23(L)`) were trained solely on neutral gas-phase molecules and have internal torsional/conformational energy errors on protonated drug-like cations too large to reliably resolve sub-kcal/mol solution conformer populations (e.g., $\Delta G_{t\to g} = +0.6\text{ kcal/mol}$). Worse, substituting a gas-phase ML potential for a charged ligand's internal energy inside standard mechanical-embedding ML/MM disrupts intra- vs. intermolecular cation–$\pi$/H-bond error cancellation and *"yields results inferior to a conventional fixed-charge MM potential"*.
  - **Tested:** ANI-2x, MACE-OFF23(L), GAFF, and bespoke PairFEQ-Net ML/MM on four protonated 2-phenylethylamine-based pharmaceutically relevant cations in gas phase (against CCSD(T)/aug-cc-pVTZ) and explicit aqueous metadynamics MD (against experimental solution populations).
  - **Relevance to us:** Gas- and explicit-water liquid-phase conformational free energies of protonated amine drug scaffolds.
  - **Proposed fix:** Yes — trains a global-descriptor ML model (`PairFEQ-Net`) for the charged solute that predicts dynamic, empirically solvent-scaled CM5 partial charges coupled to polarizable `SWM3` water, lowering solution conformational free energy MAE to 0.5 kcal/mol.
  - **Citation certainty:** checked.

- **Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations** — Peter Eastman, Evan Pretti, and Thomas E. Markland (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00130` | arXiv: `2601.16331` | URL: https://doi.org/10.1021/acs.jctc.6c00130
  - **Claim:** *(Mixed / Counter-evidence.)* Across 15 pretrained molecular MLIPs evaluated on SPICE neutral and charged test molecules, parameter count and training-set size dominate force accuracy, *"while training on charged molecules and including explicit Coulomb energy terms are less essential than one might expect."* Surprisingly, neutral-trained `MACE-OFF23(S)` exhibits the lowest charged-to-neutral error ratio of all 15 models, whereas `AceFF-1.1` and `FeNNix-Bio1(S/M)` exhibit elevated error ratios on charged molecules despite being explicitly trained on charged species.
  - **Tested:** 15 pretrained MLIPs (`AceFF-1.1/2.0`, `AIMNet2`, `Egret-1`, `FeNNix-Bio1(S/M)`, `MACE-OFF23(S/L)`, `MACE-OFF24(M)`, `MACELES-OFF`, `MACE-OMol-0`, `MACE-MH-1`, `Orb-v3-omol`, `UMA-s-1.1`, `UMA-m-1.1`) on neutral and charged SPICE test sets, water boxes, and solvated molecules.
  - **Relevance to us:** Gas-phase and solvated liquid-phase drug-like molecules, dimers, dipeptides, and ions.
  - **Proposed fix:** No architectural fix proposed; serves as an empirical selection guide showing large OMol25/SPICE equivariant models (`UMA`, `MACE-OMol-0`, `Egret-1`) minimize raw force errors near equilibrium.
  - **Citation certainty:** checked.

---

## Global Charge Conditioning Pathologies: "Electron Alchemy" and Charged-Fragment Size-Inconsistency

*(Note: Beyond Step 1's brainstormed dilution of global charge embeddings, 2026 studies uncovered a striking new failure mode—**"electron alchemy"**—in which global charge conditioning causes two like-charged anions to form a spurious neutral-like covalent bond at short range, alongside measurable size-consistency errors for separated ion pairs.)*

- **Electron Alchemy with Machine-Learned Interatomic Potentials: Case Studies of Local Charge in Bond Dissociation Curves** — Ericka Roy Miller, Vignesh Sathyaseelan, Dylan M. Gilley, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00719` | URL: https://doi.org/10.1021/acs.jctc.6c00719
  - **Claim:** *(Newly identified failure mode: "Electron Alchemy".)* Foundation MLIPs that condition on total charge only as a global graph feature (`UMA`, `MACE-OMol`, `Orb`) cannot disambiguate local atomic charge states and consequently predict spurious covalent bond minima between two like-charged anions at neutral equilibrium bond lengths. Quote: *"These benchmarks reveal that models without explicit atomic charge resolution predict spurious stable bonds between like-charged halide anions, effectively transmuting two $\text{Cl}^-$ ions into neutral $\text{Cl}_2$... the issue of spurious bond formation is intrinsic to the inability of global charge specification to disambiguate similar local geometries at different charge and spin states."* The study also exposes inconsistent adherence to restricted (rDFT) vs. unrestricted (uDFT) spin-state references along bond-dissociation curves.
  - **Tested:** `UMA`, `Orb`, `MACE-OMol`, `MACE-POLAR`, and `AIMNet2` across diatomic and molecular ionic/covalent dissociation curves (such as $\text{X}_2^{2-} / 2\,\text{X}^-$ halide anions) against rDFT and uDFT reference curves.
  - **Relevance to us:** Gas- and condensed-phase simulations containing halide counterions ($\text{Cl}^-, \text{Br}^-, \text{I}^-$) or multiple ionized groups, where close thermal encounters in MD can trigger unphysical anion–anion dimerization under global-charge foundation models.
  - **Proposed fix:** Demonstrates that architectures resolving explicit atomic partial charges via neural/Fukui charge equilibration with explicit Coulomb repulsion (`AIMNet2`, `MACE-POLAR`) eliminate like-ion spurious bonding.
  - **Citation certainty:** checked.

- **SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table** — Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.06237` | arXiv: `2611.06237` | URL: https://arxiv.org/abs/2611.06237
  - **Claim:** *(Mixed.)* While `SO3LR Tauri` accurately models charged protein–ligand complexes, mono-/divalent ion hydration, and amino-acid side-chain $\text{p}K_a$ values, rigorous size-consistency testing on separated `SAPT10k` dimers reveals that atom-wise energy decomposition fails to guarantee size consistency whenever disconnected fragments couple through global charge-conditioning or charge-equilibration layers. Specifically, `UMA` exhibits pronounced non-additivity offsets even for separated like-charge ion pairs, `AIMNet2` and `MACE-POLAR` show their largest size-consistency residuals on opposite-charge ion pairs, and `SO3LR-T-M`—while exact to numerical precision for neutral–neutral pairs—still *"retains finite residuals for charged fragments"* (and higher force MAEs of 1.61 kcal/mol/Å on `OPoly26` charged-fragment subsets).
  - **Tested:** `SO3LR-T-(S/M/L)`, `UMA`, `AIMNet2`, and `MACE-POLAR` on `SAPT10k` separated monomer vs. supermolecule interaction energies partitioned by formal charge, plus coupled-cluster `PLA15`/nucleobase benchmarks, `OPoly26`, and explicit-water biomolecular MD.
  - **Relevance to us:** Gas- and liquid-phase charged drug–protein interactions, ion pairs, and biomolecular free-energy cycles where supermolecule vs. isolated-monomer reference energies must be size-consistent.
  - **Proposed fix:** Partially mitigates neutral non-additivity via local/damped multipole electrostatics in `SO3LR Tauri`, while explicitly flagging charged-fragment size consistency as an unresolved architectural trade-off.
  - **Citation certainty:** checked.

- **UMA: A Family of Universal Models for Atoms** — Brandon M. Wood, Misko Dzamba, Xiang Fu, et al. (2025), *Advances in Neural Information Processing Systems (NeurIPS 2025)*.
  - **Identifiers:** DOI: `10.48550/arXiv.2506.23971` | arXiv: `2506.23971` | URL: https://arxiv.org/abs/2506.23971
  - **Claim:** *(Mixed.)* `UMA` achieves state-of-the-art multi-domain accuracy across ~500M structures (`OMol25`, `OMat24`, `OC20`, `ODAC23`, `OMC25`), including `OOD PDB-TM` and pocket–ligand interaction benchmarks. However, its limitations section notes that total charge and total spin are encoded as discrete lookup-table embeddings injected globally into every atom's $L=0$ hidden features: *"Currently, each discrete charge or spin uses a separate embedding, which limits its ability to generalize to unseen spins or charges"* (e.g., highly charged polyelectrolytes/biomolecules with $|Q| > 10$, and periodic `OMat` tasks where spin state is not user-selectable).
  - **Tested:** `UMA-S` and `UMA-M` (Mixture of Linear Experts) across `OMol25` test splits (`OOD-Comp`, `OOD PDB-TM`), ligand strain, and protein–ligand interaction tasks against $\omega\text{B97M-V/def2-TZVPD}$ DFT.
  - **Relevance to us:** Gas-phase and cluster drug-like molecules, metalloproteins, and organic crystals; directly limits simulation of polyionic biologics (e.g., nucleic acids or polyprotic proteins exceeding training charge bounds).
  - **Proposed fix:** None in `UMA-1/1.1`; flagged as a limitation for future physics-aware charge/spin representations.
  - **Citation certainty:** checked.

---

## Charge Equilibration (QEq) Spurious Delocalization, Charge-State Collapse, and Metallic Over-Polarization

- **Pushing charge equilibration-based machine learning potentials to their limits** — Martin Vondrák, Karsten Reuter, and Johannes T. Margraf (2025), *npj Computational Materials*.
  - **Identifiers:** DOI: `10.1038/s41524-025-01791-3` | URL: https://doi.org/10.1038/s41524-025-01791-3
  - **Claim:** Augmenting local MLIPs with machine-learned Charge Equilibration (`kQEq`) handles routine polar systems well but inherits the fundamental zero-band-gap pathology of classical QEq. Quote: *"However, we also find that some pathologies of conventional QEq carry over to the ML variants in the form of spurious charge transfer and overpolarization in the presence of static electric fields."*
  - **Tested:** Kernel Charge Equilibration (`kQEq`) coupled with local short-ranged potentials across prototypical molecular/slab systems with varying total charge states and external static electric fields against DFT references.
  - **Relevance to us:** General failure mechanism affecting any QEq-based molecular or condensed-phase MLIP exposed to strong local electric fields (such as active-site salt bridges, divalent metal ions, or membrane/interfacial potentials), causing insulating organic molecules to polarize like metals.
  - **Proposed fix:** Calls for non-quadratic/constrained electrostatic site-energy formulations beyond standard electronegativity equalization.
  - **Citation certainty:** checked.

- **Integrating Charge Equilibration with Equivariant Machine-Learning Interatomic Potentials** — Martin Vondrák, William J. Baldwin, Gábor Csányi, et al. (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c00553` | ChemRxiv: `chemrxiv.15000377/v1` (`10.26434/chemrxiv.15000377/v1`) | URL: https://doi.org/10.1021/acs.jctc.6c00553
  - **Claim:** Coupling equivariant `MACE` with self-consistent QEq (`MACE-QEq`) accurately captures localized charge states in small cells and transfers gas-phase water-cluster training to bulk liquid water, but breaks down as simulation box size scales up. Quote: *"However, further increasing system size reveals intrinsic limitations of the quadratic QEq formalism, manifesting as spurious charge delocalization and a collapse of distinct charge states."*
  - **Tested:** `MACE-QEq` vs. local `MACE` on gas-phase water clusters transferred to periodic liquid water, and charged oxygen vacancies across increasing ZnO supercell sizes against DFT references.
  - **Relevance to us:** Liquid water and general condensed-phase charge localization; proves mathematically and empirically why quadratic QEq leaks localized ionic charge into surrounding bulk media when box size grows to realistic solvated drug/protein dimensions.
  - **Proposed fix:** Demonstrates improved data efficiency from initializing QEq heads on pretrained short-range `MACE` features, while concluding that overcoming large-box charge-state collapse requires moving beyond quadratic QEq (explored in their companion `mace-scf` self-consistent multipole framework).
  - **Citation certainty:** checked.

- **Fragment-Constrained Charge Equilibration for Charge-Aware Machine Learning Potentials at Electrochemical Interfaces** — Akhil Reddy Peeketi, Blas P. Uberuaga, and Travis E. Jones (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2604.27910` | arXiv: `2604.27910` | URL: https://arxiv.org/abs/2604.27910
  - **Claim:** Global QEq layers inside charge-aware MLIPs equalize chemical potential across the entire simulation box, leaking fractional charge between electronically disconnected solvent molecules, dissolved ions, and surfaces. Quote: *"Existing charge-aware machine-learned interatomic potentials (MLIPs) built on global charge equilibration (QEq) settle electrode and electrolyte at a common electrochemical potential, leaving no room for the interfacial gradient that the double layer requires and admitting spurious charge transfer between electronically disconnected regions."* Replacing their fragment solver with global QEq at inference using identical weights collapses the interfacial electrochemical-potential gradient to a flat profile.
  - **Tested:** `HIP-NN` with global QEq vs. `Soft-FQEq` on reactive aqueous electrolyte interfaces ($\text{IrO}_2 / \text{H}_2\text{O} / \text{Na}^+ / \text{ClO}_4^-$) trained against DFT energies, forces, and DDEC6 atomic charges.
  - **Relevance to us:** Liquid-phase aqueous $\text{Na}^+$ and $\text{ClO}_4^-$ solutions and interfaces; directly addresses how to keep integer charges localized on dissolved ions and water molecules during reactive MLIP MD without fixed classical topology.
  - **Proposed fix:** Yes — introduces differentiable Soft Fragment-Constrained Charge Equilibration (`Soft-FQEq`), learning geometry-dependent soft bond connectivity so disconnected molecules/ions retain separate chemical potentials and integer-conserving fragment charges while still permitting proton/charge transfer across covalent reactions.
  - **Citation certainty:** checked.

- **A Charge-Consistent Long-Range Machine-Learned Interatomic Potential Compatible with Quantum Linear System Algorithms** — Da Bean Han and Hyun Woo Kim (2026), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.6c01621` | ChemRxiv: `chemrxiv.15004915/v1` (`10.26434/chemrxiv.15004915/v1`) | URL: https://doi.org/10.1021/acs.jctc.6c01621
  - **Claim:** Equivariant MLIPs (`NequIP`) paired with standard QEq assign unphysical fractional charges to neutral molecules separated at large distances and suffer worsening charge delocalization in extended nonmetallic organic chains as chain length increases. Quote: *"However, conventional electronegativity equalization schemes suffer from spurious fractional charges between neutral fragments at large separations."*
  - **Tested:** `NequIP+QEq` vs. `NequIP+ACKS2` on extended organic carbon chains, $\text{Ag}_3$ clusters, and benzotriazole (`BTA`) dissociation from Cu surfaces against DFT energies, forces, and charges.
  - **Relevance to us:** Gas-phase and interfacial organic molecules (extended carbon chains and heterocycles like benzotriazole), directly fixing fractional-charge dissociation artifacts.
  - **Proposed fix:** Yes — replaces QEq with second-order atom-condensed Kohn–Sham DFT (`ACKS2`) inside `NequIP`, introducing bond-hardness/polarizability constraints that restore separated fragments to neutral integer charges.
  - **Citation certainty:** checked.

---

## Tautomer, Protomer, Biochemical Proton-Transfer, and $\text{p}K_a$ Basin-Offset Errors

- **Fitting quantum machine learning potentials to experimental free energy data: predicting tautomer ratios in solution** — Marcus Wieder, Josh Fass, and John D. Chodera (2021), *Chemical Science*.
  - **Identifiers:** DOI: `10.1039/D1SC01185E` | URL: https://doi.org/10.1039/D1SC01185E
  - **Claim:** Out-of-the-box `ANI-1ccx` and `ANI-1x` fail severely when ranking drug-like tautomer free-energy differences in water: native `ANI-1ccx` alchemical relative free-energy calculations yield an RMSE of 6.7 [5.7, 7.7] kcal/mol against experimental `Tautobase` ratios, and even B3LYP continuum-solvation workflows stagnate at 3.1 kcal/mol RMSE (equivalent to >2 log units of tautomer-population error). Additionally, element restrictions (`C, H, N, O` only) and stereobond rearrangements forced removal of large fractions of `Tautobase`.
  - **Tested:** `ANI-1ccx` and `ANI-1x` on 369 drug-like tautomer pairs from `Tautobase` and `SAMPL2` against experimental aqueous tautomer hydration/equilibrium free energies.
  - **Relevance to us:** Gas- and aqueous-solution-phase tautomer equilibria of drug-like heterocycles, noting that >25% of approved drugs populate multiple tautomers.
  - **Proposed fix:** Yes — fine-tunes `ANI-1ccx` directly on experimental tautomer free energies via differentiable alchemical reweighting, cutting test RMSE from 6.7 kcal/mol to 2.8 [2.2, 3.2] kcal/mol.
  - **Citation certainty:** checked.

- **Modern semiempirical electronic structure methods and machine learning potentials for drug discovery: Conformers, tautomers, and protonation states** — Jinzhe Zeng, Yujun Tao, Timothy J. Giese, et al. (2023), *The Journal of Chemical Physics*.
  - **Identifiers:** DOI: `10.1063/5.0139281` | URL: https://doi.org/10.1063/5.0139281
  - **Claim:** Pure coordinate-only MLPs (`ANI-1x` and `ANI-2x`) cannot evaluate acid/base protonation states at all (due to charge blindness) and yield 1.73–2.07 kcal/mol MAEs on `TautoBase` and 1.00–1.37 kcal/mol MAEs on `TAUT15`, missing the <1 kcal/mol threshold needed to prevent protomer/tautomer inversion in drug discovery. Only the hybrid QM/$\Delta$-MLP `QDπ` achieves sub-kcal/mol accuracy across tautomers (`TautoBase` MAE 0.82 kcal/mol, `TAUT15` MAE 0.70 kcal/mol) and protonation states.
  - **Tested:** `ANI-1x`, `ANI-2x`, hybrid QM/MLPs (`AIQM1`, `QDπ`), and SQM methods (`DFTB3`, `GFN1-xTB`, `GFN2-xTB`, `PM6`, `ODM2`) on `TautoBase`, `TAUT15`, natural and synthetic (`AEGIS`) nucleic acid tautomers, and general acid/base protonation states against $\omega\text{B97X/6-31G*}$ and high-level references.
  - **Relevance to us:** Gas-phase drug-like tautomers, nucleobase tautomers, and RNA/medicinal acid–base protonation states.
  - **Proposed fix:** Yes — advocates $\Delta$-learning atop a charge-capable semiempirical tight-binding baseline (`DFTB3` in `QDπ`) so electronic structure handles charge/bond-order rearrangement while the NNP corrects short-range energetics.
  - **Citation certainty:** checked.

- **Efficient and Accurate pKa Prediction Enabled by Pre-Trained Machine-Learned Interatomic Potentials** — Corin Wagen and Arien Wagen (2024), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv-2024-8489b` | ChemRxiv: `chemrxiv-2024-8489b` | URL: https://doi.org/10.26434/chemrxiv-2024-8489b
  - **Claim:** *(Mixed / Counter-evidence.)* Demonstrates that a charge-aware pretrained NNP (`AIMNet2`) paired with conformational sampling, `GFN2-xTB/CPCM-X` implicit solvation, and empirical linear free-energy scaling can predict microscopic $\text{p}K_a$ values across `SAMPL6`, `SAMPL7`, and 100 medicinal ring systems (~23 s/molecule) with accuracy approaching low-cost DFT workflows. However, raw uncalibrated NNP deprotonation energies require empirical linear scaling to remove systematic basin offsets, and accuracy remains bounded by continuum-solvation errors on concentrated ionic charges and coupled tautomeric microstates.
  - **Tested:** `AIMNet2` (`ωB97M-D3`) + `CPCM-X` implicit water across `SAMPL6` and `SAMPL7` blind $\text{p}K_a$ challenge molecules and diverse organic functional groups against experimental $\text{p}K_a$ values.
  - **Relevance to us:** Solution-phase drug-like heterocycles, sulfonamides, and polyprotic small molecules.
  - **Proposed fix:** Combines conformer search, `CPCM-X` solvation corrections, and empirical linear calibration, later extended to thermodynamic microstate-ensemble ML (`Starling`) for macroscopic $\text{p}K_a$.
  - **Citation certainty:** checked.

- **Tautomer and Conformer Workflows Now Available / Tautomer Search Benchmarks** *(Blog / Technical Benchmark Report)* — Rowan Scientific (2024), *Rowan Newsletter & Documentation*.
  - **Identifiers:** URL: https://docs.rowansci.com
  - **Claim:** *(Mixed.)* Benchmarking an `AIMNet2` + `CPCM-X(water)` tautomer-scoring workflow (with empirical linear correction) on the aqueous `TautoBase` benchmark yields an overall MAE of 2.10 kcal/mol and RMSE of 2.99 kcal/mol. While the workflow identifies the dominant tautomer in 89% of all pairs, classification accuracy drops to **77%** on the medicinally critical subset of close-in-energy tautomers ($|\Delta G_{\text{exp}}| < 3\text{ kcal/mol}$), mis-ranking nearly 1 in 4 near-isoenergetic drug-like tautomer pairs.
  - **Tested:** `AIMNet2` / `GFN2-xTB` + `CPCM-X(water)` on the aqueous subset of `TautoBase` against experimental solution tautomer free energies.
  - **Relevance to us:** Aqueous solution tautomer selection for drug-like small molecules prior to docking or FEP.
  - **Proposed fix:** Applies linear empirical scaling and later upgrades default optimization to `AIMNet2/ALPB(water)` with optional `COSMO-RS` solvation corrections.
  - **Citation certainty:** checked.

- **Fast and Accurate Prediction of Tautomer Ratios in Aqueous Solution via a Siamese Neural Network** — Xiaolin Pan, Xudong Zhang, Song Xia, et al. (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00041` | URL: https://doi.org/10.1021/acs.jctc.5c00041
  - **Claim:** Combining `ANI-2x` gas-phase energies with a DFT-trained deep-learning solvation model (`MolTaut`) still yields a high 3.15 kcal/mol RMSE on experimental aqueous tautomer ratios—scarcely better than $\omega\text{B97X/6-31G*//M06-2X/6-31G*/SMD}$—because DFT-trained gas-phase NNPs plus continuum solvation miss specific hydrogen-bonding and basin-offset corrections in water.
  - **Tested:** `MolTaut` (`ANI-2x` + `MolSolv`), native/retrained `ANI-1ccx`, DFT/SMD, and Siamese `sPhysNet-Taut` on `Frag20-Taut`, `Tautobase` (100-tautomers set and external test sets), and `SAMPL2` against experimental aqueous $\Delta G_{\text{taut}}$.
  - **Relevance to us:** Aqueous solution tautomer ratios of drug-like molecules (up to 22 heavy atoms).
  - **Proposed fix:** Yes — fine-tunes a 3D `sPhysNet-MT` backbone inside a pairwise Siamese network directly against experimental `Tautobase` ratios (`sPhysNet-Taut`), lowering RMSE to 1.9 kcal/mol on the 100-tautomers set and 1.0 kcal/mol on `SAMPL2`.
  - **Citation certainty:** checked.

- **Efficient Long-Range Machine Learning Force Fields for Liquid and Materials Properties** — John L. Weber, Rishabh D. Guha, Garvit Agarwal, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2505.06462` | arXiv: `2505.06462` | URL: https://arxiv.org/abs/2505.06462
  - **Claim:** *(Mixed — reveals both ANI-2x failure and multi-task foundation-model degradation on tautomers.)* On 1,499 `Tautobase` gas-phase tautomer pairs, `ANI-2x` performs poorly with a 2.9 kcal/mol RMSD ($R^2 = 0.78$), whereas `AIMNet2` (~1.0 kcal/mol) and domain-specific `Organic MPNICE` (0.49 kcal/mol MAE) achieve chemical accuracy. Crucially, however, co-training a single unified model across inorganic crystals and organic molecules (`Hybrid MPNICE`) **degrades `Tautobase` MAE nearly sevenfold from 0.49 kcal/mol to 3.36 kcal/mol** (and `Inorganic MPNICE` reaches 6.16 kcal/mol MAE).
  - **Tested:** `ANI-2x`, `AIMNet2`, `QRNN`, `Organic MPNICE`, `Inorganic MPNICE`, and multi-task `Hybrid MPNICE` on 1,499 `Tautobase` tautomer pairs against $\omega\text{B97X-D3BJ/def2-TZVPD}$ DFT references, plus charged torsion scans.
  - **Relevance to us:** Gas-phase drug-like tautomer ranking; provides a direct warning that universal/multi-domain foundation training across materials and molecules can severely degrade subtle organic tautomer energy offsets.
  - **Proposed fix:** Domain-specific organic training with iterative partial-charge prediction (`Organic MPNICE`) or $\Delta$-learning (`Organic_MPNICE_TB`) preserves $\le 0.5\text{ kcal/mol}$ gas-phase tautomer accuracy.
  - **Citation certainty:** checked.

- **Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions** — Guilherme M. Arantes and Jan Řezáč (2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c00690` | URL: https://doi.org/10.1021/acs.jctc.5c00690
  - **Claim:** Standalone general-purpose and reactive MLIPs fail broadly to reproduce proton-transfer reaction profiles and relative protomer energies across biochemical functional groups. Quote: *"Strikingly, the ML-corrected ($\Delta$-learning) model PM6-ML improves accuracy for all properties and chemical groups, and transfers well to QM/MM simulations. Conversely, standalone ML potentials perform poorly for most reactions."* Even `Orb-v3`—the best standalone MLIP tested—remains well below DFT accuracy and merely comparable to semiempirical QC, while `ANI` variants, `MACE-OFF23(L)`, `MACE-OFF24(M)`, and `Orb-v2` fail across most non-carboxylate groups.
  - **Tested:** `ANI-1ccx`, `ANI-1x-D4`, `ANI-2x-D4`, reactive `ANI-1xnr`, `MACE-OFF23(L)`, `MACE-OFF24(M)`, `Orb-v2`, `Orb-v3`, $\Delta$-ML models (`AIQM1`, `UAIQM`, `PM6-ML`), and SQM/DFT methods on isolated and microsolvated QM/MM biochemical proton-transfer pathways against MP2 references.
  - **Relevance to us:** Gas-phase and microsolvated biomolecular/enzymatic proton transfers and acid–base protomer interconversions.
  - **Proposed fix:** Yes — $\Delta$-learning (`PM6-ML`), where the semiempirical QM baseline captures bond-breaking proton transfer and charge shift while the ML correction refines barriers and reaction energies.
  - **Citation certainty:** checked.

- **Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23** — Sara Tkaczyk, Thierry Langer, Marcus Wieder, et al. (2026; online Dec 2025), *Journal of Chemical Theory and Computation*.
  - **Identifiers:** DOI: `10.1021/acs.jctc.5c01774` | ChemRxiv: `chemrxiv-2025-vgcqf` (`10.26434/chemrxiv-2025-vgcqf`) | URL: https://doi.org/10.1021/acs.jctc.5c01774
  - **Claim:** In explicit-water alchemical free-energy simulations of aqueous tautomer pairs (1 ns/$\lambda$), `ANI-2x` exhibits severe run-to-run non-repeatability (standard deviations up to 0.8 kcal/mol), ~6 kcal/mol average error against experiment, artificial overstabilized solute metastable states, sluggish water dynamics, and inverted tautomer preferences (e.g., `tp-1516` and `tp-558`). While `MACE-OFF23(S)` converges reproducibly ($\sigma < 0.3\text{ kcal/mol}$) and predicts the right qualitative preference on this small test set, its quantitative error against experimental aqueous tautomer free energies **still remains ~3 kcal/mol RMSE**.
  - **Tested:** `ANI-2x` and `MACE-OFF23(S)` using a single-coordinate dual-topology dummy-atom masking protocol in periodic explicit water boxes (21 Å cubic) on tautomer pairs from `Tautobase` and `SAMPL2` across 5 repeats against experimental $\Delta G_{\text{aq}}$.
  - **Relevance to us:** Explicit liquid-water alchemical free-energy predictions of drug-like tautomer ratios.
  - **Proposed fix:** Demonstrates that higher-body equivariant `MACE-OFF23` fixes `ANI-2x`'s sampling/convergence pathology, while noting that eliminating the remaining ~3 kcal/mol accuracy gap requires condensed-phase/solvation-aware training targets.
  - **Citation certainty:** checked.

---

## Transition-Metal Cofactors, Spin-Splitting, Spin-Crossover, and Redox / Ionization Energetics

- **The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models** — Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. (2025), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2505.08762` | arXiv: `2505.08762` | URL: https://arxiv.org/abs/2505.08762
  - **Claim:** Even when equivariant models (`eSEN-sm/md/lg`) are trained on >100 million hybrid DFT calculations ($\omega\text{B97M-V/def2-TZVPD}$) spanning charges $-10$ to $+10$ and spin multiplicities $1$ to $11$ with global charge/spin node embeddings, downstream electronic-state benchmarks exhibit large errors. Quote: *"While baseline models have shown strong performance, approaching chemical accuracy ($\sim 1\text{ kcal/mol}$) especially in domains such as biomolecules and neutral organics; OMol25's evaluation tasks reveal significant gaps that need to be addressed. Notably, ionization energies/electron affinity, spin-gap, and long range scaling have errors as high as 200-500 meV [4.6–11.5 kcal/mol]."* The authors also note that `MACE` could only be trained on the neutral split without architectural changes, and that intermediate-spin metal complexes, multimetallic clusters, and solvated protonated organics remain scarce or excluded (`PDB-TM` metalloproteins held out as OOD).
  - **Tested:** `eSEN-sm/md/lg`, `GemNet-OC`, and neutral-split `MACE` across `OMol25` evaluation suites (protonation energies, ionization energies/electron affinities, spin gaps, conformers, ligand–pocket interactions, and OOD `PDB-TM` / metal–ligand splits) against $\omega\text{B97M-V/def2-TZVPD}$.
  - **Relevance to us:** Gas-phase and microsolvated drug-like molecules, biomolecules, electrolytes, and metalloenzyme active sites (`PDB-TM`).
  - **Proposed fix:** Releases Mulliken/Hirshfeld/NBO partial charge and atomic spin populations (and the companion 4M `OMol25 Electronic Structures` density/orbital dataset) to enable future physics-aware charge/spin architectures.
  - **Citation certainty:** checked.

- **Exploring Meta's Open Molecules 2025 (OMol25) & Universal Models for Atoms (UMA)** *(Blog)* — Corin Wagen and Ari Wagen (2025), *Rowan Scientific Blog*.
  - **Identifiers:** URL: https://www.rowansci.com/blog/exploring-omol25
  - **Claim:** *(Mixed.)* Independent early benchmarking of `eSEN` and `UMA` confirms near-DFT accuracy on neutral organic and organometallic reaction geometries (such as $\text{Pd(II)}$-mediated $\text{C–F}$ reductive elimination), while underscoring that `OMol25`'s 200–500 meV errors on ionization energy, electron affinity, and spin-gap tasks prove brute-force data scaling with global charge/spin embeddings does not replace explicit charge, spin, and solvation physics.
  - **Tested:** `eSEN` and `UMA` checkpoints analyzed on `OMol25` evaluation tasks and organometallic catalysis benchmarks against DFT.
  - **Relevance to us:** Gas-phase organic and transition-metal cross-coupling catalysis widely used in medicinal chemistry synthesis.
  - **Proposed fix:** Advocates combining `OMol25` training scale with explicit physics-aware charge, spin, and implicit/explicit solvent schemes.
  - **Citation certainty:** checked.

- **Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data** — Sawyer VanZanten and Corin Wagen (2025), *ChemRxiv*.
  - **Identifiers:** DOI: `10.26434/chemrxiv-2025-3stpx` | ChemRxiv: `chemrxiv-2025-3stpx` | URL: https://doi.org/10.26434/chemrxiv-2025-3stpx
  - **Claim:** *(Counter-evidence — with an unexpected main-group vs. organometallic inversion.)* Despite lacking explicit charge- or spin-equilibration physics, `OMol25`-trained NNPs (`eSEN-S`, `UMA-S`, `UMA-M`) predict experimental one-electron reduction potentials and gas-phase electron affinities as accurately as—or more accurately than—low-cost composite DFT (`r2SCAN-3c`, `ωB97X-3c`) and tight-binding SQM (`GFN2-xTB`, `g-xTB`). Quote: *"Surprisingly, we find that the tested OMol25-trained NNPs are as accurate or more accurate than low-cost DFT and SQM methods despite not considering explicit physics. Additionally, the tested OMol25-trained NNPs tend to predict the charge-related properties of organometallic species more accurately than the charge-related properties of main-group species, contrary to the trend for DFT and SQM methods."*
  - **Tested:** `eSEN-OMol25-small-conserving` (`eSEN-S`), `UMA-S`, `UMA-M`, `r2SCAN-3c`, `ωB97X-3c`, `g-xTB`, and `GFN2-xTB` on experimental organic/main-group and organometallic reduction-potential (`OROP`/`OMROP`/Rudshteyn) and electron-affinity datasets.
  - **Relevance to us:** Gas- and solution-phase single-electron redox potentials and electron affinities of organic main-group molecules (where errors remain comparatively larger) and organometallic catalysts.
  - **Proposed fix:** None required for single-electron organometallic screening, though main-group anion/EA accuracy still lags.
  - **Citation certainty:** checked.

- **MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry** — Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2602.19411` | arXiv: `2602.19411` | URL: https://arxiv.org/abs/2602.19411
  - **Claim:** When global-charge-conditioned foundation models (`MACE-OMol` and `UMA-S-1p1`) are deployed in explicit-solvent molecular dynamics to compute condensed-phase redox potentials across five redox couples, they fail catastrophically. Quote: *"Critically, MACE-OMOL and UMA-S-1P1 fail catastrophically on their own trajectories, with most simulations crashing during the equilibration."* Even when evaluated single-point on stable shared trajectories, local/global-embedding models exhibit much larger redox-potential errors than polarizable electrostatic models.
  - **Tested:** `MACE-POLAR-1-(M/L)` vs. `MACE-OMol` and `UMA-S-1p1` trained on `OMol25` (100M structures) across five explicit-solvent redox couples, `X23-DMC` molecular crystals, `PLA15`/protein–ligand interactions, and transition-metal complexes.
  - **Relevance to us:** Explicit-solvent redox MD, protein–ligand interactions (4× error reduction over short-range models), transition-metal complexes, and organic crystals.
  - **Proposed fix:** Yes — introduces `MACE-POLAR-1`, combining non-self-consistent polarizable spin-resolved multipole iterations with global charge and spin equilibration via learnable conceptual-DFT Fukui functions, stabilizing trajectories and achieving 0.60–0.64 V redox MAEs.
  - **Citation certainty:** checked.

- **Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials** — Yicheng Chen, Lixue Cheng, Yan Jing, et al. (2026), *Precision Chemistry*.
  - **Identifiers:** DOI: `10.1021/prechem.5c00258` | arXiv: `2510.24063` | URL: https://doi.org/10.1021/prechem.5c00258
  - **Claim:** *(Mixed — sharp contrast between PCET success and pure ET / multielectron ion failure.)* `MACE-OMol-0` and `UMA` rival their parent hybrid DFT functional on proton-coupled electron transfer (`PCET`) redox potentials (where net molecular charge stays neutral between oxidized and reduced states, e.g., quinone/hydroquinone), but degrade markedly when net ionic charge changes. Quote: *"We find that these FPs achieve exceptional accuracy for PCET processes, rivaling their target DFT method. However, the performance is diminished for ET reactions, particularly for multielectron transfers involving reactive ions that are underrepresented in the OMol25 training data, revealing a key out-of-distribution limitation."*
  - **Tested:** `MACE-OMol-0` and `UMA` vs. a hierarchy of DFT functionals on experimental molecular redox potentials spanning both pure electron transfer (`ET`, including multielectron dianions/radicals) and `PCET` organic redox-active molecules.
  - **Relevance to us:** Solution-phase redox-active organic molecules and cofactors (quinones, flavins, radical anions/dianions) relevant to biological electron transport, covalent/redox toxicity, and electrochemistry.
  - **Proposed fix:** Identifies targeted data augmentation of multielectron reactive organic ions in `OMol25`-like corpora as necessary to close the `ET` OOD gap.
  - **Citation certainty:** checked.

- **Benchmarking physics-inspired machine learning models for transition metal complexes with diverse charge and spin states** — Yuri Cho, Ksenia R. Briling, Yannick Calvino Alonso, et al. (2026), *Digital Discovery*.
  - **Identifiers:** DOI: `10.1039/D5DD00571J` | URL: https://doi.org/10.1039/D5DD00571J
  - **Claim:** Purely 3D-geometry-based ML representations and GNNs (`SLATM`, `FCHL`, `SOAP`, structure-only `MACE`, `3DMol`) perform poorly on transition-metal high-spin/low-spin splitting energies ($\Delta E_{\text{HS–LS}}$) and frontier orbital energies across complexes of varying oxidation and spin states. Quote: *"Models that incorporate electronic information consistently outperform purely structure-based models for properties whose distributions are strongly governed by electronic characters, such as spin-splitting energies and frontier orbital energies."*
  - **Tested:** Structure-only kernel (`SLATM`, `FCHL`, `SOAP`) and GNN (`MACE`, `3DMol`) models vs. electronic-aware `SPAHM` and charge/spin-embedded `MACE-QS` and `3DMol-QS` across three mononuclear transition-metal datasets (`TM-GSspin`, `tmPHOTO`, `Octa-MK`) against DFT references.
  - **Relevance to us:** Gas-phase mononuclear transition-metal coordination complexes directly analogous to bioinorganic metalloenzyme active sites and metallodrugs.
  - **Proposed fix:** Yes — shows that adding explicit charge and spin embeddings (`MACE-QS`, `3DMol-QS`, following `MACE-OMol-0`) or guess-Hamiltonian `SPAHM` features restores spin-splitting accuracy.
  - **Citation certainty:** checked.

- **Role of spin-crossover phenomena in DFT training data for robust machine-learning interatomic potentials** — Zhenyu Zhu, Museng Li, Rong Fu, et al. (2026), *Physical Review B*.
  - **Identifiers:** DOI: `10.1103/q6gr-35vw` | URL: https://doi.org/10.1103/q6gr-35vw
  - **Claim:** Constraining or restricting spin states during automated DFT dataset generation across spin-crossover regimes produces discontinuous, multi-valued force labels on nearly identical local atomic geometries. Quote: *"Similar local geometries receive conflicting force labels depending on whether the SCF solution is trapped in a spin-compromised state. This artificial discontinuity leads to inferior fitting behavior and clear outliers in the restricted MLIP."*
  - **Tested:** Spin-restricted vs. spin-unrestricted DFT-trained MLIPs across high-temperature/distorted spin-crossover solid-state configurations.
  - **Relevance to us:** *(Solid-state study included for its general electronic-structure mechanism.)* Directly applies to bioinorganic spin-crossover centers (such as heme $\text{Fe}^{2+/3+}$ in cytochrome P450s or $\text{Co/Mn/Ni}$ cofactors), where thermal bond vibrations cross high-spin/low-spin seams and restricted or wrong-spin SCF training points poison NNP force smoothness.
  - **Proposed fix:** Yes — curating unrestricted, ground-state-consistent spin-polarized DFT trajectories eliminates PES discontinuities and force outliers.
  - **Citation certainty:** checked.

- **When Is Magnetic Information Needed in Machine-Learning Interatomic Potentials?** — Yanhao Deng, Cheuk Hin Ho, Mengke Li, et al. (2026), *arXiv*.
  - **Identifiers:** DOI: `10.48550/arXiv.2611.39387` | arXiv: `2611.39387` | URL: https://arxiv.org/abs/2611.39387
  - **Claim:** Universal materials foundation models (`MACE-MP-0` and models trained on `MPtrj`, `OMat24`, and `MatPES`) predict energies and forces from nuclear geometry alone, failing wherever nearly identical coordination geometries support multiple local spin/magnetic states with distinct forces. Quote: *"In a general-purpose dataset of 84 elements, the high-ambiguity elements account for more than half of the atoms outside the lanthanides. The ambiguity also makes reference forces sensitive to calculation settings, so lower fitting error does not mean more reliable data."*
  - **Tested:** Geometry-only `MACE` (fine-tuned from `MACE-MP-0`) vs. magnetic-moment-aware models across five transition-metal datasets and an 84-element general-purpose dataset (`MPtrj`/`MatPES`/`OMat24`).
  - **Relevance to us:** *(Solid-state/universal-dataset study included for its general mechanism.)* Explains why inorganic-trained universal foundation models (`MACE-MP-0`, `Orb`, `MatterSim`) cannot be safely transferred zero-shot to open-shell metallodrugs, iron–sulfur clusters, or metalloenzyme cofactors: local $\text{Fe/Mn/Co/Cu}$ spin states collapse onto a single averaged PES.
  - **Proposed fix:** Introduces a data-driven "magnetic ambiguity" screening metric prior to training and recommends spin/magnetic-moment-conditioned MLIPs whenever ambiguity is high.
  - **Citation certainty:** checked.

---

## Not found

- **Multi-ion charge-competition misallocation in complex drug formulations:** Although `Miller et al. (2026)` proved that global charge embeddings misallocate local charge in di-halide anions ($\text{Cl}^-\cdots\text{Cl}^-$) and `Kabylda et al. (2026)` measured non-zero size-consistency residuals for pairs of charged monomers in `SAPT10k`, we found **no study testing multicomponent pharmaceutical formulation boxes**—such as a zwitterionic or polyprotic drug simulated simultaneously with explicit counterions ($\text{Na}^+, \text{Cl}^-$, mesylate) and narrow-HOMO–LUMO-gap conjugated heterocycles (quinones, nitroimidazoles, cyanine dyes) in explicit water—to check whether global-$Q$ or QEq/Fukui foundation models leak partial electron density from counterions onto the drug scaffold.
- **Explicit water-box size-extensivity scaling ($N = 10 \to 2{,}000$ waters) for single solvated ions under global-$Q$ foundation models (`UMA`, `eSEN`, `MACE-OMol`):** While `Vondrák et al. (2026)` demonstrated supercell-size charge-state collapse for quadratic QEq, we found **no published condensed-phase scaling curve** tracking single-ion solvation energy or ionic forces as a function of water-box atom count $N_{\text{atoms}}$ in `UMA` or `eSEN` to quantify whether node-injected global charge embeddings dilute or drift in large explicit-solvent boxes.
- **Spin-state splitting and spin-crossover benchmarks inside full metalloprotein active sites (`PDB-TM`):** While `Levine et al. (2025)` held out metalloprotein pockets (`PDB-TM`) for single-state force/energy evaluation and `Cho et al. (2026)` evaluated isolated mononuclear transition-metal complexes in vacuum, we found **no benchmark directly testing foundation NNPs on high-spin/low-spin or broken-symmetry energetics of realistic enzymatic cofactors** (e.g., cytochrome P450 heme $\text{Fe}^{2+/3+}$ / Compound I or non-heme iron enzymes) embedded in their protein environments.

```json
[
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
      "total charge blindness",
      "missing nonlocal charge transfer in local NNPs"
    ],
    "claim": "Established local second- and third-generation neural network potentials cannot account for global charge states or long-range charge redistribution in ionized molecules and clusters unless coupled to global charge equilibration.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Teaching a neural network to attach and detach electrons from molecules",
    "authors": [
      "Roman Zubatyuk",
      "Justin S. Smith",
      "Benjamin T. Nebgen",
      "Sergei Tretiak",
      "Olexandr Isayev"
    ],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-021-24904-0",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41467-021-24904-0",
    "kind": "journal",
    "failure_modes": [
      "total charge and spin-state blindness",
      "open-shell radical ion failure"
    ],
    "claim": "Conventional coordinate-only neural network potentials parameterized on neutral closed-shell molecules cannot represent electron attachment, detachment, or open-shell radical cations and anions without explicit spin-charge equilibration.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "SpookyNet: Learning force fields with electronic degrees of freedom and nonlocal effects",
    "authors": [
      "Oliver T. Unke",
      "Stefan Chmiela",
      "Michael Gastegger",
      "Kristof T. Schütt",
      "Huziel E. Sauceda",
      "Klaus-Robert Müller"
    ],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-021-27504-0",
    "arxiv": "2105.00304",
    "url": "https://doi.org/10.1038/s41467-021-27504-0",
    "kind": "journal",
    "failure_modes": [
      "total charge and spin-state blindness",
      "singlet-triplet and ion input degeneracy"
    ],
    "claim": "Standard machine-learned force fields ignore total charge and spin multiplicity, causing exact input degeneracy and failure on species such as singlet versus triplet carbenes and molecular ions.",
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
    "doi": "10.1039/D4SC08572H",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D4SC08572H",
    "kind": "journal",
    "failure_modes": [
      "total charge blindness in neutral-only models",
      "charged conformer and proton affinity errors"
    ],
    "claim": "Coordinate-only neutral potentials like the ANI family cannot distinguish anions, cations, and zwitterions, and even with neural charge equilibration AIMNet2 shows lower conformer recovery on charged CSD crystals (70.9%) than neutral ones (81.4%) alongside 3.33–5.71 kcal/mol proton-affinity MAEs on PA26.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Broadening the Scope of Neural Network Potentials through Direct Inclusion of Additional Molecular Attributes",
    "authors": [
      "Guillem Simeon",
      "Antonio Mirarchi",
      "Raul P. Pelaez",
      "Raimondas Galvelis",
      "Gianni De Fabritiis"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01625",
    "arxiv": "2403.15073",
    "url": "https://doi.org/10.1021/acs.jctc.4c01625",
    "kind": "journal",
    "failure_modes": [
      "total charge and spin input degeneracy"
    ],
    "claim": "Coordinate-only equivariant potentials fail on multi-charge and multi-spin datasets due to input degeneracy, but directly embedding scalar molecular charge and spin attributes into TensorNet resolves this degeneracy on isolated molecules without explicit electrostatic solvers.",
    "evidence": "mixed",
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
      "charged and zwitterionic conformer ranking failure in neutral models"
    ],
    "claim": "Neutral-only ML conformer rankers and force fields such as MACE-OFF23/24 cannot natively rank charged and zwitterionic drug-like conformer ensembles without explicit partial-charge conditioning and charged training data.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Assessing zero-shot generalisation behaviour in graph-neural-network interatomic potentials",
    "authors": [
      "Chiheb Ben Mahmoud",
      "Zakariya El-Machachi",
      "Krystian A. Gierczak",
      "John L. A. Gardner",
      "Volker L. Deringer"
    ],
    "year": 2025,
    "venue": "Digital Discovery",
    "doi": "10.1039/D5DD00103J",
    "arxiv": "2502.21317",
    "url": "https://doi.org/10.1039/D5DD00103J",
    "kind": "journal",
    "failure_modes": [
      "open-shell radical blindness in closed-shell MLIPs"
    ],
    "claim": "Closed-shell spin-blind organic potentials MACE-OFF23(L) and MACE-OFF24(M) fail to reproduce the energies of isolated open-shell radicals formed during bond dissociation and chemical reactions.",
    "evidence": "failure",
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
      "spin-state blindness in closed-shell MLIPs",
      "open-shell radical reaction failure"
    ],
    "claim": "Closed-shell MLIPs cannot distinguish spin states or accurately describe open-shell radical intermediates and homolytic reactions unless extended with spin-polarized equilibration such as AIMNet2-NSE.",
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
      "neutral-trained MLIP errors on protonated drugs",
      "ML/MM polarization imbalance on charged solutes"
    ],
    "claim": "Neutral-trained ANI-2x and MACE-OFF23(L) lack accuracy to resolve sub-kcal/mol conformer populations of protonated phenylethylamine ligands, and naive gas-phase ML/MM substitution degrades aqueous conformational free energies below classical fixed-charge MM.",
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
      "charged versus neutral force accuracy across pretrained MLIPs"
    ],
    "claim": "Across 15 pretrained MLIPs tested on SPICE, model size and dataset scale outweigh explicit Coulomb terms or charged-molecule training for short-range force accuracy, with neutral-trained MACE-OFF23(S) showing the lowest charged-to-neutral error ratio while charge-trained AceFF-1.1 and FeNNix-Bio1 show elevated charged/neutral error ratios.",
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
      "electron alchemy spurious like-ion bonding",
      "global charge conditioning local-charge ambiguity",
      "inconsistent rDFT versus uDFT dissociation spin reference"
    ],
    "claim": "Foundation models that specify total charge only as a global input feature (UMA, MACE-OMol, and Orb) fail to disambiguate local atomic charges and predict spurious covalent bonds between two like-charged halide anions (transmuting two Cl- ions into neutral-like Cl2).",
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
    "doi": "10.48550/arXiv.2611.06237",
    "arxiv": "2611.06237",
    "url": "https://arxiv.org/abs/2611.06237",
    "kind": "preprint",
    "failure_modes": [
      "charged-fragment size-consistency residuals",
      "global charge coupling across disconnected ions"
    ],
    "claim": "While SO3LR Tauri accurately models biomolecular dynamics and amino-acid side-chain pKa values, size-consistency benchmarks on separated SAPT10k fragments show non-zero energy residuals for charged fragments across UMA (including like-charge pairs), AIMNet2, MACE-POLAR (largest on opposite-charge pairs), and SO3LR-T-M.",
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
      "Kareem Abdelmaqsoud",
      "Vahe Gharakhanyan",
      "John R. Kitchin",
      "Daniel S. Levine",
      "Kyle Michel",
      "Anuroop Sriram",
      "Taco Cohen",
      "Abhishek Das",
      "Sushree Jagriti Sahoo",
      "Ammar Rizvi",
      "Zachary W. Ulissi",
      "C. Lawrence Zitnick"
    ],
    "year": 2025,
    "venue": "Advances in Neural Information Processing Systems (NeurIPS 2025)",
    "doi": "10.48550/arXiv.2506.23971",
    "arxiv": "2506.23971",
    "url": "https://arxiv.org/abs/2506.23971",
    "kind": "conference",
    "failure_modes": [
      "discrete global charge and spin embedding non-generalization"
    ],
    "claim": "UMA achieves strong multi-domain accuracy by injecting discrete global charge and spin embeddings into every atom, but its authors note this discrete lookup prevents generalization to unseen net charges or spin multiplicities outside the training range.",
    "evidence": "mixed",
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
      "QEq spurious charge transfer",
      "metallic overpolarization under electric fields"
    ],
    "claim": "Machine-learned charge equilibration potentials inherit classical QEq pathologies, exhibiting spurious nonlocal charge transfer and metallic overpolarization across varying charge states and static electric fields.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Integrating Charge Equilibration with Equivariant Machine-Learning Interatomic Potentials",
    "authors": [
      "Martin Vondrák",
      "William J. Baldwin",
      "Gábor Csányi",
      "Karsten Reuter",
      "Johannes T. Margraf"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00553",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c00553",
    "kind": "journal",
    "failure_modes": [
      "QEq spurious charge delocalization with system size",
      "collapse of distinct charge states"
    ],
    "claim": "Augmenting equivariant MACE with quadratic charge equilibration captures localized charge states in small systems and water clusters, but increasing system size triggers spurious charge delocalization and a collapse of distinct charge states.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Fragment-Constrained Charge Equilibration for Charge-Aware Machine Learning Potentials at Electrochemical Interfaces",
    "authors": [
      "Akhil Reddy Peeketi",
      "Blas P. Uberuaga",
      "Travis E. Jones"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2604.27910",
    "arxiv": "2604.27910",
    "url": "https://arxiv.org/abs/2604.27910",
    "kind": "preprint",
    "failure_modes": [
      "global QEq spurious inter-fragment charge leakage",
      "electrochemical potential gradient collapse"
    ],
    "claim": "Global charge equilibration in charge-aware MLIPs forces electronically disconnected aqueous ions, water molecules, and electrodes to a single electrochemical potential, leaking fractional charge and collapsing interfacial double-layer gradients unless fragment charge constraints (Soft-FQEq) are enforced.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A Charge-Consistent Long-Range Machine-Learned Interatomic Potential Compatible with Quantum Linear System Algorithms",
    "authors": [
      "Da Bean Han",
      "Hyun Woo Kim"
    ],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c01621",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.6c01621",
    "kind": "journal",
    "failure_modes": [
      "QEq spurious fractional charges on separated fragments",
      "charge delocalization in extended organic chains"
    ],
    "claim": "Conventional QEq-based equivariant MLIPs assign spurious fractional charges to separated neutral molecular fragments and delocalize charge excessively along extended organic carbon chains, which is corrected by incorporating ACKS2 charge equilibration.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Fitting quantum machine learning potentials to experimental free energy data: predicting tautomer ratios in solution",
    "authors": [
      "Marcus Wieder",
      "Josh Fass",
      "John D. Chodera"
    ],
    "year": 2021,
    "venue": "Chemical Science",
    "doi": "10.1039/D1SC01185E",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D1SC01185E",
    "kind": "journal",
    "failure_modes": [
      "aqueous tautomer ranking errors",
      "element coverage and basin-offset errors in ANI-1ccx"
    ],
    "claim": "Native ANI-1ccx alchemical free-energy calculations yield a 6.7 kcal/mol RMSE against experimental aqueous tautomer ratios in Tautobase, requiring direct fine-tuning on experimental free energies to reach 2.8 kcal/mol RMSE.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Modern semiempirical electronic structure methods and machine learning potentials for drug discovery: Conformers, tautomers, and protonation states",
    "authors": [
      "Jinzhe Zeng",
      "Yujun Tao",
      "Timothy J. Giese",
      "Darrin M. York"
    ],
    "year": 2023,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0139281",
    "arxiv": null,
    "url": "https://doi.org/10.1063/5.0139281",
    "kind": "journal",
    "failure_modes": [
      "tautomer relative energy errors",
      "protonation-state blindness in ANI models"
    ],
    "claim": "Pure machine learning potentials ANI-1x and ANI-2x cannot treat protonation-state changes and yield 1.73–2.07 kcal/mol MAEs on TautoBase tautomers, whereas the hybrid QM/Delta-MLP QDpi achieves 0.82 kcal/mol MAE and handles acid/base chemistry.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Efficient and Accurate pKa Prediction Enabled by Pre-Trained Machine-Learned Interatomic Potentials",
    "authors": [
      "Corin Wagen",
      "Arien Wagen"
    ],
    "year": 2024,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2024-8489b",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2024-8489b",
    "kind": "preprint",
    "failure_modes": [
      "microscopic pKa basin offsets and continuum-solvation limits"
    ],
    "claim": "Combining AIMNet2 with implicit solvation and empirical linear calibration enables rapid microscopic pKa predictions across SAMPL6/7 and drug-like heterocycles with near-DFT accuracy, though raw NNP deprotonation energies require linear scaling and remain limited by implicit solvation and coupled tautomerism.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Tautomer and Conformer Workflows Now Available / Tautomer Search Benchmarks",
    "authors": [
      "Rowan Scientific"
    ],
    "year": 2024,
    "venue": "Rowan Newsletter and Documentation",
    "doi": null,
    "arxiv": null,
    "url": "https://docs.rowansci.com",
    "kind": "blog",
    "failure_modes": [
      "aqueous tautomer mis-ranking for close-in-energy drug tautomers"
    ],
    "claim": "An AIMNet2 plus CPCM-X(water) tautomer workflow yields a 2.10 kcal/mol MAE (2.99 kcal/mol RMSE) on aqueous TautoBase and sees dominant-tautomer classification accuracy drop from 89% overall to 77% for pairs within 3 kcal/mol.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Fast and Accurate Prediction of Tautomer Ratios in Aqueous Solution via a Siamese Neural Network",
    "authors": [
      "Xiaolin Pan",
      "Xudong Zhang",
      "Song Xia",
      "Yingkai Zhang"
    ],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00041",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00041",
    "kind": "journal",
    "failure_modes": [
      "aqueous tautomer ranking errors in DFT-trained NNP plus implicit solvent"
    ],
    "claim": "Combining the ANI-2x potential with a DFT-trained deep solvation model (MolTaut) still leaves a 3.15 kcal/mol RMSE on experimental aqueous tautomer ratios, motivating Siamese fine-tuning directly on experimental Tautobase data.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Efficient Long-Range Machine Learning Force Fields for Liquid and Materials Properties",
    "authors": [
      "John L. Weber",
      "Rishabh D. Guha",
      "Garvit Agarwal",
      "Yujing Wei",
      "Aidan A. Fike",
      "Xiaowei Xie",
      "James Stevenson",
      "Karl Leswing",
      "Mathew D. Halls",
      "Robert Abel",
      "Leif D. Jacobson"
    ],
    "year": 2025,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2505.06462",
    "arxiv": "2505.06462",
    "url": "https://arxiv.org/abs/2505.06462",
    "kind": "preprint",
    "failure_modes": [
      "tautomer relative energy errors in ANI-2x",
      "multi-task inorganic-organic training degradation on tautomers"
    ],
    "claim": "On 1,499 Tautobase tautomer pairs, ANI-2x yields a 2.9 kcal/mol RMSD while AIMNet2 (~1.0 kcal/mol) and Organic MPNICE (0.49 kcal/mol MAE) reach chemical accuracy, but co-training Hybrid MPNICE on inorganic and organic data degrades Tautobase MAE nearly sevenfold to 3.36 kcal/mol.",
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
      "biochemical proton-transfer and protomer energy failure"
    ],
    "claim": "Standalone ML potentials—including ANI-1ccx, ANI-2x-D4, reactive ANI-1xnr, MACE-OFF23(L), MACE-OFF24(M), Orb-v2, and Orb-v3—perform poorly across most isolated and microsolvated biochemical proton-transfer reactions compared to MP2 and Delta-learned PM6-ML.",
    "evidence": "failure",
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
      "explicit-water alchemical tautomer free-energy error and non-repeatability"
    ],
    "claim": "In explicit-water alchemical tautomer free-energy simulations, ANI-2x suffers run-to-run variability up to 0.8 kcal/mol, ~6 kcal/mol average error, and inverted tautomer preferences, while MACE-OFF23(S) converges reproducibly (<0.3 kcal/mol SD) but still exhibits ~3 kcal/mol RMSE against experiment.",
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
    "doi": "10.48550/arXiv.2505.08762",
    "arxiv": "2505.08762",
    "url": "https://arxiv.org/abs/2505.08762",
    "kind": "preprint",
    "failure_modes": [
      "high ionization energy and electron affinity errors",
      "spin-gap errors in global-embedding foundation models",
      "missing intermediate-spin and limited metalloprotein coverage"
    ],
    "claim": "Even when trained on over 100 million hybrid DFT calculations with global charge and spin node embeddings, OMol25 baseline eSEN models exhibit errors as high as 200–500 meV (4.6–11.5 kcal/mol) on ionization energy, electron affinity, and spin-gap evaluation tasks.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Exploring Meta's Open Molecules 2025 (OMol25) & Universal Models for Atoms (UMA)",
    "authors": [
      "Corin Wagen",
      "Ari Wagen"
    ],
    "year": 2025,
    "venue": "Rowan Scientific Blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/exploring-omol25",
    "kind": "blog",
    "failure_modes": [
      "ionization energy, spin-gap, and solvation limitations in OMol25 models"
    ],
    "claim": "Early practical tests show eSEN and UMA excel on routine organic and Pd-catalyzed organometallic geometries, but confirm that 200–500 meV errors on ionization, electron-affinity, and spin-gap benchmarks necessitate explicit charge, spin, and solvent physics.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data",
    "authors": [
      "Sawyer VanZanten",
      "Corin Wagen"
    ],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-3stpx",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-3stpx",
    "kind": "preprint",
    "failure_modes": [
      "main-group versus organometallic electron-affinity accuracy gap"
    ],
    "claim": "OMol25-trained eSEN-S, UMA-S, and UMA-M models match or outperform low-cost DFT and SQM methods on experimental single-electron reduction potentials and electron affinities despite lacking explicit charge/spin physics, while unexpectedly showing higher errors on main-group species than organometallics.",
    "evidence": "counter-evidence",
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
      "catastrophic MD crashes on condensed-phase redox couples",
      "redox potential errors without polarizable Fukui equilibration"
    ],
    "claim": "Global-charge-embedded MACE-OMol and UMA-S-1p1 fail catastrophically during equilibration of explicit-solvent redox MD trajectories and yield poor redox potentials, whereas MACE-POLAR-1 with polarizable multipoles and learnable Fukui charge/spin equilibration achieves 0.60–0.64 V MAE.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials",
    "authors": [
      "Yicheng Chen",
      "Lixue Cheng",
      "Yan Jing",
      "Peichen Zhong"
    ],
    "year": 2026,
    "venue": "Precision Chemistry",
    "doi": "10.1021/prechem.5c00258",
    "arxiv": "2510.24063",
    "url": "https://doi.org/10.1021/prechem.5c00258",
    "kind": "journal",
    "failure_modes": [
      "pure electron-transfer and multielectron ion redox failure"
    ],
    "claim": "MACE-OMol-0 and UMA match target hybrid DFT accuracy on charge-neutral proton-coupled electron transfer (PCET) redox potentials, but suffer diminished accuracy on pure electron transfer (ET) and multielectron transfers involving underrepresented reactive ions.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking physics-inspired machine learning models for transition metal complexes with diverse charge and spin states",
    "authors": [
      "Yuri Cho",
      "Ksenia R. Briling",
      "Yannick Calvino Alonso",
      "Rubén Laplaza",
      "Clémence Corminboeuf"
    ],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/D5DD00571J",
    "arxiv": null,
    "url": "https://doi.org/10.1039/D5DD00571J",
    "kind": "journal",
    "failure_modes": [
      "transition-metal spin-splitting and frontier-orbital errors in geometry-only models"
    ],
    "claim": "Purely geometry-based ML descriptors and GNNs (including structure-only MACE) perform poorly on spin-splitting and frontier-orbital energies across mononuclear transition-metal complexes unless augmented with explicit charge and spin embeddings.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Role of spin-crossover phenomena in DFT training data for robust machine-learning interatomic potentials",
    "authors": [
      "Zhenyu Zhu",
      "Museng Li",
      "Rong Fu",
      "Shunbo Hu",
      "Yin Wang"
    ],
    "year": 2026,
    "venue": "Physical Review B",
    "doi": "10.1103/q6gr-35vw",
    "arxiv": null,
    "url": "https://doi.org/10.1103/q6gr-35vw",
    "kind": "journal",
    "failure_modes": [
      "spin-crossover PES discontinuities and SCF-trapped force outliers"
    ],
    "claim": "Artificially constraining spin states in DFT training sets across spin-crossover regimes assigns conflicting, discontinuous forces to nearly identical geometries trapped in spin-compromised SCF states, producing severe MLIP fitting outliers.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "When Is Magnetic Information Needed in Machine-Learning Interatomic Potentials?",
    "authors": [
      "Yanhao Deng",
      "Cheuk Hin Ho",
      "Mengke Li",
      "Lingxiao Li",
      "Bonan Zhu",
      "Zeyu Deng"
    ],
    "year": 2026,
    "venue": "arXiv",
    "doi": "10.48550/arXiv.2611.39387",
    "arxiv": "2611.39387",
    "url": "https://arxiv.org/abs/2611.39387",
    "kind": "preprint",
    "failure_modes": [
      "spin/magnetic state force degeneracy in geometry-only foundation models"
    ],
    "claim": "In an 84-element universal dataset, over half of non-lanthanide transition-metal atoms exhibit high magnetic ambiguity where nearly identical geometries support distinct spin states and forces that geometry-only foundation models like MACE-MP-0 cannot distinguish.",
    "evidence": "failure",
    "citation_checked": true
  }
]
```

---

Sources the model reported:

- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGr1O30i6H_pb91XmJt6Z-nhcxyy6ozACFvUllHHdIOGx7P5eNoUX8NRKneSxq_05G4dfvfL-VeCh5GLBu_r1XwHFKFQWpW4plzT78TWwxrgLY-8D_u8kjW_7KXULDzvpTSh_nBqcWeELfvrQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGrjvwEu6vR91voYVF65u8LWwlxUt038ky2bg5Au7bNt4EIrOLQv4oFkAfxGfqMqGSIJXoypgFGIDjrK1r0z1vXIL-sUZZcJ4qnIBt1HmMoHZ1RV1H0bPu7)
- [aau.dk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE4KMSWU7NSGD0A5QkkYt_ckhq0aeUcUYdSlAAsCW6bSTzYo26eAseM6xRom18WzPOEHo_mITZowdpnmQe1ugGPB27QUkHwmOTkMZCMbHdkomyjvuC5S5NWWJq_C37EZQxFeWyhX4Es5LxwYLZ_oBv2KOZ6eeS4sVtfA5d1ZexgudygATjwLkc0DTEs1bT1GmNReTStz_PvyDMk7Q==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEVf-vpqLt_06d95xbHuKXXxEEmEkFHrkhvjrUNo8_PDeTC1FvSom86ZyXBHA17lErcaiicbam3JnyhaktLEtfSpNf1qiJkgKHIHquF5QHH3yun5jIgSsrb_VFZ)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFPEBnHB8kxEjyJijti3qXuk5KaNlyynDQNY1ohd80euxsL9lXuWosMKMOBAhfK5khPAaoHlnDXsuYpPCIXm7af4HybUvMIuH4EqVfd2gphm4-KjlFfrg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUmQJQB6qHFj4ekqYFt30oi5Bmwski8adEyRRbVACWUOc1_giNakwkXBIDljFzW4btCrKRlIDgZnImDmf7ADYO4nl_4_T8vuXeY-_Um6Y8w5nWaHP7QOF9CvpvXi7x6BgH1Xt-ZN1NNDWlIXyqKEBruMiWowq33oO_-CynySmpDLL0SINAK1zWqTcxj_-iTDg7-tPhZ3ApJLP4fK3mvpcX_8X7TxPVuPYrTlB8KQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEd_0pYI7ZSWX3sdpGaeFdE6EqVzQ3Prg1FtpVG4sphPbjyywyl8AjlOtJLUm4HwNC8SU4POJlDhylA73fJMhTAkxY5AjWN-ot5xW5wWEG8FCxXP0lTlSFspDx1SwNnwQZKbqFmx3b1sUM4P6AUjytKNPOaacpv8slznMStsm28Od3vnY_EogSYu5QngXkh3aumYD1ctZA9rOnLii4FzwRuV42245M_5K85KoY3b8g_OnT4r__CbUDjtSb-XJ4zAMKXoUXY_z87FDjPD4_Jw5qOfR_bveZEDnGtPJd-P0QoR21_ElJTJdIX)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMoUmlzPjMCDLQtQRJH_ErNNx6Jj61HA9xg-cIqy-hcXnXlHcRXAYenI-Q-vqQFYokkUlN-3PRdoE0PVaMzuwvWD1X6hO5x9m30D7wHUy4uYrEaDKrPmQ0L0Ip9R-e)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHWjgSLtfkM6hHcXgr7yG2-GcR-xv6hU3PTeHLnRJOJadOj0mQdz_897tw28S70WRBEboR2fttt6hhBThpgrbV5WDtXuPNyqBSYNz9Qha8-o7FwoYgj2pot491QOsjA5P98bTrZfbGFTeq_adz9pXyhbYBg3EIuB_cST7IZDQ-0Eo4-dLDrHVty4KFiXcAWr9ak-BSvcmBP80o3Da8VRKJ5SpEnKvHXRuujsEawjBFd)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF2hZysP9hE7BGHz6wPVSwlXExA0y5ZuSC2dXRavbMIyKdRyykvpUbuDdnejWMsko1Fxw1-DuPZelt0DY5vBUdGzYBmXY1QVTiyuA97GEvbDFXSOquI4nldOVjPkaYvgg==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-0_kCWgxAh5hv0SGE2s3DqSKSmdIJZF6siTOcIDoV-0O8hQWfhJnAUysyqJDIVlTex9AlKCCppXZP6NjlSw_J2cHrqhp-iWM2aKCpvYN1HUC25b3Ce7zp_ThC7tEGj0iNTYaxJ-CI88butd1lWwG-zEXp0R2WefcFSIbugBHsO6x1pzAYTeFpbVAyvlS7sKV6RDDI_hgoMSnHPtWuVMYQhB3QTA-nAGc2Y7v4yyRXMPUmUVq07EOit7rezu7l8z05)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFd8bW870mrOCEi6u9duG0toslt1bdne9Q4lCNjnlq7J_3BbfAzYP4pJbCQ8w32LfOxdSRS7dk3jR9jFkXVGpdJPOVOisxwayio3zSTNsJiuJkmqI7-5RF7h6iXPs1eCUg=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS_8du8CuKzAlQeLeIxVDxZlm6kbtY3BHkezGCInIBveodOjodKl6l9tq-PTnwg6eBoyR72BGeHHwam6Q3Ov4ceCowZozARRlxT0cmNtdxFh8D3OTOJzSgPw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF5omWcFa0B2AVYeGSq-afNBglo0p1e92YTpoWPORYN0EdyGd0AUfdXDGv6E9UxFrQVIw7YuwrCH1XgRA67y6Hwfd-oZiGmbn75RbxHBe4MoEtrYTunLqj2fra7tPorTUzVp54lV_3EuA==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG-nQGSQJNwzCqSK1G9mAhR14WP40jkCdZ2oAJvP6qOp_JCgpjpaIrD_4QYxylgmQgdTr2UeURg0UMTCGo0K4VtFPVlC5vwmxUMvt3nFZLW9niloQR9OFU2LFDN3Nfc0osBoRA42TzwuApFy5CfTacqF7_4oXEdld1aJwafL5E7_A8yn7XbSxr6n1pUQp0Ohd_WhEkoW8fN)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF6S2uCcHXBW3uDKFRyf7l_feCCR1APzPM9ewxMzdP6UT-CoYn7gzB8owo-j_TIA8KPHwFBgdKqjm9Jkl7N6wvZ0NHTchUtpHCOFvxqmFlmvJaEeJ2zhgCRHH7PuFw9OpugkepzuoLL1uokQOIVREMGV8XuUo_BOGM9MnJkmVcra0XXa6J6rSBBKXu2I2gOTp2NWAJ8i1AtnnkEXs8=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEHaYwJ9tlbSyZ9b1aXV_W9DLZFccjVgmkECSc4Jtl8_-BpYhp0aFKirbwwv7AQlei7Han6fM43DN6UBVUgowBlzCjdNazh0gQ2Lb-MRI5f5gxox3mn8evmUOad7plR-zIv4PCcukd7NA==)
- [olexandrisayev.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVQDLgkviewgOpRPC-bveE2xFtUoJR8x70a3amuRmlfuwtdbpXbLgAZoAUtCSiauiO1xWLI3_1JLNAdwxXb0X9zU0ybuCmak_18KxUe3Uh-E7n0wMr1gwgK6y8aD10i4C4C1TWnhD4BKi-8YJm7VM=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVqQGeflfh7k-l2OAxmUbyM0YIMszYyGRVSNCjycWhmOXZh8a8s6hFLLyNKki_k8mONySDzoeHI-v7hV9tRVF5R_NdUqHXAxI4K4wlPQi9Y3GQyvUof5WJQiO2Gfe6RFeYoFbyyJM1Bq0kQ9bjw1BrK8WU26_P0VaxqtmAuYw=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEqBpD0xXmP1eGNCSmm6HIaRbu643kwn9wkaSgy5HPcEWW_AJjCmpoZpOuEFTyptOye3vWzzN3-_wprPERMjaM9932imZE7TrBH6FK9s9AwyDAysWDs_e7SuTxbztis2yo0JeOLkHSwm0QVOvObiPl_WLTjL-VbQKttEo8roe3LjTJ-GWwjvR8-Al-t9utXVhCbloIerffTKxyomYj25htmWfLYoiZ67dfnvMdOi6SJ5cq-vs9TTfClcTx1zKphxONyKfpJ_Go3rZG9d2ooFQ4O)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEBpz95O8B4XjsK5vAlPogXMu2uI8sQCVtlcbsu5gecUbXYkxoIDfLNMd8eexK5EBRzDCdEazFrLW-bwz4f0UjWFAgmgx-ilxNRvSWgUCZsLaWjDVMiQem7ksFmUDRHKtqtZOx38rZP-ARvOH_zwUXU5-kvlzPT6h1MkYo2TfFl25oQThUWvRt0uA95Lwk0LxCNZ_3BIBb3eLBSE4vo1g==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG4t80akdPUF6EWiy_i_8Wp9A9tt8H35c989p3sA1CvMLz0EOT3IitGlsthXA6kDyAMxAP_vgFBrNmy7T_BqOhU0E3s6p1MUMUEdaHbxUCgI9FgeuSyst4iYcueSyVk41IqWR0Dbtwmce2q45jmg9kbInU7YiDF6ZElgH8UMlYZVRlSKUQrkisHu4Dz80sQQhOiwNdUBryQaflxYsn5)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-QpIIpOTG0XTMefp9dK3rG05asSboGZ_njPaFk-1hEILF_i7pvqw0WIkXLVnbKEnVbsKXGSvd_llt9jpIkUr0Ymty0KdYpgNz6XbqSevsSTaMH-mF5w==)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEq_aIVpcX7ZUJ3j6CXZZsTwprrSRW-rQURvaDpGo3Vc4GbW2hdxOun8cbxHxNZ3jyvFfGtyWl5zfRsG1RdW83JaDCB2prLW3UCTxpY4pY7Kw47Vlbxmg4xbkw9Y10S1SA63U35uHMu-eLeI7U_LhkFuCvIP3JLEiA=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHFsRJ4uN94U1ySqd0AFDX8pCLcrH9QS1nWCmfC_hm53zUHzup91o5c2S6Gg9Wv80wV9Ry-i3bY42POBhyn3_RxrPXSUBaJyUvUAGIS8yiBjEHUQfsga1NnfVqo4kMLgg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHEyEJ_htKfYWQrwzfeD-kTaTrGPyOTv-rw83Ypn1v82IK3bpZu7jtiET2lqLuT1iAqA7rZ_dIrePc81_XsFMHVxnxZmxLvPOzWxMMcaCalwOl362zadD6vFtEb3O_UWkxSu90oS3_PKFF7vg==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHdrDdPR_DZN44o4yW6l0F9UfDZ5S9ptgW4dSLhxKjqJULkSfkiHEZBNPg8VWJEGQtqarsueQrWST_JsQULBDpDapen8lHeSTVyUDtP2Gp2fjgB1kQkZu9lWJRUmo-736Z_ROSVTkRXjNhK3Ig-Wx9utUCzbg7i5k--oTlgNsEC7V_1K40J7KjA7jC9Uz9NV8-l_yktoBaGI_MmTcE=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEL5qa8QzwweeG0wu6ta3x_EDDBYh_ZhMU50OlCAprn-3udYJyluR6VZSObiHzYqUD8FWvuS5xC5KfEpqBYGRgcD3tptTVNxlpWmpqLydvK1iFm84BOKdE1efqthTx292vJo8_SNmG4Ii43xoHUYV0=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcHFyJtPaY77nAat1byf5bnlulLulyHtYVzwJFcsT8QVLSDCdlTMx_-e3Vr7O3MsUwH4bwROTdy5cWhZffNMZ9P45umkUH2koIv4yhFIB8lQq2VjfOraKA_6mHysEENY_RlsATJajIDXWs2cTXqUceF1v8YXCYEwo1hc6ph2k0k33qHmGfzIy2SD-YWuUVO6xLhTKxQs2rYmjZ8mo=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGWOXta9nS0nSajyyRrv44qSBSZdopdw08rYih2k3i9eIMbsQBvzw_hz3-9XLYKvevCkAz9K1fcT62PiqiEtyPSQfWLTWW9NIOTsjufnsKIwFP2i7D19JY7d-OvGTR2bokJFfL5qpCjtnVsqP6VSCPF3_GJ2tyeLz1-vOb0g1vfRERMan9IQJpDUvCqHDZXskMxvqN71H3qgvSzag=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFJI06gu7wU7bLCwXL5IPJ6fg4LaobQhsO-vBzsFGK7HR9duQuu72MUsyccYWPrUIi8CNTHlF1vpz25cGJ9fjEuLXBmu5kxV6Z0Ghr7XrKswh-JjtapQws82JH6rg-GPC1Vw0ZhLOfsKEfr9H4Hd4v6fIENV-eY5m3jVT99whTbDo9dWsyuTfD1N4UprYYaqO0D8Uvr-70yJlZ9C1VWs1POcXQ=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHoSuACk-9vROq5OqjCkTDOf5cZeBykganGiAywtLJjia2UE22w2eZeaJfXJ4D-0xlM9ES_S51bcY4lLgs-l6QaU8wxQdWDh_HFaZREwZ8s_WpX3pc-_8gNd-tRF9tajAys_tBMr9WgWGeuizw7deIlxgLqIm2kK9G0bodnhpCTE9-qBBtyHZ_yBaIwzmw4a-afP_k6kI_FywYNa7Q=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGsCcLKgBB1uSZ0VvyTotNZobAlp3ZNEjb9TIUZHD5RnfeUfjezrfC52EZMRfhf58PoX08zDZUzwrSzgbvWM3x0PhQJMA91NL4f3qRyc_CeM7QxYVwVya0ulgYdDC5ASA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtgShVzZsi-m8uqeliVlqqculdhSeBke7m2SPcIOfSQfqcPUuaaylQvq4knn7npqUKQARnJ0IzDgtaZQ7J-v584r5fqrSZ8diCRXpZ-9FR_v0cpmOX7g==)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEztHzqDt3Y64OTP8V9OaqgfMpLdBaDr81NRMPW92VkQqvMh-01zxXLPge7E96yyx3b4cQRxLXzviIprzktwob1PcNF4g1qx9eWBkSKcl7Pa84rmYpLjvOY22WtZXU--KQ3wfG32p3QFBH3PpNYGkur_cFj_NxBTkjPtrlQYL83CGMbWKO6S2ZuA5D0txhwMe8hftsQ94o=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-nN18jOVusnUWb_lnrH9UBCuc1AUarywBtVo-6qOsbIK0I4zI-aW_FY0DLgLVa1K0hvOP3_nrvkaBbAcYuRjq6jAqJ22_p70Ebid2bH4_9x-i30I4Oc08ovws18FGclrahoAN2wsaCEc8K2-xB-Q-6wYadmyiMtFKmbGTTOPoSy-961lirGi6Kh5fXYmhURls5RDCDI4=)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRltVoV5hwOnOWekOYKgaRnMMKL-LcXGKwVX41l_HIx6WNmnu2KM32Kz7j7Dz4KslsvC3ioxZBLfAwWN81wDsqtqr4ZFSlTj6lmEAR_KC5QKZ8TNHyiJry6_Ud6-qz1FB_jRRWITQcyo0S5E5m4aJ7J46Lc7p6L1pohmGvOxFlU5RUVmVD6x_R)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNXuufjR8R9E5fU99ms1yqIZEt9IyIyMDBPEaPuwZ4DvJZghj3tiL1tGOxTes3yG3bLbwO55qxWMwJzw-PE9QNRslwYwK2OmvmfJfLjTEFY9Px3wh5CFNW77QWnXh-Nw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEftLoC5xPl38F09angzOblr5Oi8MkaHGqAq95GStvMAcD22SpDcr1IFXhDjCeGPF8fzwJ0CtfFX8bF0gjdnxkaT7Dp7PN4Qi9arp_rpxxDV6avwaObGuD6Ooj0Lx2-cirIMug85ObQLDk55mFE)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHoQol67kfBghreYjkdLC27CBcLWTuzkxJh8L0fD8iUYoTOlW9QgmxrZEpAGcDUYTTmmg_TksjB_dYob-poJW9g9nZLZmQMsHIiKTp2aDt26wxmjA0cjUXsnPnkyEmOMvgmWrGFpZqwIL-vqEVTwd5C3bRsg_1FcAAR0OdQSStj8elXykqkCo9dYNaJlgQyc8cfr8VAyGQfKds8r2zokcRKyGsSI3jpY7mgekNH3DsPlDfFy2pSPU9R1AmLDP-vQw==)
- [github.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQET63julIa8TDdVt6JjDadcMhIiv8P_MYjyh0PCtSzKFAGFn317iWF14D02ZnshP9HmQKbXvvLbaI-7UXA_2dX4mkX9Y1THtSRVt7UkElAh8pg5AGCOL-gN9I_vUsRYNxW1AnZ1-ois08NlsS2E)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8J6NAjpKvOYfIA4ysM3p7ItFGVmtqasomPyixrbtd_0ks2GiFc9gyzU0vOIq6mqD5LxX447KQoQ757jw9YsPPnhll7EnsUXdfAvQKR1UltDS0t9w24iAz_kdG7Ta3DWOGJw==)
- [manchester.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGE3EsMeTDKzkWb5IXGMDnUO6uZ6UwGLnUw1rBrUHH7akqTHaX7gxG7vRdHAk-ETBc0lg3EziPT60qPS04md-OUsfihY8aIH2ZDr_VQZvy34U_2a2VSbRk5qgoiPwYQI2bdigOzoGhqAtFfM0m_q5eK3KH2Wl3SILLaop4L9GH_K7GdN1JAazqNPEX7EQyV5V_yQZC2LLu7bRw05VwbhuX0FEYeedLlLaCH7w==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHffCsOxg55cLzwAk9E5knmKfPxqtYd60Pw8Zu9T9uZLSPi2btO2iiX92pM2wAfSm4Jh6MrVhT3GkwEKYHCkejLmSeSX6XeG2XY1u8njCxwY5bKV7S7ik8VnSNS6g==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEJ-pz60rdbrnI5aWEafMB9Ou4xY_w69NdDrwNHNzojXpOROw_L6RB-2zi4VLzdiEYl3KqKDg9HMFMrVVFK_fYcsTe9_ELI5PqBGzW4g7JAYB-9gw1pwz2uHp0kz6I49aUmfhrltfZl3FGEHw==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEwJbD4H-2TccNGkhrGXXKUf1yFvXWqPpAV5-yDmBPFr09V7KpG6e1VENPuaJbzeJRwUNU4thoLjgIddYezbZMga47xrFdJdRpDrSthJ_W_tgLoblD8rrGkpPSHzhiqG_50xpjyUp_ZWRRr8u7dST4=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkQ3dqqqY7kpSJ9JoO0a9wtE-5YxjAsWq5y5D89v62eGVe0lt0d7pWExyAW8BBjUp7ZfVb4EEohOmPDQs6CmWpnBBnqnVzwElEm1I_5v_aSOfap_j2iXvygD8RZ9E9Q1SBUV0P8bE4ZMcpii4giww=)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEtPbZAlnJ0HTDcJMeNU9zkNelwlgPN5aPfGcHYPJEFCHdTGfp36l-NAPemi7SQVjk2xIN9RWGMFoIHar-OS-9y7_vPjBQhgps7ggR0Fi8EebAW4d2r72p5lGOPJBOsFZKJXGRA3IQ5nToeRtNTWOa16oTBWsgBFpvi4ibaTD1fcMXjg_l05GLksS_-sPI92uK023MVKOVCgGx_CgIRrrTzXhh2muB66r_aDJbX_sfgts753qaHhAQZ2xIH3w95vyDyLS0YYRz_mZLvXlUF454mWSPsKI10HLGuAO6x7Q==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF8kbaRgbkfa4PASd7v3ll3fRsPUkaHEayC65H5sxLd7snZ_daNEQ_OeST_LFFag8wbF8f3kcqjq7I1f2xtlOVqDej_QUt3V7bJNH5zzAiEZfgAU4dG2foM7Pnad8AxejwX8SVCdFzHZryPCG0DO1-8iK5Eh_xXUnI3rmj-5fKVbSyQ5bvndxXez0ZFYtEX5tnZWyZ4n9Xo4cXT-V4W)
- [marklandlab.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFh8aT8-mjEQ-Iqby8gMzn0NMzMIh6qlWn5Wzw3KZuOyhtpfATE8Wfd_Kz4Gr7hycOyg-MwcSPlXsUTmr94zbc3Z7U6CcLoxE6VzB34ei28lTgRAGOr_H2rIPB-fIVM)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHX4FHPOfmwYYbkFa0n1QxnMB2MxDmkr9bE6bNOnSDzNoTHCQqlkJl8WE9NfXc4HB_f7eRPOeaiGpP-CG0O0AxW8-hhHjLCYtnBR9Rm7VgDawHH5c18-Q==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwTSC2y2wK4vQTK8XfzteCaEuyw7mDoI08agOCHSnTCTk8sllqSgLK-_JLc2uZKhVF99yXAXKzRljStAcpC-Mvp-GYH_52PxDOA41d2i3OsaemVyxK2gt1owuUSw8Pg1ikYHnrgjasfAHCm1hPuIYZv_Q379LSd5b3_6qygEXyKyA99FtENkN8Ff94U69JunevUTmyf_QL_sR-s8UsbxCX34t9KbeHzYeJB5ud7Mr0bMWA3USBagaw0zjbcKv77ciL-5vOkROzkqYk54e8s9nz)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtGS929zTyiFhxp16lbl3c6-Gd6Dph3OrypKCKq8X_eBG4G6lt36lDNMHDdIX2LH0Cirp3cKcK7Ryq86D2gTIU5YNQ73Mr8CR-sK3wwtidgZccaHYjh21vAjRO-UxEQapbbwEq27kDBH7Z8xXdCFBbrYJxazUCzTum0oSuM7_e_dDWSmwyjDdiQ4LH-5hj4GW3VmIBO07LvJbgfDdf)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFw1SE7OAR2xe_IkIxjtnzpeI60v8rKc8MZRuBoAw55VTP7B1ERZVM4umNdNvATA3mmXZKXswROjqh04VMjSmcVZcEYVen53TQFEdQxS2OWN0MifIPToJBc8s7zk2fNFf94zUiRK0UD5bpR-2zraFJBoYavnbkp48V41sAAi5YRpQ1w2r1Q8_cqDpAq7esaNCHR5q-dldEELgw7wKFZYWKs7Ic_HIdcOpYK7TbYhgIK8SYkLGCDAX0KC9o0ErV-wXu0zb6txHocdbVJtSaRvCsp)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGVD6VKEMn9iofar34cNmERdenFa9_ZS_yCg0HzdLflq5JHRb15B0TzSDRfwcV8hwtzJidvpykg58IOa-NPrBVJXYIiJSS94ZDAAF9EOytx_AuKZspnOwnQ430rPfcfM8A=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGu_6627c-omwS3Zs4vpyrMfaNMV9KGbsSVrXM9H9gldn1aI9afpzzzV7qsLOxmsaB6EAxDfcpbuYrY23DgaS_klOrBG5UCngUXLQmJGs3wv80XMcEy1-ByXweX0LIso9WosoGQ_NGT0g==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHe0-KbSx3RtC3OdJ9zfnNA9u38MPCjyW9GMXgHK8ljsZV4kAD-6KwviAvn0A8BNEaJ_6ktbCm36SzZIsaGIoZI7VgxCHOyfNOIx5fXJjQ0-AIf6J-ocXmUX2owpPE2ngVVMutwRJjaht9hL1ZqaPUz-3NlbdYmbVOpcVTQhnrOI_Islenuzq6QjEk-VZFgHrTBYWQm1z0IjmRu2DEwhQ==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGKnnvFOX4KsNCQdh8yb_VMPNTl-c5jdKVRd-dSZ0UIc2cmNPm-BreXHy4Yoag-jiVQ4ZuycqR5smKchKzY11GOGL6-uZSOvKYd5NL-nV5Xne1DuUjImoghRL7KKBXEDA==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmvmksYtnd0xKnu1lf8A97kD2A8OC1lZjrerdfMu15yCYaND8PyX0eJ3C5HnXpGgCzewWENTGr_VtqT1U90wYMrNtDcuiisgMIKNulLeLhOF9FkBXM7A==)
- [bifold.berlin](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsByY99vmEW-gGgUBCP9n6RQ7JQxWsEQRCWS9IvcNzxOFw1nakKealLhvo7mKMHc9GtchTcr7Ov7MsjgcifB9nzTPdiPA16ipk1RxGeKYoQaP8VS-NnevRz1JvmjRNoD7iEuQQWs_e3YJCpnUWrw0OTujuOGRSt7c=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHtNRiq5Ssvzj3jvFmGiUpyGQO0OQLS5F37Kzz9tQEN3b9Owya7X5albzU0z_x9eekuzlHuPGD5uHwQpV_4Khm5P1z1ztrwEN6gYgk8NVzsll1iz8TOSQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZXdAffdsQ4icCw_aWNe75P28bNsCxFOy8rdAQRgfzh0ksd5WKH1DsiBtbe08Yb99CJKzFspSxWFu9qJOwEYjOpkUxJ6s5b3ZhlG9wtGFoKfO4mO1ALtowvw==)
- [neurips.cc](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEQvcVzrlCJ-dcc4kowvR8XqnvQxqNhku6CCohr-2k1bsLjHD58u80eTk4jWqO76WLlLRderz4sN_1nGddOiWsEDQA4vk3HZPdeZ-Ju6Ky5yplvubFLUV5q6ak-TV5VHoW6LOlSSPRw8XQ9XZKQnEBlejMALSn_ZFMtKcW8-xIpoRtM5kjKKckrxFRb9-EARQpn-8TCIHT75Ojbsrqrxexzd0MunMUf)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH7C0O7xdOK7kXYeUsaEDYnfLWp-6VzAhFhHG4PEiTEkTNaDWj7Lz8MX3aUhtGJUoNrtIVSDrtvoVOg_yBC6yz052H2wRwr3kJ3KJwG9KzBenuGQenFIB6s82PAF2zTf54=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE8DJa35J61OO3Y2Tq5hHl9N2nTwfy76KNqL1gfZWEalfhedxxNkfJ9tVXv_k7dgIX0q5Qt3yUvC0sVxWd2eNejT3zKqPp9ihoZEz2_bV8nbMpXhepg0g==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXggFEvGKbadFemdrrFFr_JYQFQcI5G4lVN-nCuiW5f0cZcW3Kx2V0cwn_HDpg2Pv-DszdLsMS2NcXWQ0TeFcYfhWJ1eROc9Cv_gcBnvEG5gwUm4nA-_6ikPKEvLV3Qb9L-y8ElMiCesIY0-fc_o94AQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE0Ifj6bHLyJ6z2i3-US_U6rSm-yh18ieNDfomuV-hXMTuXLa56FaecjcCj_c1PnPC4HZOJhy-n9d_ai2urc15X2N3Bmj8Gxu6hNw2_ObqW7QcnJmuSFhZkog==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGTGay3-pgki_U1WtFKKvJidJQrgthD3SnGXS5FnSNOeovuKMVV0pIjjEuf2jELJnGPkxlNdvKd-QZJBF4QvLClbAEMrvhFA6S-6JRzIX1rg9NyJ3I8QgmlgQbSetjbLKterB9HEv1CMEWmHqZ4l4jhyWgvUdz6FHJax7MAQsDO8rk1xwgfZW8unkbGV4jnRHg4FAzk7Iao5fU=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFqAqrdS_vpMT6bkqQEZBWv8brz7iPWd15rZw9LqPmOF6wOc_0PuCvEf5778-3EXLUA5Br_SIlT9N5XznJ0fouOaT5Kv1G4EiY6oR2FQjjHSTPvD1o0GRMahkkg_Hk=)
- [samson-connect.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKUDpuU9Us-cHxRIDLCO_9w-lNvoGJNUjdA_pwiAC0K-v2k3W8MJxPOcLPHo0krZrrzJMEBXF35jxpi6E5P8XPCbl-9mttPrMZDxNFu1xwWdRWyEsDHzYIC6xXmpoKhmtx785adofriJW9g_t8jlSDzbzHqH0j_AfrUWPF_zDnn1EgqGw=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGBvzVqrcEfBqPC7Mk9npKvZZcuy5pKPu0HLE93HonfHNH50dkYzhktNlC4X0_Z6tO-QrMTuAI3Behxzm3gJvoLWahZ9OV4wzZFOOFeafSjykm1hTiiu2143-n5Aj5DWfiVQMvLDOzWWaQBWhhe6MA_0PA9FP0OzxXjtzgCvyTNayMHy5hSGjfp1rwnB3TMipcaHf9jFOeZUwuYj_edioY8lvTK42qgU3rNZeM8kGCdieXxBd_fcOBa)
- [wps.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE5PL3kzdV00MUr_--nNGbbpYhBrIa7tFMsF1QywDSiUxH7UvoLuUew1ymOfV1IWk9KQx5365JiGLZ-VhaC7jJPnWTcEvdqjmprWkzDkqhLyRW1DUo3woFtT-_bzLJph69zAzY3xXque3osuM3oderQDp5xNrd4FArPIwjAyXwWVoNYgk_TEF0tAvAqKdN6hJ-ntFlmWQAYdvo6al3nP_QXFZNaMXcwxzUgSr2z51A=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-UlLvfvtyX6RzdCh2VjUdKWw8Pgw3Tq-F1rEblM8M7DKyv8kCVu3xReFu4hqkCe4vJ9ZP3D_QRuFum3NtfKEIbiwgVeq5nv3GeFtxFAetBU0TKskfr-X-cFtLdtKUwm4BqLianIUAdLjznw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFRkrIdJysoqHxt_-kCCuGvhYEFpWDDl79fBYIumMTxkIyJ_k3QJT55y1BhjhL3uEVaaqreZIOVJho0m3Q1sHwGZCjBVGymZQbmirT0IYuskNAznvFWLg7CYw==)
- [mpg.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEabsun0SLPFXYcxo8Yk6-uLHbCoosGBvf974PflUQIBuyihDESWi8oxF81V42GbQGNGOOoOI25oJnzAgd_68wj_opHDvyC-fe4Q5qsMBSulRy_7Oq4r8q4MSJAz_9l1W5aI9bA)
- [tum.de](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHiguwdh0_O_bxKKeC5yYj8-3-sSYNecncTNcdAxcHpcywRuDY-3UpgnIOLeCkam_ySau1pnxyXX0J617e7nPiHNkyUkmrnpgbbbEW68y96G7dKhwlb_DbtRGYy6uHUxq6GsWPee30x0A==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEv7lSFDbpsFynTm5OtsqMzn0Y63vyyBEzcpncLaVlSMEbWU3jrWqPGOiTyibuZF_MaNncaQ5d8-m4vFKEGK6djFfJfQh-VdE_h5iLRNP7tjWuVEG9-kHgJtLYUHwa5Y3AP78ggDOUxC1g=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGn8VFnk6DtavIf5nqzRMuh8VngpLemwQR9BQp8A_upSfv148HoRLNxAqwsloDufb2NoBzmk9arVP77pj2_lKRqKrQKVFYVq95M_eFcNQsN9GQdpo7GQGT7dF7KDelmSg==)
- [cam.ac.uk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF06YWn4kU7-a-PMOOxT8k24CbiZvav7kicolVNJdtzRc-iVhJH_GtRPxOAPjGb8hhP3BRwO0qDukSp-zPt6mDIJZ1QHwLsL1DhSiVGDr2xvuwfUHViSAm-PzxR_Bc6hc9fhR_xg_Btej67heKyFePBgMMcSOnKOKLEsjy3UYZeLDzdXeECGexBqV_ITDZaQmid18I5_MILRIrynApLhmjzm637CBcHIVuaPaaMi5U_zp1Iplh8ePXiP2-uZ9NQ3a8nd8-ujtOlwH_salW96qyXKSxZwCrFDeIFTayhqsxLM0aGYzsIwzqCHqw6x5OKR-QW_ZqS0CKLCl2wBz24GIV_7pkqrHkXE7eApyKlzWZPrVxAMWqgo2geCe1Nv0JBDUj4H8ROqk7NPVkxJFedMp7EKTSouro0aysFtWbs6cA5FkBWsNjEnyHhvw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXicB7ZVAei7ePCCjZIytCBYbLL6BGgNZD1xf1ocPRsHn7bg2dztCdn6YLPlMHvRUKtajVQUl71nfWa009DQQskYVLZicQhWfgVgez6N2yZOCTqN-AJbL2RQ7WEs0oZzig99bVvn6o6x6uwCqtH0hJhlCcdoeyrNsBKrhASPXly2APIK24lKWJTtgetRVJcq9qaQOVSnw12pHWnRXTLw==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF-IJfYTSLdsGm7amNfMDfDqs7LGJEEKmVuybR_-8bJK_mLP-_8mO-x0YwpmzlQPkgwMqe4zNd98r8a2AmiUVgDGb5741tzR6R9Wb_JsN5mXvTHREDB7e00fgX0zD4Rq_kHZvqdNGDCElj97Rr_)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHd8jDMsxwG1xJIkcTxXTztYMhE2kyAw6gmzIYVAPosCA7nsqnvwsPU7TaQqecgvD8O2ImADG1ovJLzgCBqVlG73vS3-qlb7d7svhaWa7CXMI_M3KxulOlLO8k1hvnFiQ==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEYP4UgZq_p4IYlqr97-wCm2qxVLU-dGAXuEANPQtLzWNolKD4I6QeKkGGScj8h94dtgdZxmAYGCZTJYql-SN2WU_KhVv5-ps07_CIJjuC8d6oIwBUUQ6v1WYnTnWUgzpg1ivacdBpvZBswMUkk1wbo6AXqATcFSAX5Rig_cA7SFVejmD1goTvE4UZspzNhxXdX06iBou89z1XxkhoChQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNHYavbVcgJfHHFmV2lMzUJUR2lXQ6VQttsvHzJzaxru-RdT1ST-n6m9ch_XwXda-v6qymm6oyiE8EUXOdPVB6RBR2_iy0lwXuLPY6e8dKfXbzJPCL2w==)
- [emergentmind.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGvb_FQ-3P7Phiol5_-TY7OtLzHB41w7hsg2QqHT3tbV6EnKXv3EfJPwsyq74w6fWISN-EXYqyN_oOf0tDZeXfxY36ulG-t_TDHj817S0WMkYpyFq565YD3sirmKHJimK3BwnF)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFtH8TTAcZxBFHAP1y9kSwuCfLgPDPqASO7JtxeBWb7GyjlIe8C84G-dgH2lXmLY8ArmUrrJeyz78BIXh97TjhTlc5u46HyvFTN8LAKgctG5b66SCfKdh49MA==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEezUDzXoqJj7n4-qLwxgBLsnkMgc4E4bt9EmnBukY-fVedkM2gYjDLQZjhwBpPjOdi6mVXCjyIMGQ3X-g0taEUWdrxd0b_nwFVF4zuATyKlVkNuVk9qzTEuhoMkcYbplshBjwrD3LJiyvO793aoSBSuYcILwj1bTDehXejX6JGhvHzHe6vC6fq4-8cjB-p75HF7fNNwSshvI1Lx7bFH-4jIn_fTf-jGhHksX1BdQ==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFyg5HxrYoXP00VD1GESgy8P-1qzb5pSPeEBPxYsIuz-auvv4s5-lsDlxuuoijx0Tqh0T2Vtpn5mb2d36IRtrkyrMaPj9vCsWBduMSxEEx-s_YbdQFXr7-dLzae)
- [figshare.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFu9Ph0FJac41QZdsmFgYt-xsXy0bsCOwNaw4soEqd_AxRByuKWkvHYbRwXFqzzhYBk3ESRwF765OsiciCpDWmQZg2n2axIA_Cpqo6JtbVOIcDFyCi6iiZIWtjz48xRSsMQxs3nf_G_jrrA7Wh6rUn1L7nOUX4vzd8U2LpaKLQWeIrN0AXStcDRUsSG2B_YRzRmeUkSCQ9XI0UpVFRVxpbiRkqoob9lTQ1iF7eRPXkB0Zp0yBzqLHy2RK-ANpuWrsKvxcPW6eJZLtTV3gWUgnC8F2_Q0tdqTuBrceyrqTiwPR7HUM61q_ln7WblJA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHWSupP0iVtI6t4PnvJD5aHnLppjSJT8XP64oUY8UIm-NmAfuFZYiwyZFtmQZyVYoI7K-BzVBemUH1CzSlnAyjTfjyDF1gSw3D-3vkCht1b9e_7qz6A3N3imZDw)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGgI-MW_tsPN1hu6jeJrqGSD48t8xbCuaX8cZ2FKJRzvRWMZlstX09dMBSyd4cllcaMDx1E3UasXXMp1neRH4OGshEZNxyBFmuG1kr7sHEEbBQdSew7DkRIbSet93Fp)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGDD7MqoT0W3xUVWhJj6flhH0t0rKclxyZjRWsR-ZtdBnLAuvELJvC3m_dHGJKQfAMgrdp-knItN9KhSa672O2L_ibkWNjTxK3B8Z5QFBZzQz6crKuCBifVoBQPzVaXzpAJuUbJRAo4PGRZRMMGYg5_03Cz-SClvFTkm4OcW7Qed2I73ecvNl2xuEDXMmfhB7kZczJWhmIZj9rN6Jv9k0M=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFBtnv0Cl6S6hxJ6hTPkg4EOuaTQwQOmgTytjDHuXlSG1QGqW92xpQe8gbqNmwcJ1G_LnseWoztlaDBxmvl_cR690F3UYlULV6nim5C7d_O-qZ4nhtsm168EdGaXBj-4mI8dv_3WFim9Hg0YsOuPQVzRo3a29dk1jZYqRkVTvd-oI0j4TPAhFjhjEqiHKRrCPJNjKeQSLE=)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFGB7rtqMw2mNG9R3DhDcBa33bOCf2Xk60lyNtKBV-y2HCVKRiBHlU_iAzI2UyAUHIjMuMcdCi4ppSCtCTAREtbnWATyu2jD5I6gqaLHtlTiAe8HARFnvFS3YR79qJYk0cHt1aIFXiRNJJgZ3BwiLMgvT_XfkvMSyS9uKRhs6rxh7cwExomztZXn-7yBs7KRx4uQ_9clXBJBkzbYNNxs9DQP4DWlbnpOZ7OkUQjUvdfQ7D42ApKYXPBY1j0)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHCINvk1_hFpLigoCA46HvrJH5xmhoj55Omk00qnqPfy3e1fg7nsfA4Fj4i5xa0h9k24joF0HFlKlDWkvWAdzXFSF43_tMfJB1nxLeL-AP5tAE5Ps3AlT05ce1aT6IFQhG48vc=)
- [biorxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGm0GFQjGZTFymPVJ37Eexf91D5J8xIFR3XvNWUvgEI2f7nilNcXWvj_3OwAaurY5CSe-dsPoxkbS1knaagykY-FgABnHlMrXzzC57g2i-bpcnqvNzf1rJ9Fg1hi6asHWk9W0ZjDI_jYDwPiluFJTzy1skLTF6EPZj2EOc=)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9WNEwHoVCpvvxKyoxpAZG1OP3D_Y8Db1qz8M3s0yPm6pjIjLLXbHW2drRIV2BAeST1u9UrZVKZ33Rw0wWBvU7XOu7N2qEpHg9UvEL_h5BQ3Hs82vs_Hh1xYhBPw==)
- [choderalab.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsnd13PmnCTSYZFDufJve6piJpGOeCqu11cZJ3dnd7U7EKBiwxiWYn9LTJBrkT76PT3eudEOzB9ARBrsfmZjAKtzipLO9gC6dba62RasLu7XoH2x7Gymzk_nr9qwVI62rAYGWIGU0SKQ6VpBeb6Q==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGx6iF6hl9qVGOakoZn9U4SdbQbhSlwdO5Mj-bjA-dJl7gZlhRMKSYpg-GdklnK840JrZslOu_eUh-8I8yKYYot_JuX1KStd_owZuK3lMBUjrZiZ4OFDh3KxIkkDlYu9qlF7XkFY83-)
- [rutgers.edu](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFfYT8PhYjxpykTcQELaiah1GpkMFFWl6RQuJughAV-qGw4Lk9z4euBGgC82lvyPVTBldFBWGtMhj6Ub0XckWhbllGGc659U6iEy_85aKTlViODI9pvP5fj9wJtLgO8F7hN4K5uji8MMepbgRQ6g8nl_zhCQt3B8yqF)
- [deepmodeling.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGa_WwGDsAP62G8SEX9y8suGUMacR2Ee6tpkB90TzTmcT6HHWfaP3ntnKzdyXyGMwUwDusGQZgdxcl0zIEL-Gbld01e8FRAR76gngarsu6btez9zSBXKczalBZpWOBbdRY-g4vhkprj)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHXnn4L3rWcSasRX5D-d-OiYzyJM6ppWBLEz3JXq4sPhMXRs7g2v__oqeBeD6B74_p7YFcdgahayfbpULmDPJ-SOJQtnHC479vxpkszTXVVua7co7dh3PMXP4sDUDN0nHZaWQ5MAkMdGN69mNdoLgVRdf2Ymrmf0JYbM9vZdP7KRzgKofE1hndpHPy4eaJQ95aPoZvh4XAbuE4lcuGrAzUy0Hw=)
- [google.ae](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFTluvwr6V4ds7IJKYNopz0AQnSLL_7hIlXLjqldK6jytp9ICBPw8O91neG2L5-0IqVG5HteSzsljhMuVmGeA_hNhuLbBUiZwMuPO_CIfJ8E9leoAc8sm2oQHAoOOBGBalImA57YlU56JfImLMaRM5EOA==)
- [aip.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE3tz7iGuP4gF3g6RO4nP9g2JV6tsEiGRwQbLqkTWVNliAGi4cyrc6mdlBpmro_67UXx6Jyp_iG24K30eb5vNCjF3lSIzzBGKf8oVdbwE9Nma1zIzjz4BgWvM0WNX4oy-lPsy02DCowWvP-IEH-B1MouSN1WAtszC7LDXtdt_FDX7YdB5_uI7Ch7xxFcaZIpxnpJLsBaZE5ckxlrE9DfoundXg=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH0-uAlCCRdNbwkcFt3cGvfJcQpVxHe2RBZ9Lxq1kLi37C2FcKR_bFxWFEgTCCuauUqlHFrp7JMcf8DM0yLBhF6znKcoN0j8GQ0mXkzivv7AYdbgJWbqyAtbXdg5j2EqVUFNdEWn_nIFYPdIg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHAd2tyDYG6CSF8NfWkO63XOBQt7RFESj4mEXk3XYBQxj9bZIlz5JDtaE4KGfTXrjhT81oe7oufiecbJjw2CU46ylv1pn48XYtXncWrDFJy482qJ2CsFZpirl28AF6DkruA8UmUA0YYQVJeSA==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF1QQMaqfxFuGGW8cqvCU6OM8fNdER8XSQI9jrBFzJCWVJqmkxBxZO7hKbzXg6aleTOxTcgelqE20o3yQWRG54mTXkbNEBIIAKNvt4ekqIFu0VkjuN8hICB)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjW7kvxCr-zgsJ4OEAouKwQsfl7b5xH3418piTXYSkonKGFGEw_ldIMwHCVSgYSLMbBLCbbYktj04cloaVSBtSaIjQnvV0uONFCsvvCZ-UqRWbT6_CCFXSmEKNgWQlJVaUri8e7qqtZU0v)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGBY1ovTM6cDBHCH0heO996RTK3fjca3Pb-u9RlrqoHSuTZEKDdxsIOnvuobf7Gn5RrDLBkoEDNKqhWhwQhwEdVLhYYiSYo3rAYGZFhW23Qq5c2ill7yHLYpwXdFncOs5sQiFoORYki-Ii16_4jAkoS577cmvZ)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFC2F1SFmUckTGykWoFIi9qePc_x9iqqbA6a3ezDrT9DUPkzNLea5F0x5RgoJGjch1PxgHoMM-JbZ-O6oskcdQ-f39FwMZaR2E-wYyMfiNoALbElTN4vjwKO2TXqEJtjxdZqmDOzJ-J-Ha1r81V8WIXt4bqM6aF)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-1tMSCuMW5jnBsuHdUQXb7jEQ3f7kbTBXZCTUKqof2onn8ThtsAMceo0VI7uulXOysC0RKm_TvMQQ852zJlpCTqpAsj6SkO4M1Bkis6AER1IK-EYut-xiBiM8btgp3OT3rVbfwn3u-cmA)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmkU_hdHaZ97dAqr4U40hIya6ihfRGWJ_G6XfjuNwobIFD-t80esXg6H5kyP9SBs5-eszUZxSKYdvzpBgYJ0fSvE4z5jI7AkvKF4zRC33aMzK7ZQKjzzq7kzALWZ4yeArAIXPeNV1PcPsqkQ-V8IUqyqgynNTU)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEqaUc-Moj4wOFFZIL26JICVtWFAAtsppDWi7Z4VOgLqnRvxaOTD0XDG8Qyt9tJKfnT3kkd3IABVJtA3bbJlZQXvI27OeggwL01gWopdsuzElVxTQtTbt0mC6PItCpuN6iCPiYp-ie5LrtHLanll5x3xjpwRnz2cxA=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEzDLKoqz4ejKPUJeBTww-gSIMUlw1Jxt78TAZIV0pB530zLRmUYSdl3yKIjfW6wXZ-frKnd9wuKGv4Wzte4gf2aRIZZYJLvVoCUqi4UJnNOMCtE7Lzr5KTbL-e3KR3kzU6pLpMnK7Mtw==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGR19rVZNBtJEdRLGkXgPNi2_XyvnhjSNutfPtyvn0daKSMrsvk4os5S68eKbDYkS1oo_qMYEiebVujx5UqFfXtPUxnahuDFYSMK0G13sbiunlGQ9gwDvl6x1QB)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHc0xP1sS8l9TMS2Sa63uo3c1ODEprhVyCcvoImpJnwpqwyh2TJ0scVRty5y7aFNPSwSZmYOg7Rw8ZlPOJIUqtb7h6f3OcI38kcRBc4f6MddF6wIE4TfN0ZVmxAne_GGJJsMw1XsB9S7Jx9n7yCzBp9kSAoj7ZWEv98Ps_LnbUbtqK2rgxUNfj21ECvE5rt3GxzxunydOb4E9NhAvOJtA==)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH9ivCHzQSyojVz9wlqvpKeB9S7D6-bT_I-Msl0KUiQ9KZNLG0ec3e4dXu4SJ_9VlRSqNtoa9SEBlHiDkhaVTx6OI90aPsqUEE00X_ZWWZZHsfRujlhRKbb7oURr4WmnA1f)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHGHKGMHpqeA0THxhvuTIP0yOtNMxm-5SysqILjwKwjeQaJay6vvbZngW8NOF_I7dQjpV59GCUd22GjJ9idtQmt2ZJerGVw9KvXYRkc2sdSaHv4_bufnesCocY1Sr26GHu5bPAMm1TQ12zCeeH7TMYmhwppliDvIxMshPSbUNoFbc8X25dg23rEomIfy-R-3Po8DEoRpbQUazvOHQSgsQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFUun9Hdo5QoEcVHDed7KKZ9Fq5q_zy6rpNRJAXR0TAODUJ7hm1Swih-0BMX8g4xuKrzSyxw88gwd4R40MIz8Fi6o-4Q3Bu2TgWekCK1JrFi9dth8l3jw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9IKfXUX2FaoDNeOhb1hOw42zX8h4uK0T0GZhuTSXb0JtNCqLPyKG0_q-z0M-pMunxPKnsMZwqrgSrcmV5rfTFsOoQcs21wnQFrFZMJq0Wzv23ZhDc0MlLQYuhLO7ldq7sOtiwswHHrEbvBYvdPS4xHyH9dpHtbKdk5usCcSzQ5LSW8WG4CLxCJ8_9M3qkIzm2Tc5gUOnBMQQWVWPtKxAUHsKoFoUiZSKG7aDADece7a_Hz8tsvUA_d_tV6EScXNk=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFy5cBoOCnN7A6uEvQVODj9p4ErzEI9fVO7HJ3yorPc7GlRqdzqc0xp48PNQgAwJGVOT9sO1De8kuDyX21iytCa9bu0Wvd9khMcDCNl-5g-FjXEHactdDC30Q==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHsw8UOm9jYKz3eofdaZMolpJZSMaA7oUldHcrMoZBU_-fzN_0bQQPG4zjOhxY6h8cQF6LPv6WX_KVwQuur2aDOB8AxU_iBKSXHqPy0a5-gmnjcQaR82JBOoDkEfpUgGflqqAeMQGKoLE_MBg==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHJDDIbVvAfRU1vomFyreFCFb5OAegXnHPTDsJygPciIwXh0pZmL4BoIU-UJGuRpyQRByVL3C3bq7k7h0Dlz_10-Ru2ATUPAA6yWRKor4eAJ_DDNf1oBx7t3RguWAuCOw==)
- [cambridge.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGDOhEC7llHgYwVPaR0ij3SSoojmLLxmvnfC4r7Wa7cfQg9yXIK5_BrzlTIc3v5p51MZZlfw0F9z2eKA2o7GCCAYQFErxsRllLWMd_J4fwEnFTlu2rH-6283QWGfMLcEu7h3SDlmM2jlVuScGe496tdlNAId5duAXfD7sQX6KQoSzi5RE4hHmo9JVSkk8ubTjNfF0lekdhxpbCQ-O7jeeS3fKdJVMxY2oWbLynyFT0yIAnRiIjT01NRoxpisDCRWkeACTNT-Q6vOqekFDddnOGC77lnSWeyQCAx9d69KZmyEd6dE0qSAuUZlpLcgcU1uy2MYJCF-Hc8JyAn6ddB7Tj_q4oXFtLib7EEMOLKYg14iobmbGstuHxWUs=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE27pzHuqJrxREpzvZXUP93NrJwQAWJhtkaqNifi9sF_QwiEya4S2YdHoaDvtyv9gR3B4PwQkqyQVFoliQUXhriVAefypsMBh07evLWrrzb9gRNwHEzDaKt6wGcpqdfByDdW28Lw37d_mcjoA==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGmeKt635EU2i_NuPgT10axQ1NHPwrDhNOaS15xQtprbI0pZVCqgiU6wgty7E2F-VFdmRm8BYajbVF-mhsVTE_1E5AO_f26HOfmO2JRCRAciQ4q3CduY_qy9I16j3vDq538ltS92EyJI5qOizShUKcvposu8nK7aGMwxJLIgoah8H3dAOAnw-TmIs6UQEI=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGlx1RlzZ2hmcbIbMqHIc6JIW-VeZzLsT86ea-FaCFL5sUS2hp0dmq24pIPbE9aKyXW-fparjQGXRNhzVRsBBhpEoh-ZBUMo1edFlD0sVSr4Rp9H1ob280Dtlw1bPm-rP4QxCPLcpqNsE5oCY2oB7M=)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGU53f-iptjYfUZp2Pl7rOGrQdhw0PxWSyJnbUmoyoa7ikNIPgZQKemS9U3s1EKN2RSnEyzR_DJJ3DvzAdXU0nrEuvm75kKLjhQHWvJe2IalhsSfB6Jcn3HwxU_ENTGF-92prR5VRBQSuzu9_efR4kR_KWO-atl8fIPYPx12haWeqCCk5JF8z_vKqCZe5JMElb4ZzlgUve6xT-iK_Gt)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFpAauaXzgz99roh3qXlAy77syoaU14bx4e9kaGmWFuXcJMoC_yQhzTGfZuB5GyA7Mj48z9_Sjj65d0DOxlXe6SUsTVT4yHO5Ah5w-WqIbQxCm9BLBgxMqRYWvjWv0F3drYpAyICWau3vPeyA==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEZuiOkznObrWR81j4bZ9twl-6utJKXZflNxyjvuvCIfznB1RApiOf2xqy9OWR7t9ZSzYns6d5V_C5I5xn6VL-5MpvX_8AQiAjaqJSDhJT51h5AduzFGRhL1XGKwR4q-B4eChzLEIDRfjqylw==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFVAWbrFJDqAn1DiMlDiLXIw6WWOV8qtXkK2Flza05dX5jC0PR1Rywg8eNxnXMBNgD7hiQAkhe7GehJOxboag7jZ4JXfDGZ3YRJzkmj7BS5K70_-UORR7XbMfRv7BBX2VJNC90HNLtTvw==)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHB2jT-YLatstBLXScbJkrYk8WXd0mQsoKj_6AFoshImDeYAO2Zg1eLG-FcbV2Ax6n7evlzufPDCyzt_cd1P5I6Zta6H33miNO1XK5AvR4PuCbtFSWmvoYpPaLiW57VCNWDK5l8l_uxOhZK3jt5xsFRHtoTKuM5BxJOn60nxol1lwdtEKRVXtSoShGqqb7k6RXhBbNxKw6N4o1z3NVI)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHS1iOkLKATl-k9NoJGQAhJMbjXsf5nTY9660Q7Dkrj92mQb00CrPhKAvBUCVWeRNkSGFvsDQ7dLJB89VqTvfOncBXPIiNza6i3AiFk_xILCFM2VfT7X0xBFuzBLLQqBB4=)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH-kL8laY-vKSPRDE1VVw4udpONMLgVDOtXJoeSTi8ePCxxYJJj9ZHLjnenVbCuaY7RgZp9FaiG3HTqIDAgsGf-YCwLU5HRUcJoA2Nk6V8CSxjXu1NXm9McjuFsZLp3H1S3Z29pSIz5ww==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF0SY35gPFxyxJdq-sdxSO-WTotPnxCW4_xiXb3paQXngKxGI7bVm2McGo5xBaooCuABEgyiD7ViCBaQKMy3rD5c4gdNT5X2Rl7OxM8_uD5AvaW2oGptQ==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtY3He4GiLZMSZJMaCvvoqlT5Fa-Im_EP6d2CbMdd5GBwyWzFM5k0nyr3MgaSRRtIBWDz7BFk91q6N2rLsoQkeiaOTXWwgH-Gl3CrqrHjFnCrmfETQVXUuE3cxyQ67v6Q=)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHECcnRcc0JILR5aTyTOeWy1EnduQ-j8weE8fCel8rcYA_2SLjLlgycIDu2y0jZ-OIEjk9F72pygF0-sK6eUos3-QHzlmiwUZQOya48FTOVNC1-DMu0_olWz0lLaFDri4j1BOgZkPzxdbIZzsDjOdc=)
- [ewcss.info](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEbSxFaPwZTrzF-TG4mzs26PES1YydzWcwHejlBD1mL_cI3GGiheWcuD2MWxu1cdpUSKce_k6ohR_uHllAcRPZWbUghbyuRLyCg0mmvxQVExHCJakEUdVkrwxmI2QTkvDM8xKvdWqczswH87Wf6F5jy4720)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFmimoO1B2gajx2zhTv2WS_Elc0T8OwvePr8J6h8xLy8XCx2IKbWqJP_rooPBl-sgjJ0gLHNyDBZDaYn2KdrFGuRSHhk9u1-LbaAlEV1TyM3f7v4UoKQSNduw==)
- [alphaxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGI0lI5e1NKb7ANt1P_j7gItS0rzv9ModO8JBmb3l-oHg2El4khqW8uNhuUPWVJbUx1I3Q2RWlFza8E83JuXnwVmAJtAZ6-oHpmNiDUDm6iUEcVSasgZ1HkRixiCdU=)
- [materialsdatafacility.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE90gx62v_d3BnlQTQTqPBQu7selOlIhN_tbDN5ufOrpA8Z5jPljXI3HZMVRVGgxOW6kjjw8jAPZmWhFLItDzN3Z0hkNWzmv5QnW10H4HPrFKYtgWs0qwEa_buWM9IkEtvPknXuK1CpYpG_jhc=)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEKs8bIIj8-LY6XA4grx_uMBUEKDbYNotOdaJ43XC9UnFJYGh_8scP9YWFpstjBOVmRUWb5_tQb6tI_zTe3vgu0nwFkaaYlVjpT-ZFiBgOrCVxvzP3VaSJCNnm9EoqqHgMAd3AWHnTLtRo-PNbQ4vsBHg==)
- [substack.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGE6nCiFS9mzT1_-e2LLkLl6i7Y5PuGaPtfcf4RTp9ZS454RpUp8RmvvqNf-rlXbaYF5TKlw52j_AMml5r_Er3JIL6NFURQEli_mmihWoI5P-aQeEeN8HhIZBfUS7LIyZSdM4p-bmddo0vSyg==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHPAj_hCo2S1YZkbVmFnyLcmUCE-Kd02z_Gh5CK9iD6oLz6p0HDwFpGJTVXpVe9m20aUdaM_4d-zF9cFnEFdZhHhrRKdV9jB_pIsHbiZJJ5iFBxLf9-PYmBb8eQTFAKxMdpko1BRRZnapAmjg3mROjc5w==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFIJXGPvtcB6wys_KWWD3ZVNJ_jbf_1jD_WKuh4K-ZRf7Vx0DO5n7pjvWKgBgPPZ9N-qu53mFJlKAPFZQwy9nccFSZK7dEEVRtRX7T_nawwTafZO2bsKkm1juXNEjS6XIrDMWR0jpKd2YHNCg==)
- [chemrxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELXU0BUtNMbqA7a2QwuGQlRpo-7BcWg7U-gXYmF1-wfcw40FOhvOvyfgwcGjJB13ZDxWLE3CQOzRKK8gjJ8D8dii_0elPPMgj6AHHbLEX9BcY9YrH4MbZWWIbjEEfItdPNr0mVKdYVFRH_Rw==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEcbIPUhYrTqJYcSVd6zhU8w3MThU28PSlIJmj8KB8yzrctJdw44SQi_WTWRtgHGzBiedqczw1Eq05JEcfgMqS--rHGDJnbOddEOuCMAlVZCc-BIQghIGK6zG3Un5vEL4lR99RrxIcXh6h_-xA2YlfAI4ZpwjHcz9GKSfuW24oA6px9WbNjFekM2oK89LBpQqilzIJSDDB6UgOsSS4UkjfIUxoyOUhnEFXuVFBFTQSsitOwxLioe7saywqfNWbecgMuFiPH-8_QksCVuQ==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG_UxkijDlABPs76tJf0Xa7cNY1wn3Tnq7GpOB_zPUi_DAZ6rxBe9dJkfNkhpfTvk4WMBTfJLtnjZI38wrH73-J0s9-XZUJX_zNW5zK1hd21avtsSE5t_JATmjwFvDviHiy3_igLOR_Vg==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEo6D9PsjR-HtB07wOpquJgviyZQmWFMIPf03bJIR9x2z8pOhfbOt5cwi2x9zjiZBpPHCWZ4lgQJUYQhgbmaJXcJEbPc1obkpbM5ilwQLKzV7rYjAjj6dvrSIRllhhu9Fgr6z8FeIBLBQ==)
- [rowansci.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFNkceBDoaRii1oKJqkPwFeB13aT4qNTFqE0FVPaUWmqv1QHvos7elont0NIfxPuQ2NaCcmJALqxRnaPnEgetvjQAaXPke21FtMnqhhx2cnOvXgoe763vnYzjQjGfaBeQ==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF606BEINcpkwDkx_V4jS8Ba79VfErf0gouxD5CQQxEjIsWThXpoeDuU7QMF5guHt06uEM98Lrf9PO8TalPh8bsopgTH9raqjiyvJOomYbW8Q_3H9_mRw==)
- [papers.cool](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEw6ZOMAv1Ie5DR0GFiwfogPNAdkAjjbDHzW34RDMGXuWg3VsJLPSbnIJRVuEO2T9KtKhejL5sGgDahnZcHMgdYpuNlxTJbIsgd2nvTHPBhKbUz5mvhBHbkLiE=)
- [github.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGe0XmpjsfeRdu_7CcucyOgMjXh1R5vhQBY2iCqR-T-HB3GLCo5oBmO4Qt1lm4qxqNka7CGDH5aOsW7T1AT41mSbuDCCMNBfwRqPEd9-_W0DNAleGA0zkfq02GD9Cr8)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEu4lPDbzbxDYSQuP3VHsJ5mw2LBEg2DZiAmsh_i_jRvvWQgHSuxc_bvnLcsJVuf9v_8YWC7sA_JzNTIM7nQJ7B9uMILWszvW0CmO4bFI7pMwQFqz0j5kjlPQ==)
- [readthedocs.io](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEaki4dHHro8_LrYWwUdFnuZduVHJHRWiydtXXs7QDCZlShpvkxQfV22JEVJg0GjrvvNFvock3SzqOt8_JvI3dnYH5ytTvqX42R7n75euYn1l5dbyzXxxSdtujHOKnX0YWJycio-tV4A5iGtG-7sS_wVF_Lggly)
- [acs.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGI_8vZ5X27Y-h40_i7A9ulhg6XhqudQq6MNU9geip6oniuNd4i6Rk97EOh1WXS5R0THYv5cNsex2GAsfwrtOa3fE7jLQE-R9e3F4XwBo4mAh9xRU8Z8ZPoYulpp97QsbKuwvOSM_uVWaKWVgwKTnmB-UmNmCUQdjtku_NmH8PxciP_Gx85FlDcwMijOEJqHqsL_Z9_5swozlOZCRU=)
- [hkust.edu.hk](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE-psUBjoEjMm_myckgkiXIvCp06doo0hqF3O34vj3Soj8hi60IExEL8hEe7Ix2GkcIO2gl0msglbpLVfYiEj6_TPQiEqGTLIc02Fdeeuuo6gfsNhfTYC15ED6QuqLN5caf7tJeQuutpLwbyUkCr-jj9caYmm6a8dEpqgNYsXnNFADGXgHifRQk77OJPOHOq6CtK1iR4pqQVSNT8Te5DKIL6xoSHLcfufHaBW3K)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEjZoxMieYCIopCBJdbv7gFsU2aGRS5XnyxE39schGhNvNg4z2mbOG8m-kt-dCeHG6IcX0pM9-4TmR_Q8Dkd_dXJ-5Qer38NmwR11_dDMjA3k3ACMr87A==)
- [openreview.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFcPKirPMnuT1DvZDdKR-aVBLUpRFzznrCKkLLpTHLy8syODiMk38WVfkpufBmeqGUfXpfsiLmv0ZI-n5ZzsWR9cTjwEeair3uJL263O4OzyOwRXVOLZNFwsBmGqeBAvq8=)
- [huggingface.co](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGx49YS7yD3PEmseX88999bmxL2DxDgCwBW98CXGmX5GCDhIjvNqb1__xUVJW9mUwbkfiYDtJzrtLG-icul_4ST8r6cCQyEl1Aa4GaYtWmxifKY_pPPQgj8BYKueQ_xd_azfsoDo-WC)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHOsCKDtBA3DGIUxGeFyAXCUckE3apqG-VHnnukwx_WizIwerAs0RyuvouOHEYL6rsEg95yMp1CM6vLIMwwquxJK-WgCjAjj7Bw5UAmf-vtbS17GoasbhpXVDe5WKdkdqPLBL7-omMpm9J6mDySXeWvETXafZ3uLI6vr0nYf2u6AtwxCsI2w3QHoQXp0gL8hHObcDmIww==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF9RNPo4dQv8tomsBxxywn7wzKaHNnutD2mx4S478qGC7WVpYxCXSjFKqUL-50ErhS7C38SIXOQg2RTup0CwnV3O-1mt4pCRfGcLO7yR8jWTTn5d-bR3KVncZlrqZxKqA==)
- [nih.gov](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHZiJat53-snrToCUdt7AaEntjwZrEQnnkoLArWSq5DS8h4tuZ1ppR6Iah5u57SVkjI0a7QrkLMnIKXiKRnwPTtlZq2dQVDeAP5bPszcOmtt3hKddS6uaO8-ctTVrQo8Q==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGd2X1jwEuGhTHe8w8yMK9AXJuuJe1-4sCqTqDILSs6ES0IdjDXnJA6aX_wZJCG2OwMc3rwl3ViNJxkVh0GhX0A3BeDXaswTS53iKH2hbQUxnp55yjJuJpT_n8p5XVV1Mblw0sf2M3FaiUbYNhUsrw9chKxRfP4f65TEgal7uNjWsNCR5YymC8=)
- [rsc.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNh-ZKcF2gQiiIF8_Xhj_Qtf5au8VxkjMhqMPJQOsE_XgoHp6zjVbZbMjxsga_0W6BUlS89ePoI-xyeiZRZ0au5q3AQAXy9VhKC9KmJW2w9r_MPpCxYQUa07jnm16_eYAI9UWTx_Bas405J9CjlqyxMrhPvKMheEMF7tkrN84pWRw7fxio6AowDK-KM1P8ExdccE01Ew==)
- [orcid.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEPnf7SPVcjg3bbnt7wW97UgRcfMysket6fx_MzrqTB-UxuUI2K9HJOe_f1ceZR3kFSxFzl-YBHO6bPQzq9YawuIzYuJxhFoxx47-y52HjKIkvN3fuu-ZTsG0uS)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEi8q5SJlSoX4WePbeggE5z_4o6oDEP0kbUKnXUItJbHDXLEjVWffKFj-VbhtH-H2I4be5bfKUxxQvfqQMeWNI4OHG6ZrWNtVDRWVOzZegF2ZEDRzmA1N5KzNMO2WkcxQ==)
- [aps.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGUaVRNqZNffLaIQkrwVTnnUNcMMMCHNpHEv8B3XvrUbicp7ZzQYfHKW1HFtG2LQAiMLmlirJPE_vfVuGWxR_8OAHJmP-jA_HPj7o6ghSUI-_X1rdlRE2UDyWkiuAK5GIE=)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGjHA0m6KHc2lFKT52FcQj043F0S6ZARPRiLws_bJie2hW2SJKFYf6mXCW8c0Wc3EXIh0V_pEqctsSg5H6lQQnHaETx9pdAWKA0XfNT-vpKfhzo7C2Zqw==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFsmbMtDimQmHpFXYPnYqPdx3B6ywKTL--m5NjaTeupsGuKJGMVGDU_i20N1wOkRhgc5hNg1ih_qEeKyT1KhJsx4wL-OmYk_ad9Iz2fhAp-5hzzx2e7r0EH1Q==)
- [arxiv.org](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3oQafpCN2UYppTQE-ZK0Rnp5rLis9CEf_BKpGOHyTBzmD89DFHNHh5EoYXr5kVhrTGwXuA9ShDihyDtlF2YKGcoVhDT0o-EP2KWxxwFOdtnq91tCn5eFPeQ==)
- [researchgate.net](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH2vfyWSxgrwHfycxQbO1aTscSvLnMSb29q9YXioBh6BZ3F7YAsqWMLJ8ed04MUt9avFpC0ziq_8r3-WZJwKnxrDDk9Rf8ThAFDVi8i_GLr0Fn-z2eOIEx7RbtaF1qEu633YZ0DK6r-JUXcZE8fvQzwJ5Dm9pj6wXNSV2Uggqw7qwLa7nCYOOxV3osjb-Krw_WdU-qn7FwO6IKnh2DuxUDOO4sQhfzgH179u6zBAZP3S1SSvNdkRrsxGb46iE7163Cw)
- [https://paperity.org/p/273920080/a-fourth-generation-high-dimensional-neural-network-potential-with-accurate](https://paperity.org/p/273920080/a-fourth-generation-high-dimensional-neural-network-potential-with-accurate)
- [https://bytez.com/docs/arxiv/2105.00304/paper](https://bytez.com/docs/arxiv/2105.00304/paper)
- [https://chemrxiv.org/doi/10.26434/chemrxiv-2025-3stpx](https://chemrxiv.org/doi/10.26434/chemrxiv-2025-3stpx)
- [https://acs.figshare.com/articles/journal_contribution/Benchmarking_Foundation_Potentials_against_Quantum_Chemistry_Methods_for_Predicting_Molecular_Redox_Potentials/31141273](https://acs.figshare.com/articles/journal_contribution/Benchmarking_Foundation_Potentials_against_Quantum_Chemistry_Methods_for_Predicting_Molecular_Redox_Potentials/31141273)
- [https://chemrxiv.org/doi/10.26434/chemrxiv-2025-j38bv](https://chemrxiv.org/doi/10.26434/chemrxiv-2025-j38bv)
- [https://note.com/handsomemaskot/n/n2181067b91f6](https://note.com/handsomemaskot/n/n2181067b91f6)
- [https://arxivdaily.com/thread/76901](https://arxivdaily.com/thread/76901)
