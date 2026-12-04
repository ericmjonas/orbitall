# Fable 5.2: decisions on the reviews of radical-halogenation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/radical-halogenation.yaml`](../../reactions/v1/radical-halogenation.yaml), and what it changed
in [`reactions/v2/radical-halogenation.yaml`](../../reactions/v2/radical-halogenation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | "racemic there": racemic describes a mixture, and other stereocenters make the faces unequal | accepted | Now "loses its configuration", and racemic only if it's the product's only stereocenter. | high |
| 2 | Astra E2 | regiochemistry states a per-hydrogen preference as a product rule | accepted | Rate per H times number of H, for both halogens. Kept it shorter than Astra's text. | high |
| 3 | Astra E3 | steps[1].via: "tertiary alkyl radical" isn't general | accepted | Now "alkyl radical", with tert-butyl as the example. | high |
| 4 | Astra E4 | fails_when: O₂ doesn't necessarily stop the reaction | accepted | Reworded: it traps radicals, slowing or stopping the chain. | high |
| 5 | Astra S1 | examples: say the products are monohalides; excess alkane limits, not prevents | accepted | Two small wording changes. | high |
| 6 | Astra S2 | examples[2]: add CIP working | partly accepted | Checked the order CH₂Cl > C₂H₅ > CH₃ > H; the labels are right. Added a short note without the CIP detail. | high |
| 7 | Astra S3 | give the chlorine side of the Hammond argument | accepted | H abstraction by Cl• is exothermic, so its transition state is early. Added to step 2. | high |
| 8 | Astra S4 | evidence[0]: define quantum yield more carefully | rejected | The item already says it correctly. | high |
| 9 | Astra S5 | related[0].note: NBS keeps Br₂ low | accepted | Added a phrase. | high |
| 10 | Astra S6 | 2-methylpropane is a gas; add hazards | accepted | Solvent now says gas phase; added HX and the Cl₂–hydrocarbon hazard. | high |
| 11 | Astra U1 | couldn't verify the racemization result for example 3's substrate | rejected | It's the classic experiment (Brown, Kharasch and Chao, 1940; in Morrison and Boyd). Made evidence[1] cite that experiment instead of a general statement. | high |

## Needs a person

None.

## Outside this file

None.
