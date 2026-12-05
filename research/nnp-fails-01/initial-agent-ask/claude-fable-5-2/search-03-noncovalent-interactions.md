# Claude (claude-fable-5-2): search 3, Non-covalent interactions and binding energies

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for benchmarks of NNPs on dimer interaction energies (S66x8, the Non-Covalent Interactions Atlas, DES370K), protein–ligand interaction energies (PLA15), host–guest and other large complexes, halogen bonds and other σ-hole interactions, cooperativity in water clusters, dissociation-curve artifacts, basis set superposition error in training data, and NNP rescoring of docking poses. The strongest and most relevant evidence is for protein–ligand interaction energies: one independent benchmark blog (Rowan, July 2025) and two 2026 model papers agree that general NNPs do worse than a semiempirical method on PLA15 and that the OMol25 models over-bind. For small dimers the evidence is older and about ANI (2020 to 2023). For halogen bonds, large host–guest sets, cooperativity and superposition error I found nothing specific.

"Checked" means I read the arXiv record, the Crossref or publisher record, or the page itself in this session. "Snippet" marks numbers or statements that come from a search-engine extract of a paper's full text or supplement.

## Protein–ligand interaction energies

**Benchmarking protein–ligand interaction energy.** Ishaan Ganti. 11 July 2025. Rowan blog (blog post, not peer reviewed).
- URL https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy
- Claim: on PLA15 (15 protein–ligand complexes with DLPNO-CCSD(T)-based reference interaction energies), the semiempirical g-xTB is best (mean absolute percent error 6.09%), then GFN2-xTB (8.15%). The OMol25 models follow (UMA-m 9.57%, eSEN-s 10.91%, UMA-s 12.70%); AIMNet2 is at 27.42% (22.05% with a different Coulomb treatment), Egret-1 24.33%, ANI-2x 38.76%, and the materials models are worst (Orb-v3 46.62%, MACE-MP-0b2-L 67.29%). Most models under-bind, but "the OMol25-trained models consistently overbound". "The worst NNPs are those that don't explicitly take a total molecular charge as input"; "every complex in the PLA15 dataset contained either a charged ligand or a charged protein." The author sees a "pretty stark gap" between NNPs and semiempirical methods for this task, and quotes Olexandr Isayev: "Due to incorrect electrostatics the public aimnet2 models should not be used for protein-ligand systems."
- Tested: two materials NNPs, six molecular NNPs, GFN-FF, GFN2-xTB and g-xTB. The page extract gives 600 to 2000 atoms for truncated protein–ligand systems, while the AceFF paper below gives up to 584 atoms for PLA15; I could not reconcile the two.
- Relation to us: gas-phase interaction energies of drug-like ligands in protein pockets, charged systems, far larger than NNP training molecules. As relevant as it gets.
- Fix: suggested only (Δ-learning correction for the systematic over-binding; better charge handling).
- How sure: checked (blog page fetched; table values as extracted from the page).

**AceFF: a state-of-the-art machine learning potential for small molecules.** Stephen E. Farr, Stefan Doerr, Antonio Mirarchi, et al. 2026. arXiv preprint.
- arXiv 2601.00581; https://arxiv.org/abs/2601.00581
- Claim relevant here (snippets of the full text): "In contrast to results on other benchmarks, the semi-empirical methods g-xTB and GFN2-xTB perform well on PLA15. Most OMol25-trained models systematically overbind." PLA15 "lies slightly outside the applicability domain of OMol25, as it contains systems with up to 584 atoms, whereas OMol25 training frames are capped at 350 atoms."
- Relation to us: confirms the Rowan result independently, following the same protocol.
- How sure: checked (arXiv record); the claims are from snippets.

**MACE-POLAR-1: a polarisable electrostatic foundation model for molecular chemistry.** Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. 2026. arXiv preprint.
- arXiv 2602.19411; https://arxiv.org/abs/2602.19411
- Claim: "the inclusion of long-range electrostatics leads to a large improvement in the description of non-covalent interactions and supramolecular complexes over non-electrostatic models, including ... a fourfold improvement over short-ranged models on protein-ligand interactions." By a snippet, UMA-S-1P1 and UMA-M-1P1 have errors of 15.13 and 13.67 kcal/mol on the protein–ligand set, and UMA-M's 66 Å interaction range does not make it better than the shorter-ranged UMA-S.
- Tested: MACE-POLAR-1 against short-range MACE models and UMA on non-covalent, supramolecular, molecular-crystal (X23) and protein–ligand benchmarks.
- Relation to us: gas-phase organic and protein–ligand complexes, molecular crystals.
- Fix: polarisable long-range electrostatics with charge equilibration.
- How sure: checked (arXiv record); the UMA numbers are from a snippet.

