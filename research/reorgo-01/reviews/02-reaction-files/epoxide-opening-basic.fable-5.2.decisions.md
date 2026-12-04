# Fable 5.2: decisions on the reviews of epoxide-opening-basic

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/epoxide-opening-basic.yaml`](../../reactions/v1/epoxide-opening-basic.yaml), and what it changed
in [`reactions/v2/epoxide-opening-basic.yaml`](../../reactions/v2/epoxide-opening-basic.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S3 | steps: hardcoded to methoxide; "base needed only in catalytic amount" is false for other nucleophiles | accepted | Made step 1 general and limited regeneration to methoxide in methanol; other nucleophiles are used up. Also said the oxygen stays on the other carbon. | high |
| 2 | Gemini E2 | related: sn2 should be variant, not uses | rejected | Fifteen v1 files link to `sn2` with `uses` for exactly this, and Astra finds it appropriate. Kept for consistency. | medium |
| 3 | Astra E1 | summary, outcome, evidence[0]: "trans" and "cyclic epoxides" conflate anti attack with a product label | accepted | Every epoxide is cyclic. Now says the opening is anti and that ring-fused epoxides give trans products. | high |
| 4 | Astra E2, Gemini S1(b) | regiochemistry and evidence[1]: "whatever the cation stability" is too absolute | accepted | Now "even when the other carbon is tertiary", and "usually the less substituted". | high |
| 5 | Astra E3 | fails_when[0]: slow, not impossible | accepted | Added "Opening is then very slow." | high |
| 6 | Astra E4 | competes_with[1]: allylic alcohol formation needs a strong amide base, not just hindrance | accepted | Reworded: a lithium amide removes a β-hydrogen. Not a competitor in NaOCH₃/CH₃OH. | high |
| 7 | Astra S1 | add CIP priorities for (R) to (R) | rejected | Checked: O > CH₂O > CH₃ > H before and after, so (R) stays (R). Not needed in the file. | high |
| 8 | Astra S2 | examples[1]: explain why the product is racemic | accepted | Added a note: cyclohexene oxide is meso, and attack at either carbon gives enantiomers. | high |
| 9 | Astra S4 | soften competes_with[0] and fails_when[1] | accepted | Small wording changes. | high |
| 10 | Astra S5 | expand the acid-opening note | rejected | The existing note is enough. | high |
| 11 | Gemini S1(a) | evidence: second-order kinetics; retention at the unattacked center | partly accepted | Added the kinetics. The retention point is already example 1. | high |
| 12 | Gemini S2 | related: add williamson-ether-synthesis | accepted | The summary already makes this comparison. | high |
| 13 | Gemini S3 | safety: small epoxides are volatile, flammable alkylating agents | accepted | True of propylene oxide, which is example 1. | high |
| 14 | Gemini S4 | examples: add a non-alkoxide nucleophile | accepted | Added (R)-2-methyloxirane with NaCN giving (R)-3-hydroxybutanenitrile. Checked the label: OH > CH₂CN > CH₃ > H, same sense as the epoxide, so (R). | medium |
| 15 | Gemini S5 | competes_with: oligomerization | accepted | Added briefly. | high |

## Needs a person

- Row 14: the cyanide example's solvent (ethanol–water) is typical but not taken from a specific procedure.

## Outside this file

- Gemini (schema section): the three epoxide files use `via` inconsistently (transition state in one, product intermediate in another).
