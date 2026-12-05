# Claude (claude-fable-5-2): search 13, Benchmarks, metrics and reporting

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for papers that criticize how NNPs are evaluated, for benchmark suites built on physical behaviour instead of test-set error, for reviews and perspectives that list limitations, and for signs of unreliable reporting. This area is well supplied with recent benchmark suites (2025 to 2026), and their shared message is consistent: energy and force errors on in-distribution test sets do not predict what the models do in practice. Most of the suites are aimed at materials; two cover organic and biomolecular systems. Much of the evidence for this area sits in papers already listed elsewhere, so this file is shorter and refers back. I found no study of train–test leakage in the molecular datasets, and nothing on reproducibility problems from changing model checkpoints.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Benchmark suites built on behaviour, and what they find

**MLIP Arena: advancing fairness and transparency in machine learning interatomic potentials via an open, accessible benchmark platform.** Yuan Chiang, Tobias Kreiman, Christine Zhang, et al. 2025. arXiv preprint (from memory, also a NeurIPS 2025 paper; not confirmed in this search).
- arXiv 2509.20630; https://arxiv.org/abs/2509.20630
- Claim: "existing benchmarks suffer from data leakage, limited transferability, and an over-reliance on error-based metrics tied to specific density functional theory (DFT) references". The platform reveals "important failure modes of current foundation MLIPs in real-world settings". By snippets: regression metrics on near-equilibrium structures "may not reflect performance in downstream scientific tasks", and static benchmarks "quickly become outdated and misleading".
- Relation to us: mostly materials models; see area 10.
- How sure: checked (arXiv record).

**MLIPAudit: a benchmarking tool for machine learned interatomic potentials.** Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. 2025. arXiv preprint.
- arXiv 2511.20487; https://arxiv.org/abs/2511.20487
- Claim: "The field still lacks a standardised and comprehensive framework for evaluating MLIP performance." The suite covers "small organic compounds, molecular liquids, proteins and flexible peptides" with a public leaderboard. By a snippet, it cites a case where three models with nearly identical force validation error differ significantly in structural relaxation.
- Relation to us: the benchmark suite closest to our systems. Its per-task results are quoted in areas 1, 2 and 5.
- How sure: checked (arXiv record).

**Accuracy and efficiency benchmarks of pretrained machine learning potentials for molecular simulations.** Peter Eastman, Evan Pretti, Thomas E. Markland. 2026. arXiv preprint.
- arXiv 2601.16331; https://arxiv.org/abs/2601.16331
- Claim: "The rapid development of pretrained [MLIPs] ... has made it challenging to select the best model for a given application." For 15 pretrained models, accuracy tracks parameter count and training-set size; "speed and memory use are determined as much by the model architecture as by the size of the model"; the benchmark also scores the "ability to produce stable simulations".
- Relation to us: organic and biomolecular simulation; independent of the model developers. Reports speed and memory alongside accuracy, which model papers often do not.
- How sure: checked (arXiv record).

**LAMBench: a benchmark for large atomistic models.** Anyang Peng, Chun Cai, Mingyu Guo, et al. 2025. arXiv preprint.
- arXiv 2504.19578; https://arxiv.org/abs/2504.19578
- Claim: for ten leading models, "our findings reveal a significant gap between the current LAMs and the ideal universal potential energy surface", and "highlight the need for incorporating cross-domain training data, supporting multi-fidelity modeling, and ensuring the models' conservativeness and differentiability".
- Relation to us: cross-domain (molecules, materials, catalysis); by a snippet, UMA was excluded for licence reasons.
- How sure: checked (arXiv record).

