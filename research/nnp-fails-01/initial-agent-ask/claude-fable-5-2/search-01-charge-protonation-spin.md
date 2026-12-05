# Claude (claude-fable-5-2): search 1, Charge, protonation and spin states

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched the web and arXiv for benchmarks of NNPs on redox potentials, electron affinities, ionization energies, pKa, proton affinities, tautomers, zwitterions, radicals and spin states, for tests of charge-blind models on ions, and for size-consistency tests of models with a global charge input. Coverage is uneven. Redox and electron-affinity benchmarks of the OMol25 models exist and are recent (2025 to 2026). The architectural argument that local, charge-blind models cannot describe charge states is old and well documented (2020 to 2021). Tautomers were tested mainly with ANI models. For pKa, proton affinities, zwitterions and organic spin gaps I found very little direct failure evidence: mostly papers that present a fix and state the limitation in a sentence.

How to read "How sure" below: "checked" means I read the paper's arXiv record, its publisher or ChemRxiv record as returned by Crossref, or its own web page in this session, and the title, authors and identifiers come from there. Where a claim comes from a search-engine snippet of the full text and not from the abstract, I say so. "From memory" means I did not see a record of the paper.

## Charge-blind models and models that cannot tell charge or spin states apart

**A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer.** Tsz Wai Ko, Jonas A. Finkler, Stefan Goedecker, Jörg Behler. 2021 (arXiv 2020). Nature Communications.
- DOI 10.1038/s41467-020-20427-2; arXiv 2009.06484; https://arxiv.org/abs/2009.06484
- Claim: most machine learning potentials "rely on local properties and are thus unable to take global changes in the electronic structure into account, which result from long-range charge transfer or different charge states". The paper shows "a series of systems representing typical scenarios in chemistry and materials science that are incorrectly described by current methods".
- Tested: second- and third-generation Behler–Parrinello networks against DFT on designed systems (from memory: charged and neutral organic chains with a protonation change at one end, metal clusters, an ionic cluster on a surface).
- Relation to us: gas phase and surfaces; the organic example (a remote protonation that changes the far end of a conjugated molecule) is directly relevant. This is the paper that first showed the failure.
- Fix: charge equilibration with environment-dependent electronegativities (4G-HDNNP).
- How sure: checked (arXiv record). The list of test systems is from memory.

**Teaching a neural network to attach and detach electrons from molecules.** Roman Zubatyuk, Justin S. Smith, Benjamin T. Nebgen, et al. 2021. Nature Communications.
- DOI 10.1038/s41467-021-24904-0; ChemRxiv DOI 10.26434/chemrxiv.12725276.v1; https://doi.org/10.1038/s41467-021-24904-0
- Claim: "Most DNN potentials were parametrized for neutral molecules or closed-shell ions due to architectural limitations." Their AIMNet-NSE model reaches errors of "about 2–3 kcal/mol" for arbitrary charge and spin multiplicity, which is itself well above chemical accuracy for ionization potentials and electron affinities.
- Tested: AIMNet-NSE on cations, neutrals and anions of small and medium organic molecules against the reference DFT.
- Relation to us: gas phase, organic molecules.
- Fix: neural spin-charge equilibration.
- How sure: checked (Crossref record with abstract).

**AIMNet2-NSE: a transferable reactive neural network potential for open-shell chemistry.** Bhupalee Kalita, Roman Zubatyuk, Dylan M. Anstine, et al. 2025 preprint, 2026 journal. Angewandte Chemie.
- DOI 10.1002/ange.202516763 (journal record seen in Crossref); ChemRxiv DOI 10.26434/chemrxiv-2025-kdg6n; https://doi.org/10.26434/chemrxiv-2025-kdg6n
- Claim: "Most of the current machine learning interatomic potentials do not distinguish between different spin states, making them unsuitable for open-shell reactive chemistry."
- Tested: the new model on radical test sets, the BASChem19 benchmark and radical polymerization reactions. The failure of other models is stated, not measured, in the abstract.
- Relation to us: gas phase, organic radicals and their reactions.
- Fix: spin-charge equilibration, training on 13 million open-shell configurations.
- How sure: checked (Crossref records for both versions).

