# Fable 5.2: decisions on the reviews of balz-schiemann-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/balz-schiemann-reaction.yaml`](../../reactions/v1/balz-schiemann-reaction.yaml), and what it changed
in [`reactions/v2/balz-schiemann-reaction.yaml`](../../reactions/v2/balz-schiemann-reaction.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | safety[0] and examples[0]: "more stable than other diazonium salts" reads as safe to dry and heat. | partly accepted | Tetrafluoroborates really are among the most stable diazonium salts, so I kept that, but v2 says the hazard depends on the salt and that the text isn't a procedure. | high |
| 2 | Gemini S1 | outcome.stereochemistry: give a reason with "Not applicable". | accepted | The schema asks for one. | high |
| 3 | Gemini S3, Astra S4 | summary and example: start from the arylamine and say what the diazotization gives. | accepted | The example starts from the amine, so the summary should too. | high |
| 4 | Astra S1 | steps and related[0].note: the aryl cation is captured inside an ion pair, not as a free ion identical to the one in water. | accepted | Small rewording in steps and in the phenol link. | medium |
| 5 | Astra S2, Gemini S4 | evidence: products alone don't prove a free aryl cation; add kinetic and ¹⁵N evidence. | partly accepted | Rewrote the line as observation, added ipso-only substitution and first-order kinetics in solution. Left out ¹⁵N scrambling: real (Zollinger), but beyond this course and measured in solution, not in the solid. | medium |
| 6 | Astra S3, Gemini S5 | competes_with and fails_when: name water as the competing nucleophile; poor precipitation limits the procedure, not the chemistry. | accepted | Phenol from a damp salt is the usual side product. | high |
| 7 | Gemini S5 | fails_when: add nitro-substituted salts and ortho nucleophilic groups. | rejected | Nitro-substituted salts do work in useful yield, and I couldn't confirm the ortho-group claim well enough to teach it. | medium |
| 8 | Gemini S6 | examples[0]: add a temperature field and split the reagents; safety: BF₃ gives HF in moist air. | partly accepted | Added the temperature field and said BF₃ fumes in moist air and needs a hood and trap. Kept the reagents as one ordered string, since the isolation isn't a reagent. | medium |
| 9 | Gemini S2 | related: add diazonium-to-iodide (contrast), a note on diazotization, and snar (next-step). | partly accepted | Added the first two. Rejected snar: 4-fluorotoluene and most Balz–Schiemann products aren't activated for SNAr. | high |

## Needs a person

- `evidence[1]`: the first-order, nucleophile-independent kinetics are for dediazoniation in solution. Check that the wording is acceptable for a reaction run on the dry solid.

## Outside this file

- Gemini: `diazotization.yaml` could link back here with `step-of`.
- Gemini: the schema has no clean way to record a two-stage isolate-then-heat procedure (one `solvent`, one `temperature`).
