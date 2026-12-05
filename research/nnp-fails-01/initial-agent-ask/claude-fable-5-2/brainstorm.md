# Claude (claude-fable-5-2): brainstorm of where NNPs might fail

*Claude (claude-fable-5-2)'s brainstorm of the areas where neural network potentials might fail (step 1 of 3). Model `claude-fable-5-2`, run on 2026-12-05 as one Claude Code subagent with `prompts/claude.txt`, effort `xhigh`, web search allowed in steps 2 and 3. The whole run, all three steps, took 51 min (about 634,000 tokens and 165 tool calls). Everything below the line is the model's own text, unedited. We haven't checked it unless [the README](../../README.md) says so.*

---

This brainstorm was written from reasoning and memory, before any web search. "Known" below means I remember it being reported; "suspected" means I am reasoning that it should happen and do not remember a paper. Both need checking in step 2.

How I got to the areas. An NNP is a function from element types and positions (and sometimes total charge and spin) to an energy, fitted to a finite set of DFT labels by minimizing an average error. Each part of that sentence is a source of failure:

- *The inputs.* If charge and spin are not inputs, the model cannot tell an ion from a neutral molecule. If they are inputs only as one global number, the model has to guess where the charge sits.
- *The function class.* Most models are sums of local atomic energies inside a 4 to 6 Å cutoff, perhaps widened by message passing. Anything that depends on atoms further away is missing or only learned as an average. Some models predict forces directly instead of as the gradient of an energy, and some do not respect rotational symmetry.
- *The labels.* The model inherits every error of its reference method and basis set, and every numerical error in the labels. It also only knows the regions of chemical and configurational space that were sampled, which are mostly small, neutral, closed-shell, near-equilibrium, gas-phase molecules.
- *The objective.* An average energy and force error says little about the quantities chemists care about. Those are differences (conformer, tautomer, polymorph, binding, barrier), second derivatives (frequencies, entropies), or long-time averages (densities, free energies). Differences need error cancellation that an average error does not promise; second derivatives are never fitted; long-time averages visit places the training set never saw.
- *The use.* Optimizers, transition-state searches and MD integrators all assume a smooth, conservative, bounded surface. They actively look for the places where a model is wrong: an optimizer walks downhill into a spurious minimum, and MD will sooner or later find a "hole".
- *The reporting.* Papers report the average error on a test set drawn from the same distribution as the training set, which hides all of the above.

The 13 areas below are ordered from most to least relevant to organic, drug-discovery and biomolecular work.

## 1. Charge, protonation and spin states

**Failure modes and mechanisms**

- *No charge input at all.* ANI-1x/2x, MACE-OFF23, MACE-MP-0, Orb, MatterSim and similar models take only elements and positions. A cation, its neutral and its radical with the same geometry get the same energy. Used on a protonated amine or a carboxylate, the model either refuses or, worse, silently returns the energy of an out-of-distribution "odd valence" neutral. Most drug molecules are ionized at physiological pH, so this is the first wall a medicinal chemist hits.
- *Global charge input, but wrong localization.* Models with a total-charge embedding (UMA, eSEN-OMol, AIMNet2, SO3LR, SpookyNet-like, 4G-HDNNP-like charge equilibration) must decide where the charge goes. For two separated fragments with total charge +1 the right answer is non-local. I suspect size-consistency violations: E(A⁺···B) at large separation ≠ E(A⁺) + E(B), and the energy of a neutral molecule changing when a distant ion is added to the box.
- *Charge-equilibration artifacts.* Models that use charge equilibration inherit its known pathology: fractional charge transfer between distant fragments and over-delocalized charge along chains.
- *Energy differences between charge states.* Ionization potentials, electron affinities and redox potentials compare states with different electron counts. They need the model's absolute energies for different charges to be consistent, which a per-charge-state average error does not guarantee. Electron affinities also suffer from reference data without diffuse functions.
- *Protonation and pKa.* Proton affinities, gas-phase basicities, microstate ranking and pKa compare species that differ by one atom and one charge unit. Errors of a few kcal/mol are several pKa units. Without solvation the numbers are not usable anyway.
- *Tautomers.* Tautomer ratios need sub-kcal/mol relative energies between isomers with different bonding, plus solvation. Tautomers of charged or zwitterionic species are worse.
- *Zwitterions.* A gas-phase-trained model is right that an isolated amino-acid zwitterion collapses by proton transfer, but that is the wrong answer for solution. With explicit water the model must get proton transfer energetics right, which is a reaction (area 7).
- *Radicals and open-shell species.* Most training sets are closed-shell. Without a spin input the model cannot tell singlet from triplet; with a spin input, spin gaps are small differences of large numbers. Homolytic bond breaking needs this (area 7).
- *Transition-metal spin states.* Metalloenzyme cofactors and organometallic catalysts need spin-state energetics that DFT itself gets wrong; the NNP adds its own error on top.
- *Net charge in periodic boxes.* I suspect that charged periodic systems (an ion in a water box) are treated inconsistently, because local models have no neutralizing-background or Ewald term.
- *Predicted partial charges and dipoles.* Where models output charges or dipoles (AIMNet2, SO3LR, PhysNet-like), those can be wrong for unusual groups, which then corrupts the long-range term and IR intensities.

**Evidence that would show it.** Benchmarks of ionization potentials, electron affinities, reduction potentials, proton affinities, pKa and tautomer ratios against experiment or coupled cluster; spin-gap benchmarks; dissociation curves of ion–molecule pairs; tests that feed a charged molecule to a charge-blind model; size-consistency tests with separated charged and neutral fragments.

**Known or suspected.** Known: the charge-blindness of ANI-2x and MACE-OFF23 is stated by their authors; the OMol25 paper's own evaluations include ionization/electron-affinity, spin-gap, protonation and distance-scaling tasks on which the baseline models were weakest; I remember a benchmark of OMol25-trained models on experimental reduction potentials and electron affinities; ANI tautomer errors were reported around 2021; the non-local charge transfer failure of local models was shown in the 4G-HDNNP paper. Suspected: size-consistency violations of global charge embeddings; periodic net-charge problems; pKa failures of the newest models.

**Search terms.** "charge-aware neural network potential", "total charge embedding", "ionization potential electron affinity benchmark neural network potential", "reduction potential OMol25 benchmark", "pKa neural network potential", "proton affinity MLIP", "tautomer ratio ANI", "spin gap UMA eSEN", "open-shell radical machine learning potential", "spin state energetics machine learned potential", "4G-HDNNP non-local charge transfer", "charge equilibration neural network failure", "AIMNet2", "AIMNet-NSE", "SpookyNet", "MACE-OFF charged molecules", "MACE-OMOL", "UMA", "eSEN", "OMol25 evaluations", "Tautobase", "SAMPL pKa".

## 2. Conformers, torsions and strain energies of drug-like molecules

**Failure modes and mechanisms**

