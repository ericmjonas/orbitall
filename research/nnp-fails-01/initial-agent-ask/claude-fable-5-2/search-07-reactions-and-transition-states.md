# Claude (claude-fable-5-2): search 7, Reactions: transition states, barriers and bond breaking

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for benchmarks of NNPs on barrier heights, transition-state searches, bond dissociation curves and energies, proton transfer, reactive MD and enzyme reactions. The picture has two clear halves. For models trained on near-equilibrium data (the ANI family, MACE-OFF-like models, the first Egret models) the failure is well documented from 2022 on: barrier errors of tens of kcal/mol and missed transition states. For models trained on data with reactive structures (OMol25 models, AIMNet2-rxn, ANI-1xBB) recent benchmarks are mostly positive, with success rates above 90% in transition-state searches of organic reactions. Hard failures remain for bond dissociation curves outside the training data, for proton transfer with general models, and for the topology of the surface (missing and spurious stationary points). I found nothing that documents spurious reactions in long MD.

"Checked" means I read the arXiv record, the Crossref or publisher record, or the page itself in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Models trained near equilibrium fail for reactions

**Transition1x: a dataset for building generalizable reactive machine learning potentials.** Mathias Schreiner, Arghya Bhowmik, Tejs Vegge, Jonas Busk, Ole Winther. 2022. Scientific Data.
- DOI 10.1038/s41597-022-01870-w (seen in the publisher URL); arXiv 2207.12858; https://arxiv.org/abs/2207.12858
- Claim: ML models have "had limited success as surrogate potentials for reaction barrier search ... due to the scarcity of training data in relevant transition state regions". "We show that ML models cannot learn features in transition-state regions solely by training on hitherto popular benchmark datasets."
- Tested: equivariant message-passing models trained on ANI-1x, QM9 and Transition1x, cross-validated; reference ωB97x/6-31G(d).
- Relation to us: gas-phase organic reactions. The paper that first showed the failure with numbers.
- Fix: 9.6 million DFT points on and around 10,000 reaction paths.
- How sure: checked (arXiv record).

**Egret-1: pretrained neural network potentials for efficient and accurate bioorganic simulation.** Elias L. Mann, Corin C. Wagen, Jonathon E. Vandezande, et al. 2025. arXiv preprint.
- arXiv 2504.20955; https://arxiv.org/abs/2504.20955
- Claim relevant here (snippet of the GMTKN55 table and text): "Barrier heights are poorly described by Egret-1 and Egret-1e, which lack transition states in their training data, but adding transition-state data to Egret-1t dramatically improves the model's performance": about 28 to 36 kcal/mol against 13.9 for the model with transition-state data, 11.8 for AIMNet2 and 2.5 for the reference DFT.
- Relation to us: gas phase, main-group organic chemistry. Even the "fixed" models are 5 times worse than DFT on barriers.
- How sure: checked (arXiv record); the numbers are from a snippet.

**ANI-1xBB: an ANI-based reactive potential for small organic molecules.** Shuhao Zhang, Roman Zubatyuk, Yinuo Yang, Adrian Roitberg, Olexandr Isayev. 2025. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.5c00347; ChemRxiv DOI 10.26434/chemrxiv-2025-m2nqq; https://doi.org/10.1021/acs.jctc.5c00347
- Claim: a model trained on off-equilibrium conformers from an automated bond-breaking workflow "significantly enhances the prediction of reaction energetics, barrier heights, and bond dissociation energies, surpassing conventional ANI models". That is the developers' own statement that conventional ANI models are poor at all three.
- Relation to us: gas-phase organic reactions, pericyclic and radical processes.
- Fix: bond-breaking training data.
- How sure: checked (Crossref records; abstract from the ChemRxiv record).

**Efficient transition state searches by freezing string method with graph neural network potentials.** Jonah Marks, Joseph Gomes. 2025. arXiv preprint.
- arXiv 2501.06159; https://arxiv.org/abs/2501.06159
- Claim: a SchNet model pre-trained on ANI-1 has to be fine-tuned on reactant, product and transition-state structures; "fine-tuning reduces GNN-FT errors by orders of magnitude for out-of-distribution cases such as non-covalent interactions, and improves TS-region predictions". After fine-tuning the success rate is 100%.
- Relation to us: gas-phase organic reactions.
- How sure: checked (arXiv record).