**MACE-OFF: short-range transferable machine learning force fields for organic molecules.** Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. 2025 (arXiv 2023). Journal of the American Chemical Society.
- DOI 10.1021/jacs.4c07099; arXiv 2312.15211; https://arxiv.org/abs/2312.15211
- Claim relevant here: the abstract reports only successes. The limitation that MACE-OFF23 was trained only on the neutral part of SPICE, has no charge input and covers 10 elements is stated in the paper body and repeated by later papers (I saw it in search snippets of the paper and of the Eastman benchmark below, not in the abstract).
- Relation to us: the main "organic force field" NNP; charged drug-like molecules and charged amino-acid side chains are outside its design.
- Fix: none in this paper; later MACE-OMol and MACE-POLAR-1 models add charge.
- How sure: checked (arXiv and Crossref records) for the citation; the limitation is from snippets and memory.

**Accuracy and efficiency benchmarks of pretrained machine learning potentials for molecular simulations.** Peter Eastman, Evan Pretti, Thomas E. Markland. 2026. arXiv preprint.
- arXiv 2601.16331; https://arxiv.org/abs/2601.16331
- Claim: a benchmark of 15 pretrained MLIPs on accuracy, speed, memory and simulation stability. "The number of model parameters and the size of the training set are both strongly correlated with accuracy, but [we] observe no benefit from including explicit Coulomb energy terms." A search snippet of the full text says that models trained only on neutral molecules, such as MACE-OFF23, are flagged as not designed for charged molecules and are expected to be less accurate on them.
- Tested: 15 pretrained models, including MACE-OFF23, MACE-OMol, UMA-s and UMA-m, AIMNet2 and AceFF.
- Relation to us: gas-phase and condensed-phase organic systems. Evidence is mixed for this area: it documents the charge limits of neutral-only models but finds that explicit electrostatics does not by itself improve accuracy.
- How sure: checked (arXiv record); the charged-molecule detail is from a snippet.

**Benchmarking physics-inspired machine learning models for transition metal complexes with diverse charge and spin states.** Yuri Cho, Ksenia R. Briling, Yannick Calvino Alonso, et al. 2026 (ChemRxiv 2025). Digital Discovery.
- DOI 10.1039/d5dd00571j; ChemRxiv DOI 10.26434/chemrxiv-2025-j38bv; https://doi.org/10.1039/d5dd00571j
- Claim: "Models that incorporate electronic information consistently outperform purely structure-based models for properties whose distributions are strongly governed by electronic characters, such as spin-splitting energies and frontier orbital energies." Structure-only models are adequate for HOMO–LUMO gaps and dipole magnitudes.
- Tested: kernel models and MACE and 3DMol with and without charge and spin embeddings, on three transition-metal-complex datasets.
- Relation to us: gas phase; organometallic, so indirect, but it is a controlled demonstration that geometry-only models fail for spin-state energetics.
- Fix: charge and spin embeddings (MACE-QS, 3DMol-QS).
- How sure: checked (Crossref records).

## Redox potentials, electron affinities and ionization energies

