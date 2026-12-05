# Claude (claude-fable-5-2): search 2, Conformers, torsions and strain energies of drug-like molecules

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for benchmarks of NNPs on conformer ranking, torsion scans, strained conformers, ligand strain, macrocycles and peptides, and for reports of size-dependent error, bad local geometries, problem functional groups and spurious minima. The literature is good on conformer and torsion benchmarks for the ANI models (2020 to 2022) and has several 2025 benchmarks that include MACE-OFF, AIMNet2 and the OMol25 models. The overall picture is mixed and improving: older models (ANI-2x above all) show clear weaknesses for high-energy conformers and torsion barriers, while the newest models do well on the same sets. I found no size-stratified study, nothing on specific functional groups, and nothing on local geometry errors.

"Checked" means I read the arXiv record or the Crossref or publisher record of the paper in this session. Numbers marked "snippet" come from a search-engine extract of the full text or of a later paper's comparison table, not from the abstract.

## Conformer ranking and high-energy conformers

**Discriminating high from low energy conformers of druglike molecules: an assessment of machine learning potentials and quantum chemical methods.** Linghan Kong, Richard A. Bryce. 2025. ChemPhysChem.
- DOI 10.1002/cphc.202400992; https://doi.org/10.1002/cphc.202400992
- Claim: GFN2-xTB, ANI-2x and MACE-OFF23(L) "perform well in identifying low energy conformer geometries, with sensitivities of 95 %, 89 % and 95 % respectively, but display a reduced ability to exclude high energy conformers, with respective specificities of 80 %, 61 % and 63 %". GFN2-xTB "exhibited the best overall performance". "Enrichment of high energy conformers in the training of machine learning potentials could improve their performance."
- Tested: ANI-2x, MACE-OFF23(L) (and, by a snippet, ANI-1ccx) and semiempirical methods on 140 solution conformers of 20 drug-like molecules against DLPNO-CCSD(T)/CBS.
- Relation to us: drug-like molecules; conformers taken from solution and bound states, energies in the gas phase. Directly relevant to strain filters in docking and de novo design.
- Fix: suggested only (more high-energy conformers in training).
- How sure: checked (Crossref record with abstract).

**Wiggle150: benchmarking density functionals and neural network potentials on highly strained conformers.** Joseph Gair, Corin Wagen, Rebecca Brew, et al. (author order as in the ChemRxiv record). 2025. ChemRxiv preprint; I believe it was later published in the Journal of Chemical Theory and Computation, but did not see that record.
- DOI 10.26434/chemrxiv-2025-4mbsk; https://chemrxiv.org/engage/chemrxiv/article-details/67f5035c6dde43c908ee4655
- Claim: "most available benchmark sets focus on equilibrium geometries"; the 150 strained conformers of adenosine, benzylpenicillin and efavirenz show much larger deviations than other conformer benchmarks. By a snippet of the abstract, AIMNet2 is "particularly robust among the NNPs surveyed". Later papers' comparison tables (snippets) give mean absolute errors of 3.05 to 4.41 kcal/mol for ANI-2x and 2.39 kcal/mol for AIMNet2, against about 0.8 to 0.9 kcal/mol for OMol25-trained models (OrbMol, MACE-OMol, UMA-m).
- Tested: DFT, composite, semiempirical methods, NNPs and force fields against DLPNO-CCSD(T)/CBS.
- Relation to us: gas phase, drug-like molecules far from equilibrium, as met in MD and reaction-path searches.
- Fix: none; later models trained on OMol25 largely close the gap, which is counter-evidence for the newest generation.
- How sure: checked (Crossref ChemRxiv record with abstract, truncated); the per-model numbers are from snippets of other papers and differ between sources.

**Assessing conformer energies using electronic structure and machine learning methods.** Dakota Folmsbee, Geoffrey Hutchison. 2021. International Journal of Quantum Chemistry.
- DOI 10.1002/qua.26381; ChemRxiv DOI 10.26434/chemrxiv.11920914.v1; https://doi.org/10.1002/qua.26381
- Claim: on about 700 molecules with up to 10 minima each and DLPNO-CCSD(T) reference energies, the paper recommends GFN2, B97-3c and RI-MP2 and says "the ANI family of ML methods shows promise, particularly the ANI-1ccx variant". From memory, the ANI-1x and ANI-2x correlations with the reference were clearly below those of GFN2-xTB and small-basis DFT; the abstract does not give those numbers.
- Tested: force fields, semiempirical, DFT, ab initio and ML methods (ANI-1x, ANI-2x, ANI-1ccx and others).
- Relation to us: gas phase, drug-like and organic molecules. The standard early conformer benchmark ("Hutchison conformers") that later model papers report against.
- How sure: checked (Crossref records, journal and preprint).

