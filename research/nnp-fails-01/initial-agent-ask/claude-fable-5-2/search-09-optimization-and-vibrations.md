# Claude (claude-fable-5-2): search 9, Geometry optimization, Hessians and vibrational analysis

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for reports of geometry optimizations that fail or end on saddle points, for benchmarks of NNP Hessians and harmonic frequencies, for the "softening" of universal models, and for errors in thermochemistry and spectra. The best practical evidence for our kind of molecule is a careful benchmark blog post (Rowan, September 2025) that counts failed optimizations and imaginary frequencies for four NNPs on 25 drug-like molecules. The curvature problem is well documented for materials models (2024 to 2026) and motivates a line of Hessian-trained models, but I found little that measures it for the pretrained organic NNPs beyond one vibrational benchmark in a model paper. Counter-evidence exists: recent work reports good harmonic frequencies and infrared spectra from general models. I found nothing that benchmarks entropies or free-energy corrections from NNP Hessians.

"Checked" means I read the arXiv record, the Crossref or publisher record, or the page itself in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Optimizations that fail or stop on saddle points

**Which optimizer should you use with NNPs?** Ari Wagen, Corin Wagen. 4 September 2025 (updated 5 September 2025). Rowan blog (blog post, not peer reviewed).
- URL https://www.rowansci.com/blog/which-optimizer-should-you-use-with-nnps
- Claim: for 25 drug-like molecules, with a force threshold of 0.01 eV/Å and at most 250 steps, the number of optimizations that converge depends strongly on the model and the optimizer. With ASE L-BFGS: OrbMol 22 of 25, OMol25 eSEN 23, AIMNet2 25, Egret-1 23, GFN2-xTB 24. With Sella in Cartesian coordinates: OrbMol 15, Egret-1 15. With geomeTRIC in Cartesian coordinates: OrbMol 8, eSEN 12, Egret-1 7 (and GFN2-xTB 9). Of the converged structures, several are not minima: with L-BFGS the counts of true minima are OrbMol 16, eSEN 16, AIMNet2 21, Egret-1 18, GFN2-xTB 20, so 4 to 7 structures per model keep imaginary frequencies. The authors write that second-order optimizers "make certain assumptions about the smoothness of the potential-energy surface" and "can get confused by noisy potential-energy surfaces", and call for "more work on building noise-tolerant optimizers for NNPs". They note a report that OrbMol converges all 25 with higher floating-point precision and more steps.
- Tested: OrbMol, OMol25 eSEN (conserving), AIMNet2, Egret-1 and GFN2-xTB with six optimizer settings.
- Relation to us: gas-phase drug-like molecules; exactly the routine task a medicinal chemist would run. The semiempirical control shows that part of the problem is the optimizer settings, not only the NNP.
- Fix: recommendations only (Sella with internal coordinates, or L-BFGS); they propose "the ability to optimize to true minima" as a benchmark for future NNPs.
- How sure: checked (blog page fetched; table values as extracted from the page; the imaginary-frequency counts are differences computed from the two tables).

**An efficient approach to large-scale ab initio conformational energy profiles of small molecules.** Yanxing Wang, Brandon Duane Walker, Chengwen Liu, Pengyu Ren. 2022. Molecules.
- DOI 10.3390/molecules27238567; https://doi.org/10.3390/molecules27238567
- Claim relevant here (snippet): "ANI often fails the optimization due to convergence issues" in constrained conformational scans. See area 2.
- How sure: checked (Crossref record); the statement is from a snippet.

**How accurate are foundational machine learning interatomic potentials for heterogeneous catalysis?** Luuk H. E. Kempen, Raffaele Cheula, Mie Andersen. 2026. The Journal of Chemical Physics.
- DOI 10.1063/5.0317672; arXiv 2512.16702; https://arxiv.org/abs/2512.16702
- Claim: across 80 MLIPs, "structure relaxation in the MLIP generally increases the energy prediction error compared to single-point evaluation of a previously optimized structure", and "no single MLIP universally performs best".
- Relation to us: surface catalysis, not our chemistry. I include it for the general mechanism: relaxing on the model's own surface moves the structure toward the model's errors, so single-point benchmarks on DFT geometries flatter the model. The same must hold for conformer and crystal optimizations.
- How sure: checked (arXiv record with DOI).

See also area 8 (Mukta et al.: rare relaxation failures and broken molecules in crystal relaxations) and area 10 (Bigi et al.: direct-force models are worse in geometry optimization).

## Curvature: softening, phonons and Hessians

