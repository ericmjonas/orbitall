# Claude (claude-fable-5-2): search 6, Long-range interactions and locality

*Claude (claude-fable-5-2)'s literature search for one area of [its brainstorm](brainstorm.md) (step 2 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

I searched for demonstrations that short-range or message-passing NNPs fail where long-range electrostatics, dispersion, polarization or non-local charge transfer matter, for distance-scaling and size-scaling tests of the foundation models, and for counter-evidence that short-range models are good enough. This is one of the best-documented areas. The failure was shown on designed examples in 2019 to 2022, and since 2024 a stream of papers shows it for interfaces, ions, large molecules and the OMol25 models. Almost every paper proposes a fix, so claims of failure come mostly from groups with a long-range model to promote; the few independent results are mixed. The counter-evidence is real: one independent benchmark of 15 pretrained models finds no accuracy benefit from explicit Coulomb terms, and neutral bulk liquids are often fine.

"Checked" means I read the arXiv record or the Crossref or publisher record in this session. "Snippet" marks statements taken from a search-engine extract of a paper's full text.

## The founding demonstrations

**Incorporating long-range physics in atomic-scale machine learning.** Andrea Grisafi, Michele Ceriotti. 2019. The Journal of Chemical Physics.
- DOI 10.1063/1.5128375; https://doi.org/10.1063/1.5128375
- Claim: models built on a locality ansatz "cannot capture nonlocal, nonadditive effects such as those arising due to long-range electrostatics or quantum interference". Demonstrated on point charges, "the unrelaxed binding curves of charged organic molecular dimers", and the dielectric response of liquid water.
- Relation to us: gas-phase charged organic dimers and liquid water.
- Fix: long-distance equivariant (LODE) representations.
- How sure: checked (Crossref record with abstract).

**A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer.** Tsz Wai Ko, Jonas A. Finkler, Stefan Goedecker, Jörg Behler. 2021. Nature Communications.
- DOI 10.1038/s41467-020-20427-2; arXiv 2009.06484; https://arxiv.org/abs/2009.06484
- Claim: local methods are "unable to take global changes in the electronic structure into account, which result from long-range charge transfer or different charge states"; several typical systems are "incorrectly described by current methods". See area 1.
- How sure: checked (arXiv record).

**Self-consistent determination of long-range electrostatics in neural network potentials.** Ang Gao, Richard C. Remsing. 2022. Nature Communications.
- DOI 10.1038/s41467-022-29243-2; arXiv 2109.13074; https://arxiv.org/abs/2109.13074
- Claim: because of the locality assumption, "the resulting neural network models cannot describe long-range interactions that play critical roles in dielectric screening and chemical reactivity".
- Tested: liquid water: dielectric properties, long-range polarization correlations, response to applied fields.
- Relation to us: liquid water and anything that depends on its dielectric response (ion solvation, interfaces).
- Fix: a self-consistent field neural network that separates short- and long-range parts.
- How sure: checked (arXiv record).

**Latent Ewald summation for machine learning of long-range interactions.** Bingqing Cheng. 2024. arXiv preprint (I believe published in npj Computational Materials in 2025; record not seen).
- arXiv 2408.15165; https://arxiv.org/abs/2408.15165
- Claim: "in systems including charged and polar molecular dimers, bulk water, and water-vapor interface, standard short-ranged MLIPs can lead to unphysical predictions even when employing message passing."
- Relation to us: gas-phase dimers, liquid water, interfaces. Important because it says message passing does not cure the problem.
- Fix: latent Ewald summation, at about twice the cost.
- How sure: checked (arXiv record).

## Foundation models and large systems

