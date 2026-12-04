# ChatGPT (gpt-6.2-astra): review of eas-sulfonation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/eas-sulfonation.yaml`](../../reactions/v1/eas-sulfonation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 19 s (2128 input and 917 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `steps[0–2]` — The file gives the same σ complex for attack on SO₃ and on HSO₃⁺, then requires a final protonation in both cases. This does not conserve charge on the HSO₃⁺ pathway. **Correction:** With neutral SO₃, `electrophilic-addition` gives a zwitterionic σ complex: the ring bears a positive charge and the attached group is SO₃⁻. The two `proton-transfer` steps shown are then a consistent textbook route: ring deprotonation restores aromaticity, and O-protonation gives ArSO₃H. With HSO₃⁺, `electrophilic-addition` instead gives a **cationic** σ complex already bearing SO₃H. Ring deprotonation gives ArSO₃H directly; omit the last step on that branch. **Confidence: high.**

2. `evidence[1]` — A kinetic isotope effect in aromatic sulfonation is an established observation, but it does not establish that the σ complex loses SO₃ “about as fast as” it loses H⁺. **Correction:** “Sulfonation can show a primary H/D kinetic isotope effect. If σ-complex formation is reversible, cleavage of the ring C–H or C–D bond can influence the observed rate of product formation. In ordinary aromatic nitration, that cleavage usually follows the rate-determining step.” No particular equality of rates is required. **Confidence: high.**

3. `related[0–1].relation` — Both nitration and bromination are labeled `variant`. They share the electrophilic aromatic substitution mechanism but are different transformations, not alternative ways to sulfonate an arene. **Correction:** Use `contrast` for both links. **Confidence: high.**

## Suggestions

1. `outcome.regiochemistry` — “Toluene gives mainly the para product” omits the important ortho product and makes the selectivity sound independent of conditions. **Suggested text:** “All positions in benzene are equivalent. Toluene gives mainly ortho- and para-toluenesulfonic acids; para is often favored, but the proportions depend on temperature and the sulfonating medium.” **Confidence: high.**

2. `examples[1].notes` — The excess-water explanation is right, but benzene itself has no substituent relative to which a site is *para*. **Suggested text:** “Hot dilute aqueous acid converts benzenesulfonic acid back to benzene. For a blocking-group application, start instead with para-toluenesulfonic acid: the para site relative to methyl is occupied, and the sites ortho to methyl are also meta to SO₃H. After substitution at one of those sites, desulfonation removes the block.” This distinguishes blocking a site from SO₃H *directing* an electrophile ortho. **Confidence: high.**

3. `evidence[0]` — Replacement of SO₃H by D in deuterated acid is consistent with the reverse mechanism. The evidence is easier to interpret if the incoming atom and the limits of the labeling result are explicit. **Suggested text:** “In D₂SO₄/D₂O, D can add to the ring carbon bearing SO₃H. Loss of the sulfur substituent restores aromaticity with D at that carbon. Acid-catalyzed H/D exchange can also label other positions, so labeling need not be exclusive to the ipso site.” **Confidence: high.**

4. `competes_with`, `fails_when` — Both correctly identify hot aqueous acid as a condition for desulfonation, but “the group comes off” sounds unconditional. **Suggested text:** “Hot, dilute aqueous acid favors desulfonation; the ease of removal depends on the arene and the conditions. An arylsulfonic acid is therefore not a reliable permanent substituent under desulfonating conditions.” **Confidence: high.**

## Claims I couldn't verify

None.
