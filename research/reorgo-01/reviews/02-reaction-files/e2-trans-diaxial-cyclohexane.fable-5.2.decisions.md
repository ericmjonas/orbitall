# Fable 5.2: decisions on the reviews of e2-trans-diaxial-cyclohexane

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/e2-trans-diaxial-cyclohexane.yaml`](../../reactions/v1/e2-trans-diaxial-cyclohexane.yaml), and what it changed
in [`reactions/v2/e2-trans-diaxial-cyclohexane.yaml`](../../reactions/v2/e2-trans-diaxial-cyclohexane.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | weeks.revisited: S1-W6 comes before the taught week S1-W8 | rejected | Not changed: weeks are a curriculum decision. Gemini is right that it is backwards; see Outside this file. | high |
| 2 | Gemini S1 | products: p-menth-2-ene should be named trans | accepted | The isopropyl and methyl carbons are untouched and are trans in both chlorides, so the product is trans-3-isopropyl-6-methylcyclohexene. | high |
| 3 | Gemini S2 | substrates: give connectivity and Cl's relation to methyl | accepted | Worked out from the chairs: neomenthyl has Cl cis to isopropyl and trans to methyl; menthyl has Cl trans to isopropyl and cis to methyl. | high |
| 4 | Gemini S3, Astra S5 | examples: add heating | accepted | These secondary chlorides need heat with NaOEt. Wrote "heated" with no number. | medium |
| 5 | Gemini S4, Astra S3 | steps[0]: make the text general and state the electron flow | accepted | Now "the base" and "the leaving group", with the examples' species named after. | high |
| 6 | Gemini S5 | outcome.regiochemistry: say what happens when both neighbors have an axial H | accepted | That is the neomenthyl case; Zaitsev applies. | high |
| 7 | Gemini S6 | related: previous-step links to sulfonate-ester-formation and alcohol-to-bromide-pbr3 | partly accepted | Added the tosylate link. Left out PBr₃, whose inversion on hindered cyclohexanols is less clean. | medium |
| 8 | Astra E1 | competes_with, related[2].note: E1 does not always give the Zaitsev alkene; SN2 is hindered | partly accepted | Now "usually gives mainly" and SN2 is noted as slow. Kept the entries short. | high |
| 9 | Astra E2 | fails_when[0], evidence[1]: tert-butyl biases the chair; it doesn't lock it | accepted | Replaced "locked" and "held" by the favored chair, and said what the other chair costs. | high |
| 10 | Astra E3 | evidence[0]: "which only the trans-diaxial requirement explains" overstates | accepted | Now "as the trans-diaxial requirement predicts from their chairs". | high |
| 11 | Astra S1 | add R/S descriptors for substrates and products | rejected | The trivial names with cis/trans relationships are enough, and descriptors for the alkenes would add risk for no teaching gain. I confirmed menthyl chloride as (1R,2S,5R) and neomenthyl as (1S,2S,5R) but did not add them. | medium |
| 12 | Astra S2 | note E/Z of the ring alkenes and that both chlorides share a product | rejected | E/Z has no meaning for a student in a six-membered ring. | high |
| 13 | Astra S4 | limit the axial-H test to endocyclic anti E2 | rejected | Pedantic for this file; the name already limits the scope. | high |
| 14 | Astra U1 | Hughes and Ingold attribution unverified | rejected | The study is Hughes, Ingold and Rose, J. Chem. Soc. 1953; the attribution stands. | medium |
| 15 | Astra U2 | rate comparison of the 4-tert-butylcyclohexyl bromides unverified | rejected | A standard textbook comparison (Vollhardt, Wade). Kept without a number. | medium |

## Needs a person

- Row 4: the exact temperature Hughes, Ingold and Rose used is not given; "heated" is safe but a person may want the figure.

## Outside this file

- Gemini E1: `weeks.revisited: [S1-W6]` is earlier than `taught: S1-W8`, so it can't be a revisit. Remove it or replace it with a later week.
- Gemini S6: `e1-alcohol-dehydration` has no link back to this file.
- Gemini (schema section): no primitive or step type for a conformational pre-equilibrium (ring flip).