**From evaluation to design: using potential energy surface smoothness metrics to guide machine learning interatomic potential architectures.** Ryan Liu, Eric Qu, Tobias Kreiman, Samuel M. Blau, Aditi S. Krishnapriyan. 2026. ICML 2026 (as stated in the arXiv comment).
- arXiv 2602.04861; https://arxiv.org/abs/2602.04861
- Claim: MLIPs "sometimes fail to reproduce the physical smoothness of the quantum potential energy surface (PES), leading to erroneous behavior in downstream simulations that standard energy and force regression evaluations can miss". A cheap test based on controlled bond deformations "detects non-smoothness, including discontinuities, artificial minima, and spurious forces, both near and far from equilibrium" and "correlates strongly with MD stability".
- Relation to us: molecular systems; a test a user could run on a model before trusting it. Also evidence for area 10 (discontinuities and artificial minima along bond stretches).
- Fix: architecture changes guided by the metric (differentiable neighbour selection, temperature-controlled attention).
- How sure: checked (arXiv record).

**UniFFBench: evaluating universal machine learning force fields against experimental measurements.** Sajid Mannan, Vaibhav Bihani, Carmelo Gonzales, et al. 2025. arXiv preprint.
- arXiv 2508.05762; https://arxiv.org/abs/2508.05762
- Claim: a "substantial 'reality gap': models achieving impressive performance on computational benchmarks often fail when confronted with experimental complexity. Even the best-performing models exhibit higher density prediction error than the threshold required for practical applications." Errors correlate "with training data representation rather than the modeling method".
- Relation to us: minerals, not our chemistry. I include it for the general point that benchmarks against the training-level DFT overstate real-world accuracy, and that the data, not the architecture, decides.
- How sure: checked (arXiv record).

Other behaviour-based benchmarks listed elsewhere: Landscape17 (area 2 and area 7), Wiggle150 (area 2), the Rowan optimization and protein–ligand tests (areas 9 and 3), compositional generalization (area 11), "Forces are not enough" (area 10), the heterogeneous-catalysis benchmark of 80 models (area 9).

## Test error does not predict practical performance

These papers are detailed in their own areas; together they make the case.

- Fu et al. 2023, "Forces are not enough" (area 10): force accuracy "is not well aligned with relevant simulation metrics".
- Stocker et al. 2022 (area 10): "low test set errors are not sufficient for obtaining stable dynamics".
- Fu et al. 2025, eSEN (area 9): "lower errors on held out test sets do not always translate to improved results on downstream physical property prediction tasks".
- Shao et al. 2021 (area 4): validation errors "do not always serve as a good indicator for the actual performance".
- Niblett et al. 2024 (area 4): MD trajectory properties are "a more stringent test than comparing prediction errors for fixed datasets".
- Loew et al. 2024 (area 9): poor phonons from models that "excel in the prediction of the energy and the forces".
- Farr and De Fabritiis 2026 (area 5): "standard single-molecule energy and charge benchmarks were not good predictors" of binding free energy accuracy.
- Li et al. 2026 (area 4): "accurate energies and forces alone do not ensure stable NPT dynamics".
- Kurniawan et al. 2026 (area 11): held-out accuracy "does not guarantee reliability for emergent, system-level behavior".
- Goncharova et al. 2026 (area 8): good energies and structures do not imply good vibrational properties.

## Flawed or saturated benchmarks and missing test data

**On the role of gradients for machine learning of molecular energies and forces.** Anders S. Christensen, O. Anatole von Lilienfeld. 2020. arXiv preprint (from memory, published in Machine Learning: Science and Technology); the paper that released the revised MD17 dataset.
- arXiv 2007.09593; https://arxiv.org/abs/2007.09593
- Claim: "The accuracy of any machine learning potential can only be as good as the data used in the fitting process." By a snippet of the dataset record, the original MD17 "contains numerical noise", so "any numbers presented from benchmarks on this data are likely flawed"; the structures come from MD and "are not guaranteed to be independent samples", and the authors advise against training on more than 1000 of them.
- Relation to us: gas-phase small organic molecules; MD17 was the standard benchmark for years.
- Fix: the recomputed rMD17 dataset.
- How sure: checked (arXiv record); the statements about noise are from a snippet of the dataset page.