**Scalable machine learning force fields for macromolecular systems through long-range aware message passing.** Chu Wang, Lin Huang, Xinran Wei, et al. 2026. arXiv preprint.
- arXiv 2601.03774; https://arxiv.org/abs/2601.03774
- Claim: the reliance on fixed-cutoff architectures "limits their applicability to macromolecular systems where long-range interactions dominate. We demonstrate that this locality constraint causes force prediction errors to scale monotonically with system size, revealing a critical architectural bottleneck."
- Tested: local models and a long-range transformer on MolLR25, a DFT benchmark of molecules up to 1200 atoms.
- Relation to us: large organic and biological molecules. This is the size-scaling evidence I could not find in area 2.
- Fix: long-range attention blocks (E2Former-LSR).
- How sure: checked (arXiv record).

**A recipe for scalable attention-based MLIPs: unlocking long-range accuracy with all-to-all node attention.** Eric Qu, Brandon M. Wood, Aditi S. Krishnapriyan, Zachary W. Ulissi. 2026. arXiv preprint.
- arXiv 2603.06567; https://arxiv.org/abs/2603.06567
- Claim: "as models scale to larger systems like biomolecules and electrolytes, they struggle to accurately capture long-range (LR) interactions, leading current approaches to rely on explicit physics-based terms". By a snippet, eSEN and UMA "degrade sharply under stretching, indicating poor long-range capacities" in the OMol25 distance-scaling evaluation. The abstract also says physical inductive biases help less, or hurt, as data and model size grow.
- Relation to us: molecular systems, electrolytes, liquids. The authors include UMA developers, so the criticism of UMA is close to a self-report.
- Fix: all-to-all node attention (AllScAIP).
- How sure: checked (arXiv record); the eSEN and UMA statement is from a snippet.

**The Open Molecules 2025 (OMol25) dataset, evaluations, and models.** Daniel S. Levine, Muhammed Shuaibi, Evan Walter Clark Spotte-Smith, et al. 2025. arXiv preprint.
- arXiv 2505.08762; https://arxiv.org/abs/2505.08762
- Claim relevant here (snippets): the distance-scaling evaluation stretches the components of clusters and complexes and splits results at about 6 Å, a typical cutoff. A secondary summary says baseline performance "degrades significantly in the long-range regime, especially for energy predictions".
- How sure: checked (arXiv record) for the citation; the claim is from snippets, one of them secondary.

**MACE-POLAR-1: a polarisable electrostatic foundation model for molecular chemistry.** Ilyes Batatia, William J. Baldwin, Domantas Kuryla, et al. 2026. arXiv preprint.
- arXiv 2602.19411; https://arxiv.org/abs/2602.19411
- Claim: "most machine learning interatomic potentials (MLIPs) rely on local atomic descriptors that cannot capture long-range electrostatic effects"; explicit electrostatics gives a large improvement for non-covalent, supramolecular, crystal and protein–ligand benchmarks (fourfold for the last). See area 3.
- How sure: checked (arXiv record).

**A universal augmentation framework for long-range electrostatics in machine learning interatomic potentials.** Dongjin Kim, Xiaoyu Wang, Peichen Zhong, et al. 2025. arXiv preprint.
- arXiv 2507.14302; https://arxiv.org/abs/2507.14302
- Claim: "Most current machine learning interatomic potentials (MLIPs) rely on short-range approximations, without explicit treatment of long-range electrostatics." MACELES-OFF is more accurate than MACE-OFF on the same data and better for bulk liquids; tests include polar dipeptides.
- How sure: checked (arXiv record).

**Long-range electrostatics for machine learning interatomic potentials is easier than we thought.** Dongjin Kim, Bingqing Cheng. 2025. arXiv preprint (perspective).
- arXiv 2512.18029; https://arxiv.org/abs/2512.18029
- Claim: "The lack of long-range electrostatics is a key limitation of modern machine learning interatomic potentials (MLIPs), hindering reliable applications to interfaces, charge-transfer reactions, polar and ionic materials, and biomolecules."
- How sure: checked (arXiv record).

