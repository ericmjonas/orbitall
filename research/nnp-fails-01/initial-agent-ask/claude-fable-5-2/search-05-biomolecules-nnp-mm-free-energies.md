# Claude (claude-fable-5-2): search 5, Biomolecular simulation, NNP/MM and free energy calculations

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for binding and hydration free energy studies with hybrid NNP/MM (also written ML/MM) potentials, for comparisons of mechanical and electrostatic embedding, for end-state correction and convergence problems, for pure-NNP simulations of peptides and proteins, and for statements about cost. The free-energy literature is the strongest part: a first positive result in 2020 was followed by careful 2024 to 2026 studies, several of them by overlapping sets of authors, that find no statistically significant gain from ANI-2x with mechanical embedding over a good force field, for both hydration and protein–ligand binding. Electrostatic embedding helps on some targets and not on others. For pure-NNP protein simulation I found mostly success claims in model papers and very few independent tests; the failure evidence there is thin and mostly about small peptides and cost.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Binding free energies with NNP/MM

**Towards chemical accuracy for alchemical free energy calculations with hybrid physics-based machine learning / molecular mechanics potentials.** Dominic A. Rufa, Hannah E. Bruce Macdonald, Josh Fass, et al. 2020. bioRxiv preprint.
- DOI 10.1101/2020.07.29.227959; https://www.biorxiv.org/content/10.1101/2020.07.29.227959v1
- Claim: the positive result that started the field. Correcting MM alchemical free energies to ANI-2x/MM with nonequilibrium switching gives "a significant accuracy improvement"; by a snippet of a later paper, the error for a Tyk2 ligand series fell from 0.97 to 0.47 kcal/mol.
- Tested: ANI-2x for the ligand with AMBER14SB, TIP3P and OpenFF 1.0.0, one target (Tyk2).
- Relation to us: protein–ligand binding in solution. Counter-evidence, but for one congeneric series.
- How sure: checked (Crossref record with abstract).

**An evaluation of machine learning/molecular mechanics end-state corrections with mechanical embedding to calculate relative protein-ligand binding free energies.** Johannes Karwounopoulos, Mateusz Bieniek, Zhiyi Wu, et al. 2025. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.4c01427; arXiv 2410.16818; https://arxiv.org/abs/2410.16818
- Claim: on 108 relative binding free energies for four benchmark systems, "MM with Open Force Field 2.2.0, MM with ML-fitted torsion potentials, and the corresponding ML/MM end-state corrected simulations show no statistically significant differences in the mean absolute errors (between 0.8 and 0.9 kcal/mol). Therefore, a well-parameterized force field is on a par with simple mechanical embedding ML/MM simulations for protein-ligand binding." Refitting torsions is cheaper and "leads to lower variances ... than the ML/MM end-state corrections".
- Tested: ANI-2x-type ML/MM with mechanical embedding against OpenFF 2.2.0 on TYK2, CDK2, JNK1 and P38 (targets by snippet).
- Relation to us: the central question for drug discovery use. The most important paper in this area.
- Fix: none needed; refit the force-field torsions to the NNP instead.
- How sure: checked (arXiv record with full abstract and journal reference).

**Insights and challenges in correcting force field based solvation free energies using a neural network potential.** Johannes Karwounopoulos, Zhiyi Wu, Sara Tkaczyk, et al. 2024. The Journal of Physical Chemistry B.
- DOI 10.1021/acs.jpcb.4c01417; ChemRxiv DOI 10.26434/chemrxiv-2023-8jgjq-v2; https://doi.org/10.1021/acs.jpcb.4c01417
- Claim: switching the solute from MM to ANI-2x/MM, "the predictive performance of the results did not change when applying this approach to all 589 small molecules in the FreeSolv database that ANI-2x can describe"; for 156 molecules where the force fields did poorly there was "a slight improvement".
- Tested: ANI-2x/MM with mechanical embedding against OpenFF and CGenFF hydration free energies and experiment.
- Relation to us: hydration free energies of small drug-like molecules. Note the phrase "that ANI-2x can describe": the rest of FreeSolv is outside its elements.
- How sure: checked (Crossref records; abstract from the ChemRxiv record).