**Overcoming systematic softening in universal machine learning interatomic potentials by fine-tuning.** Bowen Deng, Yunyeong Choi, Peichen Zhong, et al. 2024. arXiv preprint; search results show a journal version in npj Computational Materials titled "Systematic softening in universal machine learning interatomic potentials" (record not seen).
- arXiv 2405.07105; https://arxiv.org/abs/2405.07105
- Claim: M3GNet, CHGNet and MACE-MP-0 show "a consistent potential energy surface (PES) softening effect ... characterized by energy and force under-prediction" for surfaces, defects, phonons, migration barriers and "general high-energy states". It "originates from a systematic underprediction error of the PES curvature, which derives from the biased sampling of near-equilibrium atomic arrangements in uMLIP pre-training datasets".
- Relation to us: inorganic materials models. I include it because the mechanism, training data clustered near minima makes the surface too soft away from them, applies equally to molecular datasets built from minima and low-temperature MD. It would lower barriers and strain energies.
- Fix: fine-tuning, even with very little data, because the error is systematic.
- How sure: checked (arXiv record).

**Learning smooth and expressive interatomic potentials for physical property prediction.** Xiang Fu, Brandon M. Wood, Luis Barroso-Luque, et al. 2025. arXiv preprint (from memory, ICML 2025).
- arXiv 2502.12147; https://arxiv.org/abs/2502.12147
- Claim: "lower errors on held out test sets do not always translate to improved results on downstream physical property prediction tasks." Models should be tested on "their practical ability to conserve energy during molecular dynamic simulations. If passed, improved correlations are found between test errors and their performance on physical property prediction tasks", including phonons.
- Relation to us: the eSEN architecture behind the OMol25 baseline models; the argument is that smoothness and conservation decide whether second-derivative properties come out right.
- Fix: eSEN design choices.
- How sure: checked (arXiv record).

**Universal machine learning interatomic potentials are ready for phonons.** Antoine Loew, Dewen Sun, Hai-Chen Wang, Silvana Botti, Miguel A. L. Marques. 2024. arXiv preprint.
- arXiv 2412.16551; https://arxiv.org/abs/2412.16551
- Claim: mixed. On about 10,000 phonon calculations, "some models achieve high accuracy in predicting harmonic phonon properties. However, others still exhibit substantial inaccuracies, even if they excel in the prediction of the energy and the forces for materials close to dynamical equilibrium."
- Relation to us: inorganic crystals; the general lesson is that energy and force accuracy does not guarantee good second derivatives.
- How sure: checked (arXiv record).

**PFT: phonon fine-tuning for machine learned interatomic potentials.** Teddy Koker, Abhijeet Gangan, Mit Kotak, Jaime Marian, Tess Smidt. 2026. ICML 2026 (as stated in the arXiv comment).
- arXiv 2601.07742; https://arxiv.org/abs/2601.07742
- Claim: MLIPs "trained with a standard loss on energy, force, and stress errors can exhibit error in curvature, degrading the prediction of vibrational properties".
- Fix: supervise Hessian-vector products; co-training to avoid catastrophic forgetting.
- How sure: checked (arXiv record).

**HIP: Hessian interatomic potentials without derivatives.** Andreas Burger, Luca Thiede, Nikolaj Rønne, et al. 2025. arXiv preprint.
- arXiv 2509.21624; https://arxiv.org/abs/2509.21624
- Claim: Hessians from MLIPs by automatic differentiation or finite differences are "computationally expensive ... and scale poorly with system size"; a model that predicts Hessians directly is "more accurate" and better in "transition state search, geometry optimization, zero-point energy corrections, and vibrational analysis". By a snippet: Hessian error halved and eigenvalue error reduced 3.5 times relative to the baselines.
- Relation to us: gas-phase organic molecules and reactions.
- How sure: checked (arXiv record); the factors are from a snippet.

See also area 7 (Yin et al. 2026: Hessian-informed training improves transition-state searches and free energies).

## Vibrational frequencies and spectra of organic molecules

**Egret-1: pretrained neural network potentials for efficient and accurate bioorganic simulation.** Elias L. Mann, Corin C. Wagen, Jonathon E. Vandezande, et al. 2025. arXiv preprint.
- arXiv 2504.20955; https://arxiv.org/abs/2504.20955
- Claim relevant here (snippet of the VIBFREQ1295 table and text): on 115 molecules against coupled-cluster frequencies, the main model has an error of 24.4 cm⁻¹, about as good as common functionals, but its sibling models are much worse (72.3 and 39.3 cm⁻¹). The authors attribute this to training-set sensitivity: fine-tuning on transition-state geometries can under-estimate Hessian eigenvalues.
- Relation to us: gas-phase organic molecules. Shows how fragile the second derivatives are to the choice of training data, even within one model family.
- How sure: checked (arXiv record); the numbers are from a snippet.