**A dataset of chemical reaction pathways incorporating halogen chemistry (Halo8).** Minhyeok Lee, Jinyoung Jeong, Islambek Ashyrmamatov, et al. 2025. Scientific Data.
- DOI 10.1038/s41597-025-05944-3; https://doi.org/10.1038/s41597-025-05944-3
- Claim: "Existing quantum chemical datasets predominantly focus on equilibrium structures and exhibit limited halogen coverage, despite halogens being present in approximately 25% of pharmaceuticals."
- Relation to us: a coverage gap that matters for medicinal chemistry: reactions of fluorine-, chlorine- and bromine-containing molecules.
- Fix: about 20 million calculations on 19,000 reaction pathways.
- How sure: checked (Crossref record with abstract).

## The topology of the surface: missed and spurious stationary points

**Global properties of the energy landscape: a testing and training arena for machine learned potentials.** Vlad Cărare, Fabian L. Thiemann, Joe Morrow, et al. 2025. arXiv preprint.
- arXiv 2508.16425; https://arxiv.org/abs/2508.16425
- Claim: "all the models considered miss over half of the DFT transition states and generate stable unphysical structures throughout the potential energy surface"; pathway data improves kinetics, "however, these models still produce many spurious stable structures". See area 2.
- Relation to us: gas-phase small organic molecules; kinetics and reaction discovery.
- How sure: checked (arXiv record).

**Hessian-informed machine learning interatomic potential towards bridging theory and experiments.** Bangchen Yin, Jian Ouyang, Zhen Fan, et al. 2026. arXiv preprint.
- arXiv 2603.25373; https://arxiv.org/abs/2603.25373
- Claim: local curvature "remains far beyond reach for complex systems"; training with Hessian information "significantly improves transition-state search and brings Gibbs free-energy predictions close to chemical accuracy". The implied failure is that models trained on energies and forces alone have curvature too poor for reliable saddle-point searches.
- Fix: Hessian-informed training that needs far fewer Hessian labels.
- How sure: checked (arXiv record).

## Bond dissociation

**Are neural scaling laws leading quantum chemistry astray?** Siwoo Lee, Adji Bousso Dieng. 2025. arXiv preprint.
- arXiv 2509.26397; https://arxiv.org/abs/2509.26397
- Claim: "regardless of dataset size or model capacity, models trained only on stable structures fail dramatically to even qualitatively reproduce the H2 energy curve." "The largest foundation models trained on the largest and most diverse datasets containing dissociating diatomics exhibit serious failures on simple diatomic molecules. Most strikingly, they cannot reproduce the trivial repulsive energy curve of two bare protons, revealing their failure to learn the basic Coulomb's law."
- Tested: models of increasing size and data, and the largest foundation models (by a snippet: UMA, MACE-OMol, eSEN, Orb-v3, AIMNet2), on diatomic dissociation curves.
- Relation to us: gas phase. Diatomics are not our chemistry, but the result bears on every bond-breaking curve and on how far to trust extrapolation.
- Fix: none; "scaling alone is insufficient".
- How sure: checked (arXiv record); the model list is from a snippet.

**ExpBDE54: a slim experimental benchmark for exploring the Pareto frontier of bond-dissociation-enthalpy-prediction methods.** Jonathon E. Vandezande, Corin C. Wagen. 2025. ChemRxiv preprint (Rowan).
- DOI 10.26434/chemrxiv-2025-4s082 (as shown on the Rowan publication page); https://rowansci.com/publications/expbde54
- Claim: mostly counter-evidence. On 54 experimental bond dissociation enthalpies, after a linear correction, the OMol25 models (eSEN-S root-mean-square error 3.56 kcal/mol, UMA-M 3.65, UMA-S 3.80) match good DFT (about 3.6 to 4.1) and beat semiempirical methods (g-xTB 4.66, GFN2-xTB 9.47). Specific failures: UMA-M, like its reference functional, "greatly overpredict[s]" the value for hydrogen abstraction from acetone, and eSEN-S under-predicts terminal C–H cleavage in triply bonded species by a few kcal/mol.
- Relation to us: gas-phase homolytic bond strengths of small organic molecules, mostly C–H and C–halogen.
- How sure: checked (Rowan publication page fetched; I did not see the ChemRxiv record itself).