- *Conformer ranking.* Relative conformer energies are small differences (0 to 5 kcal/mol) that need error cancellation between torsional strain and intramolecular non-covalent contacts. A model with a 0.5 kcal/mol average error per molecule can still reorder the low-energy conformers. Errors grow with molecular size because per-atom errors add.
- *Torsion profiles.* Rotational barriers and minima positions can be wrong, and the profile can be bumpy, because torsion scans visit off-equilibrium geometries that are rare in training data. Torsions coupled to conjugation (biaryls, amides, anilines, sulfonamides) depend on electronic effects of substituents that may lie outside the receptive field.
- *Size extrapolation.* Models are trained on molecules of perhaps 20 to 50 atoms and used on drug-like molecules, macrocycles, peptides and PROTACs of 60 to 200 atoms. Folded conformers have intramolecular contacts between distant parts of the chain that look like intermolecular interactions the model never saw at that size.
- *High-strain and bound-state geometries.* Ligand strain energy is the difference between a protein-bound geometry (off-equilibrium, sometimes from a noisy crystal structure) and the global minimum. Strained geometries are off the training manifold.
- *Local geometry errors.* Wrong pyramidalization at nitrogen, wrong ring puckers, wrong amide planarity, wrong preference between E and Z or axial and equatorial.
- *Spurious and missing minima.* I suspect that conformer searches on an NNP surface find "ghost" minima with no DFT counterpart and miss real ones, which matters more than the average error.
- *Hard functional groups.* Sulfonamides, sulfones, phosphates, nitro groups, N-oxides, boronic acids, heavier halogens and hypervalent sulfur and phosphorus are under-represented in training sets.
- *No solvent.* Gas-phase NNPs over-stabilize intramolecular hydrogen bonds and folded conformers compared with solution. This is a limit of scope more than an error, but it is the practical outcome for a chemist.
- *Conformational free energies.* Ensemble free energies need vibrational entropies from low-frequency modes, which are the least reliable part of the surface (area 9).

**Evidence that would show it.** Benchmarks of conformer energies and torsion scans against DLPNO-CCSD(T) or high-level DFT, with rank-correlation and not only mean error; comparisons with semiempirical methods (GFN2-xTB, g-xTB) and force fields; size-stratified errors; macrocycle and peptide conformer sets; ligand-strain benchmarks.

**Known or suspected.** Known: several benchmark papers compare ANI models with DFT, semiempirical methods and force fields for conformer energies and biaryl torsions, with mixed results for ANI; I remember a benchmark of highly strained conformers ("Wiggle150") and conformer and ligand-strain tasks in the OMol25 evaluations. Suspected: ghost minima; systematic failures for sulfonamides and phosphates; degradation for macrocycles and peptides beyond 100 atoms in the newest models.

**Search terms.** "conformer energies benchmark neural network potential", "Assessing conformer energies using electronic structure and machine learning methods", "torsion profile ANI-2x benchmark", "biaryl torsion ANI", "TorsionNet500", "ligand strain energy neural network potential", "StrainRelief", "Wiggle150", "macrocycle conformers machine learning potential", "peptide conformers benchmark MLIP", "MPCONF196", "PEPCONF", "37CONF8", "GMTKN55 conformers ANI AIMNet2 MACE-OFF", "OpenFF industry benchmark ANI", "size transferability neural network potential large molecules", "Folmsbee Hutchison".

## 3. Non-covalent interactions and binding energies

**Failure modes and mechanisms**

- *Dimer interaction energies.* Interaction energies are 1 to 20 kcal/mol differences between a complex and its fragments. Models trained mostly on single molecules see few intermolecular contacts. Where the reference data used a small basis set (ANI: 6-31G*), basis set superposition error is baked into the labels.
- *Anisotropic and electronic interactions.* Halogen bonds and other σ-hole interactions, cation–π, anion–π, π-stacking, chalcogen bonds and CH–π need a correct description of the anisotropic charge distribution and of dispersion. Charged hydrogen bonds and salt bridges need charge (area 1).
- *Shape of the dissociation curve.* Past the cutoff the interaction is exactly zero in a strictly local model, and near the cutoff the curve can have steps, humps or false minima. Compressed dimers (shorter than equilibrium) are rare in training data, so the repulsive wall can be too soft.
- *Large complexes.* Protein–ligand interaction energies, host–guest complexes and stacked aromatic systems involve hundreds to thousands of atoms. Supersystem-minus-fragments differences of total energies amplify small per-atom errors, and I expect systematic over- or under-binding that grows with size. Many-body dispersion and polarization are not pairwise additive.
- *Cooperativity.* Hydrogen-bond cooperativity in water clusters and in β-sheets is a many-body polarization effect that a short-range model can only learn if the training set has clusters of the right size.
- *Use as a scoring function.* Rescoring docking poses or ranking ligands with NNP interaction energies inherits all of the above plus missing solvation and entropy.

**Evidence that would show it.** Benchmarks on S22, S66 and S66x8, X40, the Non-Covalent Interactions Atlas sets, DES370K, L7, S30L, PLF547 and PLA15, against CCSD(T) or good DFT, with comparison to semiempirical methods; dissociation curves through the cutoff; errors split by interaction type and by charge.

**Known or suspected.** Known: I remember a benchmark of protein–ligand interaction energies (PLA15) in which NNPs trained on OMol25 over-bound and a semiempirical method did best; non-covalent tasks in model papers (MACE-OFF, AIMNet2, SO3LR, OMol25) and the "DES370K" comparisons. Suspected: σ-hole failures; error growth with system size; curve artifacts at the cutoff for the newest message-passing models.

**Search terms.** "non-covalent interactions benchmark neural network potential", "S66x8 ANI-2x AIMNet2 MACE-OFF", "protein-ligand interaction energy benchmark neural network potentials PLA15", "PLF547", "halogen bond machine learning potential", "sigma hole neural network potential", "cation-pi neural network potential", "DES370K", "NCIAtlas machine learning", "L7 S30L machine learned potential", "host-guest binding neural network potential", "dimer dissociation curve MLIP", "g-xTB vs neural network potentials", "basis set superposition error ANI".

## 4. Liquids, solutions and solvation

**Failure modes and mechanisms**

