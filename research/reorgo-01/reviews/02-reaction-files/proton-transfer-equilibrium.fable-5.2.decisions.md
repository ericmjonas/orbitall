# Fable 5.2: decisions on the reviews of proton-transfer-equilibrium

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/proton-transfer-equilibrium.yaml`](../../reactions/v1/proton-transfer-equilibrium.yaml), and what it changed
in [`reactions/v2/proton-transfer-equilibrium.yaml`](../../reactions/v2/proton-transfer-equilibrium.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: "a limited amount of base removes the most acidic proton" mixes up equilibrium and kinetic selectivity. | accepted | The most acidic site wins only at equilibrium. Reworded, and added that C–H protons can be removed under kinetic control. Kept it short for a week-3 file. | high |
| 2 | Astra E2 | outcome.stereochemistry: the enolate loses the stereocenter; racemization comes from reprotonation, and can be epimerization. | accepted | Reworded along those lines. | high |
| 3 | Astra E3 | examples[1].notes: pKa 6.4 is the apparent value for CO₂/H₂CO₃ in water, not for H₂CO₃ itself. | partly accepted | 6.4 is the value every textbook table gives for carbonic acid, so I kept it, with a few words saying what it measures. Added that CO₂ escapes. | high |
| 4 | Astra E4 | evidence[1]: "downhill" alone doesn't mean diffusion-controlled, and "charge has to spread" is not a general reason for slow carbon acids. | partly accepted | Limited the statement to favorable O/N transfers in water. Replaced the reason with the enolate example (bonds and geometry change), without Astra's longer wording. | medium |
| 5 | Astra S1 | summary: give the exact formula and say it predicts equilibrium, not rate. | partly accepted | The v1 formula is already correct and plainer. Added one sentence on position against rate. | high |
| 6 | Astra S2 | examples[0]: the table pKa values aren't liquid-ammonia values; don't work up with water. | partly accepted | Added the caveat about the pKa values. The workup remark isn't needed: the product listed is the acetylide. | high |
| 7 | Astra S3 | fails_when: these are failures to build up the conjugate base, not of proton transfer. | rejected | A fair distinction, but the entries read correctly as they are. | high |
| 8 | Astra S4 | related: the kinetic-enolate note should say what makes it kinetic. | accepted | Reworded the note. | high |
| 9 | Fable | (my own check) pKa values in the examples. | no change | Alkyne 25, NH₃ 38, water 15.7, ArCO₂H about 4.5 and ArOH 9–10 for 4-hydroxybenzoic acid, carbonic acid 6.4 are all the usual table values. | high |

## Needs a person

- Water's pKa is given as 15.7, the traditional textbook value. Some recent authors argue for 14.0. The course should pick one and use it in every file.

## Outside this file

None.