**Transferable machine learning interatomic potential for bond dissociation energy prediction of drug-like molecules.** Elena Gelžinytė, Mario Öeren, Matthew D. Segall, Gábor Csányi. 2023 preprint (a search result lists a journal version in the Journal of Chemical Theory and Computation; record not seen).
- ChemRxiv DOI 10.26434/chemrxiv-2023-l85nf-v2; https://doi.org/10.26434/chemrxiv-2023-l85nf-v2
- Claim: counter-evidence for a purpose-built model. A MACE model covering open- and closed-shell molecules of H, C and O reaches a bond dissociation energy error of 1.37 kcal/mol on a cytochrome P450 set and beats AM1, GFN2-xTB and ANI-2x (on COMP6). It needed radical training data and a "minimal extension" before it found reasonable hydrogen-abstraction paths.
- Relation to us: drug metabolism; three elements only.
- How sure: checked (Crossref ChemRxiv record with abstract).

## Proton transfer and enzyme reactions

**Benchmark of approximate quantum chemical and machine learning potentials for biochemical proton transfer reactions.** Guilherme M. Arantes, Jan Řezáč. 2025. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.5c00690; ChemRxiv DOI 10.26434/chemrxiv-2025-xt41p; https://doi.org/10.1021/acs.jctc.5c00690
- Claim: against MP2 reference data for proton transfers representative of biochemistry, "the ML-corrected (Δ-learning) model PM6-ML improves accuracy for all properties and chemical groups, and transfers well to QM/MM simulations. Conversely, standalone ML potentials perform poorly for most reactions."
- Tested: semiempirical and tight-binding methods, PM6-ML and "recently developed" standalone ML potentials (not named in the abstract); isolated and microsolvated reactions with QM/MM.
- Relation to us: proton transfer is the most common reaction in enzymes and in solution. Highly relevant, and independent of any NNP developer.
- Fix: Δ-learning on a semiempirical baseline.
- How sure: checked (Crossref records; abstract from the ChemRxiv record).

**pdb2reaction: end-to-end reaction-path elucidation from PDB structures using machine-learning interatomic potentials.** Takuto Ohmura, Hajime Sato, Tohru Terada. 2026. ChemRxiv preprint.
- DOI 10.26434/chemrxiv.15003538/v2; https://doi.org/10.26434/chemrxiv.15003538/v2
- Claim: on 23 reaction steps from six enzymes, the workflow "recovered the literature mechanisms for 16 out of 23 steps using two of the five tested MLIP backends". So the best models miss about 30% of the steps and three of the five models do worse.
- Relation to us: enzyme mechanisms from cluster models.
- How sure: checked (Crossref record with abstract).

**Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential.** Meng Gao, Armin Shayesteh Zadeh, Aniruddha Seal, et al. 2026. arXiv preprint.
- arXiv 2609.09293; https://arxiv.org/abs/2609.09293
- Claim: counter-evidence. eSEN-omol reproduces "experimental barrier trends for Claisen rearrangement in chorismate mutase", resolves intermediates in PETase and distinguishes mechanisms for a metal-activated phosphoryl transfer, in complete solvated enzymes, without system-specific tuning.
- How sure: checked (arXiv record).

## Transition-state searches and barriers with the newest models

**Reliable and efficient automated transition-state searches with machine-learned interatomic potentials.** Jonah Marks, Jonathon Vandezande, Joseph Gomes. 2026. arXiv preprint.
- arXiv 2604.00405; https://arxiv.org/abs/2604.00405
- Claim: counter-evidence. Across 58 reactions, "models trained on the Open Molecules 2025 dataset exhibit markedly superior performance, with MACE-OMol25 achieving a 96.6% success rate"; UMA-Medium shows "promising transferability" to transition-metal reactions. The comparison models AIMNet2 and GFN2-xTB do worse (numbers not in the abstract). The reliability of MLIPs for such searches "remains underexplored".
- Relation to us: organic, polymerization and organometallic reactions in the gas phase; the workflow still ends with DFT refinement.
- How sure: checked (arXiv record).

