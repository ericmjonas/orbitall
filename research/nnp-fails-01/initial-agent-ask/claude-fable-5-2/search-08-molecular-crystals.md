# Claude (claude-fable-5-2): search 8, Organic molecular crystals and polymorphs

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for benchmarks of NNPs on lattice and sublimation energies, polymorph ranking, crystal structure prediction (CSP), cell relaxation, phonons and free energies, and for results on salts, hydrates and co-crystals. The literature is recent (2024 to 2026) and fairly consistent. Pretrained general models rank polymorphs of compounds like their training data reasonably, but several independent papers find that they do not resolve polymorph energy differences without system-specific fine-tuning, and one finds a clear failure for organic salts and little-sampled functional groups. Developers of the newest models (UMA with the OMC25 data, a CSP-specific MACE model) claim DFT-level ranking without fine-tuning; independent confirmation is thin and one counter-example appeared in my search. For phonons and free energies the evidence is mostly from system-specific or fine-tuned models.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Pretrained models for polymorph ranking and CSP

**Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs.** Cameron J. Nickerson, Erin R. Johnson. 2025. Physical Chemistry Chemical Physics.
- DOI 10.1039/d5cp00593k; https://doi.org/10.1039/d5cp00593k
- Claim: "The MACE-OFF23(M) machine-learned potential holds promise for crystal structure prediction of compounds similar to its training data, but not for new or little-sampled functional groups or organic salts." By snippets: tested for geometry optimization and energy ranking of candidate structures of 28 compounds; the sublimation-enthalpy error is 7.5 kJ/mol for MACE-OFF23 against 20.5 kJ/mol for ANI-2x; the groups that used ANI-2x and AIMNet in the seventh blind test "began by enhancing the model"; long-range electrostatics is named as an open problem.
- Relation to us: organic molecular crystals, including salts, which are the usual solid form of drugs. An independent test by a DFT-dispersion group. The most relevant paper in this area.
- Fix: none; the paper advises caution for salts and unusual groups.
- How sure: checked (Crossref record with its one-sentence abstract); the numbers are from snippets.

**MolCryst-MLIPs: a machine-learned interatomic potentials database for molecular crystals.** Adam Lahouari, Shen Ai, Jihye Han, et al. 2026. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.6c00735; arXiv 2604.13897; https://arxiv.org/abs/2604.13897
- Claim: "Benchmarked against three state-of-the-art foundation models on the DFT-labelled polymorph set, only the fine-tuned models resolve the polymorphic energy landscape." By snippets: for niacinamide and pyrazinamide a specific inversion of the polymorph order was corrected only by fine-tuning, and transferability holds within one chemical system, not across compounds.
- Tested: fine-tuned MACE models for nine molecular crystals (benzamide, benzoic acid, coumarin, nicotinamide and others) against three foundation models (not named in the abstract).
- Relation to us: drug-like molecular crystals.
- Fix: system-specific fine-tuning with an automated pipeline.
- How sure: checked (arXiv record with DOI).

**The acridine polymorph landscape: characterization and selective control by additives.** Adam Lahouari, Hengyu Zhou, Nikolaos Galanakis, et al. 2026. arXiv preprint.
- arXiv 2610.37597; https://arxiv.org/abs/2610.37597
- Claim relevant here (snippet): "the subtle energy differences between acridine polymorphs cannot be captured with any of the standard MLIP foundation models, making fine-tuning a necessary step". Also by snippet: harmonic and quasi-harmonic free energies miss the experimentally observed enantiotropic crossovers; anharmonic free energies with the fine-tuned model reproduce them.
- Relation to us: polymorphism of an aromatic heterocycle; shows that both the potential and the free-energy method matter.
- How sure: checked (arXiv record); the failure statements are from snippets.

**DFT accuracy on crystal structure prediction with machine learning interatomic potentials.** Laurence I. Midgley, Chen Lin, J. Harry Moore, et al. 2026. arXiv preprint.
- arXiv 2605.28905; https://arxiv.org/abs/2605.28905
- Claim: a CSP-specific model with a learned intermolecular correction and explicit dispersion reaches DFT-like ranking on 19 AstraZeneca compounds and 28 blind-test compounds including salts and co-crystals, and "is shown to outperform the MACE-POLAR-1 and UMA-OMC foundation models". "Reranking with harmonic free energies substantially improves performance relative to ranking by energy alone."
- Relation to us: pharmaceutical solid-form screening. Evidence that the general foundation models are still behind a purpose-built one.
- Fix: intramolecular model plus a Δ-learned intermolecular model trained on 50,000 periodic DFT calculations.
- How sure: checked (arXiv record).