- *Densities and heats of vaporization of organic liquids.* Intermolecular forces are a small part of the total force on an atom, so a low overall force error can hide a large relative error in the part that sets the density. Models trained on gas-phase monomers and small clusters have never seen bulk coordination. Missing long-range dispersion gives densities that are too low; over-binding at short range gives densities that are too high.
- *Water.* Radial distribution functions, density, the density maximum, diffusion and the dielectric constant are sensitive tests. A model can only be as good as its functional (PBE water is over-structured), and gas-phase-cluster training may not transfer to the bulk. Classical-nuclei MD with a DFT-level surface also misses nuclear quantum effects, so "agreement with experiment" can be error cancellation.
- *Unstable liquid simulations.* Spurious reactions between solvent molecules, runaway densification, or evaporation in NPT simulations, because the barostat pushes the system into compressed geometries outside the training set and virials are poorly learned (many molecular datasets have no stress labels).
- *Ions in solution.* Solvation shells, ion pairing and transport in electrolytes need charge (area 1) and long-range electrostatics (area 6).
- *Solvation and transfer free energies.* Hydration free energies, logP and solubility need a balanced description of solute–solvent and solvent–solvent interactions over long sampling.
- *Thermodynamic-state transfer.* A model fitted at one temperature and density may fail at another, or at an interface or a vapour–liquid boundary.
- *Dynamics.* Viscosity and diffusion depend exponentially on small barriers and are sensitive to surface roughness.
- *No implicit solvent.* Most general NNPs are gas-phase models with no continuum-solvent option, so "solution" results need explicit solvent and its cost.

**Evidence that would show it.** Liquid-property benchmarks (density, heat of vaporization, RDF, diffusion) against experiment and ab initio MD; decomposition of force errors into intra- and intermolecular parts; NPT stability tests; electrolyte benchmarks; hydration free energy benchmarks (FreeSolv).

**Known or suspected.** Known: a study of carbonate solvent mixtures showed that intermolecular errors hidden under a low total error give wrong densities and unstable liquids; model papers (MACE-OFF, SO3LR, BAMBOO, ANI-2x-based work) report density and water-structure errors, and BAMBOO needed a density correction step; reports of poor liquid water from ANI-2x and of over-structured water from PBE-level universal models. Suspected: systematic density errors of the OMol25 models for organic liquids; NPT blow-ups.

**Search terms.** "machine learning force fields for molecular liquids intermolecular", "ethylene carbonate ethyl methyl carbonate machine learning force field", "liquid density neural network potential benchmark", "heat of vaporization MACE-OFF", "ANI-2x liquid water", "MACE-MP-0 water", "universal machine learning potential liquid electrolyte benchmark", "BAMBOO electrolyte", "hydration free energy neural network potential", "solvation free energy machine learned potential", "NPT instability machine learning potential", "organic liquids foundation model MLIP", "UMA water", "condensed phase transferability gas-phase trained".

## 5. Biomolecular simulation, NNP/MM and free energy calculations

**Failure modes and mechanisms**

- *Protein and peptide MD with a pure NNP.* Models trained on small fragments are applied to thousands of atoms. Expected failures: unstable trajectories, slow unfolding, wrong balance of helix and sheet in backbone dihedral maps, unwanted proton transfers, unsupported charged side chains, and missing long-range electrostatics between charged groups.
- *Nucleic acids, lipids, sugars, cofactors, metals.* Phosphates are charged and poorly covered; metal sites need elements and spin states many models lack.
- *Cost.* NNPs are orders of magnitude slower than force fields, so free energies and conformational ensembles are under-sampled. A statistically noisy NNP result can be worse than a converged force-field one, and the cost also prevents proper validation.
- *Mechanical embedding in NNP/MM.* The NNP describes only the ligand's internal energy; ligand–protein and ligand–water interactions stay at the MM level, and the ligand is not polarized by its surroundings. The part of the binding free energy that most needs fixing is untouched, and NNP intramolecular energies are paired with MM non-bonded parameters they were never fitted with.
- *Binding and hydration free energies.* Reported gains from NNP/MM are inconsistent between targets; some hydration free energy studies find no gain over the force field.
- *Charge limits.* ANI-2x-based NNP/MM cannot treat charged ligands, which excludes a large part of medicinal chemistry.
- *End-state corrections.* Reweighting or switching from MM to NNP suffers from poor phase-space overlap, so the correction is noisy or biased.
- *Alchemy.* NNPs have no native softcore or coupling parameter. Scaling atoms in or out produces geometries far outside the training set.
- *Electrostatic embedding.* Gas-phase-trained NNPs know nothing about an external field, so embedding needs specially trained models and can over-polarize at the boundary. Cutting covalent bonds across the NNP/MM boundary adds link-atom problems.
- *Time step.* NNP surfaces with flexible X–H bonds need short time steps; constraints and hydrogen mass repartitioning may interact badly with a model never trained on constrained geometries (suspected).

**Evidence that would show it.** Long protein and peptide simulations compared with experiment (NMR observables, folding stability); relative and absolute binding free energy benchmarks with and without the NNP; hydration free energy benchmarks; comparisons of embedding schemes; overlap diagnostics for end-state corrections.

**Known or suspected.** Known: ANI-2x/MM relative binding free energy studies with a first positive result and later mixed ones; a study finding that ANI-2x corrections did not improve hydration free energies; electrostatic-embedding papers that start from the failure of mechanical embedding; hybrid NNP/polarizable-force-field work motivated by ANI's poor solute–solvent description; protein simulations with MACE-OFF, SO3LR, GEMS, AI2BMD and newer biomolecular foundation models whose papers state limits. Suspected: time-step and constraint problems; systematic secondary-structure bias.

**Search terms.** "NNP/MM", "ML/MM", "ANI-2x relative binding free energy", "neural network potential binding free energy benchmark", "hydration free energy ANI-2x ML/MM correction", "end-state correction neural network potential", "non-equilibrium switching ANI", "mechanical embedding limitation machine learning potential", "electrostatic embedding machine learning potential", "EMLE", "AI2BMD", "GEMS", "SO3LR protein", "MACE-OFF protein", "FeNNix-Bio1", "AMP-BMS", "protein molecular dynamics neural network potential stability", "peptide folding machine learned potential", "alchemical free energy machine learning potential".

## 6. Long-range interactions and locality

**Failure modes and mechanisms**

- *No Coulomb tail.* In a strictly local model the energy of two ions further apart than the cutoff does not depend on their distance. Ion-pair dissociation, salt-bridge strengths, potentials of mean force between ions and the approach of a charged ligand to a charged pocket are all wrong. In the gas phase two molecules beyond the cutoff share no graph edge, so message passing does not help.
- *Truncated dispersion.* The attractive r⁻⁶ tail beyond the cutoff is lost, which lowers liquid densities and lattice energies and under-binds large complexes.
- *Polarization and screening.* Induction beyond the cutoff, dielectric screening, interfaces and the response to a distant charge are missing or only learned as an average of the training environment.
- *Non-local charge transfer and through-bond effects.* Protonating or substituting one end of a conjugated molecule changes the other end. If the two ends are further apart than the receptive field, the model cannot know.
- *Message passing is not a cure.* A receptive field of several cutoffs is expensive, suffers from over-squashing, and does not give the right asymptotic form.
- *Bolt-on electrostatics.* Adding Coulomb terms from predicted charges can double count short-range electrostatics, depends on the quality of the charges, and needs damping choices that leave their own artifacts.
- *Counter-evidence to look for.* For homogeneous neutral liquids, short-range models often work well because of screening; some papers argue that long-range terms are unnecessary for many bulk properties.

