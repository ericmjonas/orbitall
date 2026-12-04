# Fable 5.2: decisions on the reviews of anti-dihydroxylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/anti-dihydroxylation.yaml`](../../reactions/v1/anti-dihydroxylation.yaml), and what it changed
in [`reactions/v2/anti-dihydroxylation.yaml`](../../reactions/v2/anti-dihydroxylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: 'cyclic alkenes give the racemic trans diol' is not general. | accepted | A ring with an existing stereocenter gives diastereomers. Now says trans in general and racemic for cyclohexene. | high |
| 2 | Astra E2, Gemini S2 | examples[0].notes: peroxyacetic acid in acetic acid also gives the trans hydroxy acetate. | accepted | The carboxylic acid competes with water for the protonated epoxide; the ester is then hydrolyzed. Also added to competes_with. | high |
| 3 | Astra E3 | related syn-dihydroxylation note: 'the other diastereomer' is not general. | accepted | True only when two stereocenters form. Note now uses (Z)-but-2-ene. | high |
| 4 | Astra S1 | Add R/S descriptors for the diols. | accepted | I worked them out: trans-cyclohexane-1,2-diol is (1R,2R)/(1S,2S); racemic butane-2,3-diol is (2R,3R)/(2S,3S); meso is (2R,3S). The v1 meso and racemic calls are right. | high |
| 5 | Astra S2, Gemini E1 | outcome.regiochemistry: attack at the 'carbon that better carries positive charge' is too broad. | accepted | Selective only at tertiary, benzylic or allylic carbons; this now matches epoxide-opening-acidic. | high |
| 6 | Astra S3 | evidence[0]: state that epoxidation keeps the alkene geometry. | accepted | The inference of inversion needs it. | high |
| 7 | Astra S4, Gemini S4 | steps: name the carboxylic acid by-product; call the last intermediate a protonated diol and say H₃O⁺ is returned. | accepted | Correct and avoids confusion with the protonated epoxide. | high |
| 8 | Astra S5, Gemini S5 | Add fails_when: acid-sensitive groups; epoxides that open through a cation or rearrange. | accepted | Aryl epoxides lose the clean anti result and can rearrange to carbonyl compounds. | medium |
| 9 | Gemini E2 | The back link from epoxide-opening-acidic should be step-of. | rejected | Not an error in this file. Moved to 'Outside this file'. Added the two notes it suggested. | high |
| 10 | Gemini S1 | Add safety for peroxyacids. | accepted | Correct and short. | high |
| 11 | Gemini S3 | Remove 'in CH₂Cl₂' from reagents; add a temperature for the but-2-ene example. | accepted | The solvent field already has it. (Z)-But-2-ene boils at about 4 °C, a standard value. | high |
| 12 | Gemini S6 | related: add epoxide-opening-basic (contrast) and pinacol-rearrangement (next-step). | partly accepted | Added epoxide-opening-basic. Pinacol rearrangement is not the usual next step for these diols. | medium |
| 13 | Gemini S7 | evidence: add H₂¹⁸O labeling. | partly accepted | Added in general words, without 'exactly one' or a named substrate. | medium |

## Needs a person

- `evidence[2]` (¹⁸O opening): standard, but I didn't check a source.
- `fails_when[0]`: check the wording on aryl epoxides against Clayden.

## Outside this file

- Gemini E2: `epoxide-opening-acidic` links back as `variant`; `step-of` would match.
- Gemini (schema): one `via` per step; no per-stage solvent; no `chemoselectivity` field.
