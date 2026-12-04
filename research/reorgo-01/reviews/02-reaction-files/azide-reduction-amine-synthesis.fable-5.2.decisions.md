# Fable 5.2: decisions on the reviews of azide-reduction-amine-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/azide-reduction-amine-synthesis.yaml`](../../reactions/v1/azide-reduction-amine-synthesis.yaml), and what it changed
in [`reactions/v2/azide-reduction-amine-synthesis.yaml`](../../reactions/v2/azide-reduction-amine-synthesis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: 'the alkyl azide is not nucleophilic' is too broad | accepted | Reworded: it doesn't react with more alkyl halide, and the amine appears only after substitution. | high |
| 2 | Astra E2, Gemini E1 | steps[2]: heterolysis doesn't describe ring closure and loss of N₂ | accepted | Split into ring closure (nucleophilic-addition at P) and a reverse [2+2] (cycloaddition). This is the textbook drawing; the ring may be only a transition state. | medium |
| 3 | Gemini E2, Astra S2 | steps[3–4]: proton count and order; P–N cleavage before N is protonated would expel an amide anion | accepted | Now N is protonated, hydroxide adds to P, a second proton moves to N, then P–N breaks. | high |
| 4 | Astra E3 | summary and competes_with overstate SN2 at secondary carbons | partly accepted | Now 'unhindered secondary carbons', and E2 'smaller than with most nucleophiles'. Kept it short. | high |
| 5 | Astra E4 | fails_when[1]: chemoselectivity is all-or-nothing | partly accepted | Now says what LiAlH₄ and H₂/Pd each reduce. Left out the aza-Wittig side reaction as beyond the course. | high |
| 6 | Astra S1 | add CIP working for S → R → R | rejected | Labels are right (I checked: N > hexyl > methyl > H). The working is clutter. | high |
| 7 | Astra S3 | say PPh₃ is stoichiometric; dry ether for LiAlH₄ | rejected | Not needed for the teaching point. | medium |
| 8 | Astra S4 | scope notes on fails_when and evidence | rejected | Already clear from context. | medium |
| 9 | Astra S5 | amine-alkylation note: overalkylation is a risk, with the reason | accepted | Reworded with the reason. | high |
| 10 | Astra S6 | safety: heavy-metal azides | accepted | True and a standard lab warning. | high |
| 11 | Gemini S1 | related: add nitrile-reduction, reductive-amination, sulfonate-ester-formation | accepted | All three are useful comparisons and exist in v1. | high |
| 12 | Gemini S2 | examples[0]: solvent switch and repeated solvents in reagents | accepted | Reagents no longer repeat solvents; the note says the azide is isolated first. | high |
| 13 | Gemini S3 | examples[1]: specify a basic workup | partly accepted | Kept 'aqueous workup' and added a note that it's kept basic so the amine isn't lost as its salt. | medium |
| 14 | Gemini S4 | evidence: H₂¹⁸O labeling; observed phosphazides | rejected | Plausible but I can't confirm the specific experiments. | medium |

## Needs a person

- Whether to draw the four-membered P–N–N–N ring as an intermediate (as here and in most textbooks) or as a transition state.

## Outside this file

- Gemini (fit): the schema can't show two alternative reduction mechanisms, or a chemoselectivity outcome.
