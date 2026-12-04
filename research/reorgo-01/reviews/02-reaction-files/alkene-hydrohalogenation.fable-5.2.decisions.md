# Fable 5.2: decisions on the reviews of alkene-hydrohalogenation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alkene-hydrohalogenation.yaml`](../../reactions/v1/alkene-hydrohalogenation.yaml), and what it changed
in [`reactions/v2/alkene-hydrohalogenation.yaml`](../../reactions/v2/alkene-hydrohalogenation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra U1 | summary: this isn't the first rearranging carbocation students meet | accepted | `sn1` (S1-W7) and `e1-alcohol-dehydration` (S1-W8) come first and both cover rearrangement. Now reads "Like SN1 and E1, ...". | high |
| 2 | Astra E1, Gemini S2 | regiochemistry, steps[0]: carbocation stability, not substitution count, decides | accepted | Correct: 1-phenylpropene gives the benzylic cation. Rewrote the outcome, step text and `via` name, keeping the simple-alkene rule. | high |
| 3 | Astra E2, Gemini S1 | stereochemistry: "racemate" doesn't follow from planarity alone | accepted | A racemate forms only from an achiral alkene; an existing or second stereocenter gives diastereomers. Added syn and anti capture. | high |
| 4 | Astra E3 | examples[0].notes: "only if peroxides" is too absolute | accepted | Other initiators work too. Reworded. | high |
| 5 | Astra E4 | fails_when: ethene isn't a failure | partly accepted | Ethene does add HX, slowly. Kept the entry, since students need the limit, but it now says HX still adds. Didn't add the remark that ethene has no regiochemistry. | high |
| 6 | Astra E5 | related: carbocation-1-2-shift should be `uses` | accepted | The shift is a step of the rearranging pathway, and `e1-alcohol-dehydration` already links it as `uses`. Note says "only when the carbocation rearranges". | medium |
| 7 | Astra E6 | related: acid-catalyzed-hydration should be `contrast` | rejected | Same mechanism with a different nucleophile fits `variant` ("a different reagent"). A matter of taste. | medium |
| 8 | Astra S1 | say the shift competes with direct capture; H–X pair goes to X | accepted | Both correct and short. Added to competes_with[0] and steps[0]. | high |
| 9 | Astra S2 | add CIP priorities for 2-bromobutane and why 2-bromopropane is achiral | rejected | Correct but belongs in the stereochemistry weeks; clutters the example. | high |
| 10 | Astra S3 | say the conditions are peroxide-free | accepted | Added to the example 1 note. | high |
| 11 | Astra S4 | evidence[0]: name the rearranged product, soften the inference | partly accepted | Named the products, but with HCl (the classic experiment): 2-chloro-2,3-dimethylbutane plus unrearranged 3-chloro-2,2-dimethylbutane. Kept "so a carbocation forms"; the ion-pair caveat is beyond this course. | medium |
| 12 | Astra S5 | evidence[1]: restrict the rate trend to comparable alkenes | partly accepted | Reworded to "alkenes that give more stable carbocations react faster", which drops the substitution-count claim. | high |
| 13 | Astra S6 | radical addition is specific to HBr; dienes also give 1,4-capture | partly accepted | Added the HBr point to competes_with. The 1,4 point belongs to the diene files. | high |
| 14 | Gemini S2 | fails_when: electron-poor alkenes | accepted | Enones add HX by conjugate addition, with X on the β carbon. Added. | high |
| 15 | Gemini S3 | competes_with: capture by nucleophilic solvent | accepted | Correct, and explains the solvent choice. | high |
| 16 | Gemini S4 | evidence: acid-strength order; trapping by added nucleophiles | partly accepted | Added HI > HBr > HCl. Left out the trapping experiment: I couldn't name a specific standard example with confidence. | medium |
| 17 | Gemini S5 | related: add sn1, alkene-bromination, e2 | accepted | All three exist and are useful. `e2` as `reverse`, with a note that the mechanism differs. | medium |
| 18 | Gemini S6 | add a safety note on HX | accepted | Corrosive, toxic gases. | high |

## Needs a person

- Row 11: check the 3,3-dimethylbut-1-ene + HCl product pair against Clayden or McMurry. I'm confident both chlorides form, but gave no ratio.
- Row 17: is `reverse` the right relation for `e2`, given that it isn't the microscopic reverse? The vocabulary has no better fit.

## Outside this file

- Gemini E1: the reciprocal note in `carbocation-1-2-shift` may also say "first place", and should be checked.
- Gemini (schema): protonation of a C=C bond is tagged `electrophilic-addition` here but `proton-transfer` in `keto-enol-tautomerization` and `alkyne-hydration`; the vocabulary has no "competes with" relation and one `reverse` for both net and microscopic reverses.
