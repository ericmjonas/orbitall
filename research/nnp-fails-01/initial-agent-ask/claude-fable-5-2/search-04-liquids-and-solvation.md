# Claude (claude-fable-5-2): search 4, Liquids, solutions and solvation

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for tests of NNPs on liquid densities, heats of vaporization, water structure and dynamics, electrolytes and ion solvation, constant-pressure stability, transport properties and solvation free energies. This area is well covered and the evidence is strong. Three independent 2025 studies of the pretrained organic NNPs (ANI-2x, MACE-OFF23, AIMNet2) in the condensed phase report specific failures, the mechanism (weak intermolecular forces hidden under strong intramolecular ones) was described in 2023, and several papers on universal materials models report systematic density errors for molecular liquids. Counter-evidence exists too: MACE-OFF-type models give good solvation free energies, and OMol25-trained models do much better on electrolytes than materials-trained ones. I found no independent liquid-property benchmark of the OMol25 models for ordinary organic liquids, and nothing on viscosity or dielectric constants.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## Pretrained organic NNPs in the condensed phase

**Transferable neural network potentials and condensed phase properties.** Anna Katharina Picha, Marcus Wieder, Stefan Boresch. 2025. Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.5c01355; ChemRxiv DOI 10.26434/chemrxiv-2025-wvgg0; https://doi.org/10.1021/acs.jcim.5c01355
- Claim: "the reference data on which most portable NNPs have been trained are single molecules", and condensed-phase properties "in most cases are outside the training domain". For density, heat of vaporization, heat capacity, compressibility, pair correlation functions and diffusion of six liquids, "each of the models has specific weaknesses, and seemingly small flaws lead to poor performance when applied to condensed phase simulations". A search snippet adds that ANI-2x water is over-structured and MACE-OFF23 gives densities above experiment.
- Tested: ANI-2x and MACE-OFF23 (small and medium) on water, methanol, acetone, benzene, n-hexane and N-methylacetamide, against experiment.
- Relation to us: liquid phase, common solvents and a peptide-bond model. Directly relevant.
- Fix: proposed only: include condensed-phase properties in training and validation, as force-field developers do.
- How sure: checked (Crossref records; abstract from the ChemRxiv record).

**Basic stability tests of machine learning potentials for molecular simulations in computational drug discovery.** Kavindri Ranasinghe, Adam L. Baskerville, Geoffrey P. F. Wood, Gerhard König. 2025. Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.5c01150; arXiv 2503.11537; https://arxiv.org/abs/2503.11537
- Claim: "The published ANI-2x and one of the in-house MACE models are not able to reproduce the structure of liquid water at ambient conditions, forming an amorphous solid phase instead. The ANI-1ccx model shows nonphysical additional energy minima in bond length and bond angle space, which caused a phase transition to an amorphous solid. Out of all 13 considered public and in-house models, only one in-house model ... shows better agreement with the experimental radial distribution function of water than the simple molecular mechanics TIP3P model." Also: the small MACE-OFF23 model "shows large deviations from the reference quantum-mechanical energy surface" in normal-mode scans, some reduced MACE models are unstable in gas-phase MD, and "all MACE models exhibit unfavorable behavior during steric clashes".
- Tested: ANI-2x, ANI-1ccx, MACE-OFF23, AIMNet2 and eight in-house ANI and MACE models trained on ANI-2x data; gas-phase scans and MD, liquid water.
- Relation to us: written for drug discovery; gas and liquid phase. One of the most relevant papers of the survey. Also belongs to area 10.
- Fix: none; a test protocol is proposed.
- How sure: checked (arXiv record with full abstract; Crossref record).

**Repeatability of relative free energy calculations in solution with ANI-2x and MACE-OFF23.** Sara Tkaczyk, Thierry Langer, Marcus Wieder, et al. 2026. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.5c01774; https://doi.org/10.1021/acs.jctc.5c01774
- Claim: free energies in water with ANI-2x are not repeatable because of "slow water dynamics and the overstabilization of artificial metastable states of the solute"; "our findings emphasize the importance of evaluating their performance in the condensed phase before employing them for free energy simulations".
- Relation to us: solution phase, drug-like tautomers. Listed in area 1 as well.
- How sure: checked (Crossref records).

