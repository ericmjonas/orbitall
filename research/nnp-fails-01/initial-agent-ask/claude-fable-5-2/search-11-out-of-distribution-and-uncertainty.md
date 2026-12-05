# Claude (claude-fable-5-2): search 11, Out-of-distribution chemistry, coverage and uncertainty

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for studies of how NNPs behave outside their training distribution (new chemistry, new elements, larger systems, unusual geometries), for studies of whether uncertainty estimates warn the user, and for the side effects of fine-tuning. The evidence that foundation models degrade under distribution shift is solid and recent, with two dedicated benchmark papers (2025 to 2026) that include pretrained models. The evidence that uncertainty estimates are unreliable out of distribution is also solid but comes mostly from materials test systems. On fine-tuning, a 2026 systematic study finds that forgetting is real but avoidable. I did not find a study of silent failures on unsupported elements or a systematic hunt for drug-like outliers.

Many papers in other areas are out-of-distribution results in disguise; I refer to them and do not repeat them in full. "Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Distribution shift in chemical space

**Understanding and mitigating distribution shifts for universal machine learning interatomic potentials.** Tobias Kreiman, Aditi S. Krishnapriyan. 2026 (arXiv 2025, under the title "Understanding and mitigating distribution shifts for machine learning force fields"). Digital Discovery.
- DOI 10.1039/d5dd00260e; arXiv 2503.08674; https://arxiv.org/abs/2503.08674
- Claim: diagnostic experiments reveal "common shifts that pose significant challenges, even for large foundation models trained on extensive data". The authors "hypothesize that current supervised training methods inadequately regularize MLFFs, resulting in overfitting and learning poor representations of out-of-distribution systems". By a snippet: "despite its scale, MACE-OFF experiences force norm, connectivity, and element distribution shifts when evaluated on 10k new molecules from SPICEv2."
- Tested: several models including MACE-OFF, on shifts in atomic features, force norms and graph connectivity.
- Relation to us: organic molecules; the test molecules are from the same kind of dataset as the training set, so the shift a medicinal chemist's molecules cause is likely larger.
- Fix: test-time refinement (graph edits; gradient steps on a cheap physical prior) without new DFT labels.
- How sure: checked (arXiv and Crossref records); the MACE-OFF statement is from a snippet.

**Benchmarking compositional generalisation for machine learning interatomic potentials.** Amir Masoud Nourollah, Irtaza Khalid, Stefano Leoni, Steven Schockaert. 2026. NeurIPS 2026, Evaluations and Datasets track (as stated in the arXiv comment).
- arXiv 2605.08988; https://arxiv.org/abs/2605.08988
- Claim: on four tasks where generalization "should be feasible for models that learn the underlying physical principles", the tasks are "highly challenging for state-of-the-art models, with errors on out-of-distribution examples often an order of magnitude higher than on in-distribution examples, even when using foundation models that have been pre-trained on millions of molecules".
- Relation to us: gas-phase molecules built from known fragments in new combinations, which is what a medicinal chemistry series is.
- How sure: checked (arXiv record).

**Performance of Meta's Universal Model for Atoms across the conformational and configurational space of diverse transition-metal catalysts.** Adarsh V. Kalikadien, Evgeny A. Pidko. 2026. The Journal of Physical Chemistry A.
- DOI 10.1021/acs.jpca.5c07061; https://doi.org/10.1021/acs.jpca.5c07061
- Claim (snippets of the full text): UMA (the small model) ranks conformers and configurational isomers of transition-metal complexes reliably for 84% of ligands in rigid Ni–Cl2 complexes but only 53% in flexible asymmetric environments, mainly where the differences are below 2 kJ/mol; lower reliability (about 44%) is mentioned for Ru(II) and Mn(I) complexes and fluxional systems.
- Relation to us: organometallic catalysts; an independent test of UMA where it is needed most for synthesis.
- How sure: checked (Crossref record, no abstract); the numbers are from snippets and should be confirmed.

**Are neural scaling laws leading quantum chemistry astray?** Siwoo Lee, Adji Bousso Dieng. 2025. arXiv preprint.
- arXiv 2509.26397; https://arxiv.org/abs/2509.26397
- Claim: "scaling alone is insufficient for building reliable quantum chemical models"; models extrapolate to stretched and compressed bonds only if such geometries are in the training set, and the largest foundation models still fail on simple diatomics. See area 7.
- How sure: checked (arXiv record).

Related results in other areas: redox potentials of ions under-represented in OMol25 (Chen et al., area 1); high-energy conformers (Kong and Bryce, area 2); protein–ligand complexes larger than the training systems (Rowan and AceFF, area 3); materials-trained models on organic conformers and liquids (Batatia et al., area 2; Ju et al., area 4); missing elements in ANI-2x (Wang et al., area 2; Karwounopoulos et al., area 5); long-range corrections as a requirement for transfer to unseen chemical space (Sanocki and Zavadlav, area 6); halogen reactions missing from datasets (Halo8, area 7); salts and little-sampled functional groups in crystals (Nickerson and Johnson, area 8).