**Enhancing protein-ligand binding affinity predictions using neural network potentials.** Francesc Sabanes Zariquiey, Raimondas Galvelis, Emilio Gallicchio, et al. 2024. arXiv preprint (I believe published in the Journal of Chemical Information and Modeling; record not seen).
- arXiv 2401.16062; https://arxiv.org/abs/2401.16062
- Claim: counter-evidence. Relative binding free energies with ANI-2x NNP/MM and the alchemical transfer method show "significant enhancements compared to conventional MM force fields like GAFF2".
- Relation to us: protein–ligand binding. The comparison force field (GAFF2) is weaker than the one used by Karwounopoulos et al., which may explain the different conclusion.
- How sure: checked (arXiv record).

**QuantumBind-RBFE: accurate relative binding free energy calculations using neural network potentials.** Francesc Sabanés Zariquiey, Stephen E. Farr, Stefan Doerr, Gianni De Fabritiis. 2025. arXiv preprint.
- arXiv 2501.01811; https://arxiv.org/abs/2501.01811
- Claim: mixed. With a new NNP for the ligand, "overall improved accuracy and correlation in binding affinity predictions compared with GAFF2 for molecular mechanics and ANI2-x for NNPs. Slightly less accuracy but comparable correlations with OPLS4." The model runs "at 2 fs timestep, at least two times larger than previous NNP models". A snippet states that ANI-2x "cannot handle charged species and has a restricted range of supported atom elements".
- Relation to us: protein–ligand binding; the NNP still does not beat the best commercial force field.
- Fix: a new ligand NNP (AceFF 1.0) with charges and more elements.
- How sure: checked (arXiv record).

**Evaluating electrostatic embedding MLIP/MM for relative binding free energy calculations.** Stephen E. Farr, Gianni De Fabritiis. 2026. arXiv preprint.
- arXiv 2608.13355; https://arxiv.org/abs/2608.13355
- Claim: under mechanical embedding hybrid schemes "still describe ligand–environment electrostatics with static point charges". Electrostatic embedding "improved every accuracy and correlation metric for TYK2 (ΔΔG RMSE 0.86 → 0.45 kcal/mol against GAFF2), but performed comparably to the classical and mechanical-embedding baselines for CDK2, thrombin, p38 and JNK1. Standard single-molecule energy and charge benchmarks were not good predictors of this target-dependent outcome."
- Tested: a TensorNet2 model that predicts energies, forces and RESP charges, five targets fixed in advance, three replicates per edge.
- Relation to us: protein–ligand binding. It also suggests that the 2020 Tyk2 result does not generalize: Tyk2 is the target where NNP/MM helps.
- How sure: checked (arXiv record).

## Hydration free energies and embedding

**Enhancing electrostatic embedding for ML/MM free energy calculations.** João Morado, Kirill Zinovjev, Lester O. Hedges, et al. 2025. ChemRxiv preprint.
- DOI 10.26434/chemrxiv-2025-ktjh4; https://doi.org/10.26434/chemrxiv-2025-ktjh4
- Claim: "Most ML/MM simulations reported to date employ mechanical embedding schemes, and rely on Lennard-Jones and Coulomb potentials to model intermolecular interactions between the ML and MM regions." For hydration free energies with the electrostatic machine learning embedding (EMLE) method, the authors "evaluate the accuracy limits of fitting these components to first-principles calculations" and "introduce an empirical adjustment to enhance agreement with experimental results".
- Relation to us: hydration free energies of small organic molecules. The need for an empirical adjustment is itself a finding.
- How sure: checked (Crossref record with abstract).

**Scalable hybrid deep neural networks/polarizable potentials biomolecular simulations including long-range effects.** Théo Jaffrelot Inizan, Thomas Plé, Olivier Adjoua, et al. 2023. Chemical Science.
- DOI 10.1039/D2SC04815A; arXiv 2207.14276; https://arxiv.org/abs/2207.14276
- Claim: ANI-2x is used only for solute–solute interactions; "solvent-solvent and solvent-solute interactions are computed with the AMOEBA" polarizable force field, which supplies the long-range physics ANI-2x lacks. By snippets of the full text, the remaining errors are "clearly linked to some present identified limitations of the ANI-2X potential, such as the amine groups", and ANI-2x trajectories show proton transfers between groups.
- Relation to us: solvation free energies in four solvents and host–guest binding.
- Fix: the hybrid itself.
- How sure: checked (arXiv record); the limitation statements are from snippets.