**Evidence that would show it.** Dissociation curves of charged and polar dimers through and beyond the cutoff; "distance-scaling" tests; ions in water; interfaces; systems built to need non-local charge transfer; comparison of the same architecture with and without a long-range term.

**Known or suspected.** Known: the 4G-HDNNP paper and the long-distance equivariant (LODE) and latent Ewald papers show designed examples where local models fail; the OMol25 distance-scaling evaluation; SO3LR, AIMNet2 and newer long-range MACE variants motivate themselves with these failures. Suspected: how much these failures matter for everyday drug-like systems in solution is not well quantified.

**Search terms.** "long-range interactions machine learning interatomic potential failure", "short-range machine learning potential electrostatics limitation", "nearsightedness neural network potential", "4G-HDNNP", "LODE long-distance equivariant", "latent Ewald summation", "LES long-range MLIP", "SO3LR", "MACE long-range polarizable", "distance scaling OMol25", "ion pair dissociation neural network potential", "message passing receptive field long-range", "charge transfer non-local machine learning", "Allegro long range", "electrostatic interactions machine learned force field review".

## 7. Reactions: transition states, barriers and bond breaking

**Failure modes and mechanisms**

- *Barrier heights.* Models trained on near-equilibrium structures have no transition-state data; barrier errors of many kcal/mol follow, and rates depend exponentially on them.
- *Transition-state searches.* Saddle-point optimization needs accurate Hessians and a smooth surface. Expected failures: wrong number of imaginary modes, convergence to the wrong saddle, and reaction paths that connect the wrong minima.
- *Bond dissociation.* Homolysis leads to radicals and open-shell singlets that are not in closed-shell training sets; the reference DFT itself changes character along the curve. Asymptotes are wrong and bond dissociation energies are off.
- *Reactive MD.* The model can invent reactions (spurious bond formation in hot or dense systems) or block real ones.
- *Charged and solvated reactions.* SN2 reactions with anions, proton transfers and enzyme reactions add the charge and long-range problems of areas 1 and 6.
- *Organometallic catalysis.* Metal centres, spin crossover and ligand exchange are thinly covered.
- *Reaction energies.* Isomerization and reaction energies between equilibrium structures should be easier, but need consistency across very different bonding.

**Evidence that would show it.** Benchmarks on barrier-height sets (BH76, BH9, the barrier subsets of GMTKN55), on Transition1x and RGD1, on transition-state geometry and frequency sets; success rates of NEB, string and saddle searches; bond dissociation curves and energies; reactive MD compared with ab initio MD.

**Known or suspected.** Known: the Transition1x paper showed that models trained on equilibrium-centred data fail for reactions; Hessian-based transition-state studies; bond-dissociation benchmarks; GMTKN55-style evaluations of general NNPs show barrier subsets as the weakest. Suspected: how well OMol25-trained models do on organic transition states outside their training reactions; spurious reactivity in long MD.

**Search terms.** "Transition1x", "RGD1", "transition state search neural network potential benchmark", "barrier height benchmark machine learning potential", "BH9 neural network potential", "GMTKN55 neural network potentials", "bond dissociation energy benchmark neural network potential", "bond dissociation curve MLIP", "reactive machine learning potential failure", "ANI-1xnr", "AIMNet2 reactions", "Hessian transition state deep learning potential", "nudged elastic band machine learned potential benchmark", "universal MLIP reaction barriers", "OMol25 reaction barriers", "proton transfer neural network potential".

## 8. Organic molecular crystals and polymorphs

**Failure modes and mechanisms**

- *Lattice energies.* These need the sum of many weak interactions, including long-range dispersion and many-body polarization, to about 1 kcal/mol.
- *Polymorph ranking.* Polymorphs usually differ by less than 1 to 2 kJ/mol, which is below the error of most models, so the ranking is noise unless errors cancel.
- *Crystal structure prediction.* Searching thousands of candidate packings is an adversarial test: the optimizer finds any spurious low-energy packing the model allows.
- *Gas-phase models in a periodic setting.* ANI-2x, MACE-OFF and AIMNet2 were trained on molecules and clusters; a crystal is a new environment, and they have no stress labels for cell relaxation.
- *Materials models on molecular crystals.* PBE-trained universal models lack dispersion and under-bind; adding D3 afterwards is a patch, and their training sets hold few molecular solids.
- *Thermal effects.* Free-energy ranking needs phonons, including soft lattice modes, and thermal expansion; curvature errors (area 9) matter.
- *Salts, hydrates, co-crystals, zwitterions.* These add charge and proton-position problems; the salt–co-crystal boundary is a proton-transfer energy.
- *Reference-level limits.* Even the target DFT (PBE-D3) misranks some polymorphs because of delocalization error.

**Evidence that would show it.** X23 lattice energies and cell volumes; polymorph ranking sets; results of the CCDC blind tests; crystal structure prediction studies that re-rank with DFT; phonon and thermal-expansion comparisons.

**Known or suspected.** Known: molecular-crystal tests in the MACE-OFF, AIMNet2 and ANI literature; the seventh CCDC blind test included machine-learned potentials; OMol25-era crystal datasets and prediction pipelines report where foundation models still need DFT re-ranking; benchmarks of universal materials models on molecular crystals. Suspected: failures for salts and hydrates; free-energy ranking failures.

**Search terms.** "molecular crystal machine learned potential benchmark", "polymorph ranking neural network potential", "crystal structure prediction machine learning interatomic potential", "X23 lattice energy MACE", "seventh blind test crystal structure prediction machine learning", "FastCSP", "OMC25", "AIMNet2 crystal structure prediction", "ANI-2x molecular crystals", "universal MLIP molecular crystals", "sublimation enthalpy machine learned potential", "organic crystal phonons machine learning potential", "MACE-MP-0 molecular crystal dispersion".

## 9. Geometry optimization, Hessians and vibrational analysis

**Failure modes and mechanisms**

- *Optimizations that do not converge.* Tight force thresholds are below the noise floor of the model when the surface is rough, discontinuous, evaluated in single precision, or when forces are not the gradient of the energy.
- *Wrong stationary points.* Optimization ends in a spurious minimum or on a saddle point; frequency analysis then shows imaginary modes at a supposed minimum.
- *Hessian quality.* Second derivatives are not in the loss. Harmonic frequencies, especially low-frequency torsional and intermolecular modes, are less accurate than energies and forces suggest. Direct-force models do not even have a symmetric Hessian.
- *Softening.* Universal models trained mostly on near-equilibrium data under-predict curvature away from the minimum; reported for materials models, and I suspect something similar for molecular models at high energy.
- *Thermochemistry.* Zero-point energies, entropies and free energies inherit the Hessian errors; the entropy is dominated by the least reliable low-frequency modes.
- *Spectra.* IR and Raman intensities need dipole and polarizability models that the potential does not provide; anharmonic spectra need the surface far from the minimum.
- *Structural errors.* Bond lengths and angles are usually good, but soft degrees of freedom (planarity, puckering, hydrogen-bond distances) are less so.

