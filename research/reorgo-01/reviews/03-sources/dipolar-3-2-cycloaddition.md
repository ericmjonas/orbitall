# Sources for dipolar-3-2-cycloaddition

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/dipolar-3-2-cycloaddition.yaml`](../../reactions/v3/dipolar-3-2-cycloaddition.yaml). Not checked by a
person.*

## Example 1: methyl tiglate + diazomethane → cis-dimethyl pyrazoline

- **Sources added:** Wikipedia, Diazoalkane 1,3-dipolar cycloaddition: analogous (diazomethane with trans-diethyl glutaconate), read.
- **What the source says:** "The reaction product of a cycloaddition between diazomethane and trans-diethyl glutaconate is a 1-pyrazoline."; "The reaction is also a syn addition, and the configuration in the dipolarophile is preserved."; the page says "the diazo terminal nitrogen atom bonds exclusively to the alpha-carbon of the ester." That regiochemistry agrees with the example's note that the diazomethane carbon bonds to the β-carbon. No solvent is given.
- **Considered and rejected:** Wikipedia, 1,3-dipolar cycloaddition: says the reactions are stereospecific in the dipolarophile and lists a reference titled "The Stereospecificity of Diazomethane Cycloadditions", but its text doesn't name methyl tiglate. Org. Synth. title search for "diazomethane pyrazoline" found only preparations of diazomethane.
- **Changes to the example:** None.

## Example 2: benzyl azide + phenylacetylene → 1-benzyl-4-phenyl-1H-1,2,3-triazole

- **Sources added:** Molecules 2019, 24, 2085 (doi 10.3390/molecules24112085, read at PMC6600419): analogous (benzyl azide with prop-2-ynyl diphenylphosphinate), read. Org. Synth. 2011, 88, 238, "Cu-CATALYZED AZIDE-ALKYNE CYCLOADDITION: PREPARATION OF TRIS((1-BENZYL-1H-1,2,3-TRIAZOLYL)METHYL)AMINE" (doi 10.15227/orgsyn.088.0238): analogous, not read.
- **What the source says:** Molecules paper, section 3.6: the azide and alkyne "were suspended in a mixture of tBuOH/H2O (4:1) (2 mL)"; "To this 7.5 mg (0.03 mmol) of CuSO4·5H2O and 20 mg (0.1 mmol) of sodium ascorbate were added."; "The mixture was stirred at 60 °C for 10 min." In its optimization text, at room temperature with 5 mol% CuSO₄·5H₂O and 30 mol% sodium ascorbate, "it was complete after 1 h" and the product "was obtained in a yield of 84%".
- **Considered and rejected:** Wikipedia, Azide-alkyne Huisgen cycloaddition: general only; it names CuSO₄, sodium ascorbate and tBuOH–water mixtures, and a thermal example giving "a mixture of 1,4-adduct (3a) and 1,5-adduct (3b) at 98 °C in 18 hours", but not this pair. Org. Synth. 2013, 90, 96 (ruthenium-catalyzed, 1,5-triazoles): a different catalyst and regiochemistry. Two web searches of PMC and Beilstein for this exact pair found no procedure. The session's web-search limit ran out partway through this batch, so later searching was only Crossref title searches and fetches of pages already found.
- **Changes to the example:** None.

## Needs a person

- Example 2 is the model reaction of the original CuAAC paper (Rostovtsev, Green, Fokin and Sharpless, Angew. Chem. 2002), which is not open access. A person could add it.
- Example 1 has no source for methyl tiglate itself. The Wikipedia page cites a paper titled "The Stereospecificity of Diazomethane Cycloadditions", which may be the source of the tiglate and angelate pair.
- Org. Synth. 2011, 88, 238 is worth reading for checked CuAAC conditions with benzyl azide.
