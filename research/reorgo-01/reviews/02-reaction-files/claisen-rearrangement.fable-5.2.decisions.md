# Fable 5.2: decisions on the reviews of claisen-rearrangement

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/claisen-rearrangement.yaml`](../../reactions/v1/claisen-rearrangement.yaml), and what it changed
in [`reactions/v2/claisen-rearrangement.yaml`](../../reactions/v2/claisen-rearrangement.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[1–2]: protonating the phenoxide doesn't restore aromaticity; the phenoxide is already aromatic. | accepted | Correct. Aromaticity returns when the ortho H is removed. Steps 2 and 3 reworded. | high |
| 2 | Astra E2, Gemini E1 | outcome.regiochemistry and competes_with[0]: the para rearrangement follows the ortho shift, it doesn't compete with it; net allyl connectivity is retained. | accepted | The para product comes from Claisen then Cope, so two inversions cancel. v2 says so and rewrites competes_with as a second shift of the dienone. | high |
| 3 | Gemini E1 | competes_with: replace with thermal elimination to a diene, and para product from mono-ortho-substituted ethers. | rejected | The elimination claim is a minor side reaction I couldn't confirm as general. The reworded para entry covers the real competitor. | medium |
| 4 | Astra E3, Gemini S3 | outcome.stereochemistry: "a single stereocenter forms as a racemate" holds only for achiral ethers; add chirality transfer and (E) selectivity. | accepted | Both are standard results of the chair transition state. | high |
| 5 | Astra E4 | evidence[0]: labeling shows the atom mapping; it's the crossover experiment that shows the allyl group doesn't dissociate. | accepted | Moved "doesn't dissociate" to the crossover line. | high |
| 6 | Astra U1 | evidence[0]: was the label really ¹⁴C? | rejected | Yes: the classic experiments on allyl phenyl ether used ¹⁴C at the γ carbon (Ryan and O'Connor; Schmid and Schmid, early 1950s). From memory, not looked up. | medium |
| 7 | Astra S1 | outcome.stereochemistry: say the shift is suprafacial on both parts and that the chair is a preference. | accepted | Added in a few words. | high |
| 8 | Astra S2 | examples[1]: add the CIP working. | partly accepted | Names and (±) are right (checked: one stereocenter, Ar–CH(CH₃)–CH=CH₂). Added a note on the connectivity only; the CIP working is too long for the file. | high |
| 9 | Astra S3, Gemini S1 | steps and examples[2]: the steps are the aromatic branch; say the aliphatic case ends after step 1; add a via to step 2. | accepted | Added to step 1 and example 3, and added the phenoxide via. | high |
| 10 | Gemini S4, Astra S3 | examples[1–2]: add temperatures; allyl vinyl ether boils far below the reaction temperature. | partly accepted | Added about 200 °C to example 2 and a sealed-tube or gas-phase note to example 3. Gave no number for example 3, since I wasn't sure of one. | medium |
| 11 | Gemini S2, Astra S4 | fails_when: add 2,4,6-trisubstituted aryl ethers; separate a blocked shift from a blocked tautomerization. | accepted | Both are right and now two separate entries. | high |
| 12 | Gemini S5 | evidence: add ΔS‡ values and stereospecificity as evidence for the chair. | partly accepted | Added that ΔS‡ is negative, without numbers. | medium |
| 13 | Gemini S6 | related: add sigmatropic-1-5-hydrogen-shift, williamson-ether-synthesis and friedel-crafts-alkylation. | partly accepted | Added the first two. The Friedel–Crafts contrast is a stretch. | medium |
| 14 | Astra S5 | related[1].note: say it's the aromatic Claisen that uses tautomerization. | accepted | Correct. | high |

## Needs a person

- `evidence[0]`: confirm the ¹⁴C labeling experiment against a textbook or the original papers.
- `examples[2]`: a temperature for allyl vinyl ether, if one is wanted.

## Outside this file

- Gemini: one linear `steps` list can't show that the aliphatic and aromatic cases end at different steps, and `via` holds only one of the transition state and the intermediate.
