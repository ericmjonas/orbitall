# Fable 5.2: decisions on the reviews of diels-alder

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diels-alder.yaml`](../../reactions/v1/diels-alder.yaml), and what it changed
in [`reactions/v2/diels-alder.yaml`](../../reactions/v2/diels-alder.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: the ortho/para rule is a trend for donor dienes with acceptor dienophiles | accepted | Added the condition, "mainly", and that the labels aren't product locants. | high |
| 2 | Astra E2, Gemini E2 | summary, steps[0], fails_when[1]: inverse electron demand is overlooked | accepted | Marked the HOMO/LUMO pairing as the normal-demand case and rewrote the failure as "neither partner is activated". Left out strain activation. | high |
| 3 | Astra E3 | fails_when[0]: locked s-trans and an inward substituent aren't the same | accepted | Split into two entries; the second says "slow or fails". | high |
| 4 | Gemini E3, Astra E4 | evidence[0]: "no crossover" is the wrong term; stereospecificity alone doesn't prove one step | accepted | Now "no scrambling", and the conclusion is limited to ruling out an intermediate that can rotate. | high |
| 5 | Astra E5, Astra U1 | evidence[1]: "no intermediates have been trapped" names no experiment; second order doesn't prove concertedness | accepted | Dropped the trapping claim and kept the rate law as one part of the evidence. | high |
| 6 | Gemini S5 | evidence: add solvent insensitivity, negative ΔS‡ and ΔV‡ | partly accepted | Added the small solvent effect and the large negative entropy of activation, without numbers. Left out ΔV‡. | high |
| 7 | Astra E6 | related: [3+2] should be `contrast`, not `variant` | accepted | It's a different reaction with a different ring size; `contrast` fits the vocabulary better. | medium |
| 8 | Astra E7 | related: "the [2+2] needs light" is too broad (ketenes) | accepted | Note now limits it to two ordinary alkenes. | high |
| 9 | Astra S1 | Endo/exo is separate from stereospecificity; the via isn't always endo; heat alone doesn't convert endo to exo | accepted | Relabeled the via, reworded competes_with[0], and added a note to example 1. | high |
| 10 | Astra S2, Gemini S2 | outcome.stereochemistry: say how diene substituents map (outward/inward) | accepted | Added. Left out Gemini's "out–endo–cis" rule to keep the field readable. | high |
| 11 | Astra S3 | Add CIP analysis for examples 1 and 2 | rejected | Too long. I checked the calls: the endo adduct and the cis diester are meso, and the trans diester is a (1R,2R)/(1S,2S) racemate. | high |
| 12 | Astra S4, Gemini S1 | examples[2].product: both regioisomers are racemic | accepted | C1 is a stereocenter in each. Added (±) to both. | high |
| 13 | Gemini E1 | examples[0]: cyclopentadiene is listed as both substrate and reagent | accepted | Reagents is now "none", and the cracking moved to the notes. Added the temperature. | high |
| 14 | Astra S5 | safety: maleic anhydride is corrosive; forward reaction needs no heat | accepted | Updated safety and the temperature of example 1. | high |
| 15 | Astra S6, Gemini S7 | examples 2 and 3: volatile dienes need a sealed vessel; add hazards | partly accepted | Added the sealed vessel to example 2 and a short safety line. Left out polymerization and sulfolene. | high |
| 16 | Astra S7, Gemini S4 | summary: alkyne dienophiles give cyclohexa-1,4-dienes | accepted | One sentence. | high |
| 17 | Gemini S3 | steps[0]: mention the new π bond and the driving force; drop "(endo)" from the via | partly accepted | Added the new π bond; via handled in row 9. Left out the thermodynamics. | high |
| 18 | Gemini S6 | related: add robinson-annulation and benzyne-substitution; add `revisited` weeks | partly accepted | Added both links. Weeks are outside this file. | medium |

## Needs a person

- Example 1 has no real reagent, so `reagents` is "none" (the schema needs at least one entry). Decide whether that's the convention you want for uncatalyzed two-component reactions; examples 2 and 3 use "heat".

## Outside this file

- Gemini: add `revisited: [S2-W13, S2-W14]` to `weeks`.
- Gemini: the schema makes `reagents` required and gives one `substrate` string, which fits two-component thermal reactions badly.