**Distilling latent electrostatics from foundation machine learning interatomic potentials.** Xiaoyu Wang, Bingqing Cheng. 2026. arXiv preprint.
- arXiv 2606.15001; https://arxiv.org/abs/2606.15001
- Claim: many foundation models "lack explicit electrostatics, limiting their use for systems governed by long-range interactions and electrical response". Partly counter-evidence: "electrostatic response can be extracted from most foundation MLIPs" (UMA, MACE, Orb, eSEN and others), and "the underlying DFT level and dataset used to train the teacher model play a larger role than architecture".
- Tested: distilled models against experimental infrared spectra of liquid water, concentrated hydrochloric acid and a TiO2–water interface.
- How sure: checked (arXiv record).

**Scaling graph neural networks to large proteins.** Justin Airas, Bin Zhang. 2025. Journal of Chemical Theory and Computation.
- DOI 10.1021/acs.jctc.4c01420; arXiv 2410.03921; https://arxiv.org/abs/2410.03921
- Claim: a benchmark of seven GNNs on proteins of up to 12,499 atoms (implicit-solvation energies as targets) shows "the importance of directly accounting for long-range interactions to enhance model transferability".
- Relation to us: whole proteins; the target is a many-body solvation energy, not a DFT surface.
- How sure: checked (arXiv record with DOI).

## Ions, interfaces and polar liquids

**Can DFT-trained neural network potentials reproduce structure, solvation, and water-exchange properties in aqueous magnesium solutions?** Sebastian Falkner, Pablo Montero de Hijes, Christoph Dellago, Nadine Schwierz. 2026. arXiv preprint.
- arXiv 2606.20105; https://arxiv.org/abs/2606.20105
- Claim: local MACE models get the Mg²⁺ hydration shell, ion pairing, diffusion and exchange kinetics right, but the solvation free energy "significantly underestimates the experimental value, revealing a limitation of the present local NNP architectures".
- Relation to us: ions in water; see area 5.
- How sure: checked (arXiv record).

**False metallization in short-ranged machine learned interatomic potentials.** Isaac J. Parker, Mandy J. Hoffmann, William J. Baldwin, et al. 2026. arXiv preprint.
- arXiv 2603.04228; https://arxiv.org/abs/2603.04228
- Claim: at interfaces with polar solvents, short-range models "drive unphysical long-distance dipolar alignment far away from the interface", with "artificially large fluctuations of the total solvent dipole". "Our results showcase a fundamental flaw of short-ranged MLIPs."
- Relation to us: the test system is a metal–water interface, but the flaw is in how a short-range model treats a polar liquid next to any interface (a membrane, a protein surface, a crystal face). I include it for that general mechanism.
- Fix: explicit long-range electrostatics.
- How sure: checked (arXiv record).

**Active learning and explicit electrostatics enable accurate modeling of electrolytes.** Olga Chalykh, Mikhail Polovinkin, Dmitry Korogod, et al. 2025. arXiv preprint.
- arXiv 2510.03479; https://arxiv.org/abs/2510.03479
- Claim: mixed. For neutral carbonate solvents short-range models do as well as electrostatics-augmented ones; for LiPF6 solutions only environment-dependent charges give a notable improvement and stable large-scale MD. See area 4.
- How sure: checked (arXiv record).

## Fixes that document the failure in passing

**Learning non-local molecular interactions via equivariant local representations and charge equilibration.** Paul Fuchs, Michał Sanocki, Julija Zavadlav. 2025. npj Computational Materials.
- DOI 10.1038/s41524-025-01790-4; arXiv 2501.19179; https://arxiv.org/abs/2501.19179
- Claim: message-passing GNNs remain "effectively local"; "locality precludes modeling long-range effects critical to many real-world systems, such as charge transfer, electrostatic interactions, and dispersion effects".
- Fix: a charge-equilibration layer (CELLI).
- How sure: checked (arXiv record with DOI).

