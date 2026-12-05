# Claude (claude-fable-5-2): search 12, Reference data quality and level of theory

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for audits of the DFT labels in the datasets behind general NNPs, for evidence that models inherit the errors of their reference method, for problems from mixing levels of theory, and for sampling bias. The literature here is thinner than for the "model" areas but has a few sharp results. One 2025 audit finds large numerical errors in the forces of several widely used molecular datasets. One 2026 study shows that published DFT results for liquid water were themselves not converged. Two materials papers show how mixed levels of theory inside a dataset produce artifacts. Several papers show that moving the reference from DFT to coupled cluster changes the chemistry. I found nothing that measures basis set superposition error in the ANI data or wrong electronic states in open-shell labels.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Numerical errors in the labels

**How accurate are DFT forces? Unexpectedly large uncertainties in molecular datasets.** Domantas Kuryla, Fabian Berger, Gábor Csányi, Angelos Michaelides. 2025. arXiv preprint.
- arXiv 2510.19774; https://arxiv.org/abs/2510.19774
- Claim: across SPICE, Transition1x, ANI-1x, ANI-1xbb, AIMNet2, QCML and OMol25, "several of these datasets suffer from significant nonzero DFT net forces". Recomputing forces with tighter settings at the same level of theory gives "significant discrepancies in force components averaging from 1.7 meV/Å in the SPICE dataset to 33.2 meV/Å in the ANI-1x dataset". By snippets: ANI-1x and Transition1x are worst, the AIMNet2 sample is at 4.8 meV/Å, a single SPICE outlier changes its figure from 1.34 to 30.1 meV/Å, and tight integration grids are needed for reliable forces.
- Tested: net forces over whole datasets; recomputed samples with more reliable DFT settings.
- Relation to us: these are the datasets behind ANI, MACE-OFF, AIMNet2 and the OMol25 models. A label error of 33 meV/Å is as large as the force errors that current models report, so the noise sets a floor.
- Fix: well-converged DFT settings in future datasets.
- How sure: checked (arXiv record); the per-dataset details are from snippets.

**How reproducible are first-principles simulations of liquid water?** Niamh O'Neill, Benjamin X. Shi, William J. Baldwin, et al. 2026. arXiv preprint.
- arXiv 2605.28798; https://arxiv.org/abs/2605.28798
- Claim: previous studies with the same functional differ "by over 20% in the diffusion coefficient and 10% in the density"; most "overestimate the density and underestimate the diffusion coefficient of revPBE-D3 water due to basis set incompleteness and pseudopotential inconsistencies".
- Relation to us: liquid water. An NNP trained on such data reproduces an unconverged reference, and its agreement or disagreement with experiment means little. See area 4.
- How sure: checked (arXiv record).

## The reference method is the ceiling

**Reactive chemistry at unrestricted coupled cluster level: high-throughput calculations for training machine learning potentials.** Alice E. A. Allen, Rui Li, Sakib Matin, et al. 2025. arXiv preprint.
- arXiv 2509.10872; https://arxiv.org/abs/2509.10872
- Claim: for reactions, "commonly used approaches such as Density Functional Theory (DFT) frequently fail ... due to deficiencies that are well recognized". Moving the training data from DFT to unrestricted CCSD(T) "yields an improvement of more than 0.1 eV/Å in force accuracy and over 0.1 eV in activation energy reproduction".
- Tested: a transferable potential for gas-phase organic reactions trained on 3119 configurations with coupled-cluster energies and forces, compared with DFT-trained counterparts.
- Relation to us: gas-phase organic reactions. 0.1 eV is 2.3 kcal/mol in a barrier, which the best DFT-trained NNP cannot recover.
- Fix: coupled-cluster training data.
- How sure: checked (arXiv record).

**Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning (ANI-1ccx).** Justin S. Smith, Benjamin T. Nebgen, Roman Zubatyuk, et al. 2019. Nature Communications (I saw the ChemRxiv record only).
- ChemRxiv DOI 10.26434/chemrxiv.6744440.v2; https://doi.org/10.26434/chemrxiv.6744440.v2
- Claim: a model trained on DFT and then retrained on a small coupled-cluster set "approaches CCSD(T)/CBS accuracy on benchmarks for reaction thermochemistry, isomerization, and drug-like molecular torsions". By a snippet of the journal text, the accuracy of ANI-1x "is still reliant upon the accuracy of the underlying DFT data". The earliest statement of the ceiling and the first fix.
- Relation to us: gas-phase organic molecules.
- How sure: checked (Crossref ChemRxiv record with abstract); the quoted sentence is from a snippet.

**Transfer learning meets embedded correlated wavefunction theory for chemically accurate molecular simulations: application to calcium carbonate ion-pairing.** Xuezhi Bian, Emily A. Carter. 2026. arXiv preprint.
- arXiv 2603.15846; https://arxiv.org/abs/2603.15846
- Claim: refining a DFT-level NNP with embedded MP2 and local CCSD(T) data "further refines the free-energy profile, revealing the crucial role of exact electron exchange and correlation in determining ion-pair stability and structure".
- Relation to us: ion pairing in water. Shows that for ions in solution the choice of reference method changes the answer, however well the NNP reproduces it.
- Fix: transfer learning from embedded wavefunction calculations.
- How sure: checked (arXiv record).

**Can machine learning potentials be more accurate than the methods they are trained on?** Pavlo O. Dral, Yi-Fan Hou, Yuxinxin Chen, et al. 2026. arXiv preprint (perspective).
- arXiv 2610.18027; https://arxiv.org/abs/2610.18027
- Claim: the accuracy of machine learning potentials "is commonly believed to be limited by their training methods, with improvements beyond this limit achieved so far only by refitting to experimental observables"; the authors propose models that generalize across quantum-chemical methods as a way past the ceiling.
- How sure: checked (arXiv record).

Related results in other areas: the reference functional "sometimes unreliable" for molecular crystals (Della Pia et al., area 8); the reference level matters more than the architecture for electrostatic response (Wang and Cheng, area 6); an NNP reproducing its functional's outlier for a bond dissociation enthalpy (Vandezande and Wagen, area 7); over-binding of OMol25 models possibly inherited from the dispersion treatment of the reference (Rowan, area 3); hybrid-functional single points changing solid-state reaction energetics (Goncharova et al., area 8); the small basis set of the ANI-2x reference named as a possible reason for no gain in hydration free energies (Karwounopoulos et al., area 5, by a snippet).

## Mixed and inconsistent levels of theory

**Better without U: impact of selective Hubbard U correction on foundational MLIPs.** Thomas Warford, Fabian L. Thiemann, Gábor Csányi. 2026. arXiv preprint.
- arXiv 2601.21056; https://arxiv.org/abs/2601.21056
- Claim: models trained on MPtrj, Alexandria and OMat24 "encode inconsistencies from the Materials Project's selective use of the Hubbard U correction", which "creates two incompatible potential-energy surfaces". "When trained on both, MLIPs interpolate between them, leading to systematic underbinding, or even spurious repulsion, between U-corrected metals and oxygen- or fluorine-containing species."
- Relation to us: inorganic materials models. I include it because it is the clearest demonstration of what happens when one dataset mixes two levels of theory: the model invents physics at the seam. Molecular datasets assembled from sources with different functionals, basis sets or dispersion corrections carry the same risk, and universal models with a materials head are sometimes used for metal–organic systems.
- Fix: a per-atom energy shift, or datasets without +U.
- How sure: checked (arXiv record).

**Cross-functional transferability in universal machine learning interatomic potentials.** Xu Huang, Bowen Deng, Peichen Zhong, et al. 2025. arXiv preprint.
- arXiv 2504.05565; https://arxiv.org/abs/2504.05565
- Claim: "significant energy scale shifts and poor correlations between GGA and r²SCAN pose challenges to cross-functional data transferability"; elemental energy referencing is important when moving a model from one functional to another.
- Relation to us: materials models; the lesson for multi-fidelity training and fine-tuning to a better functional is general.
- How sure: checked (arXiv record).