**The Open Molecules 2025 (OMol25) dataset, evaluations, and models.** Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. 2025. arXiv preprint.
- arXiv 2505.08762; https://arxiv.org/abs/2505.08762
- Claim relevant here: counter-evidence. By a search snippet of the full text, the OMol25 baseline models reach errors at or below 1 kcal/mol on Wiggle150, a level reached in the original benchmark only by ωB97M-V and two double hybrids. The paper's evaluations also include conformer and ligand-strain tasks; I did not see those numbers.
- How sure: checked (arXiv record) for the citation; the claim is from a snippet.

**Cross learning between electronic structure theories for unifying molecular, surface, and inorganic crystal foundation force fields.** Ilyes Batatia, Chen Lin, Joseph Hart, et al. 2025. arXiv preprint.
- arXiv 2510.25380; https://arxiv.org/abs/2510.25380
- Claim relevant here: by a search snippet of its Wiggle150 table, an OMol-trained MACE model reaches 0.83 kcal/mol and UMA-m 0.93 kcal/mol, "while models trained on OMat data show errors of roughly 5 to 26 kcal/mol". That is, materials-trained universal models fail badly on strained organic conformers even with a dispersion correction.
- Relation to us: a warning against using materials foundation models (MACE-MP, OMat-trained models) for organic conformers.
- Fix: multi-head cross-domain training.
- How sure: checked (arXiv record) for the citation; the numbers are from a snippet.

**MLIPAudit: a benchmarking tool for machine learned interatomic potentials.** Leon Wehrhan, Lucien Walewski, Marie Bluntzer, et al. 2025. arXiv preprint.
- arXiv 2511.20487; https://arxiv.org/abs/2511.20487
- Claim relevant here: by a search snippet of its results tables, UMA-Small ranks first on the dihedral-scan benchmark (score 0.71), MACE-OFF second (0.66) and MACE-MP far behind (0.40), and MACE-OFF scored 0.00 on a three-case conformer-selection test.
- How sure: checked (arXiv record) for the citation; the scores are from a snippet.

## Torsion profiles

**Benchmarking force field and the ANI neural network potentials for the torsional potential energy surface of biaryl drug fragments.** Shae-Lynn J. Lahey, Tu Nguyen Thien Phuc, Christopher N. Rowley. 2020. Journal of Chemical Information and Modeling.
- DOI 10.1021/acs.jcim.0c00904; https://doi.org/10.1021/acs.jcim.0c00904
- Claim: counter-evidence. For 88 biaryl drug fragments against CCSD(T)-level references, the NNPs were "systematically more accurate and more reliable than any of the force fields" (snippet of the abstract). Barrier-height errors by snippet: ANI-1ccx 0.8, ANI-2x 1.0, CGenFF and OpenFF about 1.3, GAFF 2.6 and OPLS 3.6 kcal/mol.
- Tested: GAFF, OpenFF, CGenFF, OPLS, ANI-2x, ANI-1ccx.
- Relation to us: gas phase; biaryl torsions are central to drug conformations.
- How sure: checked (Crossref record with the first part of the abstract); the numbers are from a snippet.

**OrbNet Denali: a machine learning potential for biological and organic chemistry with semi-empirical cost and DFT accuracy.** Anders S. Christensen, Sai Krishna Sirumalla, Zhuoran Qiao, et al. 2021. The Journal of Chemical Physics.
- DOI 10.1063/5.0061990; arXiv 2107.00299; https://arxiv.org/abs/2107.00299
- Claim relevant here: by a search snippet of the full text, on TorsionNet500 ANI-2x, "while having better accuracy at finding the low-energy minima correctly, comes out with a larger MAE and RMSE than GFN0-xTB and GFN1-xTB, due to underestimation of the rotational barriers" (about 1.4 and 2.0 kcal/mol).
- Tested: OrbNet Denali, ANI-2x, TorsionNet, GFN methods against ωB97X-D3/def2-TZVP.
- Relation to us: gas phase, drug-like fragments.
- Fix: OrbNet Denali itself (a model with quantum-mechanical features, 0.12 kcal/mol on the same set).
- How sure: checked (arXiv record); the ANI-2x statement is from a snippet.