**FastCSP: accelerated molecular crystal structure prediction with Universal Model for Atoms.** Vahe Gharakhanyan, Yi Yang, Luis Barroso-Luque, et al. 2025. arXiv preprint.
- arXiv 2508.02641; https://arxiv.org/abs/2508.02641
- Claim: counter-evidence from the developers. A workflow driven only by UMA "reliably recovers all known structures, ranking them within 9 kJ/mol of the global minimum" for 28 semi-rigid and 10 flexible molecules (74 polymorphs), and "eliminate[s] the need for ... DFT-based re-ranking". Note that 9 kJ/mol is a wide window compared with typical polymorph differences of 1 to 2 kJ/mol.
- How sure: checked (arXiv record).

**MolCrystalFlow: molecular crystal structure prediction via flow matching.** Cheng Zeng, Harry W. Sullivan, Thomas Egg, et al. 2026. arXiv preprint.
- arXiv 2602.16020; https://arxiv.org/abs/2602.16020
- Claim relevant here (snippet): in one test "UMA-OMC suggests a Z=2 polymorph close to the experimental Z=4 structure, but DFT places it approximately 3 kJ/mol higher in relative energy", a concrete ranking error of the UMA crystal model.
- How sure: checked (arXiv record); the failure case is from a snippet.

**Open Molecular Crystals 2025 (OMC25) dataset and models.** Vahe Gharakhanyan, Luis Barroso-Luque, Yi Yang, et al. 2025. arXiv preprint.
- arXiv 2508.02651; https://arxiv.org/abs/2508.02651
- Claim: model development for molecular crystals "has been hindered by the scarcity of publicly available datasets"; the dataset has 27 million structures with 12 elements. A limitation by construction: 12 elements, and by my reading of the abstract only neutral organic molecules, so salts and hydrates of metal ions are not covered (the abstract does not say this explicitly).
- How sure: checked (arXiv record).

**Efficient molecular crystal structure prediction and stability assessment with AIMNet2 neural network potentials.** Kamal Singh Nayal, Dana O'Connor, Roman Zubatyuk, et al. 2025. Crystal Growth & Design.
- DOI 10.1021/acs.cgd.5c01001; https://doi.org/10.1021/acs.cgd.5c01001
- Claim (snippets): counter-evidence with a caveat. Target-specific AIMNet2 potentials trained on molecular-cluster DFT data rank crystal structures well against the seventh blind test. The potentials are target-specific, not the general pretrained model.
- How sure: checked (Crossref record, no abstract); the content is from snippets.

**The seventh blind test of crystal structure prediction: structure ranking methods.** Lily M. Hunnisett and many co-authors. 2024. Acta Crystallographica Section B.
- No identifier seen; https://www.chem.ox.ac.uk/node/4167206 (a university listing)
- Claim (snippets): among 22 groups, periodic DFT-D methods agreed with experiment within expected error; "one machine learned model, applying system-specific AIMnet potentials, agreed with experiment in many cases", while, by a second snippet, "the other machine-learned methods performed inconsistently".
- Relation to us: the community benchmark for pharmaceutical-like solids.
- How sure: from search snippets only; I did not see the paper's own record, and Crossref returned only a conference abstract with a similar title (DOI 10.1107/s2053273324093513), which is not this paper.

**Benchmarking universal machine learning force fields for crystal structure prediction of high-energy molecular systems.** Musiha Mahfuza Mukta, Osman Goni Ridwan, Romain Perriot, Qiang Zhu. 2026. arXiv preprint.
- arXiv 2609.07477; https://arxiv.org/abs/2609.07477
- Claim: "it is unclear whether or not these UMLIPs are over-sensitive to break the desired molecular connectivity for relaxing the periodic crystals." MACE-OFF and UMA "showed very high relaxation success ... but they still exhibit failures for some rare cases"; pre-relaxation with a classical force field reduces the failures.
- Relation to us: energetic materials (nitro-rich molecules), but the failure, molecules falling apart during crystal relaxation from poor starting geometries, applies to any CSP pipeline.
- Fix: force-field pre-relaxation.
- How sure: checked (arXiv record).