**Evidence that would show it.** Optimization benchmarks that report convergence rate, steps taken and the number of imaginary frequencies; harmonic-frequency benchmarks against DFT at the training level; phonon benchmarks; comparisons of conservative and direct-force models.

**Known or suspected.** Known: the softening paper for universal materials models; papers and benchmark reports on optimization with NNPs counting failures and imaginary frequencies; the eSEN paper's argument that smoothness and conservation decide phonon and thermal-conductivity accuracy; Hessian datasets and Hessian-trained models motivated by poor NNP Hessians. Suspected: softening in molecular foundation models; single-precision effects.

**Search terms.** "geometry optimization neural network potential benchmark convergence imaginary frequencies", "Hessian neural network potential accuracy", "harmonic vibrational frequencies ANI AIMNet2 MACE-OFF benchmark", "systematic softening universal machine learning interatomic potentials", "non-conservative forces geometry optimization", "eSEN smooth expressive interatomic potentials", "phonon benchmark universal machine learning potentials", "thermochemistry neural network potential", "Hessian training machine learning potential", "IR spectra machine learned potential failure", "optimizer benchmark NNP".

## 10. MD stability and the physical consistency of the surface

**Failure modes and mechanisms**

- *Non-conservative forces.* Models that predict forces directly (Orb, EquiformerV2 and eSEN direct variants, and others) do not conserve energy: NVE simulations drift, thermostats hide heating, and sampled ensembles are not the Boltzmann distribution.
- *Holes in the surface.* With no data at short interatomic distances and no built-in repulsion, atoms can fall into unphysical low-energy regions and fuse. MD finds such holes given enough time or temperature.
- *Low error does not mean stable MD.* Stability and correct observables do not track the force error; the ranking of models by error and by simulation quality differ.
- *Runaway extrapolation.* Once a trajectory leaves the training distribution, errors feed back into the dynamics and the simulation fails quickly: bonds break, molecules explode, temperatures spike.
- *Discontinuities.* Cutoffs without smooth switching, neighbour-list changes, grid-based non-linearities and non-smooth activations make the energy non-differentiable in places.
- *Broken symmetry.* Models without exact rotational equivariance give orientation-dependent energies and spurious torques; the practical effect in MD is disputed.
- *Unphysical asymptotes.* Diatomic curves with wiggles, multiple minima or wrong dissociation limits show that the model has not learned basic physics.
- *Size-consistency from global features.* I suspect that models with global attention, global charge or spin embeddings, or composition-dependent parameters give energies that are not additive for non-interacting subsystems.
- *Incomplete representations.* Low-body-order descriptors cannot tell some distinct environments apart.
- *Numerics.* Single precision, large time steps and hydrogen mass choices can trigger failures.

**Evidence that would show it.** Long NVE and NVT stability tests; energy-drift measurements; comparison of direct and gradient forces; diatomic and compressed-geometry scans; tests under rotation; additivity tests with separated subsystems.

**Known or suspected.** Known: "Forces are not enough" and a study of GNN potentials in long, hot MD; the paper on the "dark side" of non-conservative forces; a paper on broken symmetries; MLIP Arena's diatomic and conservation tests; the Orb and eSEN papers' move to conservative variants; stability-aware training papers. Suspected: size-consistency violations of the newest foundation models; time-step and precision effects in biomolecular settings.

**Search terms.** "Forces are not enough benchmark molecular simulations", "stability molecular dynamics graph neural network potentials long hot", "non-conservative force models dark side", "energy conservation machine learning interatomic potential direct forces", "MLIP Arena", "holes potential energy surface machine learning potential", "repulsion ZBL MACE short range", "broken symmetries machine learning potential", "stability-aware training StABlE", "energy drift Orb EquiformerV2", "homonuclear diatomics universal MLIP", "size consistency machine learning potential".

## 11. Out-of-distribution chemistry, coverage and uncertainty

**Failure modes and mechanisms**

- *Unsupported elements.* ANI-2x has 7 elements, MACE-OFF 10, AIMNet2 14. Boron, silicon, selenium, heavier halogens in some models, and all metals are missing; models may fail silently.
- *Unusual bonding.* Strained rings, hypervalent centres, unusual oxidation states, organometallics, natural-product scaffolds and reactive intermediates are far from "drug-like fragments at 300 K".
- *Geometry shift.* High-energy, compressed or stretched geometries; structures from experiment or from generative models that are not relaxed at the reference level.
- *Size shift.* Larger systems than the training set (see areas 2 and 5).
- *No reliable warning.* Ensemble disagreement and other uncertainty estimates are often over-confident and only weakly correlated with the true error; many foundation models ship without any uncertainty estimate.
- *Fine-tuning side effects.* Fine-tuning to fix one failure can degrade the rest (catastrophic forgetting) and needs the DFT data the user hoped to avoid.
- *Scaling limits.* More data and bigger models may not fix systematic gaps (suspected, with some reports).

**Evidence that would show it.** Benchmarks split by chemistry, size or energy; distribution-shift studies; calibration studies of uncertainty estimates; fine-tuning studies that measure forgetting.

**Known or suspected.** Known: distribution-shift benchmarks for force fields; studies of the calibration of ensemble and single-model uncertainties; fine-tuning studies of foundation models. Suspected: silent failures on unsupported elements in common software; systematic study of drug-like outliers.

**Search terms.** "distribution shift machine learning force fields", "out-of-distribution machine learning interatomic potential", "uncertainty quantification neural network potential overconfident", "ensemble uncertainty calibration interatomic potential", "transferability foundation model interatomic potential", "fine-tuning foundation model catastrophic forgetting interatomic", "extrapolation neural network potential failure", "scaling machine learning interatomic potentials limits", "chemical space coverage dataset bias", "organometallic neural network potential benchmark", "transition metal complexes OMol25 benchmark".

## 12. Reference data quality and level of theory

**Failure modes and mechanisms**

- *Inherited functional error.* Delocalization error (charged radicals, barriers, charge-transfer complexes), the choice of dispersion correction, and the failure of single-reference DFT for diradicals and many metal systems all pass straight into the model.
- *Basis set.* Small basis sets give superposition error in non-covalent labels; anions need diffuse functions.
- *PBE-level universal models.* No dispersion, over-structured water, barriers too low.
- *Numerical noise in labels.* Loose integration grids, density-fitting settings and unconverged or wrong-state SCF solutions give noisy or inconsistent energies and forces; non-zero net forces are a sign.
- *Mixed levels.* Datasets that mix functionals, basis sets, codes or Hubbard-U settings give models an inconsistent target.
- *Sampling bias.* Normal-mode or 300 to 500 K MD sampling around minima leaves gaps; gas-phase-only data leaves out condensed-phase polarization.
- *Comparison with experiment.* The model can at best match its reference; when papers compare with experiment, missing nuclear quantum effects and finite-size effects blur what is being tested.

