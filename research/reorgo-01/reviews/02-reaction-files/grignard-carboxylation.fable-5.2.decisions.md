# Fable 5.2: decisions on the reviews of grignard-carboxylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/grignard-carboxylation.yaml`](../../reactions/v1/grignard-carboxylation.yaml), and what it changed
in [`reactions/v2/grignard-carboxylation.yaml`](../../reactions/v2/grignard-carboxylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | examples[0].shows says "aryl halide" but the substrate is the Grignard reagent. | accepted | Now "aryl Grignard reagent to aryl carboxylic acid". | high |
| 2 | Gemini E2, Astra S2 | outcome.stereochemistry should cover the reaction, not just the example, and "stereocenter is lost" should be "configuration is lost". | accepted | Rewritten: no new stereocenter; sp³ configuration lost at Grignard formation; alkenyl reagents keep E/Z. | high |
| 3 | Gemini E3 | Add next-step link to carboxylic-acid-reduction. | accepted | R–X to RCO₂H to RCH₂OH is a real homologation, and that file links here. | medium |
| 4 | Gemini E4, Astra E1 | related grignard-formation should be previous-step, not uses. | accepted | The steps start from RMgX, so formation makes the starting material. `epoxide-opening-grignard` already uses previous-step. | high |
| 5 | Gemini S1 | weeks: add revisited S2-W9 and S2-W10. | not changed | Curriculum decision; see Outside this file. | high |
| 6 | Gemini S2 | steps[1]: say why strong acid is needed; add a note on why bromobenzene suits this route. | accepted | Both correct. Stated qualitatively, without pKa values. | high |
| 7 | Gemini S3, Astra S4 | nitrile-hydrolysis note: give the scope difference; add contrast link to grignard-ester-addition. | accepted | The scope contrast is the point of comparing the two routes. | high |
| 8 | Gemini S4 | fails_when: broaden the list of incompatible groups. | partly accepted | Added terminal alkyne C–H, C≡N and NO₂. β-Leaving groups and the THF point belong in `grignard-formation`. | high |
| 9 | Gemini S5 | evidence: IR of the carboxylate, extraction behavior, retention with vinyl Grignards. | partly accepted | Added the salt's solubility behavior. No IR numbers. Retention is in the outcome instead. | medium |
| 10 | Gemini S6, Astra S5 | safety: ether flammability and a careful acid quench. | accepted | Real teaching-lab hazards. | high |
| 11 | Astra S1 | outcome.regiochemistry: say which carbon is which. | accepted | Reworded. | high |
| 12 | Astra S3 | competes_with[0]: over-addition comes from local excess of Grignard, and is minor. | accepted | Reworded with the fix (add the reagent to excess dry ice). | high |

## Needs a person

None.

## Outside this file

- Gemini S1: add `revisited: [S2-W9, S2-W10]` to `weeks`.
- Gemini E4: `grignard-formation` links here as `step-of`; it should become `next-step`. `grignard-addition` also uses `uses` for `grignard-formation`, so the convention should be settled across the Grignard files.
- Gemini S3: `grignard-ester-addition` could link back as a contrast.
- Gemini (schema fit): the area name "Addition to aldehydes and ketones" doesn't fit CO₂.