**Anticipating the selectivity of intramolecular cyclization reaction pathways with neural network potentials.** Nicholas Casetti, Dylan Anstine, Olexandr Isayev, Connor W. Coley. 2025. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.5c01161; arXiv 2507.10400; https://arxiv.org/abs/2507.10400
- Claim: counter-evidence with a caveat. The reaction-trained AIMNet2-rxn estimates activation energies well enough to anticipate stereoselectivity in cyclizations; by a snippet, the error against its reference DFT is 2.9 kcal/mol "excluding 2 outliers", against 11.2 for GFN2-xTB.
- Relation to us: natural-product-like cyclizations. 2.9 kcal/mol is still a factor of about 100 in rate at room temperature.
- How sure: checked (arXiv record with DOI); the numbers are from a snippet.

**Exploring the frontiers of condensed-phase chemistry with a general reactive machine learning potential (ANI-1xnr).** Shuhao Zhang, Małgorzata Z. Makoś, Ryan B. Jadrich, et al. 2024. Nature Chemistry.
- DOI 10.1038/s41557-023-01427-3; https://doi.org/10.1038/s41557-023-01427-3
- Claim: counter-evidence. A reactive model for C, H, N and O in the condensed phase "closely matches experiment (when available) and/or previous studies" in five applications (combustion, carbon nucleation, prebiotic glycine formation and others).
- Relation to us: high-temperature reactive chemistry of four elements; not solution organic chemistry.
- How sure: checked (Crossref record with abstract).

See also area 1 (AIMNet2-NSE: most models cannot treat radicals) and area 4 (SO3LR Tauri lists reaction barriers among the things that still need work).

## Not found

- **Spurious reactions in long MD with general NNPs** (invented bond formation, unwanted proton transfers). No paper reports this as its finding; the hybrid ANI-2x/AMOEBA paper in area 5 mentions proton transfers in ANI-2x trajectories in passing.
- **Charged and solvated organic reactions** (SN2 with anions, acid–base chemistry in explicit solvent) with general NNPs. Only the proton-transfer benchmark above; the implicit-solvation paper in area 1 mentions screening of SNAr reactions.
- **Independent barrier-height benchmark (BH76, BH9) of the OMol25 models side by side.** Not found; the Egret-1 table is the closest.
- **Organometallic catalysis.** Only the transition-metal part of the Marks et al. benchmark; nothing on spin crossover along reaction paths.
- **A comparison of MLIPs with a generative transition-state model.** A ChemRxiv preprint that compares seven MLIPs with React-OT appeared in search results; I did not see its record and do not list it.

