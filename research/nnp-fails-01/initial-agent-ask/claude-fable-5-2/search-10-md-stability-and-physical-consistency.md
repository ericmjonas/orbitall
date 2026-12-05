# Claude (claude-fable-5-2): search 10, MD stability and the physical consistency of the surface

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for evidence that low force errors do not give stable or correct MD, for the consequences of non-conservative (direct-force) models, for unphysical "holes" at short distances, for broken rotational symmetry, for unphysical diatomic curves, and for size-consistency and precision problems. The core claims are well established by widely cited papers: "Forces are not enough" (2022 to 2023), the long-and-hot MD study (2022), and "The dark side of the forces" (2024 to 2025). A 2025 paper written for drug discovery tests the public organic models directly. There is real disagreement in this area: the Orb-v3 paper argues that non-conservative, non-equivariant models can be accurate, and a careful study finds that broken rotational symmetry has negligible effects in bulk simulations. The size-consistency failure is reported once (see area 1); I found nothing on time-step limits.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Low error does not mean stable or correct MD

**Forces are not enough: benchmark and critical evaluation for machine learning force fields with molecular simulations.** Xiang Fu, Zhenghao Wu, Wujie Wang, et al. 2023 (arXiv 2022). Transactions on Machine Learning Research.
- arXiv 2210.07237; https://arxiv.org/abs/2210.07237
- Claim: models "are primarily benchmarked by their force/energy prediction errors, even though the practical use case would be to produce realistic MD trajectories". On water, organic molecules, a peptide and materials, "the commonly benchmarked force accuracy is not well aligned with relevant simulation metrics ... we identify stability as a key metric for ML models to improve."
- Tested: a collection of then state-of-the-art architectures trained per system, including alanine dipeptide.
- Relation to us: gas-phase organic molecules, a peptide and liquid water; system-specific models. The reference that named the problem.
- Fix: a benchmark suite of simulation observables.
- How sure: checked (arXiv record).

**How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?** Sina Stocker, Johannes Gasteiger, Florian Becker, Stephan Günnemann, Johannes T. Margraf. 2022. Machine Learning: Science and Technology.
- DOI 10.1088/2632-2153/ac9955; ChemRxiv DOI 10.26434/chemrxiv-2022-mc4gb; https://doi.org/10.1088/2632-2153/ac9955
- Claim: "low test set errors are not sufficient for obtaining stable dynamics and ... severe pathologies sometimes only become apparent after hundreds of ps of dynamics. Nonetheless, highly stable and transferable GemNet potentials can be obtained with sufficiently large training sets."
- Tested: GemNet models trained on QM7-x organic molecules, 245 ns of MD in total over a range of temperatures (the total by a snippet).
- Relation to us: gas-phase small organic molecules.
- How sure: checked (Crossref records with abstract).

**Basic stability tests of machine learning potentials for molecular simulations in computational drug discovery.** Kavindri Ranasinghe, Adam L. Baskerville, Geoffrey P. F. Wood, Gerhard König. 2025. Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.5c01150; arXiv 2503.11537; https://arxiv.org/abs/2503.11537
- Claim: "neural network potentials might exhibit instabilities, nonphysical behavior, or lack accuracy". Among public and in-house models: some reduced MACE models "failed to produce stable molecular dynamics simulations in the gas phase", "all MACE models exhibit unfavorable behavior during steric clashes", ANI-1ccx has "nonphysical additional energy minima in bond length and bond angle space", and ANI-2x water turns into an amorphous solid. See area 4.
- Relation to us: the public organic NNPs, tested for drug discovery use.
- Fix: a staged test protocol (during training, gas phase, condensed phase).
- How sure: checked (arXiv record).

**Stability-aware training of machine learning force fields with differentiable Boltzmann estimators.** Sanjeev Raja, Ishan Amin, Fabian Pedregosa, Aditi S. Krishnapriyan. 2025 (arXiv 2024). Transactions on Machine Learning Research.
- arXiv 2402.13984; https://arxiv.org/abs/2402.13984
- Claim: MLFFs "can produce unstable simulations, limiting their ability to model phenomena occurring over longer timescales and compromising the quality of estimated observables". "The stability improvements cannot be matched by reducing the simulation timestep."
- Tested: three architectures on organic molecules, tetrapeptides and condensed-phase systems.
- Relation to us: gas-phase organics and peptides. The remark on the time step means the instabilities are a property of the surface, not of the integrator.
- Fix: training that runs MD to find unstable regions and corrects them with reference observables.
- How sure: checked (arXiv record).