Related: the polaron benchmark in area 1 (Korostelev et al.) finds that the presence or absence of U corrections in the training data decides whether a universal model localizes an electron.

## Sampling of configurations

See area 4 (Li et al.: insufficiently sampled water datasets give wrong densities, melting points and nuclear quantum effects), area 5 (Pérez-Lemus et al.: training data generated with bond constraints causes unstable simulations), area 7 (Transition1x and Halo8: equilibrium-centred datasets) and area 9 (Deng et al.: near-equilibrium sampling causes softening).

## Position papers

**Energy & force regression on DFT trajectories is not enough for universal machine learning interatomic potentials.** Santiago Miret, Kin Long Kelvin Lee, Carmelo Gonzales, Sajid Mannan, N. M. Anoop Krishnan. 2025. arXiv preprint.
- arXiv 2502.03660; https://arxiv.org/abs/2502.03660
- Claim: progress is held back by "overreliance on Density Functional Theory (DFT) for MLIP training data creation", by "MLIPs' inability to reliably and accurately perform large-scale molecular dynamics (MD) simulations for diverse materials", and by "limited understanding of MLIPs' underlying capabilities".
- Relation to us: written about materials; a position paper, not new evidence.
- How sure: checked (arXiv record).

## Not found

- **Basis set superposition error in the ANI training data (ωB97X/6-31G*) and its effect on non-covalent predictions.** Nothing found.
- **Wrong-state or unconverged SCF solutions in open-shell parts of large datasets.** Nothing found; the OMol25 paper's version history (by a snippet) describes additions and a reclassification, not corrections of labels.
- **Delocalization error passed from the functional to the NNP** (charged radicals, charge-transfer complexes, barriers). Only general statements; no paper that measures it.
- **PBE-level artefacts (over-structured water, missing dispersion) in universal materials models used for molecules.** I found fine-tuning papers that start from such models, but no paper centred on the artefact.
- **Comparisons with experiment that separate model error, reference error and sampling error.** The water reproducibility paper is the only one that does this cleanly.

