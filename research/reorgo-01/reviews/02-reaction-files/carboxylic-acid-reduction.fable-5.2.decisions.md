# Fable 5.2: decisions on the reviews of carboxylic-acid-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/carboxylic-acid-reduction.yaml`](../../reactions/v1/carboxylic-acid-reduction.yaml), and what it changed
in [`reactions/v2/carboxylic-acid-reduction.yaml`](../../reactions/v2/carboxylic-acid-reduction.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | steps[0]: proton-transfer alone doesn't make the O–Al bond the next step relies on | accepted | Added nucleophilic-addition (O to Al), AlH₃ in the text and a via. | high |
| 2 | Astra E1 | fails_when[1]: alkenes with BH₃ is competition, not failure | accepted | Moved to competes_with. | high |
| 3 | Astra E2 | evidence[0]: 'before any reduction' is too strong | accepted | Now one H₂ per CO₂H group, using up one extra hydride. | high |
| 4 | Astra S1 | α-stereocenter wording; R/S label may change | partly accepted | Now says no bond to it is broken. Left out the CIP relabeling caveat. | high |
| 5 | Astra S2 | the aldehyde isn't isolable | accepted | Added to step 4. | high |
| 6 | Astra S3, Gemini S2 | borane selectivity is kinetic; control the amount | partly accepted | Added to the example's note. Didn't add equivalents, which I can't source for this substrate. | high |
| 7 | Astra S4 | NaBH₄: 'ordinary conditions' and what happens | accepted | Now 'on its own', and fails_when says it gives H₂ and a carboxylate. | high |
| 8 | Astra S5, U1 | evidence[1]: 'opposite of LiAlH₄'s order' isn't a measured comparison | accepted | Reworded to the observed selectivity, with the ester as the better electrophile toward nucleophilic hydrides. | medium |
| 9 | Astra S6, Gemini S4 | quench hazards | partly accepted | Safety line now mentions fire risk and slow, cooled quench. Left out diborane. | high |
| 10 | Astra S7 | longer grignard-carboxylation note | rejected | The short note is correct. | high |
| 11 | Astra U2 | example 2 not confirmed as a documented prep | rejected | It's a teaching example of a well-established selectivity; listed below for a person. | medium |
| 12 | Gemini S1 | related: add jones-oxidation (reverse), pcc-oxidation (next-step), lialh4-amide-reduction (variant) | accepted | All correct and useful. | high |
| 13 | Gemini S3 | competes_with: what else each reagent reduces | partly accepted | Added short lists for both. Left out nitro, azide, epoxide and halide detail. | high |

## Needs a person

- Example 2 (4-(methoxycarbonyl)benzoic acid with BH₃·THF) is a plausible teaching example; confirm against a literature procedure if exact conditions matter.

## Outside this file

- Gemini (fit): the borane mechanism can't be given its own steps, and there is no chemoselectivity field.
