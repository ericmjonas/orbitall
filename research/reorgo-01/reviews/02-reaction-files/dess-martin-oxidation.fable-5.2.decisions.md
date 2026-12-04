# Fable 5.2: decisions on the reviews of dess-martin-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/dess-martin-oxidation.yaml`](../../reactions/v1/dess-martin-oxidation.yaml), and what it changed
in [`reactions/v2/dess-martin-oxidation.yaml`](../../reactions/v2/dess-martin-oxidation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | fails_when[1]: large scale isn't a chemical failure | accepted | Moved to `safety`. | high |
| 2 | Astra E2, Gemini S5 | regiochemistry is too absolute; DMP can cleave 1,2-diols | partly accepted | Added "in a simple alcohol" and a short competes_with item. Kept the original sentence otherwise. | medium |
| 3 | Astra E3 | examples[1].notes: "the neutral conditions avoid this" is a guarantee | accepted | Now "keep this to a minimum". | high |
| 4 | Astra S1, Gemini E1 | steps[0]: add `proton-transfer` | accepted | The O–H proton is lost in this step; matches the PCC, Swern and Jones files. | high |
| 5 | Gemini E2, Astra S2 | steps[1]: breaking only the O–I bond leaves two acetates on iodine and a wrong charge | accepted | The alkoxyperiodinane has two acetates and the I(III) product has one, so a second acetate must leave. Said so, without committing to whether the base is bound or free acetate. | high |
| 6 | Gemini E3, Astra S6 | evidence[1]: the water effect isn't on the ligand exchange | accepted | Meyer and Schreiber attributed it to faster breakdown of a hydroxy-substituted alkoxyperiodinane. Worded as their proposal. | medium |
| 7 | Astra S3 | examples[1]: add (1R,2S,5R) and (2S,5R) | accepted | Checked: (−)-menthol is (1R,2S,5R); the CIP order at C2 and C5 doesn't change on oxidation, so (−)-menthone is (2S,5R). Added to the note. | high |
| 8 | Astra S4, Gemini S3 | add room temperature and a workup note | partly accepted | Added `temperature: rt`. Left out the workup. | high |
| 9 | Astra S5 | evidence[0]: tertiary alcohols are consistent with, not proof of, the mechanism | accepted | Reworded to "fits". | high |
| 10 | Astra S7 | add the Swern intermediate to the Swern note | rejected | Not needed here; it's in the Swern file. | high |
| 11 | Gemini S1 | add a primary alcohol example | accepted | The summary stresses stopping at the aldehyde. Added octan-1-ol to octanal. | high |
| 12 | Gemini S2 | evidence: NMR observation of the intermediate; a deuterium isotope effect | partly accepted | Added the NMR observation (Dess and Martin). Left out the isotope effect, which I couldn't confirm. | medium |
| 13 | Gemini S4 | related: add nabh4-reduction as `reverse` | partly accepted | Added it as `contrast`: other files use `reverse` only for the true microscopic reverse. | medium |

## Needs a person

- competes_with[1]: that DMP cleaves 1,2-diols (rather than giving diketones) is from memory. Check scope before teaching it.
- evidence[1]: the ¹H NMR observation of the alkoxyperiodinane (Dess and Martin, JACS 1991), recalled and not looked up.
- evidence[2]: the exact wording of Meyer and Schreiber's explanation (J. Org. Chem. 1994, 59, 7549).

## Outside this file

- Gemini: `outcome` has no chemoselectivity field, where "stops at the aldehyde" and the functional-group tolerance would go.
- Gemini: `concerted-elimination` covers both E2 and this elimination at iodine, which also reduces iodine.