**Generalization of long-range machine learning potentials in complex chemical spaces.** Michał Sanocki, Julija Zavadlav. 2026. Digital Discovery.
- DOI 10.1039/d5dd00570a; arXiv 2512.10989; https://arxiv.org/abs/2512.10989
- Claim: long-range corrections "are essential, not only for improving in-distribution performance but, more importantly, for enabling significant gains in transferability to unseen regions of chemical space".
- Relation to us: shown on metal–organic frameworks; the point about out-of-distribution transfer is general. Also relevant to area 11.
- How sure: checked (arXiv and Crossref records).

**Equivariant machine learning interatomic potentials with global charge redistribution.** Moin Uddin Maruf, Sungmin Kim, Zeeshan Ahmad. 2025. The Journal of Physical Chemistry Letters.
- DOI 10.1021/acs.jpclett.5c02352; arXiv 2503.17949; https://arxiv.org/abs/2503.17949
- Claim: local descriptor-based approaches "struggle with systems exhibiting long-range interactions, charge transfer, and compositional heterogeneity".
- Fix: charge equilibration from predicted electronegativities.
- How sure: checked (arXiv record with DOI).

**Molecular simulations with a pretrained neural network and universal pairwise force fields (SO3LR).** Adil Kabylda, J. Thorben Frank, Sergio Suarez Dou, et al. 2024 preprint (a search result lists a 2025 journal version; I did not see that record).
- ChemRxiv DOI 10.26434/chemrxiv-2024-bdfr0; https://doi.org/10.26434/chemrxiv-2024-bdfr0
- Claim: a fix: a semi-local network plus pairwise terms for short-range repulsion, electrostatics and dispersion, with "reasonable to high accuracy across the chemical space of organic (bio)molecules". By a snippet of the successor paper (SO3LR Tauri), the original learned repulsion was poorly constrained because "close interatomic contacts are rare in reference datasets".
- How sure: checked (Crossref ChemRxiv record).

See also area 1 (Baldwin et al. 2026 on the limits of existing electrostatic schemes) and area 3 (Tu et al. 2023 on truncated dispersion).

## Counter-evidence

**Accuracy and efficiency benchmarks of pretrained machine learning potentials for molecular simulations.** Peter Eastman, Evan Pretti, Thomas E. Markland. 2026. arXiv preprint.
- arXiv 2601.16331; https://arxiv.org/abs/2601.16331
- Claim: across 15 pretrained models, "the number of model parameters and the size of the training set are both strongly correlated with accuracy, but [we] observe no benefit from including explicit Coulomb energy terms".
- Relation to us: an independent benchmark. The strongest counter-evidence I found; I did not see which test sets it used, and a benchmark of small and medium molecules would not expose the failure.
- How sure: checked (arXiv record).

**Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential.** Meng Gao, Armin Shayesteh Zadeh, Aniruddha Seal, et al. 2026. arXiv preprint.
- arXiv 2609.09293; https://arxiv.org/abs/2609.09293
- Claim: counter-evidence. All-atom enzymes of up to 54,000 atoms in explicit solvent with eSEN-omol reproduce experimental barrier trends "without system-specific tuning". By a snippet, the model "correctly captures the long-range behavior of ions in solution" within an effective receptive field of 24 Å.
- Relation to us: enzymes in water; also relevant to areas 5 and 7. The authors are the model's developers.
- How sure: checked (arXiv record); the ion statement is from a snippet.

## Not found

- **How much long-range errors matter for everyday drug-like systems in water** (salt-bridge strengths, potentials of mean force between charged groups, binding of a charged ligand). No direct test of general NNPs found.
- **Through-bond electronic effects beyond the receptive field in drug-like molecules** (remote substituents, long conjugated systems). Only the designed example of the 4G-HDNNP paper.
- **Double counting and damping artifacts of bolt-on electrostatics.** Not found as a measured failure; the Baldwin et al. paper in area 1 is the closest.
- **Independent head-to-head comparison of a model with and without long-range terms on biomolecular observables.** Not found; all such comparisons are by the developers of the long-range method.