See also area 5 (Zaverkin et al.: deca-alanine MD unstable after about 350 ps; Pérez-Lemus et al.: instability from constrained training data) and area 3 (Cázares-Trejo et al.: a host–guest model unstable above about 200 K).

## Non-conservative forces

**The dark side of the forces: assessing non-conservative force models for atomistic machine learning.** Filippo Bigi, Marcel Langer, Michele Ceriotti. 2025 (arXiv 2024). ICML 2025.
- arXiv 2412.11569; https://arxiv.org/abs/2412.11569
- Claim: for models that predict forces directly, "we identify and demonstrate several fundamental issues, from ill-defined convergence of geometry optimization to instability in various types of molecular dynamics. Given the difficulty in monitoring and correcting the lack of energy conservation, direct forces should be used with great care." By snippets: all conservative models keep a stable kinetic temperature while all non-conservative ones drift, and an Orb model shows explosive behaviour in one test.
- Tested: conservative and direct-force versions of several architectures, including universal models, in optimization and in several kinds of MD.
- Relation to us: applies to any direct-force model used for organic MD, optimization or free energies (Orb direct variants, EquiformerV2, direct eSEN and UMA variants).
- Fix: pre-train on direct forces, fine-tune conservatively, and use both at run time (multiple time stepping).
- How sure: checked (arXiv record).

**Learning smooth and expressive interatomic potentials for physical property prediction.** Xiang Fu, Brandon M. Wood, Luis Barroso-Luque, et al. 2025. arXiv preprint.
- arXiv 2502.12147; https://arxiv.org/abs/2502.12147
- Claim: models should be tested on "their practical ability to conserve energy during molecular dynamic simulations"; the paper identifies "choices which may lead to models failing this test". See area 9.
- How sure: checked (arXiv record).

**Orb-v3: atomistic simulation at scale.** Benjamin Rhodes, Sander Vandenhaute, Vaidotas Šimkus, et al. 2025. arXiv preprint.
- arXiv 2504.06231; https://arxiv.org/abs/2504.06231
- Claim: counter-evidence from the developers. "Contrary to recent literature, we find that non-equivariant, non-conservative architectures can accurately model physical properties, including those which require higher-order derivatives of the potential energy surface." By snippets of the full text, only the conservative variant with an unlimited neighbour count satisfies continuity and conservation rigorously, and the direct variant with a neighbour limit "is both non-conservative and exhibits small discontinuities in the forces, and this naturally gives rise to the largest energy drift".
- Relation to us: Orb models (and OrbMol, trained on OMol25) are among the fast options a chemist might pick.
- How sure: checked (arXiv record); the variant details are from snippets.

**Pushing the limits of unconstrained machine-learned interatomic potentials.** Filippo Bigi, Paolo Pegolo, Arslan Mazitov, Jonathan Schmidt, Michele Ceriotti. 2026. arXiv preprint.
- arXiv 2601.16195; https://arxiv.org/abs/2601.16195
- Claim: counter-evidence from the authors of the "dark side" paper. "When trained on large datasets, unconstrained models can be superior in accuracy and speed when compared to physically constrained models", and "accurate unconstrained models can be applied with confidence, especially since simple inference-time modifications can be used to recover observables that are consistent with the relevant physical symmetries". They add that "care should be taken to avoid qualitative failures associated with the breaking of physical symmetries". The tests are static workflows (geometry optimization, lattice dynamics), not MD.
- Relation to us: tells a user that a non-conservative or non-equivariant model is acceptable for optimizations if the run-time corrections are switched on.
- How sure: checked (arXiv record).

