# Fable 5.2: decisions on the reviews of hell-volhard-zelinsky

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/hell-volhard-zelinsky.yaml`](../../reactions/v1/hell-volhard-zelinsky.yaml), and what it changed
in [`reactions/v2/hell-volhard-zelinsky.yaml`](../../reactions/v2/hell-volhard-zelinsky.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | steps[0–1]: the C=O oxygen, not the OH oxygen, attacks PBr₃; a proton transfer is missing; addition and collapse are bundled | accepted | Rewrote as four steps (attack by C=O oxygen, loss of H⁺, bromide addition, collapse), which matches `acid-chloride-formation`. | medium |
| 2 | Gemini E2, Astra E3 | steps[6]: hydrolysis lacks its proton transfer; the exchange with unreacted acid is not "the same" step but goes through a mixed anhydride | accepted | Added proton-transfer to the hydrolysis and described the exchange separately. Kept it as one step with three primitives instead of Gemini's three steps. | high |
| 3 | Astra E1, Gemini S3 | summary, outcome.regiochemistry: "only once" contradicts competes_with | accepted | Now one bromine with one equivalent of Br₂; more is possible with excess. | high |
| 4 | Astra E2 | outcome.stereochemistry: racemate statement is not general | accepted | Made conditional, with the diastereomer case. | high |
| 5 | Gemini S1, Astra S2 | examples[0]: add heating and one equivalent of Br₂ | accepted | HVZ is run hot. Wrote "heated" without a number. | medium |
| 6 | Gemini S2, Astra S3 | steps[2–5]: add via names, name the base, state the electron flow and HBr regeneration | partly accepted | Added the via names, the electron flow and HBr regeneration. Did not name bromide as the base; the base is not established. | high |
| 7 | Gemini S4 | evidence: trap the α-bromo acyl bromide with an alcohol; racemization of chiral acids | partly accepted | Added the alcohol trap, a standard variant. Left out the racemization line. | medium |
| 8 | Astra S4 | evidence[0]: the rate contrast supports the acyl bromide, not the enol directly | accepted | Reworded so the enol is by analogy with ketones. | high |
| 9 | Gemini S5 | related: link the SN2 follow-up | accepted | Added `sn2` as next-step. | high |
| 10 | Gemini S6, Astra S5 | fails_when and safety: groups that react with Br₂/PBr₃; Br₂ vapor and HBr | accepted | Added one line each. | high |
| 11 | Astra S1 | add CIP priorities for the racemic product | rejected | (±)-2-bromobutanoic acid is right as it stands. | high |

## Needs a person

- Row 1: which oxygen of the acid attacks PBr₃ is drawn both ways in textbooks. v2 follows `acid-chloride-formation` (the C=O oxygen).

## Outside this file

- Gemini S5: `acid-chloride-formation` has no link back to this file.
- Gemini (schema section): `steps` can't mark a catalytic cycle or a separate workup.