**Architecture-independent absolute solvation free energy calculations with neural network potentials.** Anna Katharina Picha, Sara Tkaczyk, Thierry Langer, et al. 2025. The Journal of Physical Chemistry Letters.
- DOI 10.1021/acs.jpclett.5c02980; https://doi.org/10.1021/acs.jpclett.5c02980
- Claim (snippet): absolute solvation free energies with an all-NNP description (MACE-OFF23 small and medium) need a special trick, switching off solute–solvent interactions through the neighbour list, because an NNP has no separable interaction terms. I did not see results in the abstract.
- How sure: checked (Crossref record, no abstract); the content is from a snippet.

See also area 4 (Moore, Cole and Csányi: all-NNP solvation free energies reach sub-chemical accuracy) and areas 1 and 4 (Tkaczyk et al.: ANI-2x free energies in water are not repeatable).

## Pure-NNP simulation of peptides and proteins

**MACE-OFF: short-range transferable machine learning force fields for organic molecules.** Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. 2025. Journal of the American Chemical Society.
- DOI 10.1021/jacs.4c07099; arXiv 2312.15211; https://arxiv.org/abs/2312.15211
- Claim: counter-evidence with a caveat. The abstract reports "the folding dynamics of peptides" and a "fully solvated small protein, observing accurate secondary structure and vibrational spectrum". By a snippet of the full text, "certain properties, for example the folding dynamics of small peptides, require the addition of system-specific training", and accuracy "has not yet been demonstrated for larger biomolecules".
- How sure: checked (arXiv and Crossref records); the caveats are from snippets.

**MLIPAudit: a benchmarking tool for machine learned interatomic potentials.** Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. 2025. arXiv preprint.
- arXiv 2511.20487; https://arxiv.org/abs/2511.20487
- Claim relevant here (snippet of the results tables): counter-evidence. UMA-Small, MACE-OFF and even MACE-MP pass the protein folding-stability test (3 of 3 cases); for solvent radial distribution functions UMA-Small scores 0.95 and MACE-OFF 0.73.
- How sure: checked (arXiv record); the scores are from a snippet.

**The importance of learning without constraints: reevaluating benchmarks for invariant and equivariant features of machine learning potentials in generating free energy landscapes.** Gustavo R. Pérez-Lemus, Yinan Xu, Yezhi Jin, et al. 2024. arXiv preprint.
- arXiv 2408.16157; https://arxiv.org/abs/2408.16157
- Claim: "questions remain regarding the stability of simulations using these potentials, as well as the extent to which the learned potential energy function can be extrapolated safely. Past studies have reported challenges encountered when [MLIPs] are applied to classical benchmark systems." Some of these come from training data generated with rigid bond constraints; "safe extrapolation ... depends on judicious choices related to the system's underlying free energy landscape and the symmetry features".
- Tested: system-specific models of alanine dipeptide and similar benchmarks (by snippet).
- Relation to us: peptide free energy landscapes; confirms my suspicion that constraints interact badly with NNPs, at least on the training-data side.
- Fix: unconstrained training data with correctly sampled fast modes, enhanced sampling for data generation.
- How sure: checked (arXiv record).

**Transfer learning for chemically accurate interatomic neural network potentials.** Viktor Zaverkin, David Holzmüller, Luca Bonfirraro, Johannes Kästner. 2023. Physical Chemistry Chemical Physics.
- DOI 10.1039/D2CP05793J; arXiv 2212.03916; https://arxiv.org/abs/2212.03916
- Claim relevant here (snippet): with models trained from scratch on ANI-1ccx data "it was impossible to run a stable MD simulation with Ala10 in the gas phase for more than ~350 ps", while fine-tuned models ran past 1.1 ns.
- Relation to us: gas-phase peptide; shows instability on a system only slightly larger than the training molecules.
- How sure: checked (arXiv record); the stability statement is from a snippet.

