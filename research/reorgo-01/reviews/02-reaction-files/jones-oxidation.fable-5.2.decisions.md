# Fable 5.2: decisions on the reviews of jones-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/jones-oxidation.yaml`](../../reactions/v1/jones-oxidation.yaml), and what it changed
in [`reactions/v2/jones-oxidation.yaml`](../../reactions/v2/jones-oxidation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | examples[0].notes: green Cr(III) doesn't show the oxidation is done | accepted | Green shows oxidant used up; the end point is an orange color that stays. Reworded. | high |
| 2 | Astra E2 | outcome.regiochemistry: "only the carbinol carbon" and "tertiary alcohols don't react" are too broad | partly accepted | Dropped "only", and said tertiary alcohols lack the carbinol H but can dehydrate in the acid. Didn't add a list of other oxidizable groups. | high |
| 3 | Astra S1 | steps: the oxygen attacks chromium; Cr(IV) isn't the final Cr(III); add proton-transfer to step 4 | accepted | "Adds to Cr=O" was loose. Added one sentence on Cr(IV) going on to Cr(III), without the detail of those steps. | high |
| 4 | Astra S2 | steps[2], [3]: only primary alcohols take the hydrate path | accepted | Marked in steps 2 and 3. | high |
| 5 | Astra S3 | competes_with: separate incomplete oxidation from ester formation by the hemiacetal | accepted | Split into two entries. | high |
| 6 | Astra S4 | examples[1]: say both isomers give the same achiral ketone | accepted | One-line note. The longer symmetry argument isn't needed. | high |
| 7 | Astra S5 | Add oxidant accounting, the propan-2-ol quench and waste handling | partly accepted | Added the quench to example 1 and a waste clause to safety. Left out the electron accounting. | high |
| 8 | Astra S6 | evidence[0]: Westheimer's isotope effect was measured on propan-2-ol | accepted | Named the substrate. Kept "several-fold" with no number. | high |

## Needs a person

None.

## Outside this file

None.
