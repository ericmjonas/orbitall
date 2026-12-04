# Fable 5.2: decisions on the reviews of acid-chloride-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acid-chloride-formation.yaml`](../../reactions/v1/acid-chloride-formation.yaml), and what it changed
in [`reactions/v2/acid-chloride-formation.yaml`](../../reactions/v2/acid-chloride-formation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | steps: in neat SOCl₂ the intermediates should stay protonated; v1 drew an anionic tetrahedral intermediate in strong acid. | accepted | With no base present, chloride adding to the protonated acyl chlorosulfite and deprotonation last is the sounder order, and it is how Clayden draws it. | medium |
| 2 | Astra S1 | steps: say which oxygen ends up in the C=O. | accepted | The carbonyl oxygen attacks sulfur, so the old OH oxygen becomes the new carbonyl oxygen. Added to the collapse step. | high |
| 3 | Astra E1, Gemini S1 | outcome.stereochemistry: 'a stereocenter elsewhere is not touched' is too broad; α-stereocenters can epimerize. | accepted | Acid chlorides enolize more easily than acids. Left out Gemini's oxazolone detail and Astra's CIP remark as more than a student needs here. | high |
| 4 | Astra E2 | summary: ketones aren't 'easy' from acid chlorides with a Grignard reagent. | accepted | A Grignard reagent adds twice; a cuprate or Friedel–Crafts acylation stops at the ketone. | high |
| 5 | Astra E3, Astra U1, Gemini S4 | safety[1]: dimethylcarbamoyl chloride is documented for SOCl₂ with DMF; Astra doubts it for oxalyl chloride. | partly accepted | Now names both reagents, SOCl₂ first. A web search (Wikipedia, 'Dimethylcarbamoyl chloride', citing Org. Process Res. Dev. work) gives the order thionyl chloride > oxalyl chloride > POCl₃, so oxalyl chloride was not wrong. | medium |
| 6 | Astra S2, Gemini S2 | examples[1].notes: write out the DMF catalytic cycle and say the steps list doesn't cover it. | accepted | Added the acyloxyiminium ion, chloride attack at the acyl carbon and return of DMF. | high |
| 7 | Astra S3 | examples: add dry handling and no aqueous workup. | partly accepted | Added one short note to example 1 and 'dry' to the CH₂Cl₂. Left out the full procedure. | high |
| 8 | Astra S4 | fails_when: say what water, free OH and NH do. | accepted | Added water as its own line and extended the first line. | high |
| 9 | Astra S5, Astra U2, Gemini E2 | evidence[0]: gas evolution supports the equation, not the mechanism. | accepted | Reworded, and added catalysis by DMF as evidence for activation at oxygen. Did not use Gemini's '0 °C' or pyridine details. | high |
| 10 | Astra S6 | related[0]: change variant to contrast. | rejected | A matter of taste; Astra itself rates it medium. Same reagent, different substrate fits 'variant'. The note now states the mechanistic difference. | medium |
| 11 | Gemini S3 | Add formic acid to fails_when and anhydride formation to competes_with. | accepted | Formyl chloride is unstable, and succinic and phthalic acids give cyclic anhydrides. Both are standard. | high |
| 12 | Gemini S4 | safety[0]: say the gases must be vented in a hood. | accepted | Correct and short. | high |
| 13 | Gemini S5 | related: add friedel-crafts-acylation and carbodiimide-amide-coupling. | accepted | Both ids exist and both links are useful. | high |

## Needs a person

- `safety[1]`: check the dimethylcarbamoyl chloride claim for oxalyl chloride with DMF against the primary source (Levin, Org. Process Res. Dev. 1997, as I recall it; I only saw the Wikipedia summary).
- `steps`: the protonated path is Clayden's; McMurry draws the neutral acyl chlorosulfite. Confirm which the course wants.

## Outside this file

- Gemini S5: `curtius-rearrangement` links here as `uses`; `previous-step` would fit better.
- Gemini (schema): no way to give a second mechanism (the DMF cycle) in `steps`; no `chemoselectivity` field in `outcome`.
