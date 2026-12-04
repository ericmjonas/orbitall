# Fable 5.2: decisions on the reviews of hofmann-rearrangement

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/hofmann-rearrangement.yaml`](../../reactions/v1/hofmann-rearrangement.yaml), and what it changed
in [`reactions/v2/hofmann-rearrangement.yaml`](../../reactions/v2/hofmann-rearrangement.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | steps[5]: losing CO₂ before N-protonation would expel R–NH⁻ | accepted | Correct. Now [proton-transfer, heterolysis]: nitrogen is protonated, then the C–N bond breaks. | high |
| 2 | Gemini E2 | steps[4] and summary: hydroxide adds, not water; getting to the carbamate takes two proton transfers | accepted | Summary and step 5 now agree, and the step has three primitives. | high |
| 3 | Astra E2 | fails_when[1]: side reactions of Br₂ and base belong in competes_with | accepted | They compete; they don't stop the rearrangement. | medium |
| 4 | Astra E3 | related: curtius-rearrangement should be contrast, not variant | rejected | Same C-to-N shift to the same isocyanate with a different leaving group fits "variant". Astra's own confidence was medium. | medium |
| 5 | Astra S1 | example 2: state the CIP priorities | accepted | Checked: C(=O)NH₂ > ethyl > methyl > H before, NH₂ > ethyl > methyl > H after, so retention gives (S) from (S). | high |
| 6 | Astra S2 | steps[0–2]: mention hypobromite | accepted | One sentence in step 2. | high |
| 7 | Astra S3 | steps[3]: say the nitrogen lone pair forms the C=N bond and no nitrene forms | accepted | Completes the electron count. | high |
| 8 | Astra S4, Gemini S1 | examples: excess NaOH, one equivalent of Br₂, CO₂ ends as carbonate, overall equation, temperature | accepted | Checked that the equation balances. Left out the remarks on hypobromite disproportionation and nitrile formation. | high |
| 9 | Astra S5 | evidence[1]: the methanol experiment still needs Br₂ | accepted | NaOMe alone doesn't start the reaction. | high |
| 10 | Astra S6, Gemini S4 | safety: fume hood, hot NaOH | accepted | Short addition. | high |
| 11 | Gemini S2 | evidence: no crossover; faster with electron-donating aryl groups | accepted | Both are classic results (the second is Hauser and Renfrow's). Stated without numbers. | medium |
| 12 | Gemini S3 | related: add lialh4-amide-reduction, acid-chloride-aminolysis, baeyer-villiger-oxidation | partly accepted | Added the first two. Left out Baeyer–Villiger, a weaker link. | medium |

## Needs a person

- Row 11: the two new evidence items are from memory, not checked against a source.

## Outside this file

- Gemini: `hofmann-elimination` has no link back to this file.
- Gemini (vocabulary): no primitive fits the loss of CO₂ from the N-protonated carbamate, so `heterolysis` is used; `backside-substitution` is used for attack at bromine.