**Basic stability tests of machine learning potentials for molecular simulations in computational drug discovery.** Kavindri Ranasinghe, Adam L. Baskerville, Geoffrey P. F. Wood, Gerhard König. 2025. Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.5c01150; arXiv 2503.11537; https://arxiv.org/abs/2503.11537
- Claim relevant here: "A normal mode analysis of 14 simple benchmark molecules revealed that the small MACE-OFF23 model shows large deviations from the reference quantum-mechanical energy surface", and ANI-1ccx "shows nonphysical additional energy minima in bond length and bond angle space". See area 4.
- How sure: checked (arXiv record).

**Benchmarking machine-learned interatomic potentials for molecular infrared spectroscopy.** Nitik Bhatia, Ondrej Krejci, Patrick Rinke. 2026. arXiv preprint.
- arXiv 2605.22367; https://arxiv.org/abs/2605.22367
- Claim: mixed. Five message-passing architectures "capture harmonic frequencies and infrared spectra ... with high fidelity for molecules in the training set. However, SchNet and FieldSchNet show limited transferability to unseen systems", while the equivariant models generalize better.
- Relation to us: gas-phase small organic molecules; models trained by the authors, not pretrained general models.
- How sure: checked (arXiv record).

**Quantum-accurate vibrational and conformational dynamics from small molecules to proteins with machine-learned force fields.** Sergio Suárez-Dou, Miguel Gallegos, Kyunghoon Han, et al. 2026. Nature Communications.
- DOI 10.1038/s41467-026-79241-x; arXiv 2601.09845; https://arxiv.org/abs/2601.09845
- Claim: counter-evidence. On a new set of 293 molecules and 1365 conformers (QVib), peptide amide bands and protein models, general-purpose MLFFs "substantially improve over molecular mechanics in reproducing DFT-level forces, vibrational frequencies, densities of states, mode eigenvectors ... and experimental infrared spectra".
- How sure: checked (arXiv record with DOI).

See also area 2 and area 7 (Cărare et al.: spurious stable structures) and area 8 (Goncharova et al.: good energies do not imply good vibrational properties, though system-specific models do well).

## Not found

- **Entropies, zero-point energies and free-energy corrections from Hessians of pretrained organic NNPs**, benchmarked against DFT. Nothing found.
- **Errors in low-frequency torsional and intermolecular modes specifically.** Nothing found.
- **Softening in molecular foundation models.** Not found as such; the Egret-1 remark about under-estimated Hessian eigenvalues is the nearest.
- **Single-precision arithmetic as a cause of failed optimizations.** Only the remark about OrbMol in the Rowan post.
- **Infrared and Raman intensities from general NNPs.** Not searched in depth; the distillation paper in area 6 (Wang and Cheng 2026) reports infrared spectra from foundation models with latent charges.