**PM6-ML: the synergy of semiempirical quantum chemistry and machine learning transformed into a practical computational method.** Martin Nováček, Jan Řezáč. 2025. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.4c01330; ChemRxiv DOI 10.26434/chemrxiv-2024-3nwwv; https://doi.org/10.1021/acs.jctc.4c01330
- Claim: "integrating physical principles into these models, or utilizing them in a ∆-ML scheme, significantly enhances their robustness and transferability"; the Δ-ML method "demonstrates superior performance over standalone SQM and ML approaches" and scales to thousands of atoms.
- Tested: PM6 plus an ML correction against standalone semiempirical and standalone ML potentials on the authors' non-covalent and biomolecular benchmark sets (details not in the abstract).
- Relation to us: gas-phase non-covalent interactions up to protein–ligand size.
- Fix: Δ-learning on a semiempirical baseline.
- How sure: checked (Crossref records; abstract from the ChemRxiv record).

**SO3LR Tauri: generally applicable force fields for reactive (bio)molecular simulations covering the periodic table.** Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. 2026. arXiv preprint.
- arXiv 2611.06237; https://arxiv.org/abs/2611.06237
- Claim: counter-evidence. "Against coupled-cluster references, the models accurately reproduce nucleobase-pair and charged protein-ligand interactions."
- Fix: explicit short-range repulsion, environment-dependent dispersion and electrostatics modules.
- How sure: checked (arXiv record).

## Small dimers: asymptotics, dispersion and missing dimer data

**AP-Net: an atomic-pairwise neural network for smooth and transferable interaction potentials.** Zachary L. Glick, Derek P. Metcalf, Alexios Koutsoukas, et al. 2020. The Journal of Chemical Physics.
- DOI 10.1063/5.0011521; https://doi.org/10.1063/5.0011521
- Claim: useful models should "predict smooth and asymptotically correct potential energy surfaces. However, existing ML models are not guaranteed to obey these constraints. Indeed, systemic deficiencies are apparent in the predictions of our previous hydrogen-bond model as well as the popular ANI-1X model, which we attribute to the use of an atomic energy partition."
- Tested: ANI-1x and a hydrogen-bond model on dimer interaction curves, against SAPT and experimental hydrogen-bonded dimers; S66x8.
- Relation to us: gas-phase organic dimers. The first clear report that atom-wise energy models give non-smooth, wrongly decaying intermolecular curves.
- Fix: an atom-pairwise interaction model trained on SAPT components.
- How sure: checked (Crossref record with abstract).

**A neural network potential with rigorous treatment of long-range dispersion.** Nguyen Thien Phuc Tu, Nazanin Rezajooei, Erin R. Johnson, Christopher N. Rowley. 2023. Digital Discovery.
- DOI 10.1039/d2dd00150k; https://doi.org/10.1039/d2dd00150k
- Claim (snippets of the full text): ANI-type models neglect London dispersion beyond the cutoff, and an ANI-1x-trained network "performed poorly on the DES370K benchmark", attributed to the lack of intermolecular complexes in the training set. With a learned exchange-hole dipole moment dispersion term and extra dimer data the error falls to 0.67 kcal/mol.
- Relation to us: gas-phase organic dimers.
- Fix: MLXDM dispersion correction plus active-learned dimer data.
- How sure: checked (Crossref record, short abstract); the failure statements are from snippets.

**Does a machine-learned potential perform better than an optimally tuned traditional force field? A case study on fluorohydrins.** João Morado, Paul N. Mortenson, J. Willem M. Nissink, et al. 2023. Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.2c01510; https://doi.org/10.1021/acs.jcim.2c01510
- Claim (snippet): ANI-2x "tends to predict stronger-than-expected hydrogen bonding and overstabilize global minima, and shows problems describing dispersion interactions".
- Tested: ANI-2x against a re-tuned classical force field on γ-fluorohydrins, with quantum reference data, for energies, geometries and sampling.
- Relation to us: drug-like fragments with intramolecular hydrogen bonds; gas phase and sampling. Also relevant to area 2.
- How sure: checked (Crossref record, no abstract there); the claim is from a snippet.

