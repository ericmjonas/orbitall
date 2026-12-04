# ChatGPT (gpt-6.2-astra): review of alkyne-hydroboration-oxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/alkyne-hydroboration-oxidation.yaml`](../../reactions/v1/alkyne-hydroboration-oxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 53 s (2397 input and 1968 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `steps[4]` — “The enol (or enolate) is protonated on carbon by water, giving the aldehyde.” The enol and enolate are not interchangeable in this step. Carbon protonation of the **enolate** forms the neutral carbonyl compound; carbon protonation of a neutral enol would instead give a protonated carbonyl. **Corrected text:** “If hydrolysis releases the enol, hydroxide removes its O–H proton to give the enolate. Water protonates the enolate at carbon, forming the carbonyl compound and regenerating hydroxide.” Tag both steps `proton-transfer`. The carbonyl compound is an aldehyde in the terminal example and a ketone in the internal example. **Confidence: high.**

2. `summary`, `outcome.regiochemistry`, `related[1].note` — “Boron on the less substituted carbon” is presented as the rule for alkynes generally. In an ordinary internal alkyne, *each* alkyne carbon bears one carbon substituent. Also, the methyl-ketone contrast applies to a **substituted terminal alkyne**, not to all alkynes; even acetylene gives acetaldehyde on Hg²⁺-catalyzed hydration. **Corrected text:** “For R–C≡CH (R = alkyl or aryl), boron adds preferentially at the terminal carbon; oxidation and tautomerization give R–CH₂–CHO. Hg²⁺-catalyzed hydration instead gives R–CO–CH₃. A symmetrical internal alkyne gives one ketone; an unsymmetrical internal alkyne can give two regioisomeric ketones, with selectivity depending on the substituents.” Keep the `contrast` relation. **Confidence: high.**

3. `outcome.stereochemistry` — “The product has none” confuses loss of the reacting double bond’s geometry with absence of stereochemistry in the molecule. **Corrected text:** “Syn addition to R–C≡CH gives the (E)-alkenylborane R–CH=CH–BR′₂. R outranks H at one end and B outranks H at the other; R and B are opposite because the newly added H and B are on the same face. Tautomerization removes this E/Z element; it does not imply loss of unrelated stereochemistry.” Hexanal and hexan-3-one are both achiral, so neither needs an R/S, racemic, or meso label. **Confidence: high.**

4. `steps[0]`, `examples[0].notes` — “The bulky groups on boron stop a second addition” is too absolute, and “unless it is in excess” makes excess alkyne sound like a guarantee. The second addition is attack by **another B–H reagent** on the product C=C, not a second use of the spent B–H bond. **Corrected text:** “Bulky Sia₂BH favors monohydroboration by hindering hydroboration of the resulting alkenylborane. Double hydroboration can compete, including with BH₃ or 9-BBN; reagent choice and relative concentrations matter. It is excess *alkyne*, not excess borane, that favors capture of B–H by starting material.” **Confidence: high** for the mechanistic distinction; **medium** for generalizing the effect of concentrations across reagents.

## Suggestions

1. `steps[0].via` — The `(E)-alkenylborane` is correctly identified as an **intermediate** for the terminal example, not as the four-center transition state. **Suggested addition:** “The four-center transition state leads directly to the alkenylborane, without a vinyl cation.” Identify this step as drawn for the terminal example; `concerted-addition` is correct. **Confidence: high.**

2. `steps[1–3]` — The peroxide addition, migration, and hydrolysis are in the right order and have suitable primitives, but the origin of the new C–O bond is easy to miss. **Suggested text:** “Hydroxide deprotonates H₂O₂ to form HOO⁻ (`proton-transfer`). HOO⁻ adds to boron (`nucleophilic-addition`). The alkenyl group migrates to the **boron-bound peroxide oxygen** as the O–O bond breaks and OH⁻ departs (`1-2-shift`), retaining alkene geometry. Hydrolysis at boron releases the organic enol/enolate (`ligand-exchange`).” The other B–C groups can also undergo oxidation; they need not migrate in a prescribed order. If the released species is drawn as an enolate, label `steps[3].via` accordingly. **Confidence: high.**

3. `examples[0–1]` — Both substrate–product assignments and names are correct. In particular, reversing the orientation of addition to hex-3-yne gives **the same** hexan-3-one, not a second ketone. **Suggested addition:** “Use approximately one B–H equivalent of Sia₂BH for monohydroboration in dry THF; add aqueous base and peroxide only in the subsequent oxidation.” The listed cooling-to-room-temperature conditions for the first example are reasonable, and the aqueous oxidation already supplies the hydrolytic workup. **Confidence: high.**

4. `evidence[0–1]` — Both observations are established. The first inference needs the stereochemistry of the *probe*; the second needs the connectivity of the migration. **Suggested text:** “Acetic-acid protonolysis replaces vinyl C–B by C–H with retention of alkene geometry. Thus the (Z)-alkene obtained from an ordinary internal alkyne reports syn H/B addition. In oxidative workup, oxygen takes the position previously occupied by boron; the aldehyde rather than methyl-ketone product therefore reports terminal borylation.” **Confidence: high.**

5. `competes_with`, `fails_when` — Second hydroboration and reaction with other functional groups are real concerns, but steric bulk is not an on/off switch, and incompatibility need not mean that no alkyne reacts. **Suggested text:** “Further hydroboration consumes the alkenylborane. Other borane-reactive groups can consume reagent or be modified; for example, a free carboxylic acid consumes B–H, and an aldehyde can be reduced. Consider protection or another route if those groups must survive.” **Confidence: high.**

6. `safety` — The hydrogen warning is useful for the hydride reagents; it should not be generalized to every organoborane intermediate. **Suggested text:** “The B–H reagents are flammable and can evolve H₂ on contact with water. Handle the hydroboration under dry, inert conditions; the subsequent peroxide oxidation can be exothermic.” **Confidence: high.**

## Claims I couldn't verify

None.