```json
[
  {
    "title": "Incorporating long-range physics in atomic-scale machine learning",
    "authors": ["Andrea Grisafi", "Michele Ceriotti"],
    "year": 2019,
    "venue": "The Journal of Chemical Physics",
    "doi": "10.1063/1.5128375",
    "arxiv": null,
    "url": "https://doi.org/10.1063/1.5128375",
    "kind": "journal",
    "failure_modes": ["local models cannot capture long-range electrostatics", "charged dimer binding curves", "dielectric response of water"],
    "claim": "Models built on a locality ansatz cannot capture nonlocal, nonadditive effects such as long-range electrostatics, shown for charged organic dimers and the dielectric response of water.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A fourth-generation high-dimensional neural network potential with accurate electrostatics including non-local charge transfer",
    "authors": ["Tsz Wai Ko", "Jonas A. Finkler", "Stefan Goedecker", "Jörg Behler"],
    "year": 2021,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-020-20427-2",
    "arxiv": "2009.06484",
    "url": "https://arxiv.org/abs/2009.06484",
    "kind": "journal",
    "failure_modes": ["non-local charge transfer", "different charge states"],
    "claim": "Local machine learning potentials cannot account for long-range charge transfer or different charge states and describe several typical systems incorrectly.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Self-Consistent Determination of Long-Range Electrostatics in Neural Network Potentials",
    "authors": ["Ang Gao", "Richard C. Remsing"],
    "year": 2022,
    "venue": "Nature Communications",
    "doi": "10.1038/s41467-022-29243-2",
    "arxiv": "2109.13074",
    "url": "https://arxiv.org/abs/2109.13074",
    "kind": "journal",
    "failure_modes": ["no dielectric screening in local models", "wrong response to electric fields"],
    "claim": "Because of the locality assumption, neural network potentials cannot describe the long-range interactions behind dielectric screening and chemical reactivity.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Latent Ewald summation for machine learning of long-range interactions",
    "authors": ["Bingqing Cheng"],
    "year": 2024,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2408.15165",
    "url": "https://arxiv.org/abs/2408.15165",
    "kind": "preprint",
    "failure_modes": ["unphysical predictions for charged and polar dimers", "bulk water and water-vapour interface artifacts", "message passing does not cure it"],
    "claim": "For charged and polar dimers, bulk water and the water-vapour interface, standard short-range MLIPs can give unphysical predictions even with message passing.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Scalable Machine Learning Force Fields for Macromolecular Systems Through Long-Range Aware Message Passing",
    "authors": ["Chu Wang", "Lin Huang", "Xinran Wei", "Tao Qin", "Arthur Jiang", "Lixue Cheng"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2601.03774",
    "url": "https://arxiv.org/abs/2601.03774",
    "kind": "preprint",
    "failure_modes": ["force errors grow monotonically with system size", "fixed-cutoff architectures fail on macromolecules"],
    "claim": "The locality constraint of fixed-cutoff models causes force errors to grow monotonically with system size on a DFT benchmark of molecules up to 1200 atoms.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "A recipe for scalable attention-based MLIPs: unlocking long-range accuracy with all-to-all node attention",
    "authors": ["Eric Qu", "Brandon M. Wood", "Aditi S. Krishnapriyan", "Zachary W. Ulissi"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.06567",
    "url": "https://arxiv.org/abs/2603.06567",
    "kind": "preprint",
    "failure_modes": ["eSEN and UMA degrade when fragments are stretched apart", "long-range interactions poorly captured in biomolecules and electrolytes"],
    "claim": "As models scale to biomolecules and electrolytes they struggle to capture long-range interactions; eSEN and UMA degrade sharply in distance-scaling tests (the latter from the paper body).",
    "evidence": "failure",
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
    "failure_modes": ["distance-scaling errors beyond the cutoff"],
    "claim": "In the paper's distance-scaling evaluation, baseline models degrade in the long-range regime beyond about 6 Å, especially for energies (from the paper body and a secondary summary).",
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
    "failure_modes": ["local descriptors cannot capture long-range electrostatics", "short-range models poor on protein-ligand and supramolecular benchmarks"],
    "claim": "Most MLIPs rely on local descriptors that cannot capture long-range electrostatics; adding polarisable electrostatics greatly improves non-covalent, supramolecular and protein-ligand benchmarks.",
    "evidence": "failure",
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
    "failure_modes": ["short-range models lack electrostatics", "MACE-OFF less accurate than its electrostatic counterpart"],
    "claim": "Most MLIPs rely on short-range approximations; adding latent Ewald electrostatics makes MACE-OFF more accurate on the same data and improves bulk liquids.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Long-range electrostatics for machine learning interatomic potentials is easier than we thought",
    "authors": ["Dongjin Kim", "Bingqing Cheng"],
    "year": 2025,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2512.18029",
    "url": "https://arxiv.org/abs/2512.18029",
    "kind": "preprint",
    "failure_modes": ["lack of long-range electrostatics limits interfaces, charge-transfer reactions, ionic materials and biomolecules"],
    "claim": "The lack of long-range electrostatics is a key limitation of modern MLIPs that hinders reliable application to interfaces, charge-transfer reactions, polar and ionic materials and biomolecules.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Distilling latent electrostatics from foundation machine learning interatomic potentials",
    "authors": ["Xiaoyu Wang", "Bingqing Cheng"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2606.15001",
    "url": "https://arxiv.org/abs/2606.15001",
    "kind": "preprint",
    "failure_modes": ["foundation models lack explicit electrostatics and electrical response", "training DFT level matters more than architecture"],
    "claim": "Many foundation MLIPs lack explicit electrostatics, but electrostatic response can be distilled from most of them; the training data's DFT level matters more than architecture for spectroscopic accuracy.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Scaling Graph Neural Networks to Large Proteins",
    "authors": ["Justin Airas", "Bin Zhang"],
    "year": 2025,
    "venue": "Journal of Chemical Theory and Computation",
    "doi": "10.1021/acs.jctc.4c01420",
    "arxiv": "2410.03921",
    "url": "https://arxiv.org/abs/2410.03921",
    "kind": "journal",
    "failure_modes": ["local GNNs transfer poorly to large proteins without long-range terms"],
    "claim": "A benchmark of seven GNNs on proteins up to 12,499 atoms shows that directly accounting for long-range interactions is important for transferability.",
    "evidence": "failure",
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
    "failure_modes": ["ion solvation free energy underestimated by local models"],
    "claim": "Local MACE models describe Mg2+ hydration structure and kinetics well but significantly underestimate its solvation free energy, pointing to the need for explicit long-range electrostatics.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "False Metallization in Short-Ranged Machine Learned Interatomic Potentials",
    "authors": ["Isaac J. Parker", "Mandy J. Hoffmann", "William J. Baldwin", "Shuang Han", "Srishti Gupta", "Kara D. Fong"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2603.04228",
    "url": "https://arxiv.org/abs/2603.04228",
    "kind": "preprint",
    "failure_modes": ["unphysical long-distance dipolar alignment of polar solvent at interfaces", "excess fluctuations of the total solvent dipole"],
    "claim": "Short-range MLIPs drive unphysical long-distance dipolar alignment of water at interfaces, a fundamental flaw that explicit long-range electrostatics removes.",
    "evidence": "failure",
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
    "failure_modes": ["short-range models adequate for neutral solvents but not for salt solutions"],
    "claim": "Short-range models match electrostatics-augmented ones for neutral carbonate solvents, but salt solutions need environment-dependent charges.",
    "evidence": "mixed",
    "citation_checked": true
  },
  {
    "title": "Learning Non-Local Molecular Interactions via Equivariant Local Representations and Charge Equilibration",
    "authors": ["Paul Fuchs", "Michał Sanocki", "Julija Zavadlav"],
    "year": 2025,
    "venue": "npj Computational Materials",
    "doi": "10.1038/s41524-025-01790-4",
    "arxiv": "2501.19179",
    "url": "https://arxiv.org/abs/2501.19179",
    "kind": "journal",
    "failure_modes": ["message passing remains effectively local", "charge transfer, electrostatics and dispersion beyond locality"],
    "claim": "Message-passing GNN potentials remain effectively local, and locality precludes modelling charge transfer, electrostatics and dispersion at long range.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Generalization of long-range machine learning potentials in complex chemical spaces",
    "authors": ["Michał Sanocki", "Julija Zavadlav"],
    "year": 2026,
    "venue": "Digital Discovery",
    "doi": "10.1039/d5dd00570a",
    "arxiv": "2512.10989",
    "url": "https://arxiv.org/abs/2512.10989",
    "kind": "journal",
    "failure_modes": ["short-range models transfer poorly to unseen chemical space"],
    "claim": "Long-range corrections are essential for in-distribution accuracy and, more importantly, for transferability to unseen regions of chemical space.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Equivariant Machine Learning Interatomic Potentials with Global Charge Redistribution",
    "authors": ["Moin Uddin Maruf", "Sungmin Kim", "Zeeshan Ahmad"],
    "year": 2025,
    "venue": "The Journal of Physical Chemistry Letters",
    "doi": "10.1021/acs.jpclett.5c02352",
    "arxiv": "2503.17949",
    "url": "https://arxiv.org/abs/2503.17949",
    "kind": "journal",
    "failure_modes": ["local descriptors struggle with long-range interactions and charge transfer"],
    "claim": "Local descriptor-based message-passing potentials struggle with long-range interactions, charge transfer and compositional heterogeneity.",
    "evidence": "failure",
    "citation_checked": true
  },
  {
    "title": "Molecular Simulations with a Pretrained Neural Network and Universal Pairwise Force Fields",
    "authors": ["Adil Kabylda", "J. Thorben Frank", "Sergio Suarez Dou", "Almaz Khabibrakhmanov", "Leonardo Medrano Sandonas", "Oliver T. Unke"],
    "year": 2024,
    "venue": "ChemRxiv",
    "doi": "10.26434/chemrxiv-2024-bdfr0",
    "arxiv": null,
    "url": "https://doi.org/10.26434/chemrxiv-2024-bdfr0",
    "kind": "preprint",
    "failure_modes": ["semi-local networks need added repulsion, electrostatics and dispersion"],
    "claim": "SO3LR combines a semi-local network with pairwise terms for short-range repulsion, long-range electrostatics and dispersion to reach reasonable to high accuracy for organic biomolecules.",
    "evidence": "counter-evidence",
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
    "claim": "Across 15 pretrained MLIPs there is no observed accuracy benefit from explicit Coulomb energy terms.",
    "evidence": "counter-evidence",
    "citation_checked": true
  },
  {
    "title": "Quantum-accurate atomistic modeling of enzyme catalysis using a machine learned potential",
    "authors": ["Meng Gao", "Armin Shayesteh Zadeh", "Aniruddha Seal", "Siva Dasetty", "Siddarth K. Achar", "Misko Dzamba"],
    "year": 2026,
    "venue": "arXiv",
    "doi": null,
    "arxiv": "2609.09293",
    "url": "https://arxiv.org/abs/2609.09293",
    "kind": "preprint",
    "failure_modes": ["long-range behaviour of ions in solution", "enzyme reactions without long-range terms"],
    "claim": "eSEN-omol simulates complete enzymes of up to 54,000 atoms in explicit solvent and reproduces experimental barrier trends without system-specific tuning.",
    "evidence": "counter-evidence",
    "citation_checked": true
  }
]
```