**MACE-OFF: short-range transferable machine learning force fields for organic molecules.** Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. 2025. Journal of the American Chemical Society.
- DOI 10.1021/jacs.4c07099; arXiv 2312.15211; https://arxiv.org/abs/2312.15211
- Claim: counter-evidence. The model gives "reliable descriptions of molecular crystals and liquids, including quantum nuclear effects".
- How sure: checked (arXiv and Crossref records).

**A universal augmentation framework for long-range electrostatics in machine learning interatomic potentials.** Dongjin Kim, Xiaoyu Wang, Peichen Zhong, et al. 2025. arXiv preprint.
- arXiv 2507.14302; https://arxiv.org/abs/2507.14302
- Claim: MACELES-OFF, the same model with latent Ewald electrostatics, "is more accurate than its short-range counterpart (MACE-OFF) trained on the same dataset ... and has better descriptions of bulk liquids". So part of the liquid error of the short-range model comes from missing electrostatics.
- Relation to us: organic liquids and biomolecules.
- Fix: latent Ewald summation added to any short-range model.
- How sure: checked (arXiv record).

**SO3LR Tauri: generally applicable force fields for reactive (bio)molecular simulations covering the periodic table.** Adil Kabylda, Florian N. Brünig, Miguel Gallegos, et al. 2026. arXiv preprint.
- arXiv 2611.06237; https://arxiv.org/abs/2611.06237
- Claim: mixed. Simulations "recover experimental densities of water and organic solvents, the hydration structure of mono- and divalent ions", but the authors say plainly that "much work remains to be done: achieving predictive accuracy for static and dynamic liquid properties, reaction barriers, coverage of chemical and conformational space".
- How sure: checked (arXiv record).

## Why liquids are hard: intermolecular forces, sampling and training choices

**Machine learning force fields for molecular liquids: ethylene carbonate/ethyl methyl carbonate binary solvent.** Ioan-Bogdan Magdău, Daniel J. Arismendi-Arrieta, Holly E. Smith, et al. 2023. npj Computational Materials.
- DOI 10.1038/s41524-023-01100-w; https://doi.org/10.1038/s41524-023-01100-w
- Claim: the paper addresses "the challenge posed by the separation of scale between intra- and inter-molecular interactions, which is a general issue in all condensed phase molecular systems". From memory of the paper: models with low total force errors gave wrong densities and unstable liquid simulations until intermolecular errors were measured and trained on separately. A later preprint (Chalykh et al., below) describes the earlier local model, by a snippet, as showing "unphysical density dynamics" that needed iterative, manually curated training-set additions.
- Tested: Gaussian approximation potentials for the carbonate mixture against DFT and experiment.
- Relation to us: organic liquid mixture. The paper that first named the mechanism.
- Fix: separate intra- and intermolecular error metrics; training data that isolates intermolecular interactions.
- How sure: checked (Crossref record with abstract); the detail beyond the abstract is from memory and a snippet.

**Transferability of datasets between machine-learning interaction potentials.** Samuel P. Niblett, Panagiotis Kourtis, Ioan-Bogdan Magdău, et al. 2024. arXiv preprint.
- arXiv 2409.05590; https://arxiv.org/abs/2409.05590
- Claim: assessing models by "the properties of molecular dynamics trajectories ... is a more stringent test than comparing prediction errors for fixed datasets". "For simple neural-network architectures, further iterative training is required to capture thermodynamic and kinetic properties correctly, but MACE performs well with extremely limited datasets." "Trajectory failure modes are connected with chemical structure rather than being entirely system-specific."
- Relation to us: organic liquid mixture; general lesson about validation.
- How sure: checked (arXiv record).