**AceFF: a state-of-the-art machine learning potential for small molecules.** Stephen E. Farr, Stefan Doerr, Antonio Mirarchi, et al. 2026. arXiv preprint.
- arXiv 2601.00581; https://arxiv.org/abs/2601.00581
- Claim relevant here: "generalizability across diverse chemical spaces remains difficult". By snippets of the full text, on torsion scans MACE-OFF23, AceFF-2-OMol, AIMNet2 and AceFF-1.0 "perform similarly, until ANI-2x, which is significantly worse", GFN2-xTB is poor, and ANI-2x was limiting because it supports few elements and only neutral molecules.
- Relation to us: gas phase, drug-like molecules, including charged ones.
- Fix: a new model trained for the medicinal-chemistry elements and charged states.
- How sure: checked (arXiv record); the comparison is from snippets.

**An efficient approach to large-scale ab initio conformational energy profiles of small molecules.** Yanxing Wang, Brandon Duane Walker, Chengwen Liu, Pengyu Ren. 2022. Molecules.
- DOI 10.3390/molecules27238567; https://doi.org/10.3390/molecules27238567
- Claim: for conformational scans in force-field development, the authors end up recommending semiempirical geometries with DFT single points, not ANI-2x. By a snippet of the full text, ANI-2x could not handle fragments containing P, Br or I, and "ANI often fails the optimization due to convergence issues".
- Tested: AMOEBA, GFN2-xTB, ANI-2x against ωB97X-D constrained scans.
- Relation to us: gas phase, drug-like fragments.
- How sure: checked (Crossref record with abstract); the ANI failure statements are from a snippet.

**MACE-OFF: short-range transferable machine learning force fields for organic molecules.** Dávid Péter Kovács, J. Harry Moore, Nicholas J. Browning, et al. 2025. Journal of the American Chemical Society.
- DOI 10.1021/jacs.4c07099; arXiv 2312.15211; https://arxiv.org/abs/2312.15211
- Claim: counter-evidence. "It produces accurate, easy-to-converge dihedral torsion scans of unseen molecules."
- How sure: checked (arXiv and Crossref records).

**Egret-1: pretrained neural network potentials for efficient and accurate bioorganic simulation.** Elias L. Mann, Corin C. Wagen, Jonathon E. Vandezande, et al. 2025. arXiv preprint (Rowan).
- arXiv 2504.20955; https://arxiv.org/abs/2504.20955
- Claim: mostly counter-evidence. "Existing NNPs still suffer from limited accuracy relative to state-of-the-art quantum-chemical methods", while Egret-1 "equal[s] or exceed[s] the accuracy of routinely employed quantum-chemical methods on a variety of standard tasks, including torsional scans, conformer ranking, and geometry optimization". The authors "also highlight important lacunae for future NNP research"; the abstract does not say which.
- Relation to us: gas phase; main-group, organic and biomolecular chemistry.
- How sure: checked (arXiv record).

## Ligand strain

**Strain problems got you in a twist? Try StrainRelief: a quantum-accurate tool for ligand strain calculations.** Ewan R. S. Wallace, Nathan C. Frey, Joshua A. Rackers. 2025. arXiv preprint.
- arXiv 2503.13352; https://arxiv.org/abs/2503.13352
- Claim: a MACE model estimates "ligand strain of neutral molecules" and "strain energy differences relative to DFT to within 1.4 kcal/mol, more accurately than alternative NNPs". By snippets of the full text, the model still "tends to perform poorly in certain cases, with predictions deviating by as much as 10 or 20 kcal/mol", and two commonly used strain tools agree with each other only to a Spearman correlation of 0.51.
- Tested (by a snippet): MACE, ANI and NequIP-type models against DFT on bound and global-minimum conformers.
- Relation to us: drug-like ligands in bound conformations; neutral molecules only, which leaves out charged ligands.
- Fix: a MACE model trained on a large DFT set; the outliers remain.
- How sure: checked (arXiv record); the outlier and correlation figures are from snippets.

## Spurious and missing stationary points

**Global properties of the energy landscape: a testing and training arena for machine learned potentials.** Vlad Cărare, Fabian L. Thiemann, Joe Morrow, et al. 2025. arXiv preprint.
- arXiv 2508.16425; https://arxiv.org/abs/2508.16425
- Claim: "all the models considered miss over half of the DFT transition states and generate stable unphysical structures throughout the potential energy surface." After augmenting the training data with pathway configurations, "these models still produce many spurious stable structures, indicating that current MLIP architectures face underlying challenges in capturing the topology of molecular potential energy surfaces."
- Tested: several state-of-the-art architectures trained per molecule, on Landscape17: complete kinetic transition networks (minima, transition states, paths, Hessian spectra) for the MD17 molecules at hybrid DFT level.
- Relation to us: gas phase, small organic molecules. This confirms the "ghost minima" failure my brainstorm only suspected, although for system-specific models and not for the general pretrained ones. Also relevant to areas 7 and 9.
- Fix: data augmentation with pathway configurations helps but does not remove the spurious minima.
- How sure: checked (arXiv record).

