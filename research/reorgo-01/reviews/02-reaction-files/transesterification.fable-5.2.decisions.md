# Fable 5.2: decisions on the reviews of transesterification

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/transesterification.yaml`](../../reactions/v1/transesterification.yaml), and what it changed
in [`reactions/v2/transesterification.yaml`](../../reactions/v2/transesterification.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | fails_when[0]: no excess alcohol means incomplete, not failed | accepted | Added that exchange still happens but stops at a mixture. | high |
| 2 | Astra E2 | evidence[0]: 'the same mixture from either ester' needs matched amounts | accepted | Replaced with the reaction running in each direction in the other alcohol. | high |
| 3 | Astra S1 | summary: the balance involves both esters and both alcohols | accepted | Reworded. | high |
| 4 | Astra S2 | the intermediate can lose either alkoxide; acid path's leaving group | accepted | Added to step 2, and methanol as the leaving group in the acid note. | high |
| 5 | Astra S3 | stereochemistry: caveat about an enolizable α-stereocenter | rejected | The field is about the alcohol carbons and is correct. Neither example compound has a stereocenter. | medium |
| 6 | Astra S4 | dry ethanol and workup detail | rejected | Procedure detail; the saponification line already covers water. | high |
| 7 | Astra S5 | competes_with[1]: long Claisen explanation | rejected | The existing line is right, and the detail belongs in claisen-condensation. | high |
| 8 | Astra S6 | related[0].note: Fischer versus acid-catalyzed exchange | accepted | Note now says what each loses. | high |

## Needs a person

None.

## Outside this file

None.
