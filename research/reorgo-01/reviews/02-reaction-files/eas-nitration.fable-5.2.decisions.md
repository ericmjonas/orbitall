# Fable 5.2: decisions on the reviews of eas-nitration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/eas-nitration.yaml`](../../reactions/v1/eas-nitration.yaml), and what it changed
in [`reactions/v2/eas-nitration.yaml`](../../reactions/v2/eas-nitration.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini S3 | summary: ring attack as the slow step of every EAS | accepted | Now 'usually the slow step'. Kept nitration as the model for EAS. | high |
| 2 | Astra E2, Gemini S4 | fails_when[0]: aniline doesn't simply fail | accepted | Now a meta-rich mixture plus oxidation, with the acetanilide fix. Also added phenols. | high |
| 3 | Astra E3 | evidence[1]: 'same rate' and the inference | accepted | Now 'nearly the same rate', and the C–H bond 'is not broken in the slow step'. | high |
| 4 | Astra E4 | related[0]: eas-bromination should be contrast | rejected | It's the same reaction type with a different electrophile, which is what variant means. | medium |
| 5 | Astra S1, Gemini S2 | electron bookkeeping when the ring attacks N | accepted | Added that an N=O π bond moves onto oxygen, and that ortho and para are relative to the attacked carbon. | high |
| 6 | Astra S2 | clarify that 1,3-dinitrobenzene is the product of the second nitration | rejected | Already clear. | high |
| 7 | Astra S3 | stereochemistry: planarity isn't the reason | accepted | Now 'no stereocenter forms; nitrobenzene is achiral'. | high |
| 8 | Astra S4 | related[3].note: 'the usual next step' | accepted | Now 'a common next step'. | high |
| 9 | Astra S5 | safety: benzene | accepted | Added. Left out methemoglobinemia. | high |
| 10 | Gemini S1 | related: add eas-sulfonation, eas-ortho-para-activator, snar | accepted | All correct; the regiochemistry field already points at the directing-effect files. | high |
| 11 | Gemini S5 | weeks: add revisited S2-W8 | not changed (outside this file) | Weeks are outside this file's scope; see below. | medium |
| 12 | Fable | steps[1]: added that an oxygen lone pair pushes water out | fixed | Completes the electron bookkeeping for the nitronium ion. | high |

## Needs a person

None.

## Outside this file

- Gemini S5: consider `revisited: [S2-W8]`, where nitration returns as the way into anilines and SNAr substrates.
- Gemini (fit): the EAS files generate their electrophiles in different numbers of steps.
