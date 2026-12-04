# Fable 5.2: decisions on the reviews of wittig-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/wittig-reaction.yaml`](../../reactions/v1/wittig-reaction.yaml), and what it changed
in [`reactions/v2/wittig-reaction.yaml`](../../reactions/v2/wittig-reaction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | evidence[1]: "E/Z matches cis/trans" pairs them the wrong way round and ignores drift. | accepted | cis-Oxaphosphetane gives Z. Rewritten as Z/E matching cis/trans when the oxaphosphetanes don't interconvert. | high |
| 2 | Astra E2 | steps[2]: the direct [2+2] picture depends on lithium salts being absent, not on the ylide class. | accepted | This is the current view (Vedejs; Gilheany). Reworded, and "sets the E/Z ratio" is now "normally sets". | high |
| 3 | Astra E3 | fails_when[0]: HWE isn't a general cure for unreactive ketones. | partly accepted | Now "often used instead", with the reason (the phosphonate anion is more reactive). | medium |
| 4 | Astra E4 | steps[0]: "bromide" against "alkyl halide"; state the SN2 limits and the need for an H on carbon. | accepted | Reworded. | high |
| 5 | Astra S1 | summary, outcome.regiochemistry: say which atoms the C=C joins. | accepted | One sentence in outcome. | high |
| 6 | Astra S2 | summary, steps[1], fails_when[1]: making the ylide in place isn't universal; example 3 uses a preformed ylide. | partly accepted | Summary now says "usually", and example 3 has a note. Step 2 already covered stabilized ylides. | high |
| 7 | Astra S3 | examples: add CIP working; say what cis means. | partly accepted | Checked: (Z)-prop-1-en-1-ylbenzene and ethyl (E)-cinnamate are right. Added what cis means in step 4; no CIP working. | high |
| 8 | Astra S4 | examples[0].notes, related[2].note: the dehydration comparison is for this substrate. | accepted | Small rewording; "usually" in the link note. | high |
| 9 | Astra S5 | competes_with[1]: lithium salts are a condition, not a competing pathway; HWE E-selectivity is a tendency. | accepted | Merged the two competes_with entries; HWE note says "usually E-selective". | high |

## Needs a person

None.

## Outside this file

None.
