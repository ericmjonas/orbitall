# Sources for diels-alder

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/diels-alder.yaml`](../../reactions/v3/diels-alder.yaml). Not checked by a
person.*

## Example 1: cyclopentadiene + maleic anhydride → endo anhydride

- **Sources added:**
  - LibreTexts (OpenStax Organic Chemistry) 14.5, "Characteristics of the Diels–Alder Reaction". Secondary; close (no solvent or temperature given); read.
  - Org. Synth. 1993, 71, 30, "ENANTIOSELECTIVE, CATALYTIC DIELS-ALDER REACTION: (1S-endo)-3-(BICYCLO[2.2.1]HEPT-5-EN-2-YLCARBONYL)-2-OXAZOLIDINONE" (10.15227/orgsyn.071.0030). Analogous (an endo adduct of cyclopentadiene with another dienophile, catalyzed); not read.
- **What the source says:**
  - OpenStax 14.5, text description of the scheme: "A reaction shows 1,3-cyclopentadiene reacting with maleic anhydride to form endo product. Exo product is not formed." Also: "At room temperature, 1,3-cyclopentadiene dimerizes."
- **Considered and rejected:**
  - Wikipedia "Nadic anhydride": says only that "the addition of maleic anhydride to cyclopentadiene" "gives mostly the endo isomer"; no conditions, and the LibreTexts page covers it.
  - J. Chem. Educ. paper on himic anhydride (PMC8675133): PMC returned a browser check on two tries, so it was not read and is not cited.
  - Org. Synth. 1952, 32, 41, "CYCLOPENTADIENE AND 3-CHLOROCYCLOPENTENE": about the diene, not the cycloaddition.
  - Org. Synth. 2000, 77, 254, "CYCLOPROPENE: ... ITS DIELS-ALDER REACTION WITH CYCLOPENTADIENE": further from this example than the 1993 procedure.
- **Changes to the example:** None.

## Example 2: buta-1,3-diene + dimethyl fumarate → trans diester

- **Sources added:**
  - LibreTexts (OpenStax Organic Chemistry) 14.5. Secondary; analogous (methyl (Z)- and (E)-2-butenoate); read.
  - Org. Synth. 1978, 58, 163, "2-TRIMETHYLSILYLOXY-1,3-BUTADIENE AS A REACTIVE DIENE: DIETHYL trans-4-TRIMETHYLSILYLOXY-4-CYCLOHEXENE-1,2-DICARBOXYLATE" (10.15227/orgsyn.058.0163). Analogous (a trans cyclohexene-1,2-diester from a substituted butadiene); not read.
  - Org. Synth. 1950, 30, 93, "cis-Δ4-TETRAHYDROPHTHALIC ANHYDRIDE" (10.15227/orgsyn.030.0093). Analogous (butadiene with a cis dienophile, maleic anhydride); not read.
- **What the source says:**
  - OpenStax 14.5, text descriptions of the schemes: "The first reaction shows 1,3-butadiene reacting with methyl (Z)-2-butenoate to yield a cis product." "The second reaction shows 1,3-butadiene reacting with methyl (E)-2-butenoate to yield trans product."
- **Considered and rejected:**
  - Org. Synth. 1950, 30, 29, "DIETHYL cis-Δ4-TETRAHYDROPHTHALATE AND DIETHYL cis-HEXAHYDROPHTHALATE": the title suggests an esterification and a hydrogenation, not a cycloaddition.
- **Changes to the example:** None.

## Example 3: isoprene + methyl acrylate → "para" adduct

- **Sources added:**
  - Org. Synth. 2002, 78, 160, "[4+2] CYCLOADDITION OF 1-DIMETHYLAMINO-3-tert-BUTYLDIMETHYLSILOXY-1,3-BUTADIENE WITH METHYL ACRYLATE: 4-HYDROXYMETHYL-2-CYCLOHEXEN-1-ONE" (10.15227/orgsyn.078.0160). Analogous (the same dienophile with another unsymmetrical diene); not read.
- **What the source says:** Not read; title only.
- **Considered and rejected:**
  - Org. Synth. 1995, 72, 86, "(1R)-1,3,4-TRIMETHYL-3-CYCLOHEXENE-1-CARBOXALDEHYDE": from its name the diene is symmetrical, so it can't show regiochemistry.
  - Org. Synth. search "isoprene methyl acrylate": nothing closer.
- **Changes to the example:** None.

## Needs a person

- Example 1's solvent (ethyl acetate and hexane) and temperature have no read source. The himic anhydride paper on PMC (PMC8675133) may have them, but couldn't be fetched.
- Example 3 has no read source for the regioisomer ratio, or for the note's claim about AlCl₃.
- Org. Synth. 1950, 30, 93 and 1978, 58, 163 are worth reading to confirm the conditions (sealed vessel, solvent) for butadiene cycloadditions in example 2.