**Evidence that would show it.** Audits of datasets (net forces, recomputation with tighter settings); studies that retrain on cleaned or higher-level data; cross-functional transfer studies; models shown to reproduce a known DFT error.

**Known or suspected.** Known: an audit of DFT force errors in widely used molecular datasets; the multi-fidelity and transfer-learning literature (ANI-1ccx onward); known PBE artefacts in universal models. Suspected: wrong-state SCF labels in open-shell parts of large datasets; the size of superposition error effects in ANI models.

**Search terms.** "How accurate are DFT forces molecular datasets", "net force error ANI-1x SPICE Transition1x", "dataset label noise interatomic potential", "SPICE dataset errors", "OMol25 dataset limitations", "level of theory machine learning potential transfer learning", "multi-fidelity interatomic potential", "delocalization error machine learned potential", "basis set superposition error ANI training data", "PBE water MACE-MP-0", "dataset quality universal interatomic potentials", "MPtrj GGA+U inconsistency".

## 13. Benchmarks, metrics and reporting

**Failure modes and mechanisms**

- *Test error is not chemistry.* Energy and force errors on an in-distribution split do not predict downstream accuracy.
- *Leakage.* Random splits of MD trajectories, or of conformers of the same molecules, put near-duplicates in train and test.
- *Saturated or flawed benchmarks.* MD17 had noisy labels and is saturated; leaderboards for materials stability rewarded models that then failed on dynamics.
- *Equilibrium-only tests.* Benchmarks near minima say nothing about reactions, strain or MD.
- *Circular references.* Comparing with DFT at the training level hides the DFT's own error; comparing with experiment mixes model, reference and sampling errors.
- *Unreported cost and failures.* Speed comparisons are often unfair, crashes are filtered out before statistics are computed, and limitations sections are short.
- *Moving targets.* Checkpoints and package versions change without notice, so results are hard to reproduce (suspected to be a practical problem).

**Evidence that would show it.** Papers that show rank reversals between error metrics and simulation metrics; benchmark suites built on physical observables; critiques of specific benchmarks; independent benchmark reports.

**Known or suspected.** Known: the revised-MD17 note; "Forces are not enough" (shared with area 10); MLIP Arena, LAMBench, MLIPAudit and similar suites; GMTKN55-style evaluations of NNPs; independent benchmark blogs from groups that run these models. Suspected: reproducibility problems from changing checkpoints.

**Search terms.** "benchmark machine learning interatomic potentials beyond energy force errors", "MLIP Arena", "LAMBench", "MLIPAudit", "revised MD17", "Matbench Discovery limitations", "GMTKN55 benchmark neural network potentials", "universal interatomic potentials experimental benchmark", "data leakage molecular dynamics dataset split", "foundation model interatomic potential evaluation practical", "low force error does not guarantee", "benchmark report neural network potentials blog".

