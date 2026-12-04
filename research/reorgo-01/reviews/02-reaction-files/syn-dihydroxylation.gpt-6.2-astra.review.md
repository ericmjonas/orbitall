# ChatGPT (gpt-6.2-astra): review of syn-dihydroxylation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/syn-dihydroxylation.yaml`](../../reactions/v1/syn-dihydroxylation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 44 s (2325 input and 1461 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `steps[1].text` — Both say that hydrolysis releases a “cis diol.” **Syn** describes the addition; **cis** describes a relative configuration and is not a general descriptor for an acyclic diol. **Corrected text:** “Hydrolysis releases the vicinal diol without breaking either newly formed C–O bond. The addition is syn; for cyclohexene, the product is the cis diol.” **Confidence:** high.

2. `steps[1]`, `steps[1].primitives` — The step combines ester hydrolysis and catalyst reoxidation under `ligand-exchange` and makes “hydrolysis, then oxidation” sound obligatory. The tag fits hydrolysis at Os, but does not describe the net two-electron oxidation. Reoxidation can also occur before diol release. **Corrected text:** “Water-mediated ligand exchange at osmium releases the diol. Catalyst turnover requires oxygen transfer from NMO to Os(VI), regenerating Os(VIII) and producing N-methylmorpholine.” Tag the hydrolysis `ligand-exchange` and describe turnover separately in the summary; neither `electron-transfer` nor `atom-transfer` as defined here describes this oxygen transfer. **Confidence:** high.

3. `outcome.stereochemistry` — “OsO₄ adds to the less hindered face” presents a preference as a rule. Syn addition fixes the relationship *between the two new C–O bonds*; it does not, by itself, select a face. **Corrected text:** “Either face can react. When the faces are diastereotopic, the less hindered face is often favored, but facial selectivity is substrate-dependent.” **Confidence:** high.

4. `competes_with[0]` — Warm or acidic permanganate is a different oxidizing system, not a competing reagent or pathway in the stated OsO₄/NMO reaction. **Corrected text:** Move this to a contrast: “Vigorous permanganate oxidation can proceed beyond the vicinal diol to oxidative C–C cleavage; cleavage is not the normal Upjohn outcome.” **Confidence:** high.

5. `evidence[0]` — “Cyclic alkenes give only cis diols” overgeneralizes an established observation for ordinary **cis** endocyclic double bonds. A trans-cycloalkene does not have the same stereochemical mapping. **Corrected text:** “Cyclohexene gives cis-cyclohexane-1,2-diol rather than the trans isomer, demonstrating same-face oxygen delivery.” This observation establishes syn stereochemistry, not by itself concertedness. **Confidence:** high.

6. `safety[0]` — “OsO₄ … as K₂OsO₄” conflates two compounds and oxidation states. **Corrected text:** “OsO₄ is volatile and highly toxic, particularly hazardous to the eyes, and is often dispensed in solution. Potassium osmate(VI) dihydrate, K₂OsO₄·2H₂O, is a less volatile catalyst precursor, not a salt form of OsO₄. Under oxidizing conditions it generates active Os(VIII), so OsO₄ precautions still apply.” **Confidence:** high.

## Suggestions

1. `examples[0].product`, `examples[1].product`, `examples[1].notes` — Both product assignments are correct. **Suggested addition:** “In both products, the CIP order at each new center is OH > carbon bearing the other OH > the other carbon substituent > H. The cis cyclohexanediol is meso, (1R,2S); the diol from (Z)-but-2-ene is meso, (2R,3S). In each case reversing the numbering describes the same molecule, not its enantiomer. Epoxidation of that same Z alkene **followed by aqueous epoxide opening** instead gives the racemic (2R,3R)/(2S,3S) pair.” The opening, not epoxidation, is what changes the overall outcome to anti. **Confidence:** high.

2. `also_known_as`, `examples[*].reagents`, `examples[*].solvent` — The listed reagents and aqueous acetone are appropriate. “Upjohn” names the catalytic NMO protocol in particular, not all OsO₄ dihydroxylations. **Suggested addition:** “Upjohn conditions: catalytic OsO₄, stoichiometric N-methylmorpholine N-oxide (NMO), aqueous acetone; ambient temperature is customary. A reducing quench such as aqueous sulfite is commonly used to destroy residual oxidizing osmium species before isolation.” The quench is distinct from NMO-mediated catalyst turnover. **Confidence:** high.

3. `fails_when[0]` — The stated trend is useful, but slow reaction is not necessarily failure. **Suggested text:** “Strongly electron-poor or sterically shielded alkenes can react slowly or give incomplete conversion under standard conditions.” **Confidence:** high.

4. `evidence[1]`, `evidence[2]`, `steps[0]` — Both evidence lines are recognizable. Isolation of donor-ligated osmate esters supports the **intermediate** assignment; it does not distinguish all routes to that ester. **Suggested addition:** “Alkene-carbon kinetic isotope effects, interpreted with calculated transition structures, favor direct [3+2] formation of the five-membered osmate(VI) ester over initial [2+2] formation of an osmaoxetane followed by rearrangement.” The `cycloaddition` tag and Os(VIII) → Os(VI) assignment are correct. **Confidence:** high.

5. `related[0].note` — All four `contrast` relations fit the named reactions. “The other diastereomer” is useful for cyclohexene but is not general: the butene example gives an enantiomeric pair by the anti route, and some alkenes give no distinct syn/anti products. **Suggested text:** “Anti rather than syn delivery; for cyclohexene this gives trans- rather than cis-cyclohexane-1,2-diol.” **Confidence:** high.

## Claims I couldn't verify

None.
