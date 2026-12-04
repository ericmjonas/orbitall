# ChatGPT (gpt-6.2-astra): review of acid-catalyzed-ester-hydrolysis

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/acid-catalyzed-ester-hydrolysis.yaml`](../../reactions/v1/acid-catalyzed-ester-hydrolysis.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 29 s (2203 input and 945 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `fails_when[0]` — “There isn't a large excess of water, so the equilibrium doesn't lie toward the acid.” A large excess of water is a way to obtain high conversion, not a requirement for hydrolysis to proceed. The equilibrium composition depends on the activities of the ester, water, acid product and alcohol. **Corrected text:** “For ordinary esters, conversion may be limited by equilibrium. Excess water or removal of a product favors hydrolysis.” **Confidence:** high.

2. `evidence[1]` — “For esters of tertiary alcohols the label ends up in the alcohol instead, and tertiary cation products such as isobutylene form.” This conflates two fates of the tertiary alkyl fragment. Capture by labeled water gives labeled alcohol; elimination gives an alkene, which contains no oxygen. Also, isobutylene is specific to the tert-butyl group, not to tertiary alkyl groups generally. **Corrected text:** “In alkyl–oxygen cleavage, the original ester alkoxy oxygen stays with the acid. If H₂¹⁸O traps the tertiary carbocation, the resulting tertiary alcohol contains ¹⁸O. Alternatively, elimination can give an alkene (isobutylene for a tert-butyl ester).” **Confidence:** high.

3. `summary` — “tert-Butyl esters are the exception” implies that this pathway is unique to tert-butyl esters, contrary even to the broader class mentioned in `evidence[1]`. **Corrected text:** “An important exception is acid cleavage of esters of tertiary alcohols: the alkyl–oxygen bond can ionize. tert-Butyl esters are a common example.” **Confidence:** high.

## Suggestions

1. `steps[2]`–`steps[4]` — “Ethoxy” and “ethanol” are correct for `examples[0]`. For the general mechanism, identify the leaving group and the charge after collapse. **Suggested text:** “Solvent-mediated proton transfers convert the added –OH₂⁺ to –OH and protonate the ester –OR′ group. The tetrahedral intermediate collapses, releasing neutral R′OH and giving a protonated carboxylic acid. Water removes a proton, regenerating hydronium.” The existing primitive tags and step order are appropriate. **Confidence:** high.

2. `examples[1]` — TFA in CH₂Cl₂ at room temperature is a standard tert-butyl ester deprotection, but it illustrates **acidolysis**, not the water-addition mechanism in `steps`. Benzoic acid and isobutylene are valid products; isobutylene need not be the sole fate of the tert-butyl fragment. **Suggested addition:** “Water is not required for this cleavage. Alkyl–oxygen heterolysis of the protonated ester gives benzoic acid and a tert-butyl cation-like fragment. Proton loss gives isobutylene; capture by trifluoroacetate can instead give tert-butyl trifluoroacetate.” The primitives for the depicted alkene route are `proton-transfer`, `heterolysis`, `proton-transfer`. **Confidence:** high.

3. `evidence[0]` — Label incorporation into the acid rather than the alcohol is the established expectation for acyl–oxygen cleavage of ordinary methyl and ethyl esters. The line does not distinguish incorporation during hydrolysis from acid-catalyzed oxygen exchange with water. **Suggested addition:** “A complementary tracer test follows the *ester alkoxy oxygen*: on acyl–oxygen cleavage, that oxygen leaves in the alcohol. Label in the acid alone is less diagnostic because carbonyl oxygen can exchange with water under acidic conditions.” **Confidence:** high.

4. `outcome.stereochemistry` — Retention at the alcohol-derived carbon is correct for ordinary acyl–oxygen cleavage. **Suggested addition:** “Retention here means preservation of the spatial arrangement at that carbon, if stereogenic; water attacks the acyl carbon, not the stereocenter. Neither example has a stereocenter, and isobutylene has no E/Z designation.” **Confidence:** high.

## Claims I couldn't verify

Neither evidence line identifies a particular experiment. I recognize the tracer chemistry in `evidence[0]` and the separate trapping and elimination pathways relevant to `evidence[1]`, but not `evidence[1]` as a specific experimental observation of both products under one set of conditions.