```json
[
  {
    "title": "How Accurate Are DFT Forces? Unexpectedly Large Uncertainties in Molecular Datasets",
    "authors": ["Domantas Kuryla", "Fabian Berger", "Gábor Csányi", "Angelos Michaelides"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2510.19774",
    "url": "https://arxiv.org/abs/2510.19774",
    "kind": "preprint",
    "failure_modes": ["numerical noise in DFT force labels", "nonzero net forces in training datasets", "label error comparable to model error"],
    "claim": "Several widely used molecular datasets have significant nonzero net forces, and recomputed forces differ on average by 1.7 meV/Å (SPICE) to 33.2 meV/Å (ANI-1x).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "How reproducible are first-principles simulations of liquid water?",
    "authors": ["Niamh ONeill", "Benjamin X. Shi", "William J. Baldwin", "Albert P. Bartok", "Chris J. Pickard", "Angelos Michaelides"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2605.28798",
    "url": "https://arxiv.org/abs/2605.28798",
    "kind": "preprint",
    "failure_modes": ["unconverged DFT reference for water", "basis-set incompleteness and pseudopotential inconsistencies in training data"],
    "claim": "Earlier simulations of water with one functional differ by 10% in density and over 20% in diffusion, mostly from basis-set incompleteness and pseudopotential inconsistencies in the DFT data.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Reactive Chemistry at Unrestricted Coupled Cluster Level: High-throughput Calculations for Training Machine Learning Potentials",
    "authors": ["Alice E. A. Allen", "Rui Li", "Sakib Matin", "Xing Zhang", "Benjamin Nebgen", "Nicholas Lubbers"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2509.10872",
    "url": "https://arxiv.org/abs/2509.10872",
    "kind": "preprint",
    "failure_modes": ["DFT reference fails for bond breaking and unpaired electrons", "DFT-trained models inherit barrier errors"],
    "claim": "Training a reactive potential on unrestricted CCSD(T) data in place of DFT improves forces by more than 0.1 eV/Å and activation energies by more than 0.1 eV.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Approaching coupled cluster accuracy with a general-purpose neural network potential through transfer learning",
    "authors": ["Justin S. Smith", "Benjamin T. Nebgen", "Roman Zubatyuk", "Nicholas Lubbers", "Christian Devereux", "Kipton Barros"],
    "year": 2019,
    "venue": "Nature Communications",
    "doi": null,
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv.6744440.v2",
    "kind": "journal",
    "failure_modes": ["accuracy of DFT-trained NNP limited by the DFT reference"],
    "claim": "A DFT-trained general potential is limited by its DFT data; transfer learning to a small coupled-cluster set approaches CCSD(T)/CBS accuracy for thermochemistry, isomerization and torsions.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Transfer Learning Meets Embedded Correlated Wavefunction Theory for Chemically Accurate Molecular Simulations: Application to Calcium Carbonate Ion-Pairing",
    "authors": ["Xuezhi Bian", "Emily A. Carter"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.15846",
    "url": "https://arxiv.org/abs/2603.15846",
    "kind": "preprint",
    "failure_modes": ["DFT-level NNP gives wrong ion-pair free energy profile", "reference method decides ion-pair stability"],
    "claim": "Refining a DFT-level potential with embedded MP2 and CCSD(T) data changes the free-energy profile of ion pairing in water, showing the crucial role of exact exchange and correlation.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Can Machine Learning Potentials Be More Accurate Than the Methods They Are Trained On?",
    "authors": ["Pavlo O. Dral", "Yi-Fan Hou", "Yuxinxin Chen", "Hassan Nawaz", "Mateusz Witkowski", "Szymon Śmiga"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2610.18027",
    "url": "https://arxiv.org/abs/2610.18027",
    "kind": "preprint",
    "failure_modes": ["accuracy capped by the training method"],
    "claim": "The accuracy of machine learning potentials is commonly limited by their training method; models that generalize across quantum-chemical methods are proposed as a way past that limit.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Better without U: Impact of Selective Hubbard U Correction on Foundational MLIPs",
    "authors": ["Thomas Warford", "Fabian L. Thiemann", "Gábor Csányi"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.21056",
    "url": "https://arxiv.org/abs/2601.21056",
    "kind": "preprint",
    "failure_modes": ["dataset mixes two incompatible levels of theory", "model interpolates between surfaces", "spurious repulsion and under-binding"],
    "claim": "Foundation models trained on datasets with selective Hubbard U corrections interpolate between two incompatible energy surfaces, giving systematic under-binding or spurious repulsion between corrected metals and oxygen or fluorine.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Cross-functional transferability in universal machine learning interatomic potentials",
    "authors": ["Xu Huang", "Bowen Deng", "Peichen Zhong", "Aaron D. Kaplan", "Kristin A. Persson", "Gerbrand Ceder"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2504.05565",
    "url": "https://arxiv.org/abs/2504.05565",
    "kind": "preprint",
    "failure_modes": ["energy scale shifts between functionals", "poor correlation between levels of theory hampers transfer"],
    "claim": "Significant energy scale shifts and poor correlations between GGA and r2SCAN data make cross-functional transfer hard and make elemental energy referencing important.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Energy & Force Regression on DFT Trajectories is Not Enough for Universal Machine Learning Interatomic Potentials",
    "authors": ["Santiago Miret", "Kin Long Kelvin Lee", "Carmelo Gonzales", "Sajid Mannan", "N. M. Anoop Krishnan"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2502.03660",
    "url": "https://arxiv.org/abs/2502.03660",
    "kind": "preprint",
    "failure_modes": ["over-reliance on DFT training data", "unreliable large-scale MD", "limited understanding of model capabilities"],
    "claim": "A position paper arguing that universal MLIPs are held back by over-reliance on DFT data, unreliable large-scale MD and limited understanding of what the models have learned.",
    "evidence": "failure",
    "citation_checked": true
  }
]
```