**An imbalance in the force: the need for standardised benchmarks for molecular simulation.** Kristian Kriz, Lisa Schmidt, Alfred Andersson, Marie-Madeleine Walz, David van der Spoel. 2022 preprint (a search result lists a journal version; I saw the ChemRxiv record only).
- ChemRxiv DOI 10.26434/chemrxiv-2022-ggzd3; https://doi.org/10.26434/chemrxiv-2022-ggzd3
- Claim: few benchmarks are re-used across force-field and machine learning development; "new gas phase data is still needed for compounds containing [phosphorus] and sulfur" and "more non-equilibrium energies and forces are needed for compounds with halogens, P and S"; condensed-phase experimental data exist and should be used.
- Relation to us: organic compounds, halogens and common ions. It names the same gaps (P, S, halogens, off-equilibrium) that I could not find tested in area 2.
- How sure: checked (Crossref record with abstract).

**Cross learning between electronic structure theories for unifying molecular, surface, and inorganic crystal foundation force fields.** Ilyes Batatia, Chen Lin, Joseph Hart, et al. 2025. arXiv preprint.
- arXiv 2510.25380; https://arxiv.org/abs/2510.25380
- Claim relevant here (snippet of the GMTKN55 table, whose column mapping I could not verify): OMol-trained MACE and UMA models have weighted errors of about 4.2 to 4.7 kcal/mol on the broad GMTKN55 main-group thermochemistry suite, against about 15 to 16 kcal/mol for AIMNet2 and MACE-OFF23(L). So a broad chemistry benchmark separates model generations that look similar on their own test sets.
- How sure: checked (arXiv record); the numbers are from a snippet and uncertain.

## Reviews and perspectives that list limitations

**Six open questions in machine-learned interatomic potential foundation models.** Isabel Creed, Tim Rein, Ingvars Vitenburgs, et al. 2026. arXiv preprint (perspective).
- arXiv 2606.07327; https://arxiv.org/abs/2606.07327
- Claim: "in such a new and fast moving field, there are many unanswered questions"; the paper sets out a working definition of a foundation MLIP and six open questions. The abstract does not list them.
- How sure: checked (arXiv record).

**A practical guide to machine learning interatomic potentials: status and future.** Ryan Jacobs, Dane Morgan, Siamak Attarian, et al. 2025. Current Opinion in Solid State and Materials Science.
- DOI 10.1016/j.cossms.2025.101214; arXiv 2503.09814; https://arxiv.org/abs/2503.09814
- Claim: a guide for non-experts that covers universal models "for both organic and inorganic systems", how to estimate speed, and a "summary of some key limitations of present MLIPs and current approaches to mitigate such limitations, including methods of including long-range interactions, handling magnetic systems, and treatment of excited states".
- How sure: checked (arXiv record with DOI).

See also area 12 (Miret et al., a position paper) and area 5 (De Fabritiis, a roadmap).

## A caution about the literature itself

**Comparing ANI-2x, ANI-1ccx neural networks, force field, and DFT methods for predicting conformational potential energy of organic molecules.** Mozafar Rezaee, Saeid Ekrami, Seyed Majid Hashemianzadeh. 2024, retracted 2026. Scientific Reports.
- DOI 10.1038/s41598-024-62242-5 (article, marked retracted); DOI 10.1038/s41598-026-42379-1 (retraction note)
- What I saw: the Crossref records of the article, now titled "RETRACTED ARTICLE", and of its 2026 retraction note. The abstract reported that ANI-1ccx and ANI-2x had "the highest accuracy in predicting torsional energy profiles" for five drug molecules. I did not see the reason for the retraction.
- Relation to us: a favourable ANI benchmark on drug molecules that should not be cited. It is the only retraction I came across.
- How sure: checked (Crossref records).

## Not found