```json
[
  {
    "slug": "charge-protonation-spin",
    "name": "Charge, protonation and spin states",
    "failure_modes": [
      "Charge-blind models (ANI-2x, MACE-OFF23, MACE-MP-0, Orb) cannot tell ions, radicals and neutrals apart and fail silently on charged molecules",
      "Models with a global charge input put the charge in the wrong place and may violate size-consistency for separated fragments",
      "Charge-equilibration schemes give fractional charge transfer between distant fragments",
      "Ionization potentials, electron affinities and redox potentials are poor because absolute energies of different charge states are inconsistent",
      "Proton affinities, protonation-state ranking and pKa are off by several units",
      "Tautomer ratios need sub-kcal/mol accuracy and solvation that the models lack",
      "Zwitterions collapse in gas-phase models; correct in vacuum, wrong for solution",
      "Radicals and open-shell species are out of distribution; spin gaps are poor",
      "Transition-metal spin-state energetics are unreliable",
      "Net-charged periodic systems are treated inconsistently (suspected)",
      "Predicted partial charges and dipoles are wrong for unusual groups"
    ],
    "search_terms": [
      "charge-aware neural network potential",
      "total charge embedding",
      "ionization potential electron affinity benchmark neural network potential",
      "reduction potential OMol25 benchmark",
      "pKa neural network potential",
      "proton affinity MLIP",
      "tautomer ratio ANI",
      "spin gap UMA eSEN",
      "open-shell radical machine learning potential",
      "spin state energetics machine learned potential",
      "4G-HDNNP non-local charge transfer",
      "charge equilibration neural network failure",
      "AIMNet2",
      "AIMNet-NSE",
      "SpookyNet",
      "MACE-OFF charged molecules",
      "MACE-OMOL",
      "UMA",
      "eSEN",
      "OMol25 evaluations",
      "Tautobase",
      "SAMPL pKa"
    ]
  },
  {
    "slug": "conformers-torsions-strain",
    "name": "Conformers, torsions and strain energies of drug-like molecules",
    "failure_modes": [
      "Conformer ranking is reordered because small energy differences need error cancellation",
      "Torsion profiles have wrong barriers, shifted minima or bumps",
      "Errors grow when models trained on small molecules are used on large drug-like molecules, macrocycles and peptides",
      "Ligand strain energies of bound-state, off-equilibrium geometries are unreliable",
      "Local geometry errors: nitrogen pyramidalization, ring puckers, amide planarity",
      "Spurious and missing minima in conformer searches (suspected)",
      "Under-represented groups such as sulfonamides, phosphates, boronic acids and heavy halogens are described poorly",
      "Gas-phase models over-stabilize folded and intramolecularly hydrogen-bonded conformers compared with solution",
      "Conformational free energies inherit unreliable low-frequency modes"
    ],
    "search_terms": [
      "conformer energies benchmark neural network potential",
      "Assessing conformer energies using electronic structure and machine learning methods",
      "torsion profile ANI-2x benchmark",
      "biaryl torsion ANI",
      "TorsionNet500",
      "ligand strain energy neural network potential",
      "StrainRelief",
      "Wiggle150",
      "macrocycle conformers machine learning potential",
      "peptide conformers benchmark MLIP",
      "MPCONF196",
      "PEPCONF",
      "37CONF8",
      "GMTKN55 conformers ANI AIMNet2 MACE-OFF",
      "OpenFF industry benchmark ANI",
      "size transferability neural network potential large molecules",
      "Folmsbee Hutchison"
    ]
  },
  {
    "slug": "noncovalent-interactions",
    "name": "Non-covalent interactions and binding energies",
    "failure_modes": [
      "Dimer interaction energies are inaccurate because training data is mostly single molecules and may carry basis set superposition error",
      "Halogen bonds, cation-pi, anion-pi, pi-stacking and charged hydrogen bonds are described poorly",
      "Dissociation curves have wrong shape: zero beyond the cutoff, artifacts near it, soft repulsive wall",
      "Protein-ligand and host-guest interaction energies show systematic over- or under-binding that grows with size",
      "Many-body polarization and hydrogen-bond cooperativity are missed",
      "NNP interaction energies used as scoring functions fail to rank ligands"
    ],
    "search_terms": [
      "non-covalent interactions benchmark neural network potential",
      "S66x8 ANI-2x AIMNet2 MACE-OFF",
      "protein-ligand interaction energy benchmark neural network potentials PLA15",
      "PLF547",
      "halogen bond machine learning potential",
      "sigma hole neural network potential",
      "cation-pi neural network potential",
      "DES370K",
      "NCIAtlas machine learning",
      "L7 S30L machine learned potential",
      "host-guest binding neural network potential",
      "dimer dissociation curve MLIP",
      "g-xTB vs neural network potentials",
      "basis set superposition error ANI"
    ]
  },
  {
    "slug": "liquids-and-solvation",
    "name": "Liquids, solutions and solvation",
    "failure_modes": [
      "Densities and heats of vaporization of organic liquids are wrong because intermolecular force errors hide under a low total error",
      "Liquid water structure, density and diffusion are wrong, limited by the functional and by gas-phase training",
      "Liquid simulations are unstable: spurious reactions, densification or evaporation, especially in NPT",
      "Ion solvation, ion pairing and electrolyte transport are wrong",
      "Solvation and transfer free energies are inaccurate or too costly to converge",
      "Models do not transfer across temperature, pressure or to interfaces",
      "Viscosity and diffusion are sensitive to small surface errors",
      "No implicit solvent option in most general NNPs"
    ],
    "search_terms": [
      "machine learning force fields for molecular liquids intermolecular",
      "ethylene carbonate ethyl methyl carbonate machine learning force field",
      "liquid density neural network potential benchmark",
      "heat of vaporization MACE-OFF",
      "ANI-2x liquid water",
      "MACE-MP-0 water",
      "universal machine learning potential liquid electrolyte benchmark",
      "BAMBOO electrolyte",
      "hydration free energy neural network potential",
      "solvation free energy machine learned potential",
      "NPT instability machine learning potential",
      "organic liquids foundation model MLIP",
      "UMA water",
      "condensed phase transferability gas-phase trained"
    ]
  },
  {
    "slug": "biomolecules-nnp-mm-free-energies",
    "name": "Biomolecular simulation, NNP/MM and free energy calculations",
    "failure_modes": [
      "Pure-NNP protein and peptide MD is unstable or drifts to wrong structures and wrong secondary-structure balance",
      "Nucleic acids, lipids, sugars, cofactors and metal sites are poorly covered",
      "Cost limits sampling, so free energies and ensembles are not converged",
      "Mechanical embedding leaves ligand-environment interactions at MM level and ignores polarization",
      "Binding and hydration free energies from NNP/MM do not improve consistently over force fields",
      "ANI-2x-based NNP/MM cannot treat charged ligands",
      "End-state corrections from MM to NNP suffer from poor phase-space overlap",
      "Alchemical scaling pushes NNPs into unphysical, untrained geometries",
      "Electrostatic embedding needs specially trained models and can over-polarize at the boundary",
      "Short time steps and constraints interact badly with NNPs (suspected)"
    ],
    "search_terms": [
      "NNP/MM",
      "ML/MM",
      "ANI-2x relative binding free energy",
      "neural network potential binding free energy benchmark",
      "hydration free energy ANI-2x ML/MM correction",
      "end-state correction neural network potential",
      "non-equilibrium switching ANI",
      "mechanical embedding limitation machine learning potential",
      "electrostatic embedding machine learning potential",
      "EMLE",
      "AI2BMD",
      "GEMS",
      "SO3LR protein",
      "MACE-OFF protein",
      "FeNNix-Bio1",
      "AMP-BMS",
      "protein molecular dynamics neural network potential stability",
      "peptide folding machine learned potential",
      "alchemical free energy machine learning potential"
    ]
  },
  {
    "slug": "long-range-and-locality",
    "name": "Long-range interactions and locality",
    "failure_modes": [
      "No Coulomb tail beyond the cutoff: ion pairs, salt bridges and charged-ligand approach are wrong",
      "Truncated dispersion lowers densities and lattice energies and under-binds large complexes",
      "Polarization, dielectric screening and interfaces beyond the cutoff are missing",
      "Non-local charge transfer and through-bond electronic effects beyond the receptive field are missed",
      "Message passing does not give the correct asymptotic behaviour and fails for disconnected fragments",
      "Bolt-on electrostatics double count or depend on poor predicted charges",
      "Counter-evidence: short-range models often suffice for homogeneous neutral liquids"
    ],
    "search_terms": [
      "long-range interactions machine learning interatomic potential failure",
      "short-range machine learning potential electrostatics limitation",
      "nearsightedness neural network potential",
      "4G-HDNNP",
      "LODE long-distance equivariant",
      "latent Ewald summation",
      "LES long-range MLIP",
      "SO3LR",
      "MACE long-range polarizable",
      "distance scaling OMol25",
      "ion pair dissociation neural network potential",
      "message passing receptive field long-range",
      "charge transfer non-local machine learning",
      "Allegro long range",
      "electrostatic interactions machine learned force field review"
    ]
  },
  {
    "slug": "reactions-and-transition-states",
    "name": "Reactions: transition states, barriers and bond breaking",
    "failure_modes": [
      "Barrier heights are off by many kcal/mol when transition-state regions are not in the training data",
      "Transition-state searches fail or converge to wrong saddles because Hessians are poor",
      "Bond dissociation curves and energies are wrong because radicals and open-shell states are out of distribution",
      "Reactive MD shows spurious reactions or misses real ones",
      "Charged and solvated reactions (SN2, proton transfer, enzymes) add charge and long-range errors",
      "Organometallic catalysis is thinly covered",
      "Reaction energies between very different bonding patterns are inconsistent"
    ],
    "search_terms": [
      "Transition1x",
      "RGD1",
      "transition state search neural network potential benchmark",
      "barrier height benchmark machine learning potential",
      "BH9 neural network potential",
      "GMTKN55 neural network potentials",
      "bond dissociation energy benchmark neural network potential",
      "bond dissociation curve MLIP",
      "reactive machine learning potential failure",
      "ANI-1xnr",
      "AIMNet2 reactions",
      "Hessian transition state deep learning potential",
      "nudged elastic band machine learned potential benchmark",
      "universal MLIP reaction barriers",
      "OMol25 reaction barriers",
      "proton transfer neural network potential"
    ]
  },
  {
    "slug": "molecular-crystals",
    "name": "Organic molecular crystals and polymorphs",
    "failure_modes": [
      "Lattice energies miss long-range dispersion and many-body polarization",
      "Polymorph energy differences are smaller than model error, so ranking is unreliable",
      "Crystal structure prediction finds spurious low-energy packings",
      "Gas-phase-trained molecular models do not transfer to periodic crystals and lack stress training",
      "PBE-trained materials models under-bind molecular crystals without dispersion",
      "Phonons, free energies and thermal expansion are inaccurate",
      "Salts, hydrates, co-crystals and zwitterionic crystals add charge and proton-position errors",
      "The reference DFT itself misranks some polymorphs"
    ],
    "search_terms": [
      "molecular crystal machine learned potential benchmark",
      "polymorph ranking neural network potential",
      "crystal structure prediction machine learning interatomic potential",
      "X23 lattice energy MACE",
      "seventh blind test crystal structure prediction machine learning",
      "FastCSP",
      "OMC25",
      "AIMNet2 crystal structure prediction",
      "ANI-2x molecular crystals",
      "universal MLIP molecular crystals",
      "sublimation enthalpy machine learned potential",
      "organic crystal phonons machine learning potential",
      "MACE-MP-0 molecular crystal dispersion"
    ]
  },
  {
    "slug": "optimization-and-vibrations",
    "name": "Geometry optimization, Hessians and vibrational analysis",
    "failure_modes": [
      "Optimizations do not converge on rough, discontinuous or non-conservative surfaces",
      "Optimizations end in spurious minima or on saddle points with imaginary frequencies",
      "Hessians and harmonic frequencies are less accurate than energies and forces, especially low-frequency modes",
      "Universal models systematically soften the surface (under-predict curvature)",
      "Thermochemistry (zero-point energy, entropy, free energy) inherits Hessian errors",
      "IR and Raman spectra need dipole and polarizability models the potential lacks",
      "Soft structural degrees of freedom are poorly reproduced"
    ],
    "search_terms": [
      "geometry optimization neural network potential benchmark convergence imaginary frequencies",
      "Hessian neural network potential accuracy",
      "harmonic vibrational frequencies ANI AIMNet2 MACE-OFF benchmark",
      "systematic softening universal machine learning interatomic potentials",
      "non-conservative forces geometry optimization",
      "eSEN smooth expressive interatomic potentials",
      "phonon benchmark universal machine learning potentials",
      "thermochemistry neural network potential",
      "Hessian training machine learning potential",
      "IR spectra machine learned potential failure",
      "optimizer benchmark NNP"
    ]
  },
  {
    "slug": "md-stability-and-physical-consistency",
    "name": "MD stability and the physical consistency of the surface",
    "failure_modes": [
      "Direct-force models do not conserve energy: drift, heating and wrong ensembles",
      "Holes in the surface at short distances let atoms collapse or fuse",
      "Low force error does not predict stable MD or correct observables",
      "Trajectories that leave the training distribution fail catastrophically",
      "Discontinuities from cutoffs, neighbour lists and grid-based operations",
      "Broken rotational symmetry gives orientation-dependent energies",
      "Unphysical diatomic curves and dissociation limits",
      "Global features break size-consistency for non-interacting subsystems (suspected)",
      "Incomplete representations cannot distinguish some environments",
      "Single precision and large time steps trigger failures"
    ],
    "search_terms": [
      "Forces are not enough benchmark molecular simulations",
      "stability molecular dynamics graph neural network potentials long hot",
      "non-conservative force models dark side",
      "energy conservation machine learning interatomic potential direct forces",
      "MLIP Arena",
      "holes potential energy surface machine learning potential",
      "repulsion ZBL MACE short range",
      "broken symmetries machine learning potential",
      "stability-aware training StABlE",
      "energy drift Orb EquiformerV2",
      "homonuclear diatomics universal MLIP",
      "size consistency machine learning potential"
    ]
  },
  {
    "slug": "out-of-distribution-and-uncertainty",
    "name": "Out-of-distribution chemistry, coverage and uncertainty",
    "failure_modes": [
      "Unsupported elements are rejected or handled silently wrong",
      "Unusual bonding (strained rings, hypervalent centres, organometallics, reactive intermediates) is out of distribution",
      "High-energy, compressed or unrelaxed geometries are out of distribution",
      "Systems larger than the training molecules degrade accuracy",
      "Uncertainty estimates are over-confident and weakly correlated with error; many models have none",
      "Fine-tuning causes forgetting and still needs DFT data",
      "More data and larger models do not close systematic gaps (suspected)"
    ],
    "search_terms": [
      "distribution shift machine learning force fields",
      "out-of-distribution machine learning interatomic potential",
      "uncertainty quantification neural network potential overconfident",
      "ensemble uncertainty calibration interatomic potential",
      "transferability foundation model interatomic potential",
      "fine-tuning foundation model catastrophic forgetting interatomic",
      "extrapolation neural network potential failure",
      "scaling machine learning interatomic potentials limits",
      "chemical space coverage dataset bias",
      "organometallic neural network potential benchmark",
      "transition metal complexes OMol25 benchmark"
    ]
  },
  {
    "slug": "reference-data-and-level-of-theory",
    "name": "Reference data quality and level of theory",
    "failure_modes": [
      "Models inherit DFT errors: delocalization error, dispersion choice, single-reference failure",
      "Small basis sets give superposition error and poor anions",
      "PBE-level universal models lack dispersion, over-structure water and lower barriers",
      "Numerical noise and wrong-state SCF solutions in labels; non-zero net forces",
      "Datasets that mix levels of theory or settings give inconsistent targets",
      "Sampling bias toward near-equilibrium gas-phase structures",
      "Comparisons with experiment mix model, reference and sampling errors"
    ],
    "search_terms": [
      "How accurate are DFT forces molecular datasets",
      "net force error ANI-1x SPICE Transition1x",
      "dataset label noise interatomic potential",
      "SPICE dataset errors",
      "OMol25 dataset limitations",
      "level of theory machine learning potential transfer learning",
      "multi-fidelity interatomic potential",
      "delocalization error machine learned potential",
      "basis set superposition error ANI training data",
      "PBE water MACE-MP-0",
      "dataset quality universal interatomic potentials",
      "MPtrj GGA+U inconsistency"
    ]
  },
  {
    "slug": "benchmarks-and-reporting",
    "name": "Benchmarks, metrics and reporting",
    "failure_modes": [
      "Energy and force test errors do not predict downstream chemical accuracy",
      "Train-test leakage from random splits of trajectories or conformers",
      "Saturated or flawed benchmarks (MD17) and leaderboards that reward the wrong thing",
      "Equilibrium-only benchmarks say nothing about reactions, strain or MD",
      "Comparison with training-level DFT hides reference error; comparison with experiment mixes error sources",
      "Cost, crashes and limitations are under-reported",
      "Changing checkpoints and versions hurt reproducibility (suspected)"
    ],
    "search_terms": [
      "benchmark machine learning interatomic potentials beyond energy force errors",
      "MLIP Arena",
      "LAMBench",
      "MLIPAudit",
      "revised MD17",
      "Matbench Discovery limitations",
      "GMTKN55 benchmark neural network potentials",
      "universal interatomic potentials experimental benchmark",
      "data leakage molecular dynamics dataset split",
      "foundation model interatomic potential evaluation practical",
      "low force error does not guarantee",
      "benchmark report neural network potentials blog"
    ]
  }
]
```
