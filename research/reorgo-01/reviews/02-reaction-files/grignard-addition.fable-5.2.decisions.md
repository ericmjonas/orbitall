# Fable 5.2: decisions on the reviews of grignard-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/grignard-addition.yaml`](../../reactions/v1/grignard-addition.yaml), and what it changed
in [`reactions/v2/grignard-addition.yaml`](../../reactions/v2/grignard-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini S2 | outcome.stereochemistry: achiral reactants don't guarantee a stereocenter (cyclohexanone example); chiral substrates give diastereomers. | accepted | Correct. Left out Gemini's axial/equatorial detail for cyclohexanones. | high |
| 2 | Astra E2, Gemini S3 | fails_when[0]: acidic groups consume reagent rather than always causing failure; add S–H and terminal alkynes; list other reactive groups. | accepted | Reworded and widened. | high |
| 3 | Astra E3, Astra U1 | evidence[0]: the radical-clock claim is too broad and over-interpreted. | partly accepted | Softened to "generally not seen" and "electron transfer does occur in those systems". Kept the claim: it matches published radical-clock studies as I recall them (not looked up). | medium |
| 4 | Astra E4, Gemini E2 | related[0]: grignard-formation should be previous-step, not uses. | accepted | Making RMgX isn't a step of the addition's mechanism. | high |
| 5 | Astra E5, Gemini E1 | related[4]: epoxide-opening-grignard should be contrast, not variant. | accepted | It's SN2 at sp³ carbon and puts the OH one carbon away. | high |
| 6 | Gemini S1 | related: add aldol-addition and wittig-reaction as contrasts. | accepted | Both are natural comparisons. | medium |
| 7 | Gemini S4, Astra S2 | steps[0]: the cyclic transition state — specify six-membered with two RMgX (Gemini), or call it a model (Astra). | partly accepted | v2 describes the electron flow, says a ring with a second RMgX is often drawn, and says the details depend on solvent and aggregation. | medium |
| 8 | Astra S3 | summary: "irreversible" should be "effectively irreversible". | accepted | One word. | high |
| 9 | Astra S4 | examples and safety: add equivalents, dry apparatus and inert atmosphere. | rejected | The solvents already say "dry", and safety covers water. More would be procedure. | medium |
| 10 | Astra S5 | competes_with: enolization needs an α-H; reduction gives an alkene from the reagent. | accepted | Both correct and short. | high |
| 11 | Astra S6 | fails_when[1]: explain why esters add twice. | accepted | One clause added. | high |
| 12 | Astra S7, Gemini S5 | evidence[1]: O–D exchanges, so the D₂O quench is weak evidence; use IR or trapping. | partly accepted | Replaced the D₂O line with trapping of the alkoxide by an acylating agent. Left out the IR numbers. | medium |
| 13 | Astra S8 | related: note that the nitrile variant gives a ketone. | accepted | Added as the link's note. | high |
| 14 | Astra S1 | examples: add CIP working. | rejected | Nothing to change: (±)-1-phenylethan-1-ol is right, and 1-ethylcyclohexan-1-ol is achiral (now noted). | high |

## Needs a person

- `evidence[0]`: confirm the radical-clock statement against a source before it is taught.
- `evidence[1]`: the trapping statement is sound chemistry but isn't tied to a named experiment.

## Outside this file

- `grignard-formation.yaml` links here as `step-of`; it should become `next-step` to match (Gemini E2).
- Gemini: `previous-step` is defined as making the starting material, which reads oddly for making a reagent. The vocabulary could say so.
- Gemini: no primitive for Lewis-acid coordination, and no chemoselectivity field in `outcome`.