## Lattice energies, sublimation enthalpies and finite-temperature stability

**Accurate and efficient machine learning interatomic potentials for finite temperature modelling of molecular crystals.** Flaviano Della Pia, Benjamin X. Shi, Venkat Kapil, et al. 2025. Chemical Science.
- DOI 10.1039/D5SC01325A; arXiv 2502.15530; https://arxiv.org/abs/2502.15530
- Claim: "challenges remain for the accurate and efficient calculation of sublimation enthalpies"; the two stumbling blocks are the amount of reference data and "the sometimes unreliable nature of density functional theory, the main technique for generating such data". Fine-tuning MACE-MP-0 per crystal with about 200 structures reaches sub-chemical accuracy for X23, paracetamol and aspirin.
- Relation to us: pharmaceutical crystals at ambient conditions. Evidence that the foundation model needs fine-tuning for each crystal and that the DFT reference is itself a limit.
- Fix: fine-tuning against a functional chosen with diffusion Monte Carlo benchmarks.
- How sure: checked (arXiv record with DOI).

**Data-efficient fine-tuning of foundational models for first-principles quality sublimation enthalpies.** Harveen Kaur, Flaviano Della Pia, Ilyes Batatia, et al. 2024. arXiv preprint (from memory, published in Faraday Discussions).
- arXiv 2405.20217; https://arxiv.org/abs/2405.20217
- Claim: predicting sublimation enthalpies of polymorphs "even with the aid of machine learning potentials ... is a challenge that requires sub-kJ/mol accuracy in the potential energy surface and finite-temperature sampling"; shown for ice polymorphs after fine-tuning MACE-MP-0.
- How sure: checked (arXiv record).

**MACE-POLAR-1: a polarisable electrostatic foundation model for molecular chemistry.** Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. 2026. arXiv preprint.
- arXiv 2602.19411; https://arxiv.org/abs/2602.19411
- Claim: counter-evidence. With long-range electrostatics the model gives "sub-kcal/mol prediction of molecular crystal formation energy in the X23-DMC dataset", a "large improvement ... over non-electrostatic models".
- How sure: checked (arXiv record).

**Accuracy of vibrational properties of machine-learning force fields for molecular crystal transformations.** Natalia Goncharova, Oskar Schweighofer, Johannes Hoja. 2026. arXiv preprint.
- arXiv 2610.13902; https://arxiv.org/abs/2610.13902
- Claim: "a good agreement in energies and structures does not necessarily imply an accurate description of vibrational properties". For system-specific models the result is positive: errors of about 3 cm⁻¹ in frequencies and 1 kJ/mol in harmonic free energies against the reference. Also: single-point corrections with a hybrid functional "can significantly affect the predicted reaction energetics".
- Relation to us: a polymorph transition and a solid-state Diels–Alder reaction. Counter-evidence for system-specific models; says nothing about pretrained ones.
- How sure: checked (arXiv record).

See also area 2 and area 4 for MACE-OFF's own claims about molecular crystals.

## Not found

- **Hydrates, solvates and co-crystals with pretrained models.** Only the CSP-specific model above reports salts and co-crystals; nothing on hydrates.
- **Proton position at the salt–co-crystal boundary.** Nothing found.
- **Thermal expansion and phonons of molecular crystals with pretrained (not fine-tuned) models.** Nothing found beyond the free-energy re-ranking results above.
- **Gas-phase-trained ANI-2x or AIMNet2 used unchanged on periodic crystals.** Only the sublimation-enthalpy number for ANI-2x quoted in the Nickerson and Johnson paper.
- **Spurious low-energy packings in large CSP searches.** No paper reports this as a count; the relaxation-failure benchmark above is the closest.
- **Materials-trained universal models (MACE-MP-0, Orb, MatterSim) on organic crystals without fine-tuning.** I found only fine-tuning studies that start from them.