**Developing a machine-learning interatomic potential for non-covalent interactions in proteins.** Lejia Zeng, Xintong Zhang, Yuchan Pei, et al. 2026. Digital Discovery.
- DOI 10.1039/d6dd00056h; https://doi.org/10.1039/d6dd00056h
- Claim (snippet of the supplement): AIMNet2 has errors of about 0.65 kcal/mol on S66x8 (R² 0.91), against 0.36 for the paper's pairwise model, and on a repulsive-contacts subset of the Non-Covalent Interactions Atlas (R739x5, 11 points used) AIMNet2 has an error of about 1.16 kcal/mol with R² of only 0.10.
- Relation to us: gas-phase interactions between protein fragments. Mixed evidence: AIMNet2 is adequate at equilibrium and poor for compressed contacts.
- Fix: a dedicated pairwise interaction potential (PANIP).
- How sure: checked (Crossref record, one-line abstract); the numbers are from a snippet of the supplement and should be confirmed.

**Delta-learned force fields for nonbonded interactions: addressing the strength mismatch between covalent-nonbonded interaction for global models.** Leonardo Cázares-Trejo, Marco Loreto-Silva, Huziel E. Sauceda. 2025. arXiv preprint.
- arXiv 2511.01913; https://arxiv.org/abs/2511.01913
- Claim: "accurately learning [non-covalent interactions] alongside covalent forces remains a core challenge for machine-learned force fields"; "the mismatch between predominantly covalent force labels and the [descriptor's] overrepresentation of intermolecular features biases single-model training". A single global model of C60@buckycatcher "loses stability above ∼200 K".
- Tested: sGDML models on benzene dimers, two host–guest complexes, benzene–water and benzene–Na⁺.
- Relation to us: gas-phase host–guest and dimers. A system-specific kernel model, not a general NNP, but it shows the general mechanism: the strong covalent forces dominate the fit and the weak intermolecular ones are learned badly.
- Fix: separate fragment models plus a binding model.
- How sure: checked (arXiv record).

**Assessing the persistence of chalcogen bonds in solution with neural network potentials.** Veronika Juraskova, Frederic Celerse, Ruben Laplaza, Clemence Corminboeuf. 2022. The Journal of Chemical Physics.
- DOI 10.1063/5.0085153; arXiv 2201.04503; https://arxiv.org/abs/2201.04503
- Claim: for a tellurium chalcogen-bond donor with chloride in THF, "the comparison with other potentials (e.g., AMOEBA, direct NNP and continuum solvent model) also demonstrates that baselined NNPs offer a reliable picture", that is, the NNP trained directly on DFT was less reliable than one trained as a correction to a cheaper baseline.
- Relation to us: solution phase, σ-hole-type interaction with an anion; system-specific.
- Fix: baselined (Δ-learned) NNP.
- How sure: checked (arXiv record).

## Dispersion and electrostatics as add-ons

**MBD-ML: many-body dispersion from machine learning for molecules and materials.** Evgeny Moerman, Adil Kabylda, Almaz Khabibrakhmanov, Alexandre Tkatchenko. 2026. arXiv preprint.
- arXiv 2602.22086; https://arxiv.org/abs/2602.22086
- Claim: van der Waals interactions "must also be accurately included in machine-learned force fields"; the paper offers a pretrained network that predicts the inputs of the many-body dispersion method so it can be added to any force field. No failure of a specific NNP is reported in the abstract.
- Relation to us: large complexes and molecular crystals, where pairwise dispersion is not enough.
- How sure: checked (arXiv record).

**Accuracy and efficiency benchmarks of pretrained machine learning potentials for molecular simulations.** Peter Eastman, Evan Pretti, Thomas E. Markland. 2026. arXiv preprint.
- arXiv 2601.16331; https://arxiv.org/abs/2601.16331
- Claim: counter-evidence on mechanism. Across 15 pretrained MLIPs they "observe no benefit from including explicit Coulomb energy terms"; accuracy follows model size and training-set size. This sits uneasily with the MACE-POLAR-1 and Rowan results above and may reflect the test sets used (I did not see which).
- How sure: checked (arXiv record).

## Not found