**Benchmarking OMol25-trained models on experimental reduction-potential and electron-affinity data.** Sawyer VanZanten, Corin Wagen. 2025. ChemRxiv preprint (Rowan). A Rowan blog post of 5 September 2025, "ML Models for Aqueous Solubility, NNP-Predicted Redox Potentials, and More", summarizes it.
- DOI 10.26434/chemrxiv-2025-3stpx; https://doi.org/10.26434/chemrxiv-2025-3stpx; blog: https://rowansci.substack.com/p/ml-models-for-aqueous-solubility
- Claim: mostly counter-evidence. The OMol25 models "do not explicitly consider charge- or spin-based physics", yet "the tested OMol25-trained NNPs are as accurate or more accurate than low-cost DFT and SQM methods". The weakness is where we care: the NNPs "tend to predict the charge-related properties of organometallic species more accurately than the charge-related properties of main-group species, contrary to the trend for DFT and SQM methods". The blog adds that the NNPs "aren't clearly better than conventional low-cost DFT methods for organic systems".
- Tested: UMA-S, UMA-M and eSEN-OMol25-sm-conserving against experimental reduction potentials (one named set is Grimme's ROP313) and electron affinities, compared with low-cost DFT and semiempirical methods.
- Relation to us: solution-phase redox of organic and organometallic molecules; gas-phase electron affinities.
- Fix: none proposed.
- How sure: checked (Crossref record with abstract; blog page fetched).

**Benchmarking foundation potentials against quantum chemistry methods for predicting molecular redox potentials.** Yicheng Chen, Lixue Cheng, Yan Jing, Peichen Zhong. 2025 preprint, 2026 journal. Precision Chemistry.
- DOI 10.1021/prechem.5c00258; arXiv 2510.24063; https://arxiv.org/abs/2510.24063
- Claim: MACE-OMol-0 and UMA "achieve exceptional accuracy for PCET processes, rivaling their target DFT method. However, the performance is diminished for ET reactions, particularly for multi-electron transfers involving reactive ions that are underrepresented in the OMol25 training data, revealing a key out-of-distribution limitation."
- Tested: MACE-OMol-0 and UMA against a hierarchy of DFT functionals and experimental redox potentials.
- Relation to us: solution-phase organic redox-active molecules.
- Fix: use the NNP for geometries and thermochemistry, then a DFT single point and an implicit-solvation correction.
- How sure: checked (arXiv and Crossref records).

**The Open Molecules 2025 (OMol25) dataset, evaluations, and models.** Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. 2025. arXiv preprint.
- arXiv 2505.08762; https://arxiv.org/abs/2505.08762
- Claim relevant here: the abstract describes the dataset and says it provides "a comprehensive set of model evaluations". A search snippet of the full text says the ionization-energy/electron-affinity and spin-gap evaluations show "the severe challenge presented by energy and force differences of metal-containing complexes with different charge and/or spin states", and that scaling the model improves the spin-gap task only by about 25%.
- Tested: eSEN and other baseline models on held-out OMol25 tasks at ωB97M-V/def2-TZVPD.
- Relation to us: gas phase and explicit-solvent clusters; organic, biomolecular and metal complexes.
- How sure: checked (arXiv record) for the citation; the specific claim is from a snippet, not the abstract.

## pKa and protonation

**Efficient and accurate pKa prediction enabled by pre-trained machine-learned interatomic potentials.** Corin Wagen, Arien Wagen. 2024. ChemRxiv preprint (Rowan).
- DOI 10.26434/chemrxiv-2024-8489b; https://chemrxiv.org/engage/chemrxiv/article-details/65ea085be9ebbb4db932e838
- Claim: AIMNet2 as a surrogate for DFT in a pKa workflow; "potential sources of error are discussed". A Rowan blog post about the same workflow (seen as a search snippet) gives a mean absolute error of about 1 pKa unit that grows for larger and more flexible molecules.
- Tested: AIMNet2 over many compound classes and functional groups against experimental pKa.
- Relation to us: solution-phase pKa of drug-like molecules. Mixed evidence: it works to about 1 unit, with an empirical correction.
- How sure: checked (Crossref record with abstract); the error figure is from a blog snippet.

**ANI neural network potentials for small molecule pKa prediction.** Ross James Urquhart, Alexander van Teijlingen, Tell Tuttle. 2024. Physical Chemistry Chemical Physics.
- DOI 10.1039/d4cp01982b; https://doi.org/10.1039/d4cp01982b
- Claim: pKa from thermodynamic cycles needs ANI-like potentials trained separately for each charge and phase state; the stock ANI models cannot do it. (From the Crossref abstract and a search snippet; the snippet says the test set was imidazolium-derived carbenes.)
- Relation to us: solution-phase pKa of organic molecules. Evidence of the limitation by way of the fix.
- How sure: checked (Crossref record).

**Transferable neural network potential energy surfaces for closed-shell organic molecules: extension to ions.** Leif D. Jacobson, James M. Stevenson, Farhad Ramezanghorbani, et al. 2022. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.1c00821; https://doi.org/10.1021/acs.jctc.1c00821
- Claim: extends a transferable NNP (Schrödinger's QRNN) to ionic and zwitterionic drug-like molecules, tested on torsions, conformational energies and tautomer errors (from a search snippet). I list it as the early paper that treats the neutral-only limit as the problem to solve.
- Relation to us: gas phase, drug-like ions and zwitterions.
- How sure: checked (Crossref record, no abstract there); the content is from a snippet.

**SO3LR Tauri: generally applicable force fields for reactive (bio)molecular simulations covering the periodic table.** Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. 2026. arXiv preprint.
- arXiv 2611.06237; https://arxiv.org/abs/2611.06237
- Claim: counter-evidence and a new failure. The abstract says simulations recover "the pKa values of amino-acid side chains" and "the hydration structure of mono- and divalent ions". A search snippet of the full text reports a size-consistency test on separated dimers resolved by fragment formal charge: "all models tested here are non-additive for at least some combinations of fragment charges", because "disconnected fragments may still be coupled through global electronic-state conditioning or charge assignment". This is the size-consistency failure my brainstorm only suspected.
- Tested: SO3LR Tauri and other MLFFs (not named in the snippet) on SAPT10k dimers.
- Relation to us: gas-phase dimers of organic fragments, including charged ones; solution-phase biomolecules.
- How sure: checked (arXiv record) for the citation and the abstract claims; the size-consistency result is from a snippet.

## Tautomers

**Fitting quantum machine learning potentials to experimental free energy data: predicting tautomer ratios in solution.** Marcus Wieder, Josh Fass, John D. Chodera. 2021. Chemical Science.
- DOI 10.1039/d1sc01185e; bioRxiv DOI 10.1101/2020.10.24.353318; https://doi.org/10.1039/d1sc01185e
- Claim: alchemical free energies with ANI-1ccx expose the limits of rigid-rotor harmonic-oscillator thermochemistry for tautomers, and the potential has to be retrained on experimental tautomer free energies "to correct limitations in the underlying learned quantum chemical potential energy surface".
- Tested: ANI-1ccx and ANI-1x on tautomer pairs against experimental tautomer ratios.
- Relation to us: drug-like tautomers, vacuum and solution. First clear report that an off-the-shelf NNP is not accurate enough for tautomer ratios.
- Fix: fine-tuning on experimental free energies.
- How sure: checked (Crossref records, journal and preprint).

**Auto3D: automatic generation of the low-energy 3D structures with ANI neural network potentials.** Zhen Liu, Tetiana Zubatiuk, Adrian Roitberg, Olexandr Isayev. 2022. Journal of Chemical Information and Modeling (I saw only the ChemRxiv record and a supplement DOI 10.1021/acs.jcim.2c00817.s002).
- ChemRxiv DOI 10.26434/chemrxiv-2022-fw3tg-v2; https://doi.org/10.26434/chemrxiv-2022-fw3tg-v2
- Claim: introduces ANI-2xt, trained on a tautomer-rich set; a search snippet says it gives "a 42% error reduction for tautomeric reaction energy calculations" compared with ANI-2x against coupled cluster. That is, ANI-2x had a large tautomer error.
- Relation to us: gas phase, drug-like tautomers.
- Fix: retraining with tautomer data.
- How sure: checked (Crossref ChemRxiv record); the 42% figure is from a snippet.

**Repeatability of relative free energy calculations in solution with ANI-2x and MACE-OFF23.** Sara Tkaczyk, Thierry Langer, Marcus Wieder, et al. 2026 (ChemRxiv 2025). Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.5c01774; ChemRxiv DOI 10.26434/chemrxiv-2025-vgcqf; https://doi.org/10.1021/acs.jctc.5c01774
- Claim: for tautomer free energies in water, "MACE-OFF23(small) produced converged free energy results, [while] simulations with ANI-2x showed significant variability across repeated runs", traced "to slow water dynamics and the overstabilization of artificial metastable states of the solute under ANI-2x".
- Tested: ANI-2x and MACE-OFF23(small), alchemical free energies of tautomer pairs in explicit water.
- Relation to us: solution phase, drug-like tautomers. Also belongs to areas 4 and 5.
- How sure: checked (Crossref records).

**MLIPAudit: a benchmarking tool for machine learned interatomic potentials.** Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. 2025. arXiv preprint (InstaDeep).
- arXiv 2511.20487; https://arxiv.org/abs/2511.20487
- Claim relevant here: the suite has a tautomer task (1,391 Tautobase pairs against ωB97M-D3(BJ)/def2-TZVPPD); its documentation, seen as a search snippet, says performance "varies considerably across different tautomer classes and molecular scaffolds". I did not see per-model numbers.
- How sure: checked (arXiv record); the tautomer detail is from a snippet of the documentation.

## Where the charge goes: localization, electrostatic response and separated fragments

**Design space of self-consistent electrostatic machine learning interatomic potentials.** William J. Baldwin, Ilyes Batatia, Martin Vondrák, et al. 2026. arXiv preprint.
- arXiv 2603.14700; https://arxiv.org/abs/2603.14700
- Claim: "the assumption of locality still persists in many modern foundation models"; it "poses intrinsic limitations for systems where long-range electrostatics, charge transfer, or induced polarization play a central role". Tests on metal–water interfaces and charged vacancies "highlight the limitations of existing approaches", including existing charge-equilibration and local-charge schemes.
- Relation to us: the test systems are inorganic, but the mechanism (where an excess charge localizes) is the one that matters for ions and charged fragments.
- Fix: more expressive self-consistent electrostatic models.
- How sure: checked (arXiv record).

**MACE-POLAR-1: a polarisable electrostatic foundation model for molecular chemistry.** Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. 2026. arXiv preprint.
- arXiv 2602.19411; https://arxiv.org/abs/2602.19411
- Claim: "most machine learning interatomic potentials (MLIPs) rely on local atomic descriptors that cannot capture long-range electrostatic effects"; adding electrostatics and charge equilibration gives "a fourfold improvement over short-ranged models on protein-ligand interactions". A search snippet of the full text notes that classical charge equilibration assigns wrong fractional charges on dissociation.
- Relation to us: gas-phase organic, protein–ligand and molecular-crystal benchmarks. Mostly belongs to areas 3 and 6.
- Fix: polarisable electrostatics with learnable Fukui functions for total charge and spin.
- How sure: checked (arXiv record).

**Can universal machine-learning interatomic potentials capture small polarons? A geometry-based benchmark in transition-metal oxides.** Vladislav Korostelev, Pjotrs Žguns, Konstantin Klyukin. 2026. arXiv preprint.
- arXiv 2610.17352; https://arxiv.org/abs/2610.17352
- Claim: universal models "lack explicit electronic degrees of freedom"; "all of them fail to stabilize spatially separated polaron-donor configurations, instead favoring localization near the H dopant".
- Relation to us: an inorganic-materials paper. I include it because it is the cleanest test I found of the general mechanism: a model with no electrons cannot place an excess electron away from the atom that donated it. The molecular analogues are radical ions, charge-separated states and electron transfer between distant groups.
- How sure: checked (arXiv record).

## Zwitterions and gas-phase training

**Solvating machine-learning interatomic potentials for solution-phase chemistry.** Anton Z. Ni, Joonho Lee. 2026. arXiv preprint.
- arXiv 2610.17226; https://arxiv.org/abs/2610.17226
- Claim: "Most machine-learning interatomic potentials (MLIPs) are trained on gas-phase data, which limits their use for chemistry in solution." A search snippet of the full text says a model "increasingly undersolvates the zwitterions as the chain length grows", with errors reaching 15.8 kcal/mol, attributed to the local cutoff. I could not tell from the snippet which model this refers to.
- Relation to us: solution phase; charged, open-shell and transition-state organic structures.
- Fix: AnySolv, a transferable implicit-solvation correction for existing gas-phase NNPs.
- How sure: checked (arXiv record); the zwitterion number is from a snippet.

**Intramolecular and water mediated tautomerism of solvated glycine.** Pengchao Zhang, Axel Tosello Gardini, Xuefei Xu, Michele Parrinello. 2024 (arXiv 2023). Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.4c00273; arXiv 2311.05917; https://arxiv.org/abs/2311.05917
- Claim: counter-evidence for system-specific models. A deep potential trained for the purpose gives the neutral–zwitterion free energy profile of glycine in water. A snippet of the full text stresses that the training set must contain the proton-transfer configurations.
- Relation to us: solution phase, amino acid. It shows the task is possible with targeted data; it says nothing about general-purpose models.
- How sure: checked (arXiv record).

## Not found

- **Feeding charged molecules to charge-blind models.** I found statements that ANI-2x and MACE-OFF23 are for neutral molecules, but no paper whose abstract reports a systematic test of what these models return for protonated amines, carboxylates or other common drug ions.
- **Proton affinities and gas-phase basicities.** No benchmark of general NNPs found.
- **pKa failures of the newest models.** Nothing found for UMA, eSEN or MACE-OMol; the only recent result is the SO3LR Tauri claim of success for amino-acid side chains.
- **Organic spin gaps.** No benchmark of singlet–triplet gaps of carbenes or diradicals with general NNPs found; the evidence is for metal complexes only.
- **Net-charged periodic systems.** Nothing found.
- **Accuracy of predicted partial charges and dipoles for unusual groups.** Nothing found as a failure report.
- **Zwitterion collapse in gas-phase models.** No direct report found; only the solvation-model paper above.

```json
[
  {
    "title": "A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer",
    "authors": ["Tsz Wai Ko", "Jonas A. Finkler", "Stefan Goedecker", "Jörg Behler"],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-020-20427-2",
    "arxiv": "2009.06484",
    "url": "https://arxiv.org/abs/2009.06484",
    "kind": "journal",
    "failure_modes": ["local models cannot describe non-local charge transfer", "local models cannot describe different charge states"],
    "claim": "Local machine learning potentials cannot account for global changes in electronic structure from long-range charge transfer or different charge states, and describe a series of typical systems incorrectly.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Teaching a neural network to attach and detach electrons from molecules",
    "authors": ["Roman Zubatyuk", "Justin S. Smith", "Benjamin T. Nebgen", "Sergei Tretiak", "Olexandr Isayev"],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-021-24904-0",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41467-021-24904-0",
    "kind": "journal",
    "failure_modes": ["most NNPs parametrized only for neutral or closed-shell species", "2-3 kcal/mol errors across charge and spin states"],
    "claim": "Most deep-network potentials were limited to neutral molecules or closed-shell ions by their architecture; AIMNet-NSE predicts energies for arbitrary charge and spin with errors of about 2-3 kcal/mol.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "AIMNet2-NSE: A Transferable Reactive Neural Network Potential for Open-Shell Chemistry",
    "authors": ["Bhupalee Kalita", "Roman Zubatyuk", "Dylan M. Anstine", "Maike Bergeler", "Volker Settels", "Conrad Stork"],
    "year": 2026,
    "venue": "Angewandte Chemie",
    "doi": "10.1002/ange.202516763",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-kdg6n",
    "kind": "journal",
    "failure_modes": ["most MLIPs do not distinguish spin states", "radicals and open-shell reactions out of scope"],
    "claim": "Most current machine learning interatomic potentials do not distinguish between spin states, which makes them unsuitable for open-shell reactive chemistry.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MACE-OFF: Short-Range Transferable Machine Learning Force Fields for Organic Molecules",
    "authors": ["Dávid Péter Kovács", "J. Harry Moore", "Nicholas J. Browning", "Ilyes Batatia", "Joshua T. Horton", "Yixuan Pu"],
    "year": 2025,
    "venue": "Journal of the American Chemical Society",
    "doi": "10.1021/jacs.4c07099",
    "arxiv": "2312.15211",
    "url": "https://arxiv.org/abs/2312.15211",
    "kind": "journal",
    "failure_modes": ["trained on neutral molecules only", "no charge input", "10 elements"],
    "claim": "MACE-OFF is a short-range model trained on neutral organic molecules; charged species are outside its design (stated in the paper body, not the abstract).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accuracy and Efficiency Benchmarks of Pretrained Machine Learning Potentials for Molecular Simulations",
    "authors": ["Peter Eastman", "Evan Pretti", "Thomas E. Markland"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.16331",
    "url": "https://arxiv.org/abs/2601.16331",
    "kind": "preprint",
    "failure_modes": ["neutral-only models used on charged molecules", "explicit Coulomb terms give no accuracy benefit"],
    "claim": "Across 15 pretrained MLIPs, accuracy correlates with parameter count and training-set size, with no observed benefit from explicit Coulomb energy terms.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking physics-inspired machine learning models for transition metal complexes with diverse charge and spin states",
    "authors": ["Yuri Cho", "Ksenia R. Briling", "Yannick Calvino Alonso", "Rubén Laplaza", "Clemence Corminboeuf"],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/d5dd00571j",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d5dd00571j",
    "kind": "journal",
    "failure_modes": ["structure-only models fail for spin-splitting energies", "charge and spin information needed"],
    "claim": "Models with electronic information consistently beat structure-only models for spin-splitting and frontier-orbital energies of transition-metal complexes.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking OMol25-Trained Models on Experimental Reduction-Potential and Electron-Affinity Data",
    "authors": ["Sawyer VanZanten", "Corin Wagen"],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-3stpx",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-3stpx",
    "kind": "preprint",
    "failure_modes": ["reduction potentials and electron affinities without explicit charge physics", "main-group species predicted worse than organometallic species"],
    "claim": "OMol25-trained NNPs are as accurate as or better than low-cost DFT and semiempirical methods for reduction potentials and electron affinities, but do worse on main-group than on organometallic species.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Foundation Potentials against Quantum Chemistry Methods for Predicting Molecular Redox Potentials",
    "authors": ["Yicheng Chen", "Lixue Cheng", "Yan Jing", "Peichen Zhong"],
    "year": 2026,
    "venue": "Precision Chemistry",
    "doi": "10.1021/prechem.5c00258",
    "arxiv": "2510.24063",
    "url": "https://arxiv.org/abs/2510.24063",
    "kind": "journal",
    "failure_modes": ["electron-transfer redox potentials worse than proton-coupled ones", "multi-electron transfers with reactive ions out of distribution"],
    "claim": "MACE-OMol-0 and UMA rival their target DFT for proton-coupled electron transfer but lose accuracy for electron-transfer reactions, especially multi-electron transfers involving reactive ions under-represented in OMol25.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models",
    "authors": ["Daniel S. Levine", "Muhammed Shuaibi", "Evan Walter Clark Spotte-Smith", "Michael G. Taylor", "Muhammad R. Hasyim", "Kyle Michel"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2505.08762",
    "url": "https://arxiv.org/abs/2505.08762",
    "kind": "preprint",
    "failure_modes": ["ionization energy and electron affinity errors for metal complexes", "spin-gap errors", "scaling the model helps little"],
    "claim": "The paper's own evaluations show that energy differences between charge or spin states of metal complexes are a severe challenge for the baseline models (from the paper body, not the abstract).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Efficient and Accurate pKa Prediction Enabled by Pre-Trained Machine-Learned Interatomic Potentials",
    "authors": ["Corin Wagen", "Arien Wagen"],
    "year": 2024,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2024-8489b",
    "arxiv": null,
    "url": "https://chemrxiv.org/engage/chemrxiv/article-details/65ea085be9ebbb4db932e838",
    "kind": "preprint",
    "failure_modes": ["pKa errors of about one unit", "errors grow for large flexible molecules"],
    "claim": "An AIMNet2-based workflow predicts pKa across many functional groups, and the paper discusses its sources of error.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "ANI neural network potentials for small molecule pKa prediction",
    "authors": ["Ross James Urquhart", "Alexander van Teijlingen", "Tell Tuttle"],
    "year": 2024,
    "venue": "Physical Chemistry Chemical Physics",
    "doi": "10.1039/d4cp01982b",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d4cp01982b",
    "kind": "journal",
    "failure_modes": ["stock ANI models cannot treat charged states for pKa cycles"],
    "claim": "Small-molecule pKa from thermodynamic cycles requires ANI-like potentials trained separately for each charge and phase state.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Transferable Neural Network Potential Energy Surfaces for Closed-Shell Organic Molecules: Extension to Ions",
    "authors": ["Leif D. Jacobson", "James M. Stevenson", "Farhad Ramezanghorbani", "Delaram Ghoreishi", "Karl Leswing", "Edward D. Harder"],
    "year": 2022,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.1c00821",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.1c00821",
    "kind": "journal",
    "failure_modes": ["neutral-only transferable NNPs", "ions and zwitterions need dedicated treatment"],
    "claim": "Extends a transferable neural network potential from neutral molecules to ionic and zwitterionic drug-like molecules.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "SO3LR Tauri: Generally Applicable Force Fields for Reactive (Bio)Molecular Simulations Covering the Periodic Table",
    "authors": ["Adil Kabylda", "Florian N. Brünig", "Miguel Gallegos", "J. Thorben Frank", "Evgeny Moerman", "Oliver T. Unke"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2611.06237",
    "url": "https://arxiv.org/abs/2611.06237",
    "kind": "preprint",
    "failure_modes": ["size-consistency violated for separated charged fragments", "global charge conditioning couples disconnected fragments"],
    "claim": "The model recovers amino-acid side-chain pKa values and ion hydration structure, but a size-consistency test shows all tested MLFFs are non-additive for some combinations of fragment charges (the latter from the paper body).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Fitting quantum machine learning potentials to experimental free energy data: predicting tautomer ratios in solution",
    "authors": ["Marcus Wieder", "Josh Fass", "John D. Chodera"],
    "year": 2021,
    "venue": "Chemical Science",
    "doi": "10.1039/d1sc01185e",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d1sc01185e",
    "kind": "journal",
    "failure_modes": ["tautomer ratios inaccurate with off-the-shelf ANI", "needs retraining on experimental free energies"],
    "claim": "Alchemical free energies with ANI potentials need the potential to be retrained on experimental tautomer free energies to correct limitations of the learned surface.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Auto3D: Automatic Generation of the Low-energy 3D Structures with ANI Neural Network Potentials",
    "authors": ["Zhen Liu", "Tetiana Zubatiuk", "Adrian Roitberg", "Olexandr Isayev"],
    "year": 2022,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": null,
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2022-fw3tg-v2",
    "kind": "journal",
    "failure_modes": ["ANI-2x tautomer reaction energies inaccurate"],
    "claim": "ANI-2xt, trained on a tautomer-rich dataset, cuts the tautomer reaction-energy error of ANI-2x by 42% against coupled cluster.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Repeatability of Relative Free Energy Calculations in Solution with ANI-2x and MACE-OFF23",
    "authors": ["Sara Tkaczyk", "Thierry Langer", "Marcus Wieder", "Andrea Rizzi", "Stefan Boresch"],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01774",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c01774",
    "kind": "journal",
    "failure_modes": ["ANI-2x tautomer free energies not repeatable", "slow water dynamics", "artificial metastable solute states"],
    "claim": "Tautomer free energies in water converge with MACE-OFF23(small) but vary strongly between repeats with ANI-2x, because of slow water dynamics and over-stabilized artificial metastable states.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MLIPAudit: A benchmarking tool for Machine Learned Interatomic Potentials",
    "authors": ["Leon Wehrhan", "Lucien Walewski", "Marie Bluntzer", "Heloise Chomet", "Jules Tilly", "Christoph Brunken"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2511.20487",
    "url": "https://arxiv.org/abs/2511.20487",
    "kind": "preprint",
    "failure_modes": ["tautomer energy errors vary by class and scaffold"],
    "claim": "A benchmark suite for MLIPs on small molecules, liquids, proteins and peptides that includes a tautomer-energy task on 1,391 Tautobase pairs.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Design Space of Self-Consistent Electrostatic Machine Learning Interatomic Potentials",
    "authors": ["William J. Baldwin", "Ilyes Batatia", "Martin Vondrák", "Johannes T. Margraf", "Gábor Csányi"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.14700",
    "url": "https://arxiv.org/abs/2603.14700",
    "kind": "preprint",
    "failure_modes": ["locality limits charge transfer and polarization", "existing electrostatic schemes fail on charged defects and metal-water interfaces"],
    "claim": "Tests on metal-water interfaces and charged vacancies highlight the limitations of existing local and electrostatic MLIP approaches and the need for more expressive self-consistent models.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MACE-POLAR-1: A Polarisable Electrostatic Foundation Model for Molecular Chemistry",
    "authors": ["Ilyes Batatia", "William J. Baldwin", "Domantas Kuryla", "Joseph Hart", "Elliott Kasoar", "Alin M. Elena"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2602.19411",
    "url": "https://arxiv.org/abs/2602.19411",
    "kind": "preprint",
    "failure_modes": ["local models miss long-range electrostatics and charge transfer", "short-range models four times worse on protein-ligand interactions"],
    "claim": "Adding polarisable long-range electrostatics and charge equilibration gives a fourfold improvement over short-range models on protein-ligand interaction energies.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Can Universal Machine-Learning Interatomic Potentials Capture Small Polarons? A Geometry-Based Benchmark in Transition-Metal Oxides",
    "authors": ["Vladislav Korostelev", "Pjotrs Žguns", "Konstantin Klyukin"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.17352",
    "url": "https://arxiv.org/abs/2610.17352",
    "kind": "preprint",
    "failure_modes": ["no electronic degrees of freedom", "cannot place excess charge away from its donor"],
    "claim": "All tested universal MLIPs fail to stabilize spatially separated polaron-donor configurations and instead localize the electron near the dopant.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Solvating machine-learning interatomic potentials for solution-phase chemistry",
    "authors": ["Anton Z. Ni", "Joonho Lee"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.17226",
    "url": "https://arxiv.org/abs/2610.17226",
    "kind": "preprint",
    "failure_modes": ["gas-phase training limits use in solution", "zwitterions under-solvated with growing chain length"],
    "claim": "Most MLIPs are trained on gas-phase data, which limits their use for solution chemistry; a transferable implicit-solvation correction is proposed.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Intramolecular and water mediated tautomerism of solvated glycine",
    "authors": ["Pengchao Zhang", "Axel Tosello Gardini", "Xuefei Xu", "Michele Parrinello"],
    "year": 2024,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.4c00273",
    "arxiv": "2311.05917",
    "url": "https://arxiv.org/abs/2311.05917",
    "kind": "journal",
    "failure_modes": ["zwitterion-neutral equilibrium needs targeted training data"],
    "claim": "A system-specific deep potential with enhanced sampling gives free energy profiles for the neutral-zwitterion tautomerism of glycine in water.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```
