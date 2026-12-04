# ChatGPT (gpt-6.2-astra): review of carbodiimide-amide-coupling

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/carbodiimide-amide-coupling.yaml`](../../reactions/v1/carbodiimide-amide-coupling.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 36 s (2323 input and 1501 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `also_known_as` — “Steglich esterification (with an alcohol and DMAP)” is a related reaction, not another name for amide formation. “Peptide coupling” is an application, and not all peptide couplings use carbodiimides. **Corrected text:** “Carbodiimide-mediated amidation; carbodiimide-mediated peptide coupling when the partners are amino acid or peptide derivatives.” Classify Steglich esterification as a `variant` if linked. **Confidence: high.**

2. `summary` — “An additive such as HOBt turns this into an active ester, which the amine then attacks” presents one valid pathway as the general mechanism; “this is how peptides and most amides in medicinal chemistry are made” also overstates the scope of this particular method. **Corrected text:** “Under ordinary coupling conditions an acid and an amine favor salt formation rather than direct amidation. DCC or EDC activates the acid as an O-acylisourea. The free amine can attack its acyl carbon directly, or HOBt can intercept it to form an OBt ester that undergoes aminolysis. This is one common method of making peptide bonds and other amides without an acid chloride.” **Confidence: high.**

3. `summary`, `steps[2]` — “Whose urea is a good leaving group” and “the tetrahedral intermediate expels the urea” conflate the O-linked isourea moiety with the final urea by-product. The step as tagged also omits the proton transfer needed when starting with neutral HOBt. **Corrected text:** “The oxygen nucleophile from HOBt attacks the **acyl** carbon of the O-acylisourea. Collapse of the tetrahedral intermediate cleaves the acyl–O(isourea) bond. Proton transfer and reorganization of the isourea-derived fragment give the substituted urea; the acyl product is the OBt ester.” Use `[nucleophilic-addition, tetrahedral-collapse, proton-transfer]`; no unique ordering of the proton transfers need be implied. **Confidence: high.**

4. `steps[4]` — “HOBt leaves, and loss of the N–H proton gives the amide” fails to account for the proton on departing neutral HOBt. After attack by a neutral amine, the tetrahedral intermediate has positive charge on nitrogen and negative charge on the former carbonyl oxygen. **Corrected text:** “In one charge-balanced sequence, the oxyanion reforms C=O and expels OBt⁻. Proton transfer from the protonated amide gives the neutral amide and HOBt.” The existing tags fit this sequence. **Confidence: high.**

5. `related[1].relation` — `contrast` does not describe the stated connection to Boc protection: it prepares the protected acid used in the example rather than offering a contrasting way to form the peptide bond. **Corrected text:** `previous-step` — “Boc protection of L-phenylalanine supplies the N-protected acid for this example.” **Confidence: high.**

6. `evidence[0]` — “Is isolated when no amine or additive is present” makes isolation sound like a general outcome of omitting the trap. N-acylurea formation and isolation are established, but the O-acylisourea has other fates, including interception by carboxylate to form a symmetrical anhydride. **Corrected text:** “N-acylureas have been isolated from carbodiimide activation of carboxylic acids; O-to-N acyl migration competes when the O-acylisourea is not promptly trapped.” **Confidence: high.**

## Suggestions

1. `examples[0].product`, `outcome.stereochemistry`, `competes_with[1]` — `Boc-L-Phe-Gly-OMe` is the correct intended product. Make the stereochemical check explicit rather than implying that the conditions establish optical purity. **Suggested text:** “At Phe Cα the priorities are N > carboxyl carbon > benzyl carbon > H in the acid, and N > amide carbonyl carbon > benzyl carbon > H in the product. Thus retention gives **(S)** in both. Gly has no stereocenter. The depicted product is one enantiomer, not meso or a racemate. Cyclization of an activated N-acyl or N-protected amino acid to an oxazolone can allow α-deprotonation and non-stereospecific reprotonation; HOBt reduces, but does not eliminate, that risk.” **Confidence: high.**

2. `examples[0].reagents`, `examples[0].notes` — EDC·HCl/HOBt/DIPEA and the stated temperature range are reasonable. The glycine ester is supplied as an ammonium salt, not as the nucleophile drawn in `steps[3]`. **Suggested text:** “Use a stoichiometric amount of coupling reagent and sufficient DIPEA to liberate the free amino ester and account for the hydrochloride salts. DMF is useful if the salts are poorly soluble in dichloromethane. In an extractive workup, remove the EDC-derived urea by aqueous washing. With DCC, dicyclohexylurea often precipitates and can be filtered off; precipitation need not be quantitative.” **Confidence: high.**

3. `fails_when[0]` — Hindered or weakly nucleophilic amines are a genuine limitation, not a categorical failure. **Suggested text:** “Slow aminolysis can allow competing reactions to dominate; a different activation method may be needed. Use complementary protection in peptide synthesis: here Boc blocks the Phe nitrogen, and methyl esterification leaves the Phe carboxyl group as the only free acid for activation.” **Confidence: high.**

4. `related[0]`, `related[2]` — Both `contrast` links are defensible. The acid chloride need not be isolated, and the salt comparison is conditional on ordinary, nondehydrating conditions. **Suggested notes:** “Alternative amidation by aminolysis of an acid chloride” and “Acid–base salt formation rather than acyl substitution on mixing the unactivated partners.” **Confidence: high.**

5. `evidence[1]`, `safety` — Isolation and aminolysis of OBt esters are established results. Distinguish evidence for a chemically competent intermediate from a recommendation to isolate it. **Suggested text:** “Some OBt esters have been isolated and shown to give amides on aminolysis; isolation is not required for coupling. Use the specified hydrated or wetted HOBt formulation and do not dry it.” The DCC sensitization warning is correct. **Confidence: high.**

## Claims I couldn't verify

`summary` — I cannot verify the quantitative claim that “most amides in medicinal chemistry” are made specifically by carbodiimide coupling. The prevalence of amide coupling in general does not establish that claim.