## Uncertainty estimates do not reliably warn the user

**Single-model uncertainty quantification in neural network potentials does not consistently outperform model ensembles.** Aik Rui Tan, Shingo Urata, Samuel Goldman, Johannes C. B. Dietschreit, Rafael Gómez-Bombarelli. 2023. npj Computational Materials.
- DOI 10.1038/s41524-023-01180-8; https://doi.org/10.1038/s41524-023-01180-8
- Claim: "Neural networks (NNs) often assign high confidence to their predictions, even for points far out of distribution ... this problem leads to unphysical structures that disrupt simulations, or to biased statistics and dynamics that do not reflect the true physics." Across ensembles, mean-variance estimation, evidential regression and Gaussian mixture models, "none of the methods consistently outperformed each other".
- Tested: rMD17 molecules, ammonia inversion, silica glass.
- Relation to us: small organic molecules and a materials case; system-specific models.
- How sure: checked (Crossref record with abstract).

**Comparative study of ensemble-based uncertainty quantification methods for neural network interatomic potentials.** Yonatan Kurniawan, Mingjian Wen, Ellad B. Tadmor, Mark K. Transtrum. 2026 (arXiv 2025). Machine Learning: Science and Technology.
- DOI 10.1088/2632-2153/ae9fb4; arXiv 2508.06456; https://arxiv.org/abs/2508.06456
- Claim: "uncertainty estimates can behave counterintuitively in OOD settings, often plateauing or even decreasing as predictive errors grow", which shows "fundamental limitations of current uncertainty quantification approaches".
- Tested: bootstrap, dropout, random-initialization and snapshot ensembles on carbon allotropes.
- Relation to us: a materials test system; the finding is about the method, not the chemistry.
- How sure: checked (arXiv record with DOI).

**Knowing when to trust machine-learned interatomic potentials.** Shams Mehdi, Ilkwon Cho, Olexandr Isayev. 2026. arXiv preprint.
- arXiv 2605.00640; https://arxiv.org/abs/2605.00640
- Claim: ensemble methods "scale unfavorably with foundation-scale MLIPs, and their member-disagreement signals correlate weakly with per-molecule prediction error".
- Relation to us: organic molecules; from the group behind ANI and AIMNet2, whose models are the ones that ship with ensembles.
- Fix: a classifier on the frozen per-atom representations that gives a reliability probability (PROBE).
- How sure: checked (arXiv record).

**Quality of uncertainty estimates from neural network potential ensembles.** Leonid Kahle, Federico Zipoli. 2022. Physical Review E.
- DOI 10.1103/physreve.105.015311; https://doi.org/10.1103/physreve.105.015311
- Claim (from memory; the Crossref record has no abstract): ensembles of neural network potentials under-estimate their uncertainty, so the spread of the ensemble is over-confident and needs calibration.
- How sure: checked (Crossref record) for the citation; the claim is from memory.

**Active learning for interatomic potentials: a review of uncertainty-driven data efficiency.** Ilya V. Chepkasov, Alexander V. Shapeev, Alexander G. Kvashnin. 2026. arXiv preprint (review).
- arXiv 2610.23776; https://arxiv.org/abs/2610.23776
- Claim: from a survey of more than seventy studies, "uncertainty estimates are not interchangeable across model architectures and are frequently the least reliable exactly where they matter most".
- How sure: checked (arXiv record).

**Graph neural network interatomic potential ensembles with calibrated aleatoric and epistemic uncertainty on energy and forces.** Jonas Busk, Mikkel N. Schmidt, Ole Winther, Tejs Vegge, Peter Bjørn Jørgensen. 2023. arXiv preprint (I believe published in Physical Chemistry Chemical Physics; record not seen).
- arXiv 2305.16325; https://arxiv.org/abs/2305.16325
- Claim: counter-evidence. With post hoc recalibration, ensembles give "good uncertainty calibration, with predicted uncertainty correlating with expected error" on ANI-1x and Transition1x. Calibration is shown on data like the training data, not far out of distribution.
- How sure: checked (arXiv record).

## Fine-tuning and its side effects