```json
[
  {
    "title": "Which Optimizer Should You Use With NNPs?",
    "authors": ["Ari Wagen", "Corin Wagen"],
    "year": 2025,
    "venue": "Rowan blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/which-optimizer-should-you-use-with-nnps",
    "kind": "blog",
    "failure_modes": ["geometry optimizations fail to converge within 250 steps", "converged structures keep imaginary frequencies", "second-order optimizers confused by noisy surfaces", "strong dependence on optimizer and precision"],
    "claim": "For 25 drug-like molecules, NNP optimizations fail to converge in 0 to 24 cases depending on model and optimizer, and 4 to 7 of the converged structures per model are not true minima with L-BFGS.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "An Efficient Approach to Large-Scale Ab Initio Conformational Energy Profiles of Small Molecules",
    "authors": ["Yanxing Wang", "Brandon Duane Walker", "Chengwen Liu", "Pengyu Ren"],
    "year": 2022,
    "venue": "Molecules",
    "doi": "10.3390/molecules27238567",
    "arxiv": null,
    "url": "https://doi.org/10.3390/molecules27238567",
    "kind": "journal",
    "failure_modes": ["ANI optimizations often fail to converge"],
    "claim": "In constrained conformational scans, ANI-2x optimizations often failed to converge (from the paper body).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "How accurate are foundational machine learning interatomic potentials for heterogeneous catalysis?",
    "authors": ["Luuk H. E. Kempen", "Raffaele Cheula", "Mie Andersen"],
    "year": 2026,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0317672",
    "arxiv": "2512.16702",
    "url": "https://arxiv.org/abs/2512.16702",
    "kind": "journal",
    "failure_modes": ["relaxation on the MLIP surface increases energy error", "catastrophic failures for magnetic materials", "no single model best"],
    "claim": "Across 80 MLIPs, relaxing structures with the MLIP generally increases the energy error relative to single points on pre-optimized structures, and no single model performs best everywhere.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Overcoming systematic softening in universal machine learning interatomic potentials by fine-tuning",
    "authors": ["Bowen Deng", "Yunyeong Choi", "Peichen Zhong", "Janosh Riebesell", "Shashwat Anand", "Zhuohan Li"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2405.07105",
    "url": "https://arxiv.org/abs/2405.07105",
    "kind": "preprint",
    "failure_modes": ["systematic softening of the potential energy surface", "curvature under-predicted", "energies and forces under-predicted for high-energy states"],
    "claim": "M3GNet, CHGNet and MACE-MP-0 systematically soften the potential energy surface because near-equilibrium training data leads to under-predicted curvature; fine-tuning corrects it.",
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
    "failure_modes": ["low test error does not translate to property accuracy", "non-conserving models fail phonon and thermal-conductivity tasks"],
    "claim": "Lower test-set errors do not always improve physical property predictions; models that pass an energy-conservation test show better correlation between test error and property accuracy.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Universal Machine Learning Interatomic Potentials are Ready for Phonons",
    "authors": ["Antoine Loew", "Dewen Sun", "Hai-Chen Wang", "Silvana Botti", "Miguel A. L. Marques"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2412.16551",
    "url": "https://arxiv.org/abs/2412.16551",
    "kind": "preprint",
    "failure_modes": ["poor phonons despite good energies and forces for some models"],
    "claim": "On about 10,000 phonon calculations some universal models are accurate while others show substantial inaccuracies even though they excel at energies and forces near equilibrium.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "PFT: Phonon Fine-tuning for Machine Learned Interatomic Potentials",
    "authors": ["Teddy Koker", "Abhijeet Gangan", "Mit Kotak", "Jaime Marian", "Tess Smidt"],
    "year": 2026,
    "venue": "ICML 2026",
    "doi": null,
    "arxiv": "2601.07742",
    "url": "https://arxiv.org/abs/2601.07742",
    "kind": "conference",
    "failure_modes": ["curvature errors from standard energy-force-stress training"],
    "claim": "MLIPs trained with a standard energy, force and stress loss can have curvature errors that degrade vibrational properties; supervising force constants reduces property errors by 55% on average.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "HIP: Hessian Interatomic Potentials without derivatives",
    "authors": ["Andreas Burger", "Luca Thiede", "Nikolaj Rønne", "Varinia Bernales", "Nandita Vijaykumar", "Tejs Vegge"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2509.21624",
    "url": "https://arxiv.org/abs/2509.21624",
    "kind": "preprint",
    "failure_modes": ["MLIP Hessians by differentiation are costly and less accurate"],
    "claim": "Hessians obtained from MLIPs by automatic differentiation or finite differences are expensive and scale poorly; direct Hessian prediction is faster and more accurate for transition-state search, optimization and vibrational analysis.",
    "evidence": "mixed",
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
    "failure_modes": ["vibrational frequency accuracy very sensitive to training set", "Hessian eigenvalues under-estimated after training on transition states"],
    "claim": "On VIBFREQ1295 the main Egret-1 model matches common functionals (24 cm-1) while sibling models trained on different data are far worse (39 and 72 cm-1) (from the paper body).",
    "evidence": "mixed",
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
    "failure_modes": ["normal-mode scans deviate from reference for MACE-OFF23 small", "nonphysical extra minima in bond lengths and angles for ANI-1ccx"],
    "claim": "Normal-mode analysis of 14 molecules shows large deviations from the reference surface for the small MACE-OFF23 model, and ANI-1ccx has nonphysical additional minima in bond length and angle space.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Benchmarking machine-learned interatomic potentials for molecular infrared spectroscopy",
    "authors": ["Nitik Bhatia", "Ondrej Krejci", "Patrick Rinke"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2605.22367",
    "url": "https://arxiv.org/abs/2605.22367",
    "kind": "preprint",
    "failure_modes": ["invariant models transfer poorly to unseen molecules for spectra"],
    "claim": "Message-passing models capture harmonic frequencies and infrared spectra for training-set molecules, but SchNet and FieldSchNet transfer poorly to unseen systems while equivariant models generalize better.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Quantum-Accurate Vibrational and Conformational Dynamics from Small Molecules to Proteins with Machine-Learned Force Fields",
    "authors": ["Sergio Suárez-Dou", "Miguel Gallegos", "Kyunghoon Han", "Florian N. Brünig", "Joshua T. Berryman", "Alexandre Tkatchenko"],
    "year": 2026,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-026-79241-x",
    "arxiv": "2601.09845",
    "url": "https://arxiv.org/abs/2601.09845",
    "kind": "journal",
    "failure_modes": ["vibrational frequencies and infrared spectra"],
    "claim": "General-purpose machine-learned force fields substantially improve over molecular mechanics for vibrational frequencies, mode eigenvectors and experimental infrared spectra from small molecules to proteins.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```