**How simple can you go? An off-the-shelf transformer approach to molecular dynamics.** Max Eissler, Tim Korjakow, Stefan Ganscha, et al. 2025. arXiv preprint.
- arXiv 2503.01431; https://arxiv.org/abs/2503.01431
- Claim: a transformer with "neither built-in equivariance nor energy conservation" reaches state-of-the-art benchmark errors, but "exhibits runaway energy increases on larger structures"; NVE is approximately conserved only for small structures. By snippets, an Orb-v2 model failed "to keep the simulation stable for even short durations" in NVE, and double precision stabilized the simulations markedly.
- Relation to us: gas-phase organic molecules; a clear case of excellent test errors with unusable dynamics for larger systems.
- How sure: checked (arXiv record); the Orb and precision statements are from snippets.

## Broken rotational and mirror symmetry

**Probing the effects of broken symmetries in machine learning.** Marcel F. Langer, Sergey N. Pozdnyakov, Michele Ceriotti. 2024. Machine Learning: Science and Technology.
- DOI 10.1088/2632-2153/ad86a0; arXiv 2406.17747; https://arxiv.org/abs/2406.17747
- Claim: mostly counter-evidence. For a model that is only approximately rotationally invariant, used for gas-phase, liquid and solid water, there are "negligible consequences when the model is used in an interpolative, bulk, regime. Even for extrapolative gas-phase predictions, the model remains very stable, even though symmetry artifacts are noticeable."
- Relation to us: liquid water and gas-phase clusters.
- Fix: averaging strategies that reduce the symmetry breaking.
- How sure: checked (arXiv record with DOI).

**ChiralSPE: benchmarking trustworthiness and symmetry in atomistic foundation models based on OMol25.** Smith Pataraprasitpon. 2026. ChemRxiv preprint.
- DOI 10.26434/chemrxiv.15004024/v1; https://doi.org/10.26434/chemrxiv.15004024/v1
- Claim: enantiomers "must have identical energies and force fields that are exact mirror transforms"; in a zero-shot audit of Orb, UMA and MACE models, "despite strong average accuracy, I find that these models frequently violate chiral symmetry constraints", and the paper asks whether uncertainty estimates flag these cases.
- Relation to us: directly relevant to chiral drugs. I treat it with caution: it is a single-author preprint, I saw only the abstract, and architectures that are exactly invariant under reflection cannot violate this constraint beyond numerical noise, so the result must depend on which models and how large the violations are.
- How sure: checked (Crossref record with abstract).

## Holes, short-range repulsion and unphysical asymptotes

**MLIP Arena: advancing fairness and transparency in machine learning interatomic potentials via an open, accessible benchmark platform.** Yuan Chiang, Tobias Kreiman, Christine Zhang, et al. 2025. arXiv preprint.
- arXiv 2509.20630; https://arxiv.org/abs/2509.20630
- Claim: "existing benchmarks suffer from data leakage, limited transferability, and an over-reliance on error-based metrics tied to specific density functional theory (DFT) references". The platform evaluates "physics awareness, chemical reactivity, stability under extreme conditions" and reveals "the important failure modes of current foundation MLIPs in real-world settings". From memory of the platform: its tests include homonuclear diatomic curves, on which many universal models show wiggles, spurious minima or missing repulsion, and energy-conservation tests.
- Relation to us: mostly materials models; the diatomic and conservation tests are general. Also belongs to area 13.
- How sure: checked (arXiv record); the description of the diatomic results is from memory.

**Improving robustness and training efficiency of machine-learned potentials by incorporating short-range empirical potentials.** Zihan Yan, Zheyong Fan, Yizhou Zhu. 2025. arXiv preprint.
- arXiv 2504.15925; https://arxiv.org/abs/2504.15925
- Claim: "purely data-driven MLFFs fail to prevent unphysical atomistic clustering in extended simulations due to inadequate short-range repulsion", because training sets lack rare close-contact configurations.
- Relation to us: the test system is an inorganic solid electrolyte. I include it for the general mechanism (holes at short distance), which the stability paper above reports for organic models as bad behaviour in steric clashes.
- Fix: add an empirical short-range repulsive term (ZBL).
- How sure: checked (arXiv record).

