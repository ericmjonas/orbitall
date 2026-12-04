# ChatGPT (gpt-6.2-astra): review of horner-wadsworth-emmons

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/horner-wadsworth-emmons.yaml`](../../reactions/v1/horner-wadsworth-emmons.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 37 s (2247 input and 1468 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary` — “The E-selective partner of the Wittig reaction” implies a general stereochemical contrast that does not hold. The ester-stabilized Wittig ylide corresponding to the phosphonate in the examples also generally favors the E product with aldehydes. **Corrected text:** “Standard phosphonoacetates usually favor E enoates with aldehydes. In the Wittig reaction, unstabilized ylides commonly favor Z alkenes, whereas ester-stabilized ylides commonly favor E alkenes.” **Confidence: high.**

2. `outcome.regiochemistry` — “The new C=C forms exactly where the C=O was” identifies only one end of the double bond and obscures which reagent supplies the other carbon. **Corrected text:** “The new C=C joins the former aldehyde or ketone carbonyl carbon to the carbon deprotonated on the phosphonate reagent. With a phosphonoacetate, these become the β and α carbons of the enoate, respectively.” **Confidence: high.**

3. `outcome.stereochemistry`, `steps[1]` — “The first addition is reversible” and “lets the two diastereomeric adducts equilibrate” present equilibration as an established, general explanation. Reversibility can contribute to E selectivity, but its extent relative to onward reaction depends on the substrates and conditions. Moreover, cyclohexanone in `examples[1]` does not give such a pair of diastereomeric addition products. **Corrected text for `steps[1]`:** “The phosphonate anion attacks the carbonyl carbon to give an alkoxide. With benzaldehyde and a phosphonoacetate, two relative configurations of this adduct are possible; if addition is reversible, they can interconvert by dissociation and readdition.” **Corrected outcome:** “Standard dialkyl phosphonoacetates usually favor E enoates with aldehydes. Selectivity depends on the relative rates of addition, reverse addition and onward reaction of the stereoisomeric adducts.” **Confidence: high.**

4. `evidence[0]` — The Still–Gennari reversal of selectivity is real, but “speeds the elimination and gives the Z-alkene instead. So …” conflates an experimental outcome with its mechanistic interpretation. Changing the phosphonate alone is not a general prescription for Z selectivity, and observing Z does not prove that ordinary HWE adducts equilibrate. **Corrected text:** “Bis(2,2,2-trifluoroethyl) phosphonoacetates commonly favor Z enoates with aldehydes under Still–Gennari conditions (typically KHMDS and 18-crown-6 in cold THF). This is consistent with faster onward trapping of the kinetically favored adduct relative to reverse addition; the product geometry alone does not establish those rates.” **Confidence: high.**

5. `fails_when[1]` — An acidic O–H is described as a group that NaH or the carbanion “attack,” under a heading that implies failure. The issue is proton transfer, not nucleophilic addition, and a free O–H is not an absolute exclusion. **Corrected text:** “Protic groups can consume NaH or, if sufficiently acidic, protonate the phosphonate anion. Protection or adjustment of the base charge and procedure may be needed.” **Confidence: high.**

## Suggestions

1. `examples[0].product`, `examples[1].product`, `competes_with` — Both product structures and names are correct. Make explicit why “the Z-alkene, as a minor product” is relevant only to the first example. **Suggested text:** “In ethyl cinnamate, CO₂Et outranks H at C2 and phenyl outranks H at C3. These groups are opposite in the major product, so it is E; Z is a possible minor product. In ethyl 2-cyclohexylideneacetate, the two ring paths from the alkene carbon are equivalent, so no E/Z designation or competing Z isomer exists.” Neither product has an R/S center. **Confidence: high.**

2. `steps[2]`, `steps[3]` — The ring closure, fragmentation, order and primitive tags are suitable. “Oxaphosphetane” alone misses a useful distinction from the Wittig intermediate. **Suggested text:** “The alkoxide attacks phosphorus to give an **anionic, pentacoordinate oxaphosphetane**. Its stereospecific cycloreversion breaks the ring C–P and C–O bonds, forming C=C and, for the diethyl phosphonates shown, diethyl phosphate anion.” The aldehyde or ketone oxygen thus leaves in the phosphate, not in water. **Confidence: high.**

3. `examples[*].reagents`, `examples[*].solvent`, `safety` — NaH in dry THF is suitable for both examples; the H₂ warning is correct. The reagent list does not indicate the usual order or workup. **Suggested text:** “Form the phosphonate anion with NaH in dry THF before adding the carbonyl compound. Allow for hydrogen evolution and keep ignition sources away. After reaction, cautiously quench any residual hydride before aqueous extraction; the phosphate salt partitions into the aqueous phase.” No special temperature is essential to the identity or stereochemical assignment of either example. **Confidence: high.**

4. `summary`, `fails_when[0]` — The nucleophilicity comparison and the warning about unstabilized phosphonates are useful for the standard reaction, but their scope matters. **Suggested text:** “Phosphonoacetate anions can olefinate ketones for which ester-stabilized Wittig ylides are sluggish; hindered ketones can still react poorly. Without an anion-stabilizing substituent, deprotonation is harder under the stated conditions, and even if addition occurs, the adduct need not fragment readily.” **Confidence: high.**

## Claims I couldn't verify

None.
