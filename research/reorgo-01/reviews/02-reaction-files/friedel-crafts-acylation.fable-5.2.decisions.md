# Fable 5.2: decisions on the reviews of friedel-crafts-acylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/friedel-crafts-acylation.yaml`](../../reactions/v1/friedel-crafts-acylation.yaml), and what it changed
in [`reactions/v2/friedel-crafts-acylation.yaml`](../../reactions/v2/friedel-crafts-acylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E3, Gemini E1 | steps[4]: workup tagged proton-transfer | accepted | The ketone is bound to Al, not deprotonated. Now ligand-exchange. | high |
| 2 | Gemini E2, Astra S2 | summary: anhydrides need more than two equivalents of AlCl₃ | accepted | Standard: the carboxylate by-product binds a second AlCl₃. | high |
| 3 | Astra E1 | regiochemistry: para as a general rule | partly accepted | Now 'usually goes mainly para'. Kept it one sentence. | high |
| 4 | Astra E2, Gemini S4 | stereochemistry: 'achiral aryl ketone' is true only of the examples | accepted | Now 'joins two sp² carbons, and no stereocenter forms'. | high |
| 5 | Astra E4, Gemini S3 | examples[1].notes: 'acyl electrophile with its AlCl₃' contradicts step 1 | accepted | Reworded to the bulky electrophile next to the methyl group. Didn't adopt Gemini's two-contributor acylium name. | high |
| 6 | Astra E5 | fails_when[1]: catalytic AlCl₃ gives low conversion, not nothing | accepted | Reworded. | high |
| 7 | Astra E6, Gemini S2 | 'never rearranges'; loss of CO from some acylium ions | accepted | Softened the evidence line and added pivaloyl chloride giving tert-butylbenzene to competes_with. | high |
| 8 | Astra E7 | related notes on alkylation and Wolff–Kishner overstate | accepted | Alkylation is 'prone to' both problems; Wolff–Kishner note now uses propylbenzene. | high |
| 9 | Astra S1 | hedge the free acylium ion and the slow step | rejected | The textbook mechanism is what the course teaches; the hedges would blur it. | medium |
| 10 | Astra S3 | dry conditions and quench procedure | rejected | The safety line already covers the quench. | medium |
| 11 | Astra S4, Gemini S1 | fails_when: halobenzenes still react; NHR; N-acylation | accepted | Split into ring deactivation and amine entries. Left out the Fries rearrangement. | high |
| 12 | Gemini S2 | anisole ether cleavage by AlCl₃ | rejected | Real but a detail; anisole normally acylates fine. | medium |
| 13 | Astra S5 | evidence[0]: 'without added Lewis acid' | accepted | Small and right. | high |
| 14 | Gemini S5 | related: acid-chloride-formation, anhydride-acyl-substitution, eas-meta-director; baeyer-villiger; revisited week | partly accepted | Added the first three. Left out Baeyer–Villiger. Weeks are out of scope; see below. | high |
| 15 | Gemini S6 | safety: HCl gas; add temperatures | partly accepted | Added the HCl line. Didn't add temperatures, which aren't needed for the outcome. | high |

## Needs a person

None.

## Outside this file

- Gemini S5: consider `revisited: [S2-W9]`; and wolff-kishner-reduction links back here as contrast, where previous-step would fit.
- Gemini (fit): no chemoselectivity field for the single-acylation outcome.
