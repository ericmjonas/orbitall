# Fable 5.2: decisions on the reviews of grignard-enone-1-2-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/grignard-enone-1-2-addition.yaml`](../../reactions/v1/grignard-enone-1-2-addition.yaml), and what it changed
in [`reactions/v2/grignard-enone-1-2-addition.yaml`](../../reactions/v2/grignard-enone-1-2-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E4 | evidence[1]: "depends on the reagent, not on the enone" is false | accepted | It contradicts the file's own regiochemistry. The Kharasch result shows the reacting species matters; the enone matters too. | high |
| 2 | Gemini E2, Astra E2 | examples[1].notes: the by-product with NaBH₄ alone is cyclohexanol, not cyclohexanone | accepted | Cyclohexanone is reduced by NaBH₄ faster than the enone. | high |
| 3 | Gemini E2 | examples[1]: move the Luche reduction to `nabh4-reduction` | partly accepted | I can't edit that file, and the example was put here on purpose. Kept it, but relabeled it as a comparison and said it is not a Grignard reaction (as Astra S4 suggests). | medium |
| 4 | Gemini E2 | add a chalcone example with PhLi | accepted | Classic contrast: PhMgBr adds 1,4 to chalcone (Kohler), PhLi mainly 1,2 (Gilman and Kirby). Added as example 3, no ratios. Product has no stereocenter (two phenyls on C1); (E) kept. | medium |
| 5 | Gemini E3, Astra S4 | related: nabh4-reduction should be `contrast` | accepted | A reduction isn't the same reaction as C–C addition, and `nabh4-reduction` already links back as `contrast`. | high |
| 6 | Astra E1, Gemini S3 | stereochemistry: the racemate statement isn't general | accepted | Made conditional, added chiral enones and that the C=C geometry is kept. | high |
| 7 | Astra E3 | fails_when[0]: copper isn't a universal failure | partly accepted | Now "even catalytic amounts can switch". The warning is worth keeping. | high |
| 8 | Astra S1 | mention the lithium alkoxide for RLi; charge is a rationale only | partly accepted | Added one sentence on RLi to steps[0], and the stronger 1,2 preference of RLi to the outcome. Kept the charge rationale. | high |
| 9 | Astra S2 | add CIP analysis of the products | rejected | Clutter. Checked: both allylic alcohols have one stereocenter at C1, so (±) is right. | high |
| 10 | Astra S3 | the 1,4 path gives a magnesium enolate before workup | accepted | Added to competes_with[0]. | high |
| 11 | Astra S5, Astra U1, Gemini S5 | evidence[0]: unsourced non-interconversion claim; add that the 1,4-adduct is more stable | accepted | Rewrote: the less stable product forms and stays because addition is irreversible. Stated as reasoning, not as one named experiment. | high |
| 12 | Gemini S1 | add safety | accepted | Standard hazards of RMgX, RLi and ether. | high |
| 13 | Gemini S2 | fails_when: hindered carbonyls; acidic groups | accepted | Both correct. Left out β-hydride reduction and CeCl₃ additives. | high |
| 14 | Gemini S4 | related: add diene-hbr-1-2-addition and aldol-condensation | accepted | Both exist and fit. | medium |

## Needs a person

- Row 4: check the chalcone example against a source. I remember PhMgBr giving almost only the 1,4-adduct and PhLi mainly the 1,2-adduct with some 1,4 (Gilman and Kirby, J. Am. Chem. Soc. 1941), but did not look it up.
- Example 1: MeMgBr with cyclohex-2-en-1-one is the standard textbook case of 1,2-addition, but real Grignard additions to cyclohexenone give variable amounts of 1,4-product. MeLi would be a cleaner main example.

## Outside this file

- Gemini E2: the Luche reduction would sit better in `nabh4-reduction`, or in its own file.
- Gemini fit: this reaction, `cuprate-conjugate-addition` and the diene HBr additions are taught together in S2-W5 but fall in three different areas.
- Gemini S4: `michael-addition` has no link back to this file.
- The file's name covers Grignard reagents only, while the summary and example 3 include organolithiums. A rename is a curriculum decision.
