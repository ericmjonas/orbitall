# Fable 5.2: decisions on the reviews of malonic-ester-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/malonic-ester-synthesis.yaml`](../../reactions/v1/malonic-ester-synthesis.yaml), and what it changed
in [`reactions/v2/malonic-ester-synthesis.yaml`](../../reactions/v2/malonic-ester-synthesis.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: "forms as a racemate" isn't general; monoalkylation gives no stereocenter, and a chiral R gives diastereomers. | accepted | Rewrote to cover the three cases. | high |
| 2 | Astra E2 | steps[2]: the proton transfer that gives the carboxylate isn't tagged. | accepted | Added `proton-transfer` and the two equivalents of hydroxide. | high |
| 3 | Astra E3 | evidence[0]: "loses CO₂ only when heated" is too absolute. | accepted | Dropped "only". | medium |
| 4 | Astra E4 | related[0]: enolate-alkylation should be `uses`, not `variant`. | rejected | That file is about lithium enolates of ketones made with LDA, which this synthesis doesn't use. `variant` matches the link coming back from it. | medium |
| 5 | Astra E5 | related[1]: the diacid isn't a β-keto acid, so use `contrast`. | rejected | Astra couldn't see the linked file. It's named "Decarboxylation of β-keto acids and malonic acids" and links here as `step-of`. Added a note saying so. | high |
| 6 | Astra S1 | summary: two alkylations give R¹R²CHCOOH. | accepted | One sentence. | high |
| 7 | Astra S2 | steps[1]: mention inversion at the halide carbon and hindered primary halides. | rejected | Covered by the sn2 link; it would clutter the step. | medium |
| 8 | Astra S3 | steps[4]: say which oxygen takes the proton. | accepted | Added. | high |
| 9 | Astra S4 | examples: add carbon counting and CIP priorities. | rejected | I checked all three products and the (±) label, and they're right. The extra text isn't needed. | high |
| 10 | Astra S5 | examples[2]: explain the two deprotonations and the ring closure. | accepted | Added as a note, without the dilution advice. | high |
| 11 | Astra S6 | competes_with[0]: say why dialkylation happens and how to limit it. | accepted | Short addition. | high |
| 12 | Fable | steps[1].via said "dialkyl alkylmalonate", which reads like a dialkylated product. | fixed | It's diethyl alkylmalonate. | high |

## Needs a person

None.

## Outside this file

None.
