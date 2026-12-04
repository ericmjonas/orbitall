# Fable 5.2: decisions on the reviews of electrocyclic-4pi-thermal

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/electrocyclic-4pi-thermal.yaml`](../../reactions/v1/electrocyclic-4pi-thermal.yaml), and what it changed
in [`reactions/v2/electrocyclic-4pi-thermal.yaml`](../../reactions/v2/electrocyclic-4pi-thermal.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: "each stereoisomer gives one specific diene isomer" ignores the choice between the two conrotatory senses. | partly accepted | Reworded: conrotation ties the cyclobutene's configuration to the diene's geometry. The detail went into outcome.stereochemistry. | high |
| 2 | Astra E2, Gemini S2 | outcome.stereochemistry: state the results for the dimethyl cases; name torquoselectivity and its electronic side. | accepted | The trans rule isn't general. Added that both senses are allowed, that outward wins for alkyl and donor groups, and that CHO turns inward (Houk). | high |
| 3 | Gemini S2 | Add that unlike cis substituents can give (E,Z)/(Z,E) mixtures. | rejected | Correct but one case too many for this entry. | medium |
| 4 | Astra E3 | competes_with[0]: the real competitor is the other allowed conrotation; "forbidden" needs qualifying. | accepted | Rewritten. | high |
| 5 | Gemini E1, Astra E4 | fails_when[0]: not all bicyclic cyclobutenes are constrained, and more heat doesn't give the conrotatory product. | accepted | Limited to cis-fused bicyclic cyclobutenes with a small second ring; said they give the cis,cis-diene at much higher temperature by another path. Didn't add Gemini's eight-membered-ring detail. | medium |
| 6 | Astra E5, Gemini S3 | evidence[0]: tie it to the dimethyl results; stereospecificity supports concertedness rather than proving it; note the less stable diene forms. | accepted | Rewritten, with first-order gas-phase kinetics as a second line. Left out solvent and inhibitor effects, which I couldn't confirm. | high |
| 7 | Astra S1 | examples: the cis substrate is meso; both trans enantiomers give the same achiral diene. | accepted | Checked both, and both product names: cis gives (2E,4Z), trans gives (2E,4E) by outward rotation. Short notes added. | high |
| 8 | Astra S2 | summary and steps[0]: say where the four electrons come from and which π bonds form. | accepted | The cyclobutene has only two π electrons, so the count needed explaining. | high |
| 9 | Gemini S1 | examples: add temperature 150–175 °C. | rejected | v1 removed the temperature on purpose because sources differed. I recall 175 °C for the cis isomer from textbooks but not well enough to add it. | low |
| 10 | Astra S3 | examples solvent: say gas-phase thermolysis only. | rejected | "None (gas phase or neat)" is already accurate. | medium |
| 11 | Gemini S4 | related: add diels-alder as next-step. | accepted | Opening then trapping is a real and common sequence. | medium |
| 12 | Gemini S5 | safety: add a section on heating volatile compounds in sealed vessels. | rejected | The schema asks for safety only where it matters for teaching; this is general lab practice. | medium |

## Needs a person

- A temperature for the two examples. Textbooks commonly show 175 °C for the cis isomer; confirm before adding.
- `fails_when[0]`: confirm the bicyclo[3.2.0]hept-6-ene statement against Clayden.

## Outside this file

- Gemini: for reagentless thermal reactions the schema forces "heat" into `reagents` while `temperature` stays optional.
