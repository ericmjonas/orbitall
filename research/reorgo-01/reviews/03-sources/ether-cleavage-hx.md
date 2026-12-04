# Sources for ether-cleavage-hx

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/ether-cleavage-hx.yaml`](../../reactions/v3/ether-cleavage-hx.yaml). Not checked by a
person.*

## Example 1: anisole → phenol + bromomethane

- **Sources added:** Molecules 2023, 28, 2657 (10.3390/molecules28062657), a review, read on PMC (PMC10056990). Analogous (4-(3-methoxyphenoxy)benzoic acid); read.
- **What the source says:** "4-(3-hydroxyphenoxy) benzoic acid was synthesized from 4-(3-methoxyphenoxy) benzoic acid by refluxing it with 48% hydrogen bromide in acetic acid." (The section on demethylation; it also mentions BBr₃ "as a dealkylating agent", which agrees with the example's note.)
- **Considered and rejected:** Org. Synth. 1977, 56, 44, "DEMETHYLATION OF METHYL ARYL ETHERS: 4-ETHOXY-3-HYDROXYBENZALDEHYDE": the title doesn't name the reagent. Org. Synth. 1979, 59, 35 uses iodotrimethylsilane, a different reagent. PMC2788676 (48% HBr with and without acetic acid) could not be read: PMC returned a browser check. The LibreTexts and Wikipedia pages on ether cleavage don't mention anisole.
- **Changes to the example:** None.

## Example 2: tert-butyl ethyl ether → 2-iodo-2-methylpropane + ethanol

- **Sources added:** LibreTexts (Morsch et al.), section 18.3, "Reactions of Ethers: Acidic Cleavage". Analogous (tert-butyl methyl ether); read. A textbook, so secondary.
- **What the source says:** A figure description: "2-methoxy-2-methylpropane reacts with HI to produce methanol and (CH3)C plus", "which produces 2-methylprop-1-ene by elimination of the proton or produces 2-iodo-2-methylpropane with SN 1 attack." No amounts, solvent or temperature.
- **Considered and rejected:** Wikipedia's "Ether cleavage" describes the same path for methyl tert-butyl ether with bromide, also without conditions. No Org. Synth. title fit.
- **Changes to the example:** None.

## Example 3: (R)-2-methoxybutane → (R)-butan-2-ol + iodomethane

- **Sources added:** The same LibreTexts page. Analogous (ethyl isopropyl ether with HBr); read.
- **What the source says:** "when ethyl isopropyl ether is cleaved with hydrobromic acid the products isopropyl alcohol and bromoethane are produced"; "The bromide nucleophile preferably attacks the ether's ethyl substituent because it is less hindered (1o)".
- **Considered and rejected:** The page has no 2-methoxybutane example and no chiral ether. No Org. Synth. title fit.
- **Changes to the example:** None.

## Needs a person

Example 3 is a teaching example: no source shows retention at C2 for (R)-2-methoxybutane itself, and none gives conditions (1 equiv of aqueous HI) for examples 2 or 3. Wikipedia says of HX cleavage in general that "the reaction is slow and requires heat", while examples 2 and 3 give no temperature. Org. Synth. 1977, 56, 44 is worth a look to see which reagent it uses.

*Limits of this search: the session's web-search budget ran out partway, and pmc.ncbi.nlm.nih.gov began answering with a browser check, so several open-access papers found by search could not be read.*