- **Halogen bonds and other σ-hole interactions.** No benchmark of general NNPs found. Only special-purpose models (a network for halogen–π energies, a system-specific chalcogen-bond study) and a dataset paper (Halo8) noting that halogen chemistry is missing from reaction datasets.
- **Cation–π, anion–π and π-stacking by interaction type.** Nothing found that splits NNP errors by interaction type.
- **Dissociation-curve artifacts at the cutoff for current pretrained models.** Only the 2020 AP-Net report for ANI-1x.
- **Basis set superposition error baked into ANI training data.** Nothing found.
- **Error growth with complex size on host–guest sets (S30L, L7).** No study found; the MACE-POLAR-1 abstract mentions improvement for "supramolecular complexes" without the failure numbers.
- **Hydrogen-bond cooperativity and many-body effects in water clusters with general NNPs.** Nothing found for ANI-2x, AIMNet2, MACE-OFF or the OMol25 models.
- **NNP interaction energies as docking scoring functions.** I found only positive developer reports for ANI-2x-based rescoring and pose refinement, and no independent failure report.

```json
[
  {
    "title": "Benchmarking Protein–Ligand Interaction Energy",
    "authors": ["Ishaan Ganti"],
    "year": 2025,
    "venue": "Rowan blog",
    "doi": null,
    "arxiv": null,
    "url": "https://www.rowansci.com/blog/benchmarking-protein-ligand-interaction-energy",
    "kind": "blog",
    "failure_modes": ["NNPs worse than semiempirical g-xTB on protein-ligand interaction energies", "OMol25 models over-bind", "charge-blind NNPs worst on charged complexes", "materials NNPs fail on protein-ligand systems", "AIMNet2 electrostatics unsuitable for protein-ligand systems"],
    "claim": "On PLA15, g-xTB (6.1% error) and GFN2-xTB beat every NNP; OMol25 models are next (about 10-13%) and consistently over-bind, AIMNet2 and Egret-1 are near 25%, ANI-2x 39% and materials models 47-67%.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "AceFF: A State-of-the-Art Machine Learning Potential for Small Molecules",
    "authors": ["Stephen E. Farr", "Stefan Doerr", "Antonio Mirarchi", "Alireza Moradzadeh", "Francesc Sabanes Zariquiey", "Saee Paliwal"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.00581",
    "url": "https://arxiv.org/abs/2601.00581",
    "kind": "preprint",
    "failure_modes": ["OMol25 models systematically over-bind on PLA15", "PLA15 systems larger than OMol25 training cap"],
    "claim": "On PLA15 the semiempirical g-xTB and GFN2-xTB perform well while most OMol25-trained models systematically over-bind; the systems exceed the 350-atom cap of OMol25 training frames (from the paper body).",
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
    "failure_modes": ["short-range models poor on protein-ligand and supramolecular interactions", "long receptive field does not replace electrostatics"],
    "claim": "Including long-range electrostatics gives a fourfold improvement over short-range models on protein-ligand interactions and a large improvement for non-covalent and supramolecular complexes.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "PM6-ML: The Synergy of Semiempirical Quantum Chemistry and Machine Learning Transformed into a Practical Computational Method",
    "authors": ["Martin Nováček", "Jan Řezáč"],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01330",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jctc.4c01330",
    "kind": "journal",
    "failure_modes": ["standalone ML potentials less robust and transferable than delta-ML on a semiempirical baseline"],
    "claim": "A delta-ML correction on PM6 outperforms both standalone semiempirical and standalone ML approaches and scales to thousands of atoms.",
    "evidence": "failure",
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
    "failure_modes": ["charged protein-ligand interactions", "nucleobase pairs"],
    "claim": "With explicit repulsion, dispersion and electrostatics modules, the models reproduce nucleobase-pair and charged protein-ligand interactions against coupled-cluster references.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "AP-Net: An atomic-pairwise neural network for smooth and transferable interaction potentials",
    "authors": ["Zachary L. Glick", "Derek P. Metcalf", "Alexios Koutsoukas", "Steven A. Spronk", "Daniel L. Cheney", "C. David Sherrill"],
    "year": 2020,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0011521",
    "arxiv": null,
    "url": "https://doi.org/10.1063/5.0011521",
    "kind": "journal",
    "failure_modes": ["non-smooth intermolecular curves", "wrong asymptotic behaviour", "atomic energy partition unsuited to interaction energies"],
    "claim": "Systemic deficiencies in intermolecular potentials from ANI-1x and an earlier hydrogen-bond model are attributed to the atomic energy partition; existing ML models are not guaranteed to be smooth or asymptotically correct.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A neural network potential with rigorous treatment of long-range dispersion",
    "authors": ["Nguyen Thien Phuc Tu", "Nazanin Rezajooei", "Erin R. Johnson", "Christopher N. Rowley"],
    "year": 2023,
    "venue": "Digital Discovery",
    "doi": "10.1039/d2dd00150k",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d2dd00150k",
    "kind": "journal",
    "failure_modes": ["ANI-type models lack long-range dispersion", "ANI-1x-trained network poor on DES370K dimers", "training sets lack intermolecular complexes"],
    "claim": "An ANI-1x-trained network performs poorly on DES370K because the training set lacks intermolecular complexes and long-range dispersion; a learned XDM dispersion term plus dimer data brings the error to 0.67 kcal/mol (from the paper body).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Does a Machine-Learned Potential Perform Better Than an Optimally Tuned Traditional Force Field? A Case Study on Fluorohydrins",
    "authors": ["João Morado", "Paul N. Mortenson", "J. Willem M. Nissink", "Jonathan W. Essex", "Chris-Kriton Skylaris"],
    "year": 2023,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.2c01510",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.2c01510",
    "kind": "journal",
    "failure_modes": ["ANI-2x over-stabilizes hydrogen bonds", "ANI-2x over-stabilizes global minima", "ANI-2x dispersion problems"],
    "claim": "For gamma-fluorohydrins, ANI-2x predicts stronger-than-expected hydrogen bonding, over-stabilizes global minima and has problems with dispersion, compared with a re-tuned force field (from the paper body).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Developing a machine-learning interatomic potential for non-covalent interactions in proteins",
    "authors": ["Lejia Zeng", "Xintong Zhang", "Yuchan Pei", "Lifeng Zhao", "Lan Hua", "Jincai Yang"],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/d6dd00056h",
    "arxiv": null,
    "url": "https://doi.org/10.1039/d6dd00056h",
    "kind": "journal",
    "failure_modes": ["AIMNet2 poor on repulsive (compressed) contacts", "general NNP less accurate than a dedicated pairwise interaction model"],
    "claim": "A dedicated pairwise potential for non-covalent interactions in proteins is more accurate than AIMNet2 on S66x8, and AIMNet2 correlates poorly on a repulsive-contacts subset (numbers from the supplement).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Delta-learned force fields for nonbonded interactions: Addressing the strength mismatch between covalent-nonbonded interaction for global models",
    "authors": ["Leonardo Cázares-Trejo", "Marco Loreto-Silva", "Huziel E. Sauceda"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2511.01913",
    "url": "https://arxiv.org/abs/2511.01913",
    "kind": "preprint",
    "failure_modes": ["covalent force labels dominate training", "weak intermolecular forces learned poorly", "host-guest MD unstable above 200 K"],
    "claim": "The mismatch between strong covalent and weak non-covalent forces biases single-model training; a single global model of a host-guest complex loses MD stability above about 200 K.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Assessing the persistence of chalcogen bonds in solution with neural network potentials",
    "authors": ["Veronika Juraskova", "Frederic Celerse", "Ruben Laplaza", "Clemence Corminboeuf"],
    "year": 2022,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0085153",
    "arxiv": "2201.04503",
    "url": "https://arxiv.org/abs/2201.04503",
    "kind": "journal",
    "failure_modes": ["direct NNP less reliable than baselined NNP for chalcogen bonds in solution"],
    "claim": "For a chalcogen-bond donor with chloride in THF, a baselined NNP gives a reliable picture of competing non-covalent interactions where a direct NNP, AMOEBA and continuum solvent do less well.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "MBD-ML: Many-body dispersion from machine learning for molecules and materials",
    "authors": ["Evgeny Moerman", "Adil Kabylda", "Almaz Khabibrakhmanov", "Alexandre Tkatchenko"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2602.22086",
    "url": "https://arxiv.org/abs/2602.22086",
    "kind": "preprint",
    "failure_modes": ["many-body dispersion missing from machine-learned force fields"],
    "claim": "Van der Waals interactions must be accurately included in machine-learned force fields; a pretrained network supplies the inputs for many-body dispersion as an add-on.",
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
    "failure_modes": ["explicit Coulomb terms give no accuracy benefit"],
    "claim": "Across 15 pretrained MLIPs there is no observed accuracy benefit from explicit Coulomb energy terms; accuracy follows parameter count and training-set size.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```
