# Fable 5.2: decisions on the reviews of keto-enol-tautomerization

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/keto-enol-tautomerization.yaml`](../../reactions/v1/keto-enol-tautomerization.yaml), and what it changed
in [`reactions/v2/keto-enol-tautomerization.yaml`](../../reactions/v2/keto-enol-tautomerization.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: "every reaction in this area starts here" conflates tautomerization with making an enolate by strong base. | partly accepted | Reworded: the reactions start by forming the enol or the enolate. Astra's replacement was longer than needed. | high |
| 2 | Astra E2 | outcome.regiochemistry: "more substituted enol" is a trend, and assumes both sides can enolize. | accepted | Now "more stable enol … usually the more substituted". | high |
| 3 | Astra E3 | outcome.stereochemistry: only enolization at the stereocenter racemizes it; a single protonation doesn't "give the more stable diastereomer". | accepted | Both right. Rewritten, and a note added to the 2-methylcyclohexanone example. | high |
| 4 | Astra E4 | evidence[0]: state the conditions for the rate law. | partly accepted | Added "at ordinary halogen concentrations". The rest of the item was already correct. | medium |
| 5 | Astra E5, Astra U1 | evidence[1]: equal rates are not general for any ketone with an α stereocenter; no substrate named. | accepted | Limited to a ketone whose only α-H is at the stereocenter and named 2-methyl-1-phenylbutan-1-one, the classic substrate (Bartlett and Stauffer for iodination; Ingold and co-workers for exchange). | medium |
| 6 | Astra S1 | examples[0–1]: enol isn't isolable; CIP priorities for the ketone. | partly accepted | Added "can't be isolated this way". The (±) product label was already right. | high |
| 7 | Astra S2 | examples[2]: use a large excess of D₂O; workup cautions. | partly accepted | Added "large excess" to the solvent. Workup detail left out. | medium |
| 8 | Astra S3 | steps: spell out the reverse (ketonization) steps. | partly accepted | One clause added to the acid path's second step. The base path already says it. | medium |
| 9 | Astra S4 | fails_when[1]: Bredt's rule applies to small bridged systems and to that site only. | accepted | Added both qualifications. | high |
| 10 | Astra S5 | related[1].note: name the kind of base. | accepted | Added "such as LDA". | high |
| 11 | Astra S6 | summary: β-diketones have much more enol. | accepted | Added in one clause, with no number. | high |

## Needs a person

- evidence[1]: confirm the substrate and attributions for the equal-rate experiments (racemization versus iodination; racemization versus deuterium exchange) against a textbook such as Lowry and Richardson or March. The exchange result is usually quoted for base catalysis, so "acid-catalyzed" may need narrowing for that half.

## Outside this file

None.
