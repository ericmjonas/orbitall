# Fable 5.2: decisions on the reviews of dichlorocarbene-cyclopropanation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/dichlorocarbene-cyclopropanation.yaml`](../../reactions/v1/dichlorocarbene-cyclopropanation.yaml), and what it changed
in [`reactions/v2/dichlorocarbene-cyclopropanation.yaml`](../../reactions/v2/dichlorocarbene-cyclopropanation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | fails_when: electron-poor alkenes are slow, not impossible. | accepted | Reworded to 'strongly electron-poor' and slow. | high |
| 2 | Astra E2, Gemini E1 | competes_with: 'so the alkene is used in excess' is wrong. | accepted | Rewritten: water and hydroxide give CO and formate, alcohols trap the carbene, and dry KOtBu or phase transfer avoids both. Left out orthoformates and Gemini's stoichiometry advice. | high |
| 3 | Astra E3 | evidence[0]: retention of geometry doesn't alone prove one step. | accepted | Now says it rules out an intermediate that lives long enough to rotate. | high |
| 4 | Astra S1, Gemini S2 | Say the cis product is meso and the trans one racemic. | accepted | I checked: cis has a mirror plane; trans is the (2R,3R)/(2S,3S) pair. Did not add Gemini's facial selectivity and OH-directing remarks. | high |
| 5 | Astra S2 | examples[0]: say the product is cis-fused and achiral. | accepted | Correct; one sentence, no descriptors. | high |
| 6 | Astra S3, Gemini S3 | Base is consumed; the butenes are gases at rt; add temperatures. | accepted | Used 'about 0 °C' and 'below 0 °C' and the butenes' boiling range, not Gemini's exact figures. | medium |
| 7 | Astra S4, Gemini S4 | steps[0]: say the deprotonation is reversible. steps[2]: add a transition state and the orbital picture. | accepted | Matches the Hine evidence line and the summary. | high |
| 8 | Gemini S1 | outcome.regiochemistry: add which C=C reacts in a polyene and 1,2 addition to dienes. | accepted | Standard behavior of an electrophilic carbene. | high |
| 9 | Gemini S5 | Add safety for chloroform and base. | accepted | Left out the phosgene remark. | high |
| 10 | Gemini S6 | related: add e2 as a contrast (α- against β-elimination). | rejected | Rated medium by Gemini and a matter of taste. | medium |

## Needs a person

- `examples[*].temperature`: 'about 0 °C' and 'below 0 °C' are from memory of the Doering–Hoffmann and Skell procedures. Check a procedure.

## Outside this file

- Gemini (schema): the vocabulary calls carbene addition 'non-pericyclic', but it is a cheletropic reaction; no area for carbenes in S2-W13; `epoxidation` has no link back to this file.