- **Measured train–test leakage** in the molecular datasets (conformers of the same molecule on both sides of a split, near-duplicate MD frames). Asserted in the MLIP Arena abstract; I found no paper that quantifies it for SPICE, ANI or OMol25.
- **Reproducibility problems from changing checkpoints, software versions or precision settings.** Not found as a study. Several benchmark write-ups note that results differ between sources for the same model (for example the ANI-2x error on Wiggle150, area 2).
- **Unfair or missing cost comparisons.** Not found as a critique; the Eastman et al. benchmark reports speed and memory.
- **Under-reporting of failed runs** (crashed simulations filtered before statistics). Not found.

```json
[
  {
    "title": "MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform",
    "authors": ["Yuan Chiang", "Tobias Kreiman", "Christine Zhang", "Matthew C. Kuner", "Elizabeth Weaver", "Ishan Amin"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2509.20630",
    "url": "https://arxiv.org/abs/2509.20630",
    "kind": "preprint",
    "failure_modes": ["benchmarks with data leakage", "over-reliance on error metrics tied to one DFT reference", "static benchmarks become misleading"],
    "claim": "Existing benchmarks suffer from data leakage, limited transferability and over-reliance on error-based metrics; behaviour-based tests reveal important failure modes of current foundation MLIPs.",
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
    "failure_modes": ["no standardized evaluation framework", "similar force errors but different downstream behaviour"],
    "claim": "The field lacks a standardized framework for evaluating MLIPs; a suite for small molecules, liquids, proteins and peptides with a public leaderboard is proposed.",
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
    "failure_modes": ["hard to choose among pretrained models", "speed and memory depend on architecture as much as size"],
    "claim": "A benchmark of 15 pretrained MLIPs on accuracy, speed, memory and simulation stability finds accuracy correlated with parameter count and training-set size, with no benefit from explicit Coulomb terms.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "LAMBench: A Benchmark for Large Atomistic Models",
    "authors": ["Anyang Peng", "Chun Cai", "Mingyu Guo", "Duo Zhang", "Chengqian Zhang", "Wanrun Jiang"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.19578",
    "url": "https://arxiv.org/abs/2504.19578",
    "kind": "preprint",
    "failure_modes": ["gap between current large models and a universal potential energy surface", "lack of conservativeness and differentiability", "poor cross-domain generalization"],
    "claim": "Benchmarking ten leading large atomistic models reveals a significant gap between them and the ideal universal potential energy surface.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "From Evaluation to Design: Using Potential Energy Surface Smoothness Metrics to Guide Machine Learning Interatomic Potential Architectures",
    "authors": ["Ryan Liu", "Eric Qu", "Tobias Kreiman", "Samuel M. Blau", "Aditi S. Krishnapriyan"],
    "year": 2026,
    "venue": "ICML 2026",
    "doi": null,
    "arxiv": "2602.04861",
    "url": "https://arxiv.org/abs/2602.04861",
    "kind": "conference",
    "failure_modes": ["non-smooth potential energy surface", "discontinuities, artificial minima and spurious forces along bond deformations", "failures missed by energy and force regression metrics"],
    "claim": "MLIPs sometimes fail to reproduce the smoothness of the potential energy surface, with discontinuities, artificial minima and spurious forces that standard evaluations miss; a bond-deformation test detects them and correlates with MD stability.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "UniFFBench: Evaluating Universal Machine Learning Force Fields Against Experimental Measurements",
    "authors": ["Sajid Mannan", "Vaibhav Bihani", "Carmelo Gonzales", "Kin Long Kelvin Lee", "Nitya Nand Gosvami", "Sayan Ranu"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2508.05762",
    "url": "https://arxiv.org/abs/2508.05762",
    "kind": "preprint",
    "failure_modes": ["reality gap between computational benchmarks and experiment", "density errors above practical thresholds", "errors follow training-data coverage"],
    "claim": "Six universal force fields show a substantial reality gap: models that do well on computational benchmarks often fail against experimental measurements, with errors that follow training-data representation.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "On the role of gradients for machine learning of molecular energies and forces",
    "authors": ["Anders S. Christensen", "O. Anatole von Lilienfeld"],
    "year": 2020,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2007.09593",
    "url": "https://arxiv.org/abs/2007.09593",
    "kind": "preprint",
    "failure_modes": ["noisy labels in the original MD17 benchmark", "correlated MD samples in benchmark splits"],
    "claim": "A potential can only be as good as its data; the original MD17 benchmark contains numerical noise, so results on it are likely flawed, and a recomputed version is provided (the noise statement from the dataset record).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "An Imbalance in the Force: The Need for Standardised Benchmarks for Molecular Simulation",
    "authors": ["Kristian Kriz", "Lisa Schmidt", "Alfred Andersson", "Marie-Madeleine Walz", "David van der Spoel"],
    "year": 2022,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2022-ggzd3",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2022-ggzd3",
    "kind": "preprint",
    "failure_modes": ["no shared benchmarks across force-field and ML development", "missing reference data for P, S and halogen compounds off equilibrium"],
    "claim": "Few benchmarks are re-used between development teams, and new gas-phase and non-equilibrium reference data are needed for compounds with phosphorus, sulfur and halogens.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Cross Learning between Electronic Structure Theories for Unifying Molecular, Surface, and Inorganic Crystal Foundation Force Fields",
    "authors": ["Ilyes Batatia", "Chen Lin", "Joseph Hart", "Elliott Kasoar", "Alin M. Elena", "Sam Walton Norwood"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2510.25380",
    "url": "https://arxiv.org/abs/2510.25380",
    "kind": "preprint",
    "failure_modes": ["older organic NNPs poor on broad main-group thermochemistry"],
    "claim": "On the broad GMTKN55 suite, OMol-trained models reach errors of about 4-5 kcal/mol while AIMNet2 and MACE-OFF23 are near 15-16 kcal/mol (from a table in the paper body; uncertain).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Six Open Questions in Machine-Learned Interatomic Potential Foundation Models",
    "authors": ["Isabel Creed", "Tim Rein", "Ingvars Vitenburgs", "Wojciech G. Stark", "Viktor Ellingsson", "Ahmed Y. Ismail"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2606.07327",
    "url": "https://arxiv.org/abs/2606.07327",
    "kind": "preprint",
    "failure_modes": ["open questions about foundation MLIPs"],
    "claim": "A perspective that defines foundation MLIPs and sets out six open questions the authors expect to define research in the coming years.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A practical guide to machine learning interatomic potentials -- Status and future",
    "authors": ["Ryan Jacobs", "Dane Morgan", "Siamak Attarian", "Jun Meng", "Chen Shen", "Zhenghao Wu"],
    "year": 2025,
    "venue": "Current Opinion in Solid State and Materials Science",
    "doi": "10.1016/j.cossms.2025.101214",
    "arxiv": "2503.09814",
    "url": "https://arxiv.org/abs/2503.09814",
    "kind": "journal",
    "failure_modes": ["long-range interactions", "magnetic systems", "excited states"],
    "claim": "A practical guide for non-experts that summarizes key limitations of present MLIPs, including long-range interactions, magnetic systems and excited states, and ways to mitigate them.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "RETRACTED ARTICLE: Comparing ANI-2x, ANI-1ccx neural networks, force field, and DFT methods for predicting conformational potential energy of organic molecules",
    "authors": ["Mozafar Rezaee", "Saeid Ekrami", "Seyed Majid Hashemianzadeh"],
    "year": 2024,
    "venue": "Scientific Reports",
    "doi": "10.1038/s41598-024-62242-5",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41598-024-62242-5",
    "kind": "journal",
    "failure_modes": ["retracted favourable benchmark of ANI models"],
    "claim": "A 2024 paper reporting that ANI-1ccx and ANI-2x were most accurate for torsional profiles of five drug molecules was retracted in 2026 (reason not seen).",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```
