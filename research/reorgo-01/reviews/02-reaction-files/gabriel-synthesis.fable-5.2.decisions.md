# Fable 5.2: decisions on the reviews of gabriel-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/gabriel-synthesis.yaml`](../../reactions/v1/gabriel-synthesis.yaml), and what it changed
in [`reactions/v2/gabriel-synthesis.yaml`](../../reactions/v2/gabriel-synthesis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E2 | steps[4]: collapse before proton transfer would expel RNH⁻. | accepted | Correct. Order is now addition, proton transfer, collapse, and the text says neutral RNH₂ leaves. Used one `proton-transfer` tag for the shuttle, as other files do. | high |
| 2 | Gemini E2 | steps[2–3]: the added hydrazine nitrogen must lose its proton before collapse. | accepted | Otherwise neutral hydrazine is the better leaving group. Added the proton transfer before the collapse. | high |
| 3 | Astra S1 | steps[2]: "expelling the nitrogen" sounds as if a fragment leaves the molecule. | accepted | Now says one C–N bond breaks, the ring opens, and the nitrogen stays on the other carbonyl. Step 4 describes the ring-opened molecule. | high |
| 4 | Astra E1 | fails_when[0]: failed SN2 doesn't always mean E2; tertiary halides don't do SN2 at all. | accepted | Phthalimide anion is a weak base. Reworded. | high |
| 5 | Astra S3, Gemini S2 | Add neopentyl halides; Gemini also says unhindered secondary carbons work well and suggests a chiral secondary example. | partly accepted | Added neopentyl. Kept "methyl and unhindered primary": most textbooks limit the Gabriel synthesis to these, and I can't vouch for a clean secondary example. | medium |
| 6 | Astra S2 | outcome.stereochemistry: the example can't show inversion; hydrazinolysis leaves the carbon alone. | partly accepted | Added that the hydrazine step doesn't touch the carbon, and that there is usually no stereocenter. No CIP walk-through. | high |
| 7 | Gemini S1, Astra S4 | Workup: acid, filter off phthalhydrazide, then base; split the reagents list. | partly accepted | Added the workup to the notes. The reagents were already a two-item list (the comma separates them). | medium |
| 8 | Gemini S3 | evidence: add inversion with a chiral secondary halide, and isolation of phthalhydrazide. | partly accepted | Added phthalhydrazide. The inversion claim needs a specific documented case, which I don't have. | medium |
| 9 | Gemini S4 | related: add mitsunobu-reaction and reductive-amination; weeks.revisited. | partly accepted | Added both links. `weeks` is a curriculum decision; listed below. | high |
| 10 | Gemini S5 | Hydrazine reacts with aldehydes, ketones and esters elsewhere in the molecule. | accepted | Added to fails_when. | high |
| 11 | Gemini S6, Astra S6 | safety: hydrazine hydrate versus anhydrous; IARC class; DMF. | partly accepted | Added "probable human carcinogen", corrosive, and the hydrate. Left DMF out. | medium |
| 12 | Gemini S7 | steps[1]: name the N-alkylphthalimide. | accepted | Added. | high |
| 13 | Astra S5 | summary, evidence[0]: bound the no-overalkylation claim to the conditions; no N–H remains. | accepted | Added to both. | high |

## Needs a person

- Whether the Gabriel alkylation is reliable at unhindered secondary carbons with inversion (Gemini S2, S3). The file keeps the conservative textbook scope.

## Outside this file

- Consider `revisited: [S2-W9]` for the acyl-substitution steps (Gemini S4).
- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