```json
[
  {
    "title": "Transition1x - a Dataset for Building Generalizable Reactive Machine Learning Potentials",
    "authors": ["Mathias Schreiner", "Arghya Bhowmik", "Tejs Vegge", "Jonas Busk", "Ole Winther"],
    "year": 2022,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-022-01870-w",
    "arxiv": "2207.12858",
    "url": "https://arxiv.org/abs/2207.12858",
    "kind": "journal",
    "failure_modes": ["models trained on equilibrium data fail in transition-state regions", "limited success as surrogates for barrier search"],
    "claim": "ML models cannot learn features in transition-state regions solely by training on popular near-equilibrium benchmark datasets such as ANI-1x.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Egret-1: Pretrained Neural Network Potentials for Efficient and Accurate Bioorganic Simulation",
    "authors": ["Elias L. Mann", "Corin C. Wagen", "Jonathon E. Vandezande", "Arien M. Wagen", "Spencer C. Schneider"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.20955",
    "url": "https://arxiv.org/abs/2504.20955",
    "kind": "preprint",
    "failure_modes": ["barrier heights off by tens of kcal/mol without transition-state training data", "barriers still far worse than DFT with it"],
    "claim": "Barrier heights are poorly described by models that lack transition states in their training data (about 28-36 kcal/mol), and adding such data improves this to about 14 kcal/mol against 2.5 for DFT (from the paper body).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "ANI-1xBB: An ANI-Based Reactive Potential for Small Organic Molecules",
    "authors": ["Shuhao Zhang", "Roman Zubatyuk", "Yinuo Yang", "Adrian Roitberg", "Olexandr Isayev"],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00347",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00347",
    "kind": "journal",
    "failure_modes": ["conventional ANI models poor for reaction energetics, barrier heights and bond dissociation energies"],
    "claim": "Training on off-equilibrium bond-breaking conformers significantly improves reaction energetics, barrier heights and bond dissociation energies over conventional ANI models.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Efficient Transition State Searches by Freezing String Method with Graph Neural Network Potentials",
    "authors": ["Jonah Marks", "Joseph Gomes"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2501.06159",
    "url": "https://arxiv.org/abs/2501.06159",
    "kind": "preprint",
    "failure_modes": ["model pre-trained on ANI-1 needs fine-tuning for transition-state regions", "large out-of-distribution errors before fine-tuning"],
    "claim": "A GNN pre-trained on ANI-1 must be fine-tuned on reactant, product and transition-state structures; fine-tuning cuts out-of-distribution errors by orders of magnitude and gives a 100% success rate in transition-state searches.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A dataset of chemical reaction pathways incorporating halogen chemistry",
    "authors": ["Minhyeok Lee", "Jinyoung Jeong", "Islambek Ashyrmamatov", "Umit V. Ucak", "Sunwoo Kim", "Juyong Lee"],
    "year": 2025,
    "venue": "Scientific Data",
    "doi": "10.1038/s41597-025-05944-3",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41597-025-05944-3",
    "kind": "journal",
    "failure_modes": ["reaction datasets focus on equilibrium structures", "limited halogen coverage in reaction data"],
    "claim": "Existing quantum chemical datasets focus on equilibrium structures and have limited halogen coverage although halogens occur in about 25% of pharmaceuticals.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Global properties of the energy landscape: a testing and training arena for machine learned potentials",
    "authors": ["Vlad Cărare", "Fabian L. Thiemann", "Joe Morrow", "David J. Wales", "Edward O. Pyzer-Knapp", "Luke Dicks"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2508.16425",
    "url": "https://arxiv.org/abs/2508.16425",
    "kind": "preprint",
    "failure_modes": ["over half of DFT transition states missed", "spurious stable structures", "wrong kinetics"],
    "claim": "All tested MLIPs miss over half of the DFT transition states and produce stable unphysical structures; pathway data helps kinetics but spurious structures remain.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Hessian-informed machine learning interatomic potential towards bridging theory and experiments",
    "authors": ["Bangchen Yin", "Jian Ouyang", "Zhen Fan", "Kailai Lin", "Hanshi Hu", "Dingshun Lv"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.25373",
    "url": "https://arxiv.org/abs/2603.25373",
    "kind": "preprint",
    "failure_modes": ["poor curvature without Hessian supervision", "unreliable transition-state searches and free energies"],
    "claim": "Hessian-informed training significantly improves transition-state searches and brings Gibbs free energies close to chemical accuracy, which energy-and-force training does not deliver.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Are neural scaling laws leading quantum chemistry astray?",
    "authors": ["Siwoo Lee", "Adji Bousso Dieng"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2509.26397",
    "url": "https://arxiv.org/abs/2509.26397",
    "kind": "preprint",
    "failure_modes": ["H2 dissociation curve qualitatively wrong", "foundation models fail on simple diatomics", "Coulomb repulsion of two protons not reproduced", "scaling data and model size does not help"],
    "claim": "Models trained only on stable structures fail to reproduce the H2 dissociation curve at any scale, and the largest foundation models fail on simple diatomics, including the repulsion of two bare protons.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "ExpBDE54: A Slim Experimental Benchmark for Exploring the Pareto Frontier of Bond-Dissociation-Enthalpy-Prediction Methods",
    "authors": ["Jonathon E. Vandezande", "Corin C. Wagen"],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-4s082",
    "arxiv": null,
    "url": "https://rowansci.com/publications/expbde54",
    "kind": "preprint",
    "failure_modes": ["bond dissociation enthalpies", "specific outliers inherited from the reference functional"],
    "claim": "After linear correction, OMol25-trained NNPs predict experimental bond dissociation enthalpies with errors of about 3.6-3.8 kcal/mol, on par with good DFT and better than semiempirical methods.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Transferable Machine Learning Interatomic Potential for Bond Dissociation Energy Prediction of Drug-like Molecules",
    "authors": ["Elena Gelžinytė", "Mario Öeren", "Matthew D. Segall", "Gábor Csányi"],
    "year": 2023,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2023-l85nf-v2",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2023-l85nf-v2",
    "kind": "preprint",
    "failure_modes": ["radicals need dedicated training data", "general ANI-2x limited to closed-shell molecules"],
    "claim": "A MACE model trained on open- and closed-shell H, C, O molecules reaches a bond dissociation energy error of 1.37 kcal/mol on a P450 set and outperforms ANI-2x, AM1 and GFN2-xTB.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Benchmark of Approximate Quantum Chemical and Machine Learning Potentials for Biochemical Proton Transfer Reactions",
    "authors": ["Guilherme M. Arantes", "Jan Řezáč"],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c00690",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.5c00690",
    "kind": "journal",
    "failure_modes": ["standalone ML potentials poor for proton transfer reactions"],
    "claim": "For biochemical proton transfer reactions, the delta-learning model PM6-ML improves accuracy for all properties, whereas standalone ML potentials perform poorly for most reactions.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "pdb2reaction: End-to-End Reaction-Path Elucidation from PDB Structures Using Machine-Learning Interatomic Potentials",
    "authors": ["Takuto Ohmura", "Hajime Sato", "Tohru Terada"],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15003538/v2",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15003538/v2",
    "kind": "preprint",
    "failure_modes": ["enzyme reaction steps not recovered", "large differences between MLIP backends"],
    "claim": "On 23 enzyme reaction steps, literature mechanisms were recovered for 16 steps with two of five tested MLIP backends.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential",
    "authors": ["Meng Gao", "Armin Shayesteh Zadeh", "Aniruddha Seal", "Siva Dasetty", "Siddarth K. Achar", "Misko Dzamba"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2609.09293",
    "url": "https://arxiv.org/abs/2609.09293",
    "kind": "preprint",
    "failure_modes": ["enzyme reaction barriers"],
    "claim": "eSEN-omol reproduces experimental barrier trends and resolves mechanisms for three enzymes simulated in full with explicit solvent, without system-specific tuning.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Reliable and Efficient Automated Transition-State Searches with Machine-Learned Interatomic Potentials",
    "authors": ["Jonah Marks", "Jonathon Vandezande", "Joseph Gomes"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2604.00405",
    "url": "https://arxiv.org/abs/2604.00405",
    "kind": "preprint",
    "failure_modes": ["transition-state search reliability", "older models less reliable than OMol25 models"],
    "claim": "Across 58 reactions, OMol25-trained models are markedly superior for transition-state searches, with MACE-OMol25 reaching a 96.6% success rate.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Anticipating the Selectivity of Intramolecular Cyclization Reaction Pathways with Neural Network Potentials",
    "authors": ["Nicholas Casetti", "Dylan Anstine", "Olexandr Isayev", "Connor W. Coley"],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.5c01161",
    "arxiv": "2507.10400",
    "url": "https://arxiv.org/abs/2507.10400",
    "kind": "journal",
    "failure_modes": ["activation energies", "outliers excluded"],
    "claim": "The reaction-trained AIMNet2-rxn estimates activation energies well enough to anticipate stereoselectivity in cyclizations (about 2.9 kcal/mol against its reference DFT, excluding two outliers, from the paper body).",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Exploring the frontiers of condensed-phase chemistry with a general reactive machine learning potential",
    "authors": ["Shuhao Zhang", "Małgorzata Z. Makoś", "Ryan B. Jadrich", "Elfi Kraka", "Kipton Barros", "Benjamin T. Nebgen"],
    "year": 2024,
    "venue": "Nature Chemistry",
    "doi": "10.1038/s41557-023-01427-3",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41557-023-01427-3",
    "kind": "journal",
    "failure_modes": ["general reactive chemistry of C, H, N, O"],
    "claim": "ANI-1xnr, trained by automated sampling of condensed-phase reactions, closely matches experiment or earlier model-chemistry studies in five reactive applications for C, H, N and O.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```