**Fine-tuning MLIP foundation models: strategies for accuracy and transferability.** Tamás Lajos Tompa, Eszter Varga-Umbrich, Ilyes Batatia, et al. 2026. arXiv preprint.
- arXiv 2606.12704; https://arxiv.org/abs/2606.12704
- Claim: across five benchmarks (aqueous NaCl, ice polymorphs, SN2 reactions, SPICE biomolecules, lithium electrolytes), "naive fine-tuning offers the best convergence for single-system applications, while multihead replay ... is the only approach tested that consistently preserves out-of-distribution robustness, maintaining both pretraining-distribution accuracy for broader deployment and many-body short-range repulsion". So naive fine-tuning, layer freezing and low-rank adaptation lose general accuracy and can lose short-range repulsion. Also: "foundation model quality, correct E0 initialisation, and well-chosen hyperparameters are prerequisites whose impact routinely exceeds that of the fine-tuning strategy".
- Relation to us: includes organic reactions and biomolecular fragments. Directly useful for anyone who plans to fine-tune.
- Fix: multihead replay, with original or pseudo-labelled data.
- How sure: checked (arXiv record).

**Fine-tuning universal machine-learned interatomic potentials: a tutorial on methods and applications.** Xiaoqing Liu, Kehan Zeng, Zedong Luo, et al. 2025. arXiv preprint.
- arXiv 2506.21935; https://arxiv.org/abs/2506.21935
- Claim: universal models "often require fine-tuning to achieve task-specific accuracy", and "there remains a lack of systematic guidance on how to effectively fine-tune these models".
- Relation to us: materials examples; the statement of need is general.
- How sure: checked (arXiv record).

Related results in other areas: per-crystal fine-tuning needed for polymorph ranking and sublimation enthalpies (area 8); fine-tuning corrects systematic softening (Deng et al., area 9); active-learned data from one architecture does not help another (Niblett et al., area 4); phonon fine-tuning needs co-training "to mitigate catastrophic forgetting" (Koker et al., area 9).

## Not found

- **Silent failures on unsupported elements or charge states in common software.** No study found; only statements of the element lists.
- **A systematic search for drug-like outliers** (unusual scaffolds, strained rings, hypervalent sulfur and phosphorus, natural products) on which pretrained models fail. Not found.
- **Calibration of uncertainty for the OMol25 models** (UMA, eSEN, MACE-OMol). Not found; these models ship without an uncertainty estimate.
- **Geometries from experiment or from generative models** as an out-of-distribution input. Not found as a study; the ligand-strain papers in area 2 touch it.
- **Evidence that more data and larger models do close the gaps** was found only in developers' benchmark papers (for example the Eastman et al. benchmark in area 1, where accuracy follows model and dataset size); the Lee and Dieng and Nourollah et al. papers argue the opposite for extrapolation.

