# Fable 5.2: decisions on the reviews of claisen-condensation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/claisen-condensation.yaml`](../../reactions/v1/claisen-condensation.yaml), and what it changed
in [`reactions/v2/claisen-condensation.yaml`](../../reactions/v2/claisen-condensation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | summary: "every step is uphill or roughly even" is wrong; only the overall equilibrium to the neutral β-keto ester is uphill. | accepted | Gemini's pKa bookkeeping is right. Now "reversible, and uphill overall". | high |
| 2 | Gemini E2, Astra E2 | outcome.regiochemistry: "the less acidic one is the electrophile" is not a rule for two enolizable esters. | accepted | Rewritten: selective with a partner lacking α-H or a ketone nucleophile; otherwise a mixture. Left the LDA route to other files. | high |
| 3 | Astra E3 | outcome.stereochemistry: not every product has a stereocenter; the loss of configuration is racemization, through the enolate. | accepted | Correct; ethyl acetoacetate has a CH₂ there. | high |
| 4 | Astra E4 | competes_with[1]: "four products" is too definite. | accepted | Now "up to four". | high |
| 5 | Astra E5 | fails_when[1]: catalytic base gives little product, not none. | accepted | Reworded with the reason. | high |
| 6 | Astra E6, Gemini S2 | evidence: success with a stronger base doesn't show that the final deprotonation drives the reaction. | accepted | Split into two items with separate conclusions. Named sodium triphenylmethide (Hauser's classic result with ethyl 2-methylpropanoate). | high |
| 7 | Gemini S1 | Add hydroxide/water causing saponification, and a link. | accepted | A common exam confusion with aldol conditions. | high |
| 8 | Gemini S3 | examples[2]: note NaH equivalents; add safety. | partly accepted | Wrote "at least 1 equiv" and added a NaH safety line. Did not state 2 equiv, which I can't confirm as standard. | medium |
| 9 | Gemini S4 | related: add beta-keto-acid-decarboxylation and grignard-ester-addition. | partly accepted | Added the first. The Grignard contrast is a stretch. | medium |
| 10 | Astra S1 | Add stoichiometry and dry-conditions text to steps/reagents. | partly accepted | Added "for each β-keto ester formed" to step 4; dryness is covered by the new competes_with item. | medium |
| 11 | Astra S2 | Add CIP priority explanations for the racemic products. | rejected | The names and (±) labels are right (checked); the priorities aren't needed for a racemate. | high |
| 12 | Astra S3 | examples[2].notes: say how the NaH conditions differ. | accepted | Expanded the note briefly. | high |
| 13 | Astra S4 | fails_when[0]: the two-α-H rule applies to the donor only. | accepted | Added. | high |
| 14 | Astra S5 | related: lengthen the aldol note. | rejected | The existing note already makes the point. | medium |
| 15 | Astra U1 | evidence names no substrate or base. | accepted | Now names ethyl 2-methylpropanoate and sodium triphenylmethide. | medium |

## Needs a person

- Example 3: the number of NaH equivalents normally used for cyclohexanone with diethyl carbonate (Gemini says 2). The file says "at least 1 equiv".

## Outside this file

- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