**Quantum-accurate vibrational and conformational dynamics from small molecules to proteins with machine-learned force fields.** Sergio Suárez-Dou, Miguel Gallegos, Kyunghoon Han, et al. 2026. Nature Communications.
- DOI 10.1038/s41467-026-79241-x; arXiv 2601.09845; https://arxiv.org/abs/2601.09845
- Claim: counter-evidence. General-purpose MLFFs "substantially improve over molecular mechanics in reproducing DFT-level forces, vibrational frequencies, densities of states, mode eigenvectors, conformational energetics, and experimental infrared spectra" from small molecules to solvated protein assemblies; SO3LR has the best accuracy-cost balance among models with long-range electrostatics.
- How sure: checked (arXiv record with DOI).

**SO3LR Tauri: generally applicable force fields for reactive (bio)molecular simulations covering the periodic table.** Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. 2026. arXiv preprint.
- arXiv 2611.06237; https://arxiv.org/abs/2611.06237
- Claim: counter-evidence with stated limits. Simulations recover "the structure and dynamics of proteins, membranes, nucleic acids, glycoproteins, and metal-containing biomolecules", but work remains on "the sampling and inference speed needed to describe biomolecular processes".
- How sure: checked (arXiv record).

## Ions in biomolecular simulation

**Can DFT-trained neural network potentials reproduce structure, solvation, and water-exchange properties in aqueous magnesium solutions?** Sebastian Falkner, Pablo Montero de Hijes, Christoph Dellago, Nadine Schwierz. 2026. arXiv preprint.
- arXiv 2606.20105; https://arxiv.org/abs/2606.20105
- Claim: system-specific MACE models reproduce the hydration shell, ion pairing, diffusion and water-exchange rates of Mg²⁺, but "the NNP-derived solvation free energy significantly underestimates the experimental value, revealing a limitation of the present local NNP architectures for describing ion solvation thermodynamics", "highlighting the need for explicit long-range electrostatic treatments".
- Relation to us: Mg²⁺ is the standard ion of nucleic-acid and enzyme simulations. Structure and kinetics are right; the thermodynamics is not. Also belongs to area 6.
- How sure: checked (arXiv record).

## Cost

**OpenMM 8: molecular dynamics simulation with machine learning potentials.** Peter Eastman, Raimondas Galvelis, Raúl P. Peláez, et al. 2023. arXiv preprint (from memory, published in The Journal of Physical Chemistry B in 2024).
- arXiv 2310.03121; https://arxiv.org/abs/2310.03121
- Claim relevant here (snippet): simulating a 53-atom ligand with ANI-2x cost more than simulating a 134,046-atom system with Amber14. The abstract's own framing is that the features "make it practical to use machine learning ... at only a modest increase in cost" when only the ligand is treated with the NNP.
- How sure: checked (arXiv record); the cost comparison is from a snippet.

**Transferable implicit solvent machine learning potential for drugs and proteins approaching ab initio accuracy.** Jan Eckwert, Julija Zavadlav. 2026. arXiv preprint.
- arXiv 2607.10887; https://arxiv.org/abs/2607.10887
- Claim: "inference time of MLPs is orders of magnitude slower than that of classical force fields, hindering real-world applications for biomolecular systems that require timescales of microseconds and beyond".
- Fix: an implicit-water NNP (TWIN) with a two-orders-of-magnitude faster time step than explicit-solvent NNPs.
- How sure: checked (arXiv record).

**Machine learning potentials: a roadmap toward next-generation biomolecular simulations.** Gianni De Fabritiis. 2024. arXiv preprint (perspective).
- arXiv 2408.12625; https://arxiv.org/abs/2408.12625
- Claim: a perspective that discusses "key challenges that must be addressed" for machine learning potentials in biomolecular simulation; the abstract does not list them.
- How sure: checked (arXiv record).

## Not found

