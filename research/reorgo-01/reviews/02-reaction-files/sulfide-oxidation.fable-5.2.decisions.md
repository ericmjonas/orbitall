# Fable 5.2: decisions on the reviews of sulfide-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sulfide-oxidation.yaml`](../../reactions/v1/sulfide-oxidation.yaml), and what it changed
in [`reactions/v2/sulfide-oxidation.yaml`](../../reactions/v2/sulfide-oxidation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | stereochemistry: a racemate forms only from an achiral sulfide | accepted | A sulfide with a stereocenter gives two diastereomers. Added. | high |
| 2 | Astra E2 | summary, evidence[1]: one equivalent isn't a guarantee; isolation isn't a rate measurement | partly accepted | Summary now "about one equivalent ... used with care, stops mainly at". Evidence now "fits a second oxidation that is slower". Kept both points, which are sound. | high |
| 3 | Astra E3 | regiochemistry, competes_with[1]: "only sulfur is oxidized" isn't a general rule; excess isn't required for epoxidation | partly accepted | Reworded to "the oxygen goes onto sulfur", kept the correct statement that sulfides beat most alkenes, and changed "with excess" to "especially with excess". | high |
| 4 | Astra E4 | fails_when[0]: resolution also gives a single enantiomer | accepted | Added "or resolution of the racemate". | high |
| 5 | Astra S1 | the steps describe a peracid but example 1 uses periodate | accepted | Step 1 now begins "Shown for a peracid" and names the carboxylic acid by-product; example 1 has a note that periodate ends as iodate. | high |
| 6 | Astra S2 | add CIP priorities at sulfur | rejected | Clutter. Checked: methyl phenyl sulfoxide has O, Ph, Me and a lone pair on S, so it is chiral and (±) is right; the sulfone is achiral. | high |
| 7 | Astra S3 | mCPBA assay, temperature and peroxide quench | rejected | Lab procedure, not needed to teach the reaction. The safety line already gives the purity. | medium |
| 8 | Astra S4 | evidence[0], [2]: reword the inferences | rejected | The v1 wording is correct and plainer. | medium |

## Needs a person

None.

## Outside this file

- No Gemini review exists for this file.