```json
[
  {
    "title": "Understanding and mitigating distribution shifts for universal machine learning interatomic potentials",
    "authors": ["Tobias Kreiman", "Aditi S. Krishnapriyan"],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/d5dd00260e",
    "arxiv": "2503.08674",
    "url": "https://arxiv.org/abs/2503.08674",
    "kind": "journal",
    "failure_modes": ["force-norm, connectivity and element distribution shifts", "foundation models overfit and represent out-of-distribution systems poorly", "MACE-OFF degrades on new SPICE molecules"],
    "claim": "Common distribution shifts in atomic features, force norms and connectivity pose significant challenges even for large foundation models, which appear inadequately regularized by supervised training.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Compositional Generalisation for Machine Learning Interatomic Potentials",
    "authors": ["Amir Masoud Nourollah", "Irtaza Khalid", "Stefano Leoni", "Steven Schockaert"],
    "year": 2026,
    "venue": "NeurIPS 2026",
    "doi": null,
    "arxiv": "2605.08988",
    "url": "https://arxiv.org/abs/2605.08988",
    "kind": "conference",
    "failure_modes": ["out-of-distribution errors an order of magnitude higher", "no compositional generalization to unseen fragment combinations"],
    "claim": "On four compositional-generalization tasks, errors on out-of-distribution molecules are often an order of magnitude higher than in distribution, even for foundation models pre-trained on millions of molecules.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Performance of Meta's Universal Model for Atoms across the Conformational and Configurational Space of Diverse Transition-Metal Catalysts",
    "authors": ["Adarsh V. Kalikadien", "Evgeny A. Pidko"],
    "year": 2026,
    "venue": "The Journal of Physical Chemistry A",
    "doi": "10.1021/acs.jpca.5c07061",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpca.5c07061",
    "kind": "journal",
    "failure_modes": ["unreliable ranking of conformers and isomers of flexible transition-metal complexes", "small energy differences not resolved"],
    "claim": "UMA ranks conformers and configurational isomers reliably for 84% of ligands in rigid nickel complexes but only about half in flexible asymmetric ones (from search snippets).",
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
    "failure_modes": ["scaling data and model size does not give extrapolation", "failure outside sampled geometries"],
    "claim": "Scaling model capacity and data does not let models extrapolate to bond dissociation unless stretched geometries are in the training set, and even the largest foundation models fail on simple diatomics.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Single-model uncertainty quantification in neural network potentials does not consistently outperform model ensembles",
    "authors": ["Aik Rui Tan", "Shingo Urata", "Samuel Goldman", "Johannes C. B. Dietschreit", "Rafael Gómez-Bombarelli"],
    "year": 2023,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-023-01180-8",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-023-01180-8",
    "kind": "journal",
    "failure_modes": ["high confidence far out of distribution", "unphysical structures disrupt simulations", "no uncertainty method consistently reliable"],
    "claim": "Neural network potentials often assign high confidence far out of distribution, and none of the tested uncertainty methods consistently outperformed the others.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Comparative study of ensemble-based uncertainty quantification methods for neural network interatomic potentials",
    "authors": ["Yonatan Kurniawan", "Mingjian Wen", "Ellad B. Tadmor", "Mark K. Transtrum"],
    "year": 2026,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ae9fb4",
    "arxiv": "2508.06456",
    "url": "https://arxiv.org/abs/2508.06456",
    "kind": "journal",
    "failure_modes": ["uncertainty plateaus or decreases as out-of-distribution error grows", "precision is a poor proxy for accuracy"],
    "claim": "Ensemble uncertainty estimates can plateau or even decrease as predictive errors grow out of distribution, a fundamental limitation of current approaches.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Knowing when to trust machine-learned interatomic potentials",
    "authors": ["Shams Mehdi", "Ilkwon Cho", "Olexandr Isayev"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2605.00640",
    "url": "https://arxiv.org/abs/2605.00640",
    "kind": "preprint",
    "failure_modes": ["ensemble disagreement correlates weakly with per-molecule error", "ensembles too costly for foundation-scale models"],
    "claim": "Ensemble-based uncertainty scales unfavourably to foundation-scale MLIPs and its disagreement signal correlates weakly with per-molecule error; a classifier on frozen representations does better.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Quality of uncertainty estimates from neural network potential ensembles",
    "authors": ["Leonid Kahle", "Federico Zipoli"],
    "year": 2022,
    "venue": "Physical Review E",
    "doi": "10.1103/physreve.105.015311",
    "arxiv": null,
    "url": "https://doi.org/10.1103/physreve.105.015311",
    "kind": "journal",
    "failure_modes": ["ensemble uncertainties over-confident"],
    "claim": "Ensembles of neural network potentials under-estimate their uncertainty and need calibration (claim recalled; the record seen has no abstract).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Active Learning for Interatomic Potentials: A Review of Uncertainty-Driven Data Efficiency",
    "authors": ["Ilya V. Chepkasov", "Alexander V. Shapeev", "Alexander G. Kvashnin"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.23776",
    "url": "https://arxiv.org/abs/2610.23776",
    "kind": "preprint",
    "failure_modes": ["uncertainty estimates least reliable where they matter most", "not interchangeable across architectures"],
    "claim": "A review of more than seventy studies finds that uncertainty estimates are not interchangeable across architectures and are frequently least reliable exactly where they matter most.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Graph Neural Network Interatomic Potential Ensembles with Calibrated Aleatoric and Epistemic Uncertainty on Energy and Forces",
    "authors": ["Jonas Busk", "Mikkel N. Schmidt", "Ole Winther", "Tejs Vegge", "Peter Bjørn Jørgensen"],
    "year": 2023,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2305.16325",
    "url": "https://arxiv.org/abs/2305.16325",
    "kind": "preprint",
    "failure_modes": ["uncertainty calibration"],
    "claim": "With post hoc recalibration, GNN ensembles give well-calibrated energy and force uncertainties on ANI-1x and Transition1x.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Fine-tuning MLIP foundation models: strategies for accuracy and transferability",
    "authors": ["Tamás Lajos Tompa", "Eszter Varga-Umbrich", "Ilyes Batatia", "Alin M. Elena", "Noam Bernstein", "Gábor Csányi"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2606.12704",
    "url": "https://arxiv.org/abs/2606.12704",
    "kind": "preprint",
    "failure_modes": ["naive fine-tuning loses out-of-distribution robustness", "loss of short-range repulsion after fine-tuning", "sensitivity to reference-energy initialization and hyperparameters"],
    "claim": "Among seven fine-tuning strategies, only multihead replay consistently preserves out-of-distribution robustness, pretraining-distribution accuracy and short-range repulsion; naive fine-tuning is best only for single-system use.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Fine-Tuning Universal Machine-Learned Interatomic Potentials: A Tutorial on Methods and Applications",
    "authors": ["Xiaoqing Liu", "Kehan Zeng", "Zedong Luo", "Yangshuai Wang", "Teng Zhao", "Zhenli Xu"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2506.21935",
    "url": "https://arxiv.org/abs/2506.21935",
    "kind": "preprint",
    "failure_modes": ["universal models need fine-tuning for task-specific accuracy"],
    "claim": "Universal MLIPs often require fine-tuning to reach task-specific accuracy, and systematic guidance on how to fine-tune has been lacking.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```