**Training dataset matters for machine learning interatomic potentials: water simulation as an example.** Yifan Li, Bingjia Yang, Chunyi Zhang, et al. 2025. arXiv preprint.
- arXiv 2512.23939; https://arxiv.org/abs/2512.23939
- Claim: "insufficiently sampled datasets of MLIPs lead to wrong predictions of densities, melting temperatures, and nuclear quantum effects", while models "trained on comprehensive datasets with the same electronic structure method yield consistent property predictions agnostic of MLIP architecture".
- Relation to us: liquid water; the data, not the architecture, decides.
- How sure: checked (arXiv record).

**Training algorithm matters for the performance of neural network potential: a case study of Adam and the Kalman filter optimizers.** Yunqi Shao, Florian M. Dietrich, Carl Nettelblad, Chao Zhang. 2021. The Journal of Chemical Physics.
- DOI 10.1063/5.0070931; arXiv 2109.03769; https://arxiv.org/abs/2109.03769
- Claim: for liquid-water NNPs, "error metrics of the validation set do not always serve as a good indicator for the actual performance". By a snippet, only 2 of 10 models trained with Adam predicted a stable density.
- Relation to us: liquid water; system-specific models, general lesson.
- How sure: checked (arXiv record); the 2-of-10 figure is from a snippet.

**How reproducible are first-principles simulations of liquid water?** Niamh O'Neill, Benjamin X. Shi, William J. Baldwin, et al. 2026. arXiv preprint.
- arXiv 2605.28798; https://arxiv.org/abs/2605.28798
- Claim: published results for the same functional (revPBE-D3) vary "by over 20% in the diffusion coefficient and 10% in the density"; "most previous results overestimate the density and underestimate the diffusion coefficient ... due to basis set incompleteness and pseudopotential inconsistencies, coupled with limitations in statistical sampling".
- Relation to us: liquid water. Shows that the DFT labels behind water NNPs were themselves not converged; also relevant to area 12.
- Fix: carefully converged training data and long-range MLIPs give consensus across six codes.
- How sure: checked (arXiv record).

## Universal materials models and OMol25 models on molecular liquids and electrolytes

**Application of pretrained universal machine-learning interatomic potential for physicochemical simulation of liquid electrolytes in Li-ion batteries.** Suyeon Ju, Jinmu You, Gijin Kim, et al. 2025. Digital Discovery.
- DOI 10.1039/d5dd00025d; arXiv 2501.05211; https://arxiv.org/abs/2501.05211
- Claim: for 20 solvents, SevenNet-0 (trained mostly on inorganic data) gives reasonable solvation and transport, "however, systematic errors were identified, particularly in the predicted density of liquid electrolytes".
- Relation to us: organic carbonates, esters and ethers with lithium salts. A warning about materials-trained models for organic liquids.
- Fix: fine-tuning.
- How sure: checked (arXiv and Crossref records).

**A lightweight universal machine-learning interatomic potential via knowledge distillation for scalable atomistic simulations.** Sangmin Oh, Jinmu You, Jaesun Kim, et al. 2026. arXiv preprint.
- arXiv 2604.10887; https://arxiv.org/abs/2604.10887
- Claim relevant here (snippets): on the same 20 solvents, SevenNet-0 "tends to systematically overestimate the densities, yielding a MAPE of 9.5%", while SevenNet-Omni is better (about 6%) but under-estimates the densities of cyclic and linear carbonates because it predicts larger stresses.
- How sure: checked (arXiv record); the numbers are from snippets.

**Prediction and experimental verification of electrolyte solvation structure from an OMol25-trained interatomic potential.** Nitesh Kumar, Jianwei Lai, Casey S. Mezerkor, et al. 2026. arXiv preprint; I saw a supplement record that points to The Journal of Physical Chemistry Letters (DOI 10.1021/acs.jpclett.6c01037.s001), not the article record itself.
- arXiv 2603.20183; https://arxiv.org/abs/2603.20183
- Claim: counter-evidence for the OMol25 models, failure for materials models. UMA-OMol "predicts experimentally measured densities and X-ray structure factors in substantially better agreement compared to state-of-the-art models trained only on inorganic materials data".
- Tested: materials-trained MLIPs and UMA-OMol on sodium-ion battery electrolytes against experiment.
- Relation to us: organic solvents with ions.
- How sure: checked (arXiv record).

