# Fable 5.2: decisions on the reviews of acetal-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acetal-formation.yaml`](../../reactions/v1/acetal-formation.yaml), and what it changed
in [`reactions/v2/acetal-formation.yaml`](../../reactions/v2/acetal-formation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, fails_when[0]: water removal is a way to drive the equilibrium, not a requirement. | partly accepted | True that excess dry alcohol also drives it, so the summary and fails_when now say so. Kept the emphasis on water removal, which is what students need for ketones. | high |
| 2 | Astra E2 | outcome.stereochemistry: "not applicable" is wrong for unsymmetrical diols. | accepted | An unsymmetrical diol with an aldehyde or unsymmetrical ketone makes the acetal carbon a stereocenter. Added one sentence. | high |
| 3 | Astra E3 | evidence[1]: "only with acid" is too absolute, and the "protonated, neutral leaving group" wording is muddled. | accepted | Reworded: the OH or OR is protonated first, so neutral water or alcohol leaves. | high |
| 4 | Astra E4 | related: carbonyl-hydration should be `contrast`, since the 1,1-diol matches the hemiacetal. | accepted | Hydration parallels only the first half of the mechanism. Relabeled and said so in the note. | medium |
| 5 | Astra S1; Gemini fit 2 | steps[0].via: calling the protonated carbonyl an "oxocarbenium ion" blurs it with the C=O⁺R ion. | accepted | Renamed it "O-protonated carbonyl, R₂C=O⁺H" and added a sentence at step 5 on the difference. Primitive tags kept. | high |
| 6 | Astra S2 | examples[0]: "trapped chemically" fits the orthoformate only; say what each drying agent does. | accepted | Changed `shows`, and added that the orthoformate gives methyl formate and methanol and that sieves adsorb water. | high |
| 7 | Astra S3 | examples: state that both products are achiral. | rejected | Correct, but the names already carry no descriptors and the outcome field says there's no stereocenter. | high |
| 8 | Astra S4; Gemini S4 | examples: neutralize the acid before workup. | accepted | Standard practice and it follows from the reversibility. Added to example 1's notes. | high |
| 9 | Astra S5 | examples[1]: the ester could transesterify under forcing conditions. | rejected | True in principle, but not under these standard conditions, and it would blur the chemoselectivity lesson. | medium |
| 10 | Astra S6 | competes_with[0]: the enol ether is reversibly formed and need not accumulate. | accepted | Reworded to say it's reversible in acid. | high |
| 11 | Astra S7 | evidence[0]: hemiacetal to acetal is slow, not impossible, without acid. | accepted | Softened to "at a useful rate". | high |
| 12 | Gemini S1 | outcome.regiochemistry: a carboxylic acid isn't inert here; it is esterified. | accepted | Fischer esterification runs under exactly these conditions. Also added that aldehyde acetals are more favorable. | high |
| 13 | Gemini S2 | related: add fischer-esterification as a contrast (and maybe enamine-formation). | partly accepted | Added fischer-esterification. Left out enamine-formation, which is already reached through imine-formation. | high |
| 14 | Gemini S3 | evidence: add ¹⁸O labeling, retention with chiral alcohols, Hammett ρ and solvent isotope effects. | partly accepted | Added the retention-of-configuration result, the classic textbook evidence for which C–O bond breaks. Left out Hammett and isotope-effect data, which are beyond this course and which I couldn't give accurately without numbers. | medium |
| 15 | Gemini fit 1, 3 | No chemoselectivity field; no apparatus field. | rejected | Schema points, not for this file. See "Outside this file". | high |

## Needs a person

None.

## Outside this file

- Gemini suggests an `outcome.chemoselectivity` field and a field for apparatus or water removal in examples.
- Gemini notes that water loss from a protonated tetrahedral species is tagged `heterolysis` here and in `acetal-hydrolysis` and `imine-formation`, but `tetrahedral-collapse` in `fischer-esterification`. The files should agree.
