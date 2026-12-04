# Fable 5.2: decisions on the reviews of nitrile-hydrolysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/nitrile-hydrolysis.yaml`](../../reactions/v1/nitrile-hydrolysis.yaml), and what it changed
in [`reactions/v2/nitrile-hydrolysis.yaml`](../../reactions/v2/nitrile-hydrolysis.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: "water adds twice to a C≡N group" mixes stoichiometry with mechanism. | accepted | The second water adds to the amide C=O. Reworded as two waters overall: hydration, then amide hydrolysis. | high |
| 2 | Astra E2 | steps[4–5]: "nitrogen leaves, taking a proton from water as it goes" fixes one timing; draw NH₂⁻ leaving, then a proton transfer. | partly accepted | Didn't adopt free NH₂⁻ as the drawn leaving group; it is misleading in water. The text now says the proton arrives as the nitrogen leaves or just after. | medium |
| 3 | Astra E3 | steps[6]: "benzoic acid" is specific to example 1. | accepted | Made generic. | high |
| 4 | Astra E4 | related[3]: Sandmeyer makes the nitrile, so it is a previous step, not a contrast. | accepted | Matches the vocabulary's definition. | high |
| 5 | Astra S1 | steps[0–3]: spell out the proton shuttle. | partly accepted | Step 3's text now names the two proton transfers. Left out the resonance-form detail. | high |
| 6 | Astra S2 | The steps are the basic pathway, but example 2 is acidic. | accepted | Scoped the steps to base, and outlined the acid pathway in the summary and in example 2's notes. | high |
| 7 | Astra S3 | examples: equivalents of base; don't acidify a mixture that still holds NaCN. | partly accepted | Added the HCN warning to example 2's notes. Left out the equivalents. | high |
| 8 | Astra S4 | outcome/summary: spell out the carbon mapping. | rejected | Already clear from the examples and the regiochemistry line. Both products checked: achiral, names right. | high |
| 9 | Astra S5 | competes_with/evidence: amide isolation isn't guaranteed by stopping early. | partly accepted | Evidence now says "from some nitriles ... under milder conditions". Kept `competes_with` as it is. | medium |
| 10 | Astra S6 | fails_when: depends on whether acid or base is chosen. | accepted | Reworded. | high |
| 11 | Astra S7 | related notes: the Grignard gives a ketone only after hydrolysis. | partly accepted | Added "after hydrolysis". The other notes were fine. | high |
| 12 | Fable | (my own find) steps[2] said "two proton transfers" but listed one primitive. | fixed | Now `[proton-transfer, proton-transfer]`, as the vocabulary asks for tautomerization. | high |
| 13 | Fable | (my own find) The summary's cyanide SN2 route had no link. | fixed | Added `sn2` as previous-step. | high |
| 14 | Fable | (my own find) outcome.stereochemistry ignored an α-stereocenter. | fixed | Added that a stereocenter bearing H next to the nitrile can epimerize in hot base. | medium |

## Needs a person

- Step 5: check how the course text draws the loss of nitrogen from the tetrahedral intermediate in base (NH₂⁻ leaving and then protonated, as in McMurry, or protonated as it leaves).

## Outside this file

None.