**A predictive machine learning force field framework for liquid electrolyte development (BAMBOO).** Sheng Gong, Yumin Zhang, Zhenliang Mu, et al. 2024 preprint; from memory, published in Nature Machine Intelligence in 2025.
- arXiv 2404.07181; https://arxiv.org/abs/2404.07181
- Claim: the framework needs "an ensemble knowledge distillation approach ... to reduce the fluctuation of observations from MD simulations" and "a density alignment algorithm to align BAMBOO with experimental measurements". That is, a DFT-trained model alone gave run-to-run scatter and off densities. A snippet attributes simulation collapse and unstable results to the randomness of training.
- Relation to us: organic liquid electrolytes.
- Fix: ensemble distillation and alignment to experimental densities.
- How sure: checked (arXiv record); the journal is from memory.

**Active learning and explicit electrostatics enable accurate modeling of electrolytes.** Olga Chalykh, Mikhail Polovinkin, Dmitry Korogod, et al. 2025. arXiv preprint.
- arXiv 2510.03479; https://arxiv.org/abs/2510.03479
- Claim: for pure carbonate solvents short-range models are as good as electrostatics-augmented ones, but "for LiPF6 solutions ... a notable improvement in accuracy is achieved only with environment-dependent charges, which also enhance stability in large-scale molecular dynamics simulations, unlike the fixed-charge model".
- Relation to us: organic solvents with dissolved ions; counter-evidence for neutral liquids, failure for ionic solutions.
- Fix: active learning plus environment-dependent charges.
- How sure: checked (arXiv record).

## Constant-pressure dynamics

**Melt-quench failures and practical solutions for universal machine-learning interatomic potentials in amorphous structure generation.** Shuwei Li, Yuqi An, Xingyu Guo, et al. 2026. arXiv preprint.
- arXiv 2606.16385; https://arxiv.org/abs/2606.16385
- Claim: for eight leading universal models, "all models yield unphysically expanded structures with densities of 1-4 g/cm3, far below the ab initio molecular dynamics (AIMD) reference value of 10.04 g/cm3". "Accurate energies and forces alone do not ensure stable NPT dynamics; correct energy-volume responses and pressure predictions are also essential." The failure "proves general" across 30 materials.
- Relation to us: an inorganic-materials paper. I include it because the mechanism is general and matters for any NPT simulation of liquids and crystals: the barostat follows the model's pressure, which is the least validated output.
- Fix: pressure-targeted fine-tuning, or a protocol that avoids hot NPT.
- How sure: checked (arXiv record).

## Solvation free energies

**Computing solvation free energies of small molecules with experimental accuracy.** J. Harry Moore, Daniel J. Cole, Gabor Csanyi. 2024 (latest version 2026). arXiv preprint; earlier versions were titled "Computing hydration free energies of small molecules with first principles accuracy".
- arXiv 2405.18171; https://arxiv.org/abs/2405.18171
- Claim: counter-evidence. MLPs "are not readily decomposed into physically motivated functional forms, which has thus far rendered them incompatible with standard alchemical free energy methods"; with an alchemically equipped pretrained model the authors "demonstrate sub-chemical accuracy for the solvation free energies of a wide range of organic molecules".
- Relation to us: solution phase, drug-like small molecules in water and organic solvents.
- Fix: an alchemical protocol built into the MLP.
- How sure: checked (arXiv record).

**Machine-learned potentials for solvation modeling.** Roopshree Banchode, Surajit Das, Shampa Raghunathan, Raghunathan Ramakrishnan. 2026. Journal of Physics: Condensed Matter (review).
- DOI 10.1088/1361-648X/ae2177; arXiv 2505.22402; https://arxiv.org/abs/2505.22402
- Claim: a review that ends with "open challenges and future directions toward transferable, robust, and physically grounded MLPs for solvation-aware atomistic modeling". Useful as an entry point; no specific failure in the abstract.
- How sure: checked (arXiv record).

