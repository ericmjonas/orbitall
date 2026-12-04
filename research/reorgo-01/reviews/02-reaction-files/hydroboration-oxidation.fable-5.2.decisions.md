# Fable 5.2: decisions on the reviews of hydroboration-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/hydroboration-oxidation.yaml`](../../reactions/v1/hydroboration-oxidation.yaml), and what it changed
in [`reactions/v2/hydroboration-oxidation.yaml`](../../reactions/v2/hydroboration-oxidation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: 'a new stereocenter forms as a racemate' is not automatic. | accepted | Now conditional on an achiral alkene and borane and a chiral product. | high |
| 2 | Astra E2 | steps: one B–H addition gives RBH₂, not R₃B; the source of HOO⁻ is missing. | accepted | Added the further additions to step 1 and a proton-transfer step for HOO⁻. Renumbered the 'steps repeat' sentence. | high |
| 3 | Astra E3 | fails_when: the acid or aldehyde consumes borane; the alkene still reacts. | accepted | Reworded as loss of selectivity. | high |
| 4 | Astra S1 | examples[0]: add that H and OH are cis and the (1R,2R)/(1S,2S) descriptors. | accepted | I worked the descriptors out from a drawing: trans is (1R,2R)/(1S,2S). | high |
| 5 | Astra S2 | Regiochemistry is a preference; 'nothing rearranges' should mean the skeleton. | accepted | Both reworded briefly. Kept competes_with as it was. | high |
| 6 | Astra S3 | steps[3]: say the C–O bond stays intact. | accepted | One sentence. | high |
| 7 | Astra S4 | examples[1]: 9-BBN has one B–H bond. | accepted | Added to the note. | high |
| 8 | Astra S5, Astra U1 | evidence[0]: 'so no free carbocation forms' is too strong; the named substrate couldn't be verified. | partly accepted | Now 'argues against a free carbocation'. Kept 3,3-dimethylbut-1-ene, a standard textbook case. | high |
| 9 | Astra S6 | safety: separate the dry hydroboration from the aqueous oxidation. | accepted | Correct and short. | high |
| 10 | Fable | (my own find) related was in flow style in v1. | fixed | The brief asks for block style. | high |

## Needs a person

None.

## Outside this file

None.