**Nutmeg and SPICE: models and data for biomolecular machine learning.** Peter Eastman, Benjamin P. Pritchard, John D. Chodera, Thomas E. Markland. 2024. arXiv preprint.
- arXiv 2406.13112; https://arxiv.org/abs/2406.13112
- Claim: counter-evidence and fix. Models trained on SPICE 2 "produce stable molecular dynamics trajectories" and handle "highly charged molecules or ones that are significantly larger than the molecules in the training set". By a snippet, the models add an empirical screened nuclear repulsion at very short distances, the standard patch for holes.
- Relation to us: drug-like molecules and biomolecular fragments.
- How sure: checked (arXiv record); the repulsion detail is from a snippet.

See also area 13 (Liu et al. 2026: a bond-deformation test finds discontinuities, artificial minima and spurious forces in MLIP surfaces and correlates with MD stability), area 7 (Lee and Dieng: foundation models fail on diatomic curves and on the repulsion of two protons), area 1 (SO3LR Tauri: all tested models violate additivity for some separated charged fragments; its predecessor's learned repulsion was poorly constrained) and area 2 (Cărare et al.: spurious stable structures).

## Incomplete representations

**Incompleteness of atomic structure representations.** Sergey N. Pozdnyakov, Michael J. Willatt, Albert P. Bartók, Christoph Ortner, Gábor Csányi, Michele Ceriotti. 2020. Physical Review Letters.
- No identifier seen in this session.
- Claim (from memory): descriptors built from two- and three-body correlations cannot distinguish some distinct atomic environments, which puts a floor under the error of models that use them (this includes symmetry-function descriptors of the kind used in the ANI models).
- Relation to us: a theoretical limit; I do not know of a demonstration that it matters for drug-like molecules.
- How sure: from memory; an arXiv title search in this session did not return it.

## Not found

- **Size-consistency failures from global charge or spin embeddings or composition-dependent parameters** beyond the SO3LR Tauri test in area 1. No test of UMA's mixture-of-experts routing for additivity found.
- **Time-step limits and hydrogen-mass repartitioning with NNPs.** Only the remarks in areas 5 and this area that stability cannot be bought with a smaller step and that newer ligand models run at 2 fs.
- **Discontinuities from cutoffs and neighbour lists as a measured cause of failure in organic simulations.** Only the Orb-v3 self-report.
- **Single precision.** Two passing remarks (double precision stabilizes NVE; higher precision helps optimization); no systematic study found.
- **Wrong ensembles from thermostatted non-conservative models** (as opposed to drift in NVE). Discussed in the "dark side" paper by my memory of it; I did not see it in the abstract.

```json
[
  {
    "title": "Forces are not Enough: Benchmark and Critical Evaluation for Machine Learning Force Fields with Molecular Simulations",
    "authors": ["Xiang Fu", "Zhenghao Wu", "Wujie Wang", "Tian Xie", "Sinan Keten", "Rafael Gomez-Bombarelli"],
    "year": 2023,
    "venue": "Transactions on Machine Learning Research",
    "doi": null,
    "arxiv": "2210.07237",
    "url": "https://arxiv.org/abs/2210.07237",
    "kind": "journal",
    "failure_modes": ["force accuracy not aligned with simulation metrics", "unstable MD", "wrong observables despite low errors"],
    "claim": "Force accuracy is not well aligned with simulation metrics for water, organic molecules, a peptide and materials, and stability is a key weakness of machine learning force fields.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "How robust are modern graph neural network potentials in long and hot molecular dynamics simulations?",
    "authors": ["Sina Stocker", "Johannes Gasteiger", "Florian Becker", "Stephan Günnemann", "Johannes T. Margraf"],
    "year": 2022,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ac9955",
    "arxiv": null,
    "url": "https://doi.org/10.1088/2632-2153/ac9955",
    "kind": "journal",
    "failure_modes": ["low test error insufficient for stable dynamics", "pathologies appear only after hundreds of picoseconds"],
    "claim": "Low test-set errors are not sufficient for stable dynamics, and severe pathologies sometimes appear only after hundreds of picoseconds; large training sets give stable models.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Basic Stability Tests of Machine Learning Potentials for Molecular Simulations in Computational Drug Discovery",
    "authors": ["Kavindri Ranasinghe", "Adam L. Baskerville", "Geoffrey P. F. Wood", "Gerhard König"],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c01150",
    "arxiv": "2503.11537",
    "url": "https://arxiv.org/abs/2503.11537",
    "kind": "journal",
    "failure_modes": ["unstable gas-phase MD for small MACE models", "bad behaviour in steric clashes", "nonphysical extra minima", "liquid water amorphizes"],
    "claim": "Public and in-house NNPs show instabilities and nonphysical behaviour: unstable gas-phase MD for reduced MACE models, bad behaviour in steric clashes for all MACE models, nonphysical minima in ANI-1ccx and amorphous water with ANI-2x.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Stability-Aware Training of Machine Learning Force Fields with Differentiable Boltzmann Estimators",
    "authors": ["Sanjeev Raja", "Ishan Amin", "Fabian Pedregosa", "Aditi S. Krishnapriyan"],
    "year": 2025,
    "venue": "Transactions on Machine Learning Research",
    "doi": null,
    "arxiv": "2402.13984",
    "url": "https://arxiv.org/abs/2402.13984",
    "kind": "journal",
    "failure_modes": ["unstable simulations limit timescales and corrupt observables", "smaller time step does not fix instability"],
    "claim": "Machine learning force fields can produce unstable simulations that compromise observables, and the instability cannot be removed by reducing the time step.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "The dark side of the forces: assessing non-conservative force models for atomistic machine learning",
    "authors": ["Filippo Bigi", "Marcel Langer", "Michele Ceriotti"],
    "year": 2025,
    "venue": "ICML 2025",
    "doi": null,
    "arxiv": "2412.11569",
    "url": "https://arxiv.org/abs/2412.11569",
    "kind": "conference",
    "failure_modes": ["ill-defined convergence of geometry optimization with direct forces", "MD instability and temperature drift", "energy non-conservation hard to monitor or correct"],
    "claim": "Direct-force models have fundamental issues, from ill-defined convergence of geometry optimization to instability in several kinds of MD, and should be used with great care or together with conservative forces.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Learning Smooth and Expressive Interatomic Potentials for Physical Property Prediction",
    "authors": ["Xiang Fu", "Brandon M. Wood", "Luis Barroso-Luque", "Daniel S. Levine", "Meng Gao", "Misko Dzamba"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2502.12147",
    "url": "https://arxiv.org/abs/2502.12147",
    "kind": "preprint",
    "failure_modes": ["models that fail to conserve energy in MD", "test error not predictive of property accuracy"],
    "claim": "Testing MLIPs on their ability to conserve energy in MD identifies design choices that make models fail and restores the link between test error and property accuracy.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Orb-v3: atomistic simulation at scale",
    "authors": ["Benjamin Rhodes", "Sander Vandenhaute", "Vaidotas Šimkus", "James Gin", "Jonathan Godwin", "Tim Duignan"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.06231",
    "url": "https://arxiv.org/abs/2504.06231",
    "kind": "preprint",
    "failure_modes": ["energy drift of direct-force variants", "force discontinuities with neighbour limits"],
    "claim": "Contrary to recent literature, non-equivariant and non-conservative architectures can accurately model physical properties, including ones that need higher-order derivatives; the direct variants still show energy drift (the latter from the paper body).",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Pushing the limits of unconstrained machine-learned interatomic potentials",
    "authors": ["Filippo Bigi", "Paolo Pegolo", "Arslan Mazitov", "Jonathan Schmidt", "Michele Ceriotti"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.16195",
    "url": "https://arxiv.org/abs/2601.16195",
    "kind": "preprint",
    "failure_modes": ["qualitative failures from broken symmetries if uncorrected", "non-conservative and non-equivariant models in static workflows"],
    "claim": "Trained on large datasets, unconstrained models can beat physically constrained ones in accuracy and speed and can be used with confidence in geometry optimization and lattice dynamics with simple inference-time corrections.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "How simple can you go? An off-the-shelf transformer approach to molecular dynamics",
    "authors": ["Max Eissler", "Tim Korjakow", "Stefan Ganscha", "Oliver T. Unke", "Klaus-Robert Müller", "Stefan Gugler"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2503.01431",
    "url": "https://arxiv.org/abs/2503.01431",
    "kind": "preprint",
    "failure_modes": ["runaway energy increase on larger structures", "non-conservative and non-equivariant model unstable in NVE", "precision sensitivity"],
    "claim": "A transformer without built-in equivariance or energy conservation reaches state-of-the-art benchmark errors but shows runaway energy increases in MD of larger structures.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Probing the effects of broken symmetries in machine learning",
    "authors": ["Marcel F. Langer", "Sergey N. Pozdnyakov", "Michele Ceriotti"],
    "year": 2024,
    "venue": "Machine Learning: Science and Technology",
    "doi": "10.1088/2632-2153/ad86a0",
    "arxiv": "2406.17747",
    "url": "https://arxiv.org/abs/2406.17747",
    "kind": "journal",
    "failure_modes": ["symmetry artifacts in extrapolative gas-phase predictions"],
    "claim": "A model with only approximate rotational invariance shows negligible consequences in bulk water simulations and stays stable in the gas phase, where symmetry artifacts are noticeable.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "ChiralSPE: Benchmarking Trustworthiness and Symmetry in Atomistic Foundation Models based on OMol25",
    "authors": ["Smith Pataraprasitpon"],
    "year": 2026,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv.15004024/v1",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.15004024/v1",
    "kind": "preprint",
    "failure_modes": ["enantiomers given different energies", "mirror symmetry violated by foundation models"],
    "claim": "In a zero-shot audit, leading foundation models (Orb, UMA, MACE) frequently violate the constraint that enantiomers have identical energies and mirror-image forces.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "MLIP Arena: Advancing Fairness and Transparency in Machine Learning Interatomic Potentials via an Open, Accessible Benchmark Platform",
    "authors": ["Yuan Chiang", "Tobias Kreiman", "Christine Zhang", "Matthew C. Kuner", "Elizabeth Weaver", "Ishan Amin"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2509.20630",
    "url": "https://arxiv.org/abs/2509.20630",
    "kind": "preprint",
    "failure_modes": ["lack of physics awareness", "instability under extreme conditions", "benchmarks with data leakage and error-only metrics"],
    "claim": "A benchmark platform based on physics awareness, reactivity, stability and thermodynamic properties reveals important failure modes of current foundation MLIPs that error-based benchmarks miss.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Improving robustness and training efficiency of machine-learned potentials by incorporating short-range empirical potentials",
    "authors": ["Zihan Yan", "Zheyong Fan", "Yizhou Zhu"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.15925",
    "url": "https://arxiv.org/abs/2504.15925",
    "kind": "preprint",
    "failure_modes": ["unphysical atomic clustering from inadequate short-range repulsion", "rare close-contact configurations missing from training data"],
    "claim": "Purely data-driven force fields fail to prevent unphysical atomic clustering in long simulations because of inadequate short-range repulsion; adding an empirical repulsive term removes the artifact.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Nutmeg and SPICE: Models and Data for Biomolecular Machine Learning",
    "authors": ["Peter Eastman", "Benjamin P. Pritchard", "John D. Chodera", "Thomas E. Markland"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2406.13112",
    "url": "https://arxiv.org/abs/2406.13112",
    "kind": "preprint",
    "failure_modes": ["MD stability", "charged and large molecules"],
    "claim": "Models trained on SPICE 2 with injected partial charges reproduce conformational energies even for highly charged or larger molecules and give stable MD trajectories.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Incompleteness of Atomic Structure Representations",
    "authors": ["Sergey N. Pozdnyakov", "Michael J. Willatt", "Albert P. Bartók", "Christoph Ortner", "Gábor Csányi", "Michele Ceriotti"],
    "year": 2020,
    "venue": "Physical Review Letters",
    "doi": null,
    "arxiv": null,
    "url": null,
    "kind": "journal",
    "failure_modes": ["low-body-order descriptors cannot distinguish some environments"],
    "claim": "Descriptors built from two- and three-body correlations cannot distinguish some distinct atomic environments, which limits the accuracy of models built on them (recalled, not seen).",
    "evidence": "failure",
    "citation_checked": false
  }
]
```