## Not found

- **Independent liquid-property benchmarks of the OMol25 models** (UMA, eSEN, MACE-OMol) for water and ordinary organic liquids: densities, heats of vaporization, diffusion. I found only the electrolyte study above and the models' own papers.
- **Viscosity and dielectric constants** from general NNPs. Nothing found.
- **Spurious reactions between solvent molecules in long liquid simulations** with pretrained models. Not found as such; the stability papers above report amorphization and instability instead.
- **Thermodynamic-state transfer** (temperature, pressure, interfaces) for general organic NNPs. Only the water-dataset paper above.
- **Nuclear quantum effects as hidden error cancellation.** Mentioned in the water-dataset abstract; no dedicated paper found.
- **Errors from using a gas-phase NNP without any solvent model.** See the implicit-solvation paper in area 1 (Ni and Lee 2026); no error benchmark found.

```json
[
  {
    "title": "Transferable Neural Network Potentials and Condensed Phase Properties",
    "authors": ["Anna Katharina Picha", "Marcus Wieder", "Stefan Boresch"],
    "year": 2025,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.5c01355",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.5c01355",
    "kind": "journal",
    "failure_modes": ["condensed-phase properties outside the training domain", "wrong liquid densities and heats of vaporization", "over-structured water", "small flaws amplified in liquid simulations"],
    "claim": "For six pure liquids, ANI-2x and MACE-OFF23 each have specific weaknesses, and seemingly small flaws lead to poor performance in condensed-phase simulations.",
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
    "failure_modes": ["ANI-2x water becomes an amorphous solid", "ANI-1ccx has nonphysical extra minima in bond lengths and angles", "MACE-OFF23 small deviates in normal-mode scans", "bad behaviour in steric clashes", "unstable gas-phase MD for small MACE models"],
    "claim": "ANI-2x cannot reproduce liquid water and forms an amorphous solid, ANI-1ccx has nonphysical extra minima, and only one of 13 public and in-house models beats TIP3P for the water radial distribution function.",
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
    "failure_modes": ["slow water dynamics with ANI-2x", "artificial metastable solute states", "unrepeatable free energies in solution"],
    "claim": "Free energies in water are not repeatable with ANI-2x because of slow water dynamics and over-stabilized artificial metastable states, while MACE-OFF23(small) converges.",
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
    "failure_modes": ["liquid properties from a short-range gas-phase-trained model"],
    "claim": "MACE-OFF gives reliable descriptions of molecular crystals and liquids, including nuclear quantum effects.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "A universal augmentation framework for long-range electrostatics in machine learning interatomic potentials",
    "authors": ["Dongjin Kim", "Xiaoyu Wang", "Peichen Zhong", "Daniel S. King", "Theo Jaffrelot Inizan", "Bingqing Cheng"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2507.14302",
    "url": "https://arxiv.org/abs/2507.14302",
    "kind": "preprint",
    "failure_modes": ["short-range MACE-OFF less accurate for bulk liquids than the same model with electrostatics"],
    "claim": "MACELES-OFF, with latent Ewald electrostatics, is more accurate than short-range MACE-OFF trained on the same data and describes bulk liquids better.",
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
    "failure_modes": ["static and dynamic liquid properties not yet predictive"],
    "claim": "The models recover experimental densities of water and organic solvents and ion hydration structure, but predictive accuracy for static and dynamic liquid properties is named as work that remains.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Machine learning force fields for molecular liquids: Ethylene Carbonate/Ethyl Methyl Carbonate binary solvent",
    "authors": ["Ioan-Bogdan Magdău", "Daniel J. Arismendi-Arrieta", "Holly E. Smith", "Clare P. Grey", "Kersti Hermansson", "Gábor Csányi"],
    "year": 2023,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-023-01100-w",
    "arxiv": null,
    "url": "https://doi.org/10.1038/s41524-023-01100-w",
    "kind": "journal",
    "failure_modes": ["separation of scale between intra- and intermolecular interactions", "wrong density and unstable liquid from low-error models"],
    "claim": "Modelling a molecular liquid mixture requires addressing the separation of scale between intra- and intermolecular interactions, a general issue for all condensed-phase molecular systems.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Transferability of datasets between Machine-Learning Interaction Potentials",
    "authors": ["Samuel P. Niblett", "Panagiotis Kourtis", "Ioan-Bogdan Magdău", "Clare P. Grey", "Gábor Csányi"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2409.05590",
    "url": "https://arxiv.org/abs/2409.05590",
    "kind": "preprint",
    "failure_modes": ["trajectory properties more stringent than prediction errors", "simple networks need iterative training for thermodynamic and kinetic properties", "failure modes tied to chemical structure"],
    "claim": "Properties of MD trajectories are a more stringent test than prediction errors; simple neural-network models of an organic liquid need iterative training to get thermodynamic and kinetic properties right, while MACE does well with little data.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Training Dataset Matters for Machine Learning Interatomic Potentials: Water Simulation as an Example",
    "authors": ["Yifan Li", "Bingjia Yang", "Chunyi Zhang", "Axel Gomez", "Pinchen Xie", "Yixiao Chen"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2512.23939",
    "url": "https://arxiv.org/abs/2512.23939",
    "kind": "preprint",
    "failure_modes": ["insufficient sampling gives wrong densities, melting temperatures and nuclear quantum effects"],
    "claim": "Insufficiently sampled training sets give wrong densities, melting temperatures and nuclear quantum effects for water, whereas comprehensive sets give consistent results regardless of architecture.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Training Algorithm Matters for the Performance of Neural Network Potential: A Case Study of Adam and the Kalman Filter Optimizers",
    "authors": ["Yunqi Shao", "Florian M. Dietrich", "Carl Nettelblad", "Chao Zhang"],
    "year": 2021,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0070931",
    "arxiv": "2109.03769",
    "url": "https://arxiv.org/abs/2109.03769",
    "kind": "journal",
    "failure_modes": ["validation error does not indicate simulation performance", "unstable liquid density depending on optimizer"],
    "claim": "For liquid-water NNPs, validation-set error metrics do not always indicate actual performance, which depends on the training algorithm.",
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
    "failure_modes": ["unconverged DFT reference data for water", "literature spread of 10% in density and 20% in diffusion for one functional"],
    "claim": "Published simulations of revPBE-D3 water differ by over 20% in diffusion and 10% in density because of basis-set incompleteness, pseudopotential inconsistencies and limited sampling; converged data and long-range MLIPs give consensus across six codes.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Application of pretrained universal machine-learning interatomic potential for physicochemical simulation of liquid electrolytes in Li-ion batteries",
    "authors": ["Suyeon Ju", "Jinmu You", "Gijin Kim", "Yutack Park", "Hyungmin An", "Seungwu Han"],
    "year": 2025,
    "venue": "Digital Discovery",
    "doi": "10.1039/d5dd00025d",
    "arxiv": "2501.05211",
    "url": "https://arxiv.org/abs/2501.05211",
    "kind": "journal",
    "failure_modes": ["systematic density errors of a materials-trained universal model for organic liquids"],
    "claim": "SevenNet-0 predicts liquid-electrolyte properties reasonably but with systematic errors, particularly in density, which fine-tuning corrects.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "A Lightweight Universal Machine-Learning Interatomic Potential via Knowledge Distillation for Scalable Atomistic Simulations",
    "authors": ["Sangmin Oh", "Jinmu You", "Jaesun Kim", "Jiho Lee", "Hyungmin An", "Seungwu Han"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2604.10887",
    "url": "https://arxiv.org/abs/2604.10887",
    "kind": "preprint",
    "failure_modes": ["solvent densities over-estimated by 9.5% by SevenNet-0", "carbonate densities under-estimated by SevenNet-Omni"],
    "claim": "On 20 organic solvents SevenNet-0 systematically over-estimates densities (9.5% error) and SevenNet-Omni under-estimates those of carbonates (from the paper body).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Prediction and Experimental Verification of Electrolyte Solvation Structure from an OMol25-Trained Interatomic Potential",
    "authors": ["Nitesh Kumar", "Jianwei Lai", "Casey S. Mezerkor", "Jiaqi Wang", "Kamila M. Wiaderek", "J. David Bazak"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.20183",
    "url": "https://arxiv.org/abs/2603.20183",
    "kind": "preprint",
    "failure_modes": ["materials-trained models worse on electrolyte densities and structure factors"],
    "claim": "UMA-OMol predicts measured densities and X-ray structure factors of sodium-ion electrolytes substantially better than models trained only on inorganic materials data.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "A predictive machine learning force field framework for liquid electrolyte development",
    "authors": ["Sheng Gong", "Yumin Zhang", "Zhenliang Mu", "Zhichen Pu", "Hongyi Wang", "Zhiao Yu"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2404.07181",
    "url": "https://arxiv.org/abs/2404.07181",
    "kind": "preprint",
    "failure_modes": ["run-to-run fluctuation of MD observables between trained models", "DFT-trained model density needs alignment to experiment"],
    "claim": "A DFT-trained force field for liquid electrolytes needs ensemble distillation to reduce fluctuation of MD observables and a density-alignment step to match experiment.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Active learning and explicit electrostatics enable accurate modeling of electrolytes",
    "authors": ["Olga Chalykh", "Mikhail Polovinkin", "Dmitry Korogod", "Nikita Rybin", "Alexander Shapeev"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2510.03479",
    "url": "https://arxiv.org/abs/2510.03479",
    "kind": "preprint",
    "failure_modes": ["short-range and fixed-charge models inadequate for salt solutions", "fixed-charge model unstable in large-scale MD"],
    "claim": "Short-range models suffice for neutral carbonate solvents, but salt solutions need environment-dependent charges for accuracy and for stable large-scale MD.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Melt-Quench Failures and Practical Solutions for Universal Machine-Learning Interatomic Potentials in Amorphous Structure Generation",
    "authors": ["Shuwei Li", "Yuqi An", "Xingyu Guo", "Wenqiang Yang", "Zhenbin Wang"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2606.16385",
    "url": "https://arxiv.org/abs/2606.16385",
    "kind": "preprint",
    "failure_modes": ["unphysical volume expansion in NPT", "accurate energies and forces do not ensure stable NPT dynamics", "poor pressure predictions"],
    "claim": "All eight tested universal models give unphysically expanded structures in constant-pressure melt-quench runs; accurate energies and forces alone do not ensure stable NPT dynamics.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Computing solvation free energies of small molecules with experimental accuracy",
    "authors": ["J. Harry Moore", "Daniel J. Cole", "Gabor Csanyi"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2405.18171",
    "url": "https://arxiv.org/abs/2405.18171",
    "kind": "preprint",
    "failure_modes": ["MLPs incompatible with standard alchemical methods", "solvation free energies"],
    "claim": "With an alchemically equipped pretrained MLP, solvation free energies of a wide range of organic molecules reach sub-chemical accuracy.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Machine-Learned Potentials for Solvation Modeling",
    "authors": ["Roopshree Banchode", "Surajit Das", "Shampa Raghunathan", "Raghunathan Ramakrishnan"],
    "year": 2026,
    "venue": "Journal of Physics: Condensed Matter",
    "doi": "10.1088/1361-648X/ae2177",
    "arxiv": "2505.22402",
    "url": "https://arxiv.org/abs/2505.22402",
    "kind": "journal",
    "failure_modes": ["open challenges in transferable solvation modelling"],
    "claim": "A review of machine-learned potentials for solvation that closes with open challenges toward transferable, robust and physically grounded models.",
    "evidence": "mixed",
    "citation_checked": true
  }
]
```
