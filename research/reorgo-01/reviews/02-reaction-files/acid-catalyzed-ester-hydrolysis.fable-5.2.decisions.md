# Fable 5.2: decisions on the reviews of acid-catalyzed-ester-hydrolysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acid-catalyzed-ester-hydrolysis.yaml`](../../reactions/v1/acid-catalyzed-ester-hydrolysis.yaml), and what it changed
in [`reactions/v2/acid-catalyzed-ester-hydrolysis.yaml`](../../reactions/v2/acid-catalyzed-ester-hydrolysis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S2 | examples[1]: TFA/CH₂Cl₂ cleavage is not a hydrolysis; "SN1-like" blurs E1; TFA is not catalytic; summary and fails_when unqualified | accepted | No water is used and the cation loses a proton, so it is an acidolysis with E1 overall. Kept the example, relabeled it, marked TFA as excess, and limited summary and fails_when to ordinary esters. | high |
| 2 | Gemini E2 | steps[2]: one proton-transfer for a two-event proton shuttle | accepted | Split into deprotonation of –OH₂⁺ and protonation of OR′, through the neutral tetrahedral intermediate; a direct 1,3 jump is a known student error. | high |
| 3 | Astra E1 | fails_when[0]: excess water is a way to get conversion, not a requirement | accepted | Reworded as an equilibrium limit for ordinary esters. | high |
| 4 | Astra E2 | evidence[1]: conflates labeled alcohol (water capture) with alkene (elimination) | accepted | The alkene has no oxygen; the two fates are now separate. | high |
| 5 | Astra E3 | summary: the exception is tertiary esters generally, not only tert-butyl | accepted | Alkyl–oxygen cleavage applies to any ester whose alkyl group gives a stable cation. | high |
| 6 | Astra S1 | steps: use OR′/R′OH instead of ethoxy/ethanol; say what collapse gives | accepted | The steps are the general mechanism; ethanol kept as the example. | high |
| 7 | Astra S3, Gemini S2 | evidence: add a tracer that shows the tetrahedral intermediate (carbonyl-¹⁸O exchange) | partly accepted | Added Bender's carbonyl-¹⁸O exchange in ethyl benzoate. Did not add Astra's alkoxy-oxygen label or Gemini's retention line, which add little. | high |
| 8 | Astra S4 | outcome.stereochemistry: spell out what retention means; no E/Z for isobutylene | rejected | Pedantic; the sentence is already clear. | high |
| 9 | Gemini S1 | outcome.stereochemistry: say what happens on alkyl–oxygen cleavage | accepted | Added one sentence: the planar cation loses the stereocenter. Left out the acyl α-stereocenter remark. | high |
| 10 | Gemini S3 | fails_when/competes_with: acid-sensitive groups, hindered esters, cation alkylation | accepted | All three are true and useful; added briefly. | medium |
| 11 | Gemini S4 | related: add amide-hydrolysis and transesterification | accepted | Both are close variants of the same acid-catalyzed mechanism. | high |
| 12 | Gemini S5 | safety for TFA, isobutylene, H₂SO₄, dioxane; add revisited S2-W10 | partly accepted | Added TFA and isobutylene. Skipped routine H₂SO₄/dioxane warnings. The week is a curriculum decision (see below). | high |
| 13 | Astra U1 | evidence lines don't name an experiment | rejected | Both are standard textbook results; no change beyond row 4. | medium |
| 14 | Fable | (my own find) steps[0] and steps[1] had no or an ambiguous via name | fixed | Named the protonated ester and the protonated tetrahedral intermediate so the new neutral intermediate is distinct. | high |

## Needs a person

None.

## Outside this file

- Gemini S5: add `revisited: [S2-W10]` to `weeks`.
- Gemini (schema section): tert-butyl ester acidolysis could be its own reaction file, parallel to `boc-deprotection`.
- Gemini S4: `acetal-hydrolysis` has no link back to this file.
- Gemini (schema section): `fischer-esterification` and `amide-hydrolysis` also write the proton shuttle as one proton transfer; and the vocabulary doesn't say whether addition to a protonated C=O is `nucleophilic-addition` or `cation-capture`.