- **Independent long simulations of proteins with pretrained NNPs that fail** (unfolding, wrong secondary-structure balance, spurious proton transfer). I found only success reports by model authors and one benchmark suite that the models pass. I think this reflects cost: few groups can run the test.
- **Nucleic acids, lipids, sugars and cofactors.** No failure reports; only the SO3LR Tauri success claim.
- **Poor phase-space overlap in end-state corrections as a measured failure.** The Karwounopoulos papers report higher variance for ML/MM corrections and mostly consistent one- and two-directional switching; I found no paper centred on overlap failure for NNPs.
- **Alchemical scaling pushing NNPs into unphysical geometries.** Only method papers that work around it (Moore et al.; Picha et al.).
- **Time-step and constraint problems at simulation time.** Only the remark that earlier ligand NNPs needed time steps of 1 fs or less.
- **Covalent NNP/MM boundaries and link atoms.** Nothing found.

```json
[
  {
    "title": "Towards chemical accuracy for alchemical free energy calculations with hybrid physics-based machine learning / molecular mechanics potentials",
    "authors": ["Dominic A. Rufa", "Hannah E. Bruce Macdonald", "Josh Fass", "Marcus Wieder", "Patrick B. Grinaway", "Adrian E. Roitberg"],
    "year": 2020,
    "venue": "bioRxiv",
    "doi": "10.1101/2020.07.29.227959",
    "arxiv": null,
    "url": "https://www.biorxiv.org/content/10.1101/2020.07.29.227959v1",
    "kind": "preprint",
    "failure_modes": ["NNP/MM binding free energies"],
    "claim": "Correcting MM alchemical free energies to ANI-2x/MM gives a significant accuracy improvement for a Tyk2 ligand series.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "An evaluation of machine learning/molecular mechanics end-state corrections with mechanical embedding to calculate relative protein-ligand binding free energies",
    "authors": ["Johannes Karwounopoulos", "Mateusz Bieniek", "Zhiyi Wu", "Adam L. Baskerville", "Gerhard Koenig", "Benjamin P. Cossins"],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01427",
    "arxiv": "2410.16818",
    "url": "https://arxiv.org/abs/2410.16818",
    "kind": "journal",
    "failure_modes": ["no gain in binding free energies from ML/MM with mechanical embedding", "higher variance of ML/MM end-state corrections", "high cost"],
    "claim": "Across 108 relative binding free energies, ML/MM end-state corrections with mechanical embedding are not statistically better than a well-parameterized force field (errors 0.8-0.9 kcal/mol) and have higher variance than refitted torsions.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Insights and Challenges in Correcting Force Field Based Solvation Free Energies Using a Neural Network Potential",
    "authors": ["Johannes Karwounopoulos", "Zhiyi Wu", "Sara Tkaczyk", "Shuzhe Wang", "Adam Baskerville", "Kavindri Ranasinghe"],
    "year": 2024,
    "venue": "The Journal of Physical Chemistry B",
    "doi": "10.1021/acs.jpcb.4c01417",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpcb.4c01417",
    "kind": "journal",
    "failure_modes": ["no gain in hydration free energies from ANI-2x/MM corrections", "ANI-2x element coverage limits the test set"],
    "claim": "Correcting hydration free energies from MM to ANI-2x/MM did not change predictive performance for the 589 FreeSolv molecules ANI-2x can describe, with a slight improvement only for a subset where the force fields did poorly.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Enhancing Protein-Ligand Binding Affinity Predictions using Neural Network Potentials",
    "authors": ["Francesc Sabanes Zariquiey", "Raimondas Galvelis", "Emilio Gallicchio", "John D. Chodera", "Thomas E. Markland", "Gianni de Fabritiis"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2401.16062",
    "url": "https://arxiv.org/abs/2401.16062",
    "kind": "preprint",
    "failure_modes": ["NNP/MM binding free energies"],
    "claim": "Relative binding free energies with NNP/MM and the alchemical transfer method show significant enhancements over GAFF2.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "QuantumBind-RBFE: Accurate Relative Binding Free Energy Calculations Using Neural Network Potentials",
    "authors": ["Francesc Sabanés Zariquiey", "Stephen E. Farr", "Stefan Doerr", "Gianni De Fabritiis"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2501.01811",
    "url": "https://arxiv.org/abs/2501.01811",
    "kind": "preprint",
    "failure_modes": ["ANI-2x cannot treat charged ligands or many elements", "NNP/MM still slightly less accurate than OPLS4", "short time steps for earlier NNPs"],
    "claim": "A new ligand NNP improves relative binding free energies over GAFF2 and ANI-2x but is slightly less accurate than OPLS4.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Evaluating Electrostatic Embedding MLIP/MM for Relative Binding Free Energy Calculations",
    "authors": ["Stephen E. Farr", "Gianni De Fabritiis"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2608.13355",
    "url": "https://arxiv.org/abs/2608.13355",
    "kind": "preprint",
    "failure_modes": ["mechanical embedding uses static point charges for ligand-environment electrostatics", "electrostatic embedding helps on one target of five", "single-molecule benchmarks do not predict free-energy accuracy"],
    "claim": "Electrostatic embedding improved every metric for TYK2 but performed comparably to classical and mechanical-embedding baselines for four other targets, and single-molecule benchmarks did not predict the outcome.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Enhancing Electrostatic Embedding for ML/MM Free Energy Calculations",
    "authors": ["João Morado", "Kirill Zinovjev", "Lester O. Hedges", "Daniel J. Cole", "Julien Michel"],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-ktjh4",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2025-ktjh4",
    "kind": "preprint",
    "failure_modes": ["mechanical embedding relies on MM non-bonded terms", "electrostatic embedding needs an empirical adjustment to match experiment"],
    "claim": "Most ML/MM simulations use mechanical embedding; for hydration free energies, electrostatic embedding needs careful fitting and an empirical adjustment to agree with experiment.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Scalable Hybrid Deep Neural Networks/Polarizable Potentials Biomolecular Simulations including long-range effects",
    "authors": ["Théo Jaffrelot Inizan", "Thomas Plé", "Olivier Adjoua", "Pengyu Ren", "Hattice Gökcan", "Olexandr Isayev"],
    "year": 2023,
    "venue": "Chemical Science",
    "doi": "10.1039/D2SC04815A",
    "arxiv": "2207.14276",
    "url": "https://arxiv.org/abs/2207.14276",
    "kind": "journal",
    "failure_modes": ["ANI-2x lacks long-range interactions and needs a force field for solvent", "ANI-2x limitations for amine groups", "proton transfers in ANI-2x trajectories"],
    "claim": "A hybrid in which ANI-2x treats only solute-solute interactions and AMOEBA supplies solvent and long-range physics gives solvation and host-guest binding free energies within chemical accuracy; remaining errors are linked to ANI-2x limitations.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Architecture-Independent Absolute Solvation Free Energy Calculations with Neural Network Potentials",
    "authors": ["Anna Katharina Picha", "Sara Tkaczyk", "Thierry Langer", "Marcus Wieder", "Stefan Boresch"],
    "year": 2025,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.5c02980",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jpclett.5c02980",
    "kind": "journal",
    "failure_modes": ["NNPs have no separable interaction terms for alchemical decoupling"],
    "claim": "Absolute solvation free energies with an all-NNP description require switching off solute-solvent interactions through the neighbour list (from a search snippet).",
    "evidence": "mixed",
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
    "failure_modes": ["peptide folding needs system-specific training", "accuracy for larger biomolecules not demonstrated"],
    "claim": "MACE-OFF simulates peptide folding and a solvated small protein with accurate secondary structure, though peptide folding dynamics needed system-specific training (the caveat from the paper body).",
    "evidence": "counter-evidence",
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
    "failure_modes": ["protein folding stability", "solvent structure"],
    "claim": "UMA-Small, MACE-OFF and MACE-MP all pass the suite's protein folding-stability cases; solvent structure scores differ (from the paper body).",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "The Importance of Learning without Constraints: Reevaluating Benchmarks for Invariant and Equivariant Features of Machine Learning Potentials in Generating Free Energy Landscapes",
    "authors": ["Gustavo R. Pérez-Lemus", "Yinan Xu", "Yezhi Jin", "Pablo F. Zubieta Rico", "Juan J. de Pablo"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2408.16157",
    "url": "https://arxiv.org/abs/2408.16157",
    "kind": "preprint",
    "failure_modes": ["unstable MD and wrong free energy landscapes for peptide benchmarks", "training data generated with rigid constraints", "unsafe extrapolation"],
    "claim": "Stability and free-energy-landscape problems of MLIPs on classical benchmark systems are partly caused by training data generated with rigid constraints; unconstrained data and enhanced sampling fix much of it.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Transfer learning for chemically accurate interatomic neural network potentials",
    "authors": ["Viktor Zaverkin", "David Holzmüller", "Luca Bonfirraro", "Johannes Kästner"],
    "year": 2023,
    "venue": "Physical Chemistry Chemical Physics",
    "doi": "10.1039/D2CP05793J",
    "arxiv": "2212.03916",
    "url": "https://arxiv.org/abs/2212.03916",
    "kind": "journal",
    "failure_modes": ["unstable gas-phase MD of a ten-residue peptide"],
    "claim": "Models trained from scratch on ANI-1ccx data could not run stable gas-phase MD of deca-alanine beyond about 350 ps, while fine-tuned models could (from the paper body).",
    "evidence": "failure",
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
    "failure_modes": ["vibrational and conformational properties of biomolecules"],
    "claim": "General-purpose machine-learned force fields substantially improve over molecular mechanics for vibrational and conformational properties from small molecules to solvated proteins.",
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
    "failure_modes": ["sampling and inference speed insufficient for biomolecular processes"],
    "claim": "The models reproduce structure and dynamics of proteins, membranes, nucleic acids and glycoproteins, while sampling and inference speed for biomolecular processes remain open problems.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Can DFT-trained neural network potentials reproduce structure, solvation, and water-exchange properties in aqueous magnesium solutions?",
    "authors": ["Sebastian Falkner", "Pablo Montero de Hijes", "Christoph Dellago", "Nadine Schwierz"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2606.20105",
    "url": "https://arxiv.org/abs/2606.20105",
    "kind": "preprint",
    "failure_modes": ["ion solvation free energy underestimated by local NNPs", "missing long-range electrostatics"],
    "claim": "MACE models reproduce Mg2+ hydration structure, ion pairing, diffusion and water-exchange rates, but significantly underestimate the solvation free energy, a limitation of local architectures.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "OpenMM 8: Molecular Dynamics Simulation with Machine Learning Potentials",
    "authors": ["Peter Eastman", "Raimondas Galvelis", "Raúl P. Peláez", "Charlles R. A. Abreu", "Stephen E. Farr", "Emilio Gallicchio"],
    "year": 2023,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2310.03121",
    "url": "https://arxiv.org/abs/2310.03121",
    "kind": "preprint",
    "failure_modes": ["cost of NNP evaluation"],
    "claim": "Treating a 53-atom ligand with ANI-2x costs more than simulating a 134,046-atom system with a classical force field (from the paper body).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Transferable Implicit Solvent Machine Learning Potential for Drugs and Proteins Approaching Ab Initio Accuracy",
    "authors": ["Jan Eckwert", "Julija Zavadlav"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2607.10887",
    "url": "https://arxiv.org/abs/2607.10887",
    "kind": "preprint",
    "failure_modes": ["MLP inference orders of magnitude slower than force fields", "microsecond timescales out of reach"],
    "claim": "Inference time of machine-learned potentials is orders of magnitude slower than classical force fields, which hinders biomolecular applications needing microseconds; an implicit-water model is proposed.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Machine Learning Potentials: A Roadmap Toward Next-Generation Biomolecular Simulations",
    "authors": ["Gianni De Fabritiis"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2408.12625",
    "url": "https://arxiv.org/abs/2408.12625",
    "kind": "preprint",
    "failure_modes": ["open challenges for machine learning potentials in biomolecular simulation"],
    "claim": "A perspective on the key challenges that must be addressed before machine learning potentials can transform biomolecular simulation.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```
