# Fable 5.2: decisions on the reviews of nabh4-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/nabh4-reduction.yaml`](../../reactions/v1/nabh4-reduction.yaml), and what it changed
in [`reactions/v2/nabh4-reduction.yaml`](../../reactions/v2/nabh4-reduction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E2 | steps[1] protonates "the alkoxide", but steps[0] ends at an alkoxyborate with a B–O bond | accepted | Release needs the B–O bond cleaved by solvent or workup. Now `[ligand-exchange, proton-transfer]`; the four-hydrides point moved to step 1. | high |
| 2 | Astra E1 | Acids don't "survive": they use up borohydride and give H₂ | accepted | Not reduced, but not inert. Reworded the summary. fails_when is unchanged, since it's about the acid as the target. | high |
| 3 | Astra E3 | Enones don't reliably give "mainly the 1,2-adduct" | accepted | Simple enones such as cyclohexenone give a lot of 1,4-reduction. Now says a mixture that depends on the enone. | high |
| 4 | Astra E4 | "In cyclohexanones" is too general | accepted | Limited to unhindered cyclohexanones held in one chair. | high |
| 5 | Astra S1 | Add a CIP note to example 1 | rejected | (±) already says it; the name and label are right. | high |
| 6 | Astra S2 | Example 2: the products are achiral diastereomers | partly accepted | Added "Both products are achiral." I checked trans = equatorial OH. | high |
| 7 | Astra S3 | Reword excess-reagent and workup advice | rejected | The existing entries say the same thing more briefly. | medium |
| 8 | Astra S4 | The O–D label is exchangeable | accepted | Added in parentheses, and "none on carbon". | high |
| 9 | Astra S5 | Link notes: "preferentially", not exclusively; "cleanly" overclaims | accepted | Small wording changes to both notes. | high |
| 10 | Astra U1 | Evidence lines cite no experiment | rejected | Both are standard textbook observations. | medium |

## Needs a person

None.

## Outside this file

None.