```json
[
  {
    "title": "Assessment of a foundational machine-learned potential for energy ranking of molecular crystal polymorphs",
    "authors": ["Cameron J. Nickerson", "Erin R. Johnson"],
    "year": 2025,
    "venue": "Physical Chemistry Chemical Physics",
    "doi": "10.1039/d5cp00593k",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d5cp00593k",
    "kind": "journal",
    "failure_modes": ["polymorph ranking fails for organic salts", "fails for new or little-sampled functional groups", "ANI-2x sublimation enthalpies off by about 20 kJ/mol", "long-range electrostatics missing"],
    "claim": "MACE-OFF23(M) holds promise for crystal structure prediction of compounds similar to its training data, but not for new or little-sampled functional groups or organic salts.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MolCryst-MLIPs: A Machine-Learned Interatomic Potentials Database for Molecular Crystals",
    "authors": ["Adam Lahouari", "Shen Ai", "Jihye Han", "Jillian Hoffstadt", "Philipp Hoellmer", "Charlotte Infante"],
    "year": 2026,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.6c00735",
    "arxiv": "2604.13897",
    "url": "https://arxiv.org/abs/2604.13897",
    "kind": "journal",
    "failure_modes": ["foundation models do not resolve polymorph energy landscapes", "polymorph order inverted without fine-tuning"],
    "claim": "On a DFT-labelled polymorph set for nine molecular crystals, only fine-tuned models resolve the polymorphic energy landscape; three state-of-the-art foundation models do not.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "The Acridine Polymorph Landscape: Characterization and Selective Control by Additives",
    "authors": ["Adam Lahouari", "Hengyu Zhou", "Nikolaos Galanakis", "Michael Kilgour", "Daisuke Kuroshima", "Jihye Han"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.37597",
    "url": "https://arxiv.org/abs/2610.37597",
    "kind": "preprint",
    "failure_modes": ["standard foundation models cannot capture small polymorph energy differences", "harmonic free energies miss enantiotropic crossovers"],
    "claim": "The subtle energy differences between acridine polymorphs cannot be captured by standard foundation MLIPs, so fine-tuning and anharmonic free energies are needed (from the paper body).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "DFT Accuracy on Crystal Structure Prediction with Machine Learning Interatomic Potentials",
    "authors": ["Laurence I. Midgley", "Chen Lin", "J. Harry Moore", "Flaviano Della Pia", "Javier Antorán", "Sten O. Nilsson Lill"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2605.28905",
    "url": "https://arxiv.org/abs/2605.28905",
    "kind": "preprint",
    "failure_modes": ["general foundation models (MACE-POLAR-1, UMA-OMC) behind a CSP-specific model", "energy-only ranking worse than free-energy ranking"],
    "claim": "A CSP-specific model with a learned intermolecular correction reaches near-DFT ranking on 47 compounds including salts and co-crystals and outperforms the MACE-POLAR-1 and UMA-OMC foundation models.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "FastCSP: Accelerated Molecular Crystal Structure Prediction with Universal Model for Atoms",
    "authors": ["Vahe Gharakhanyan", "Yi Yang", "Luis Barroso-Luque", "Daniel S. Levine", "Sushree Jagriti Sahoo", "Brandon M. Wood"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2508.02641",
    "url": "https://arxiv.org/abs/2508.02641",
    "kind": "preprint",
    "failure_modes": ["polymorph ranking without DFT"],
    "claim": "A CSP workflow driven only by UMA recovers all 74 known polymorphs of 38 molecules, ranking them within 9 kJ/mol of the global minimum, without fine-tuning or DFT re-ranking.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "MolCrystalFlow: Molecular Crystal Structure Prediction via Flow Matching",
    "authors": ["Cheng Zeng", "Harry W. Sullivan", "Thomas Egg", "Maya M. Martirossyan", "Philipp Höllmer", "Jirui Jin"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2602.16020",
    "url": "https://arxiv.org/abs/2602.16020",
    "kind": "preprint",
    "failure_modes": ["UMA-OMC ranks a wrong polymorph that DFT places 3 kJ/mol higher"],
    "claim": "In one test, UMA-OMC proposes a Z=2 polymorph near the experimental Z=4 structure that DFT places about 3 kJ/mol higher (from the paper body).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Open Molecular Crystals 2025 (OMC25) Dataset and Models",
    "authors": ["Vahe Gharakhanyan", "Luis Barroso-Luque", "Yi Yang", "Muhammed Shuaibi", "Kyle Michel", "Daniel S. Levine"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2508.02651",
    "url": "https://arxiv.org/abs/2508.02651",
    "kind": "preprint",
    "failure_modes": ["scarcity of molecular-crystal training data", "12 elements only"],
    "claim": "Models for molecular crystals have been held back by scarce public data; OMC25 provides 27 million structures of organic molecular crystals with 12 elements.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Efficient Molecular Crystal Structure Prediction and Stability Assessment with AIMNet2 Neural Network Potentials",
    "authors": ["Kamal Singh Nayal", "Dana O'Connor", "Roman Zubatyuk", "Dylan M. Anstine", "Yi Yang", "Rithwik Tom"],
    "year": 2025,
    "venue": "Crystal Growth & Design",
    "doi": "10.1021/acs.cgd.5c01001",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.cgd.5c01001",
    "kind": "journal",
    "failure_modes": ["CSP ranking needs target-specific potentials"],
    "claim": "Target-specific AIMNet2 potentials trained on molecular-cluster data rank crystal structures well on seventh-blind-test targets (from search snippets).",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "The seventh blind test of crystal structure prediction: structure ranking methods",
    "authors": ["Lily M. Hunnisett"],
    "year": 2024,
    "venue": "Acta Crystallographica Section B",
    "doi": null,
    "arxiv": null,
    "url": "https://www.chem.ox.ac.uk/node/4167206",
    "kind": "journal",
    "failure_modes": ["most machine-learned ranking methods inconsistent in the blind test", "system-specific potentials needed"],
    "claim": "In the seventh blind test, periodic DFT-D ranked structures within expected error, one system-specific AIMNet approach agreed with experiment in many cases, and other machine-learned methods performed inconsistently (from search snippets).",
    "evidence": "mixed",
    "citation_checked": false
  },
  {
    "title": "Benchmarking Universal Machine Learning Force Fields for Crystal Structure Prediction of High-Energy Molecular Systems",
    "authors": ["Musiha Mahfuza Mukta", "Osman Goni Ridwan", "Romain Perriot", "Qiang Zhu"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2609.07477",
    "url": "https://arxiv.org/abs/2609.07477",
    "kind": "preprint",
    "failure_modes": ["molecular connectivity broken during crystal relaxation", "relaxation failures in rare cases"],
    "claim": "MACE-OFF and UMA relax molecular crystals with very high success but still fail in rare cases, sometimes breaking molecular connectivity; force-field pre-relaxation reduces the failures.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Accurate and efficient machine learning interatomic potentials for finite temperature modeling of molecular crystals",
    "authors": ["Flaviano Della Pia", "Benjamin X. Shi", "Venkat Kapil", "Andrea Zen", "Dario Alfè", "Angelos Michaelides"],
    "year": 2025,
    "venue": "Chemical Science",
    "doi": "10.1039/D5SC01325A",
    "arxiv": "2502.15530",
    "url": "https://arxiv.org/abs/2502.15530",
    "kind": "journal",
    "failure_modes": ["sublimation enthalpies need per-crystal fine-tuning", "DFT reference itself sometimes unreliable"],
    "claim": "Accurate sublimation enthalpies remain a challenge because of training-data cost and the sometimes unreliable DFT reference; per-crystal fine-tuning of a foundation model with about 200 structures reaches sub-chemical accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Data-efficient fine-tuning of foundational models for first-principles quality sublimation enthalpies",
    "authors": ["Harveen Kaur", "Flaviano Della Pia", "Ilyes Batatia", "Xavier R. Advincula", "Benjamin X. Shi", "Jinggang Lan"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2405.20217",
    "url": "https://arxiv.org/abs/2405.20217",
    "kind": "preprint",
    "failure_modes": ["sub-kJ/mol accuracy needed for polymorph sublimation enthalpies"],
    "claim": "Sublimation enthalpies of polymorphs need sub-kJ/mol accuracy and finite-temperature sampling, which a foundation model reaches only after fine-tuning on a few tens of structures.",
    "evidence": "mixed",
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
    "failure_modes": ["lattice energies of molecular crystals with short-range models"],
    "claim": "With long-range electrostatics the model predicts X23 molecular-crystal formation energies to sub-kcal/mol, a large improvement over non-electrostatic models.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Accuracy of Vibrational Properties of Machine-Learning Force Fields for Molecular Crystal Transformations",
    "authors": ["Natalia Goncharova", "Oskar Schweighofer", "Johannes Hoja"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.13902",
    "url": "https://arxiv.org/abs/2610.13902",
    "kind": "preprint",
    "failure_modes": ["good energies do not imply good vibrational properties", "reference functional changes solid-state reaction energetics"],
    "claim": "Good agreement in energies and structures does not necessarily imply accurate vibrational properties, but system-specific models reproduce frequencies to about 3 cm-1 and harmonic free energies to about 1 kJ/mol.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```
