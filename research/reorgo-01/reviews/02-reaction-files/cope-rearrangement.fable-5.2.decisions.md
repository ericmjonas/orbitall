# Fable 5.2: decisions on the reviews of cope-rearrangement

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/cope-rearrangement.yaml`](../../reactions/v1/cope-rearrangement.yaml), and what it changed
in [`reactions/v2/cope-rearrangement.yaml`](../../reactions/v2/cope-rearrangement.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | fails_when[0]: an unfavorable equilibrium limits net conversion; it doesn't stop the rearrangement. | accepted | Correct, and the degenerate Cope in the evidence shows it. Reworded. | high |
| 2 | Astra E2 | competes_with[0]: equilibrium sets the ratio only once equilibrium is reached. | accepted | Reworded briefly; left out Astra's longer text. | high |
| 3 | Astra E3 | outcome.stereochemistry: "equatorial gives (E)" overgeneralizes; add suprafacial and the axial/(Z) half. | accepted | Rule now tied to the methyl examples, with pseudo-axial giving (Z). | high |
| 4 | Astra S1 | Say where the π bonds go (C2=C3 and C4=C5) and that there's no intermediate. | accepted | Helps students draw the product. | high |
| 5 | Astra S2 | examples[0]: either enantiomer of the substrate gives the same achiral product. | accepted | Added one sentence. Left out the CIP walk-through. | high |
| 6 | Astra S3 | examples[1]: explain the meso (one eq, one ax) and (±) (both eq) outcomes. | accepted | Checked myself: meso chair gives E,Z; (±) chair gives E,E (or Z,Z from the diaxial chair); a boat reverses the pattern. Matches Doering and Roth. | high |
| 7 | Astra S4 | competes_with[1]: the boat is a higher-energy alternative, not only used when the chair is blocked. | accepted | More accurate. | high |
| 8 | Astra S5 | evidence[1]: say what the label does. | accepted | Added one sentence. | high |
| 9 | Gemini S1 | Add a sealed-tube or gas-phase note and a safety entry. | accepted | The diene can't be held at 300 °C in open glassware. Didn't quote a boiling point. | medium |
| 10 | Gemini S2 | steps: name the [3s,3s] topology; outcome: add stereochemistry transfer from C1/C6 alkene geometry. | accepted | Both correct; kept short. | high |
| 11 | Gemini S3 | fails_when: anionic oxy-Cope is also far faster; add strain relief in cis-1,2-divinylcyclopropane. | accepted | Both standard. Left out temperature figures. | high |
| 12 | Gemini S4 | evidence: first-order kinetics, negative ΔS‡, no crossover. | accepted | Standard evidence for a concerted cyclic path. No numbers added. | medium |
| 13 | Fable | (my own check) example products and geometries in v1. | no change | 3-methylhexa-1,5-diene gives hepta-1,5-diene, (E) major; meso gives (2E,6Z); (±) gives mainly (2E,6E). All correct. | high |

## Needs a person

- "about 300 °C" for 3-methylhexa-1,5-diene is the figure I remember from March. Check it, and how the original experiment was run (sealed tube or flow).

## Outside this file

- Gemini (schema fit): `reagents` must have an entry, so "heat" is listed as a reagent; `steps` has no way to mark a reversible step.