## Not found

- **Error as a function of molecular size.** No study that bins conformer or torsion errors by atom count for general NNPs. The MACE-OFF paper itself (snippet) says accuracy "has not yet been demonstrated for larger biomolecules".
- **Macrocycles and peptides.** Only datasets (CREMP, MPCONF196, PEPCONF) and one ChemRxiv preprint that applies a NequIP-like model to macrocycle conformational analysis ("Conformational analysis of macrocyclic compounds using a machine-learned interatomic potential", seen only as a search result). No failure report.
- **Local geometry errors** (nitrogen pyramidalization, amide planarity, ring puckers). Nothing found.
- **Problem functional groups** (sulfonamides, phosphates, boronic acids, hypervalent sulfur and phosphorus). Nothing specific found beyond the element limits of ANI-2x.
- **Spurious minima in conformer searches of drug-like molecules with pretrained models.** Not found; Landscape17 shows it for small molecules and system-specific models.
- **Solution versus gas-phase conformer preferences.** No benchmark of the error made by using a gas-phase NNP for solution conformers; the implicit-solvation paper in area 1 (Ni and Lee 2026) addresses the gap.
- **Conformational free energies and entropies.** Nothing found.

```json
[
  {
    "title": "Discriminating High from Low Energy Conformers of Druglike Molecules: An Assessment of Machine Learning Potentials and Quantum Chemical Methods",
    "authors": ["Linghan Kong", "Richard A. Bryce"],
    "year": 2025,
    "venue": "ChemPhysChem",
    "doi": "10.1002/cphc.202400992",
    "arxiv": null,
    "url": "https://doi.org/10.1002/cphc.202400992",
    "kind": "journal",
    "failure_modes": ["poor exclusion of high-energy conformers", "semiempirical method beats NNPs as a conformer filter"],
    "claim": "ANI-2x and MACE-OFF23(L) identify low-energy conformers well (sensitivity 89% and 95%) but exclude high-energy conformers poorly (specificity 61% and 63%, against 80% for GFN2-xTB).",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Wiggle150: Benchmarking Density Functionals And Neural Network Potentials On Highly Strained Conformers",
    "authors": ["Joseph Gair", "Corin Wagen", "Rebecca Brew", "Ian Nelson", "Meruyert Binayeva", "Amlan Nayak"],
    "year": 2025,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2025-4mbsk",
    "arxiv": null,
    "url": "https://chemrxiv.org/engage/chemrxiv/article-details/67f5035c6dde43c908ee4655",
    "kind": "preprint",
    "failure_modes": ["large errors on highly strained conformers for older NNPs", "benchmarks focus on equilibrium geometries"],
    "claim": "On 150 highly strained conformers of three drug-like molecules, NNP accuracy varies widely; AIMNet2 is the most robust of the NNPs surveyed and ANI-2x errs by several kcal/mol.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Assessing conformer energies using electronic structure and machine learning methods",
    "authors": ["Dakota Folmsbee", "Geoffrey Hutchison"],
    "year": 2021,
    "venue": "International Journal of Quantum Chemistry",
    "doi": "10.1002/qua.26381",
    "arxiv": null,
    "url": "https://doi.org/10.1002/qua.26381",
    "kind": "journal",
    "failure_modes": ["conformer ranking by ANI models weaker than semiempirical and small-basis DFT"],
    "claim": "On about 700 molecules against DLPNO-CCSD(T), GFN2, B97-3c and RI-MP2 are recommended for conformer energies, while the ANI family shows promise, particularly ANI-1ccx.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "The Open Molecules 2025 (OMol25) Dataset, Evaluations, and Models",
    "authors": ["Daniel S. Levine", "Muhammed Shuaibi", "Evan Walter Clark Spotte-Smith", "Michael G. Taylor", "Muhammad R. Hasyim", "Kyle Michel"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2505.08762",
    "url": "https://arxiv.org/abs/2505.08762",
    "kind": "preprint",
    "failure_modes": ["strained conformers"],
    "claim": "OMol25 baseline models reach about 1 kcal/mol or better on the Wiggle150 strained-conformer benchmark (from the paper body).",
    "evidence": "counter-evidence",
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
    "failure_modes": ["materials-trained universal models fail on strained organic conformers"],
    "claim": "On Wiggle150, OMol-trained models reach under 1 kcal/mol while models trained on materials data err by roughly 5 to 26 kcal/mol (from the paper body).",
    "evidence": "mixed",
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
    "failure_modes": ["conformer selection failure for MACE-OFF", "materials model poor on dihedral scans"],
    "claim": "In the suite's small-molecule tasks, UMA-Small leads on dihedral scans, MACE-MP is far behind, and MACE-OFF scores zero on a conformer-selection test (from the paper body).",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Benchmarking Force Field and the ANI Neural Network Potentials for the Torsional Potential Energy Surface of Biaryl Drug Fragments",
    "authors": ["Shae-Lynn J. Lahey", "Tu Nguyen Thien Phuc", "Christopher N. Rowley"],
    "year": 2020,
    "venue": "Journal of Chemical Information and Modeling",
    "doi": "10.1021/acs.jcim.0c00904",
    "arxiv": null,
    "url": "https://doi.org/10.1021/acs.jcim.0c00904",
    "kind": "journal",
    "failure_modes": ["biaryl torsion barriers"],
    "claim": "For 88 biaryl drug fragments, ANI-1ccx and ANI-2x are systematically more accurate than GAFF, OpenFF, CGenFF and OPLS, with barrier errors near 1 kcal/mol.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "OrbNet Denali: A machine learning potential for biological and organic chemistry with semi-empirical cost and DFT accuracy",
    "authors": ["Anders S. Christensen", "Sai Krishna Sirumalla", "Zhuoran Qiao", "Michael B. O'Connor", "Daniel G. A. Smith", "Feizhi Ding"],
    "year": 2021,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/5.0061990",
    "arxiv": "2107.00299",
    "url": "https://arxiv.org/abs/2107.00299",
    "kind": "journal",
    "failure_modes": ["ANI-2x underestimates rotational barriers"],
    "claim": "On TorsionNet500, ANI-2x has larger errors than GFN0-xTB and GFN1-xTB because it underestimates rotational barriers (from the paper body).",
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
    "failure_modes": ["ANI-2x significantly worse on torsion scans", "ANI-2x limited elements and neutral only", "generalization across chemical space remains difficult"],
    "claim": "Generalizability across diverse chemical space remains difficult; on torsion scans ANI-2x is significantly worse than MACE-OFF23, AIMNet2 and AceFF (comparison from the paper body).",
    "evidence": "mixed",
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
    "failure_modes": ["ANI-2x cannot treat P, Br, I", "ANI optimizations often fail to converge"],
    "claim": "For conformational energy scans, semiempirical geometries with DFT single points are recommended; ANI-2x could not treat fragments with P, Br or I and often failed to converge optimizations (the latter from the paper body).",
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
    "failure_modes": ["torsion scans"],
    "claim": "MACE-OFF produces accurate, easy-to-converge dihedral torsion scans of unseen molecules.",
    "evidence": "counter-evidence",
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
    "failure_modes": ["existing NNPs less accurate than state-of-the-art quantum chemistry", "open lacunae for NNP research"],
    "claim": "Egret-1 equals or exceeds routinely used quantum-chemical methods on torsional scans, conformer ranking and geometry optimization, while existing NNPs still had limited accuracy; the paper also lists open gaps.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Strain Problems got you in a Twist? Try StrainRelief: A Quantum-Accurate Tool for Ligand Strain Calculations",
    "authors": ["Ewan R. S. Wallace", "Nathan C. Frey", "Joshua A. Rackers"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2503.13352",
    "url": "https://arxiv.org/abs/2503.13352",
    "kind": "preprint",
    "failure_modes": ["ligand strain outliers of 10-20 kcal/mol", "neutral molecules only", "alternative NNPs less accurate for strain"],
    "claim": "A MACE model estimates ligand strain of neutral molecules to within 1.4 kcal/mol of DFT, more accurately than alternative NNPs, with occasional outliers of 10 to 20 kcal/mol (outliers from the paper body).",
    "evidence": "mixed",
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
    "failure_modes": ["spurious stable structures (ghost minima)", "over half of DFT transition states missed", "wrong landscape topology"],
    "claim": "All tested MLIPs miss over half of the DFT transition states of the MD17 molecules and generate stable unphysical structures throughout the surface, even after data augmentation.",
    "evidence": "failure",
    "citation_checked": true
  }
]
```
