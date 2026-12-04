# Fable 5.2: decisions on the reviews of carbonyl-hydration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/carbonyl-hydration.yaml`](../../reactions/v1/carbonyl-hydration.yaml), and what it changed
in [`reactions/v2/carbonyl-hydration.yaml`](../../reactions/v2/carbonyl-hydration.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: the carbonyl oxygen reacts too. | accepted | Reworded: OH to carbon, H to oxygen. | high |
| 2 | Astra E2, Gemini E1 | steps[0] tags protonation plus addition as one nucleophilic-addition. | accepted | Steps are now the three-step acid path, with the base path in brackets. | high |
| 3 | Astra E3, Gemini E2 | steps[2]: a backward step doesn't belong in the list; heterolysis is the wrong tag; in base hydroxide leaves, not water. | accepted | Removed the step. Reversal, with the right leaving group for each pH, is now in the last step's text. | high |
| 4 | Astra E4 | outcome.stereochemistry: 'never a stereocenter' fails for a ¹⁶OH/¹⁸OH hydrate of an unsymmetrical carbonyl. | partly accepted | Dropped 'never' and said 'two identical OH groups'. The isotope case is too fine for this file. | high |
| 5 | Astra E5, Gemini S3 | fails_when: an unfavorable equilibrium is not a failure to add; most ketones and aromatic aldehydes qualify. | accepted | Reworded as a limit on making a gem-diol. | high |
| 6 | Astra E6 | related[0]: acetal-formation should be contrast, not variant. | rejected | Hemiacetal formation is the first stage of that file and is the same reaction with ROH. Kept variant and clarified the note. | medium |
| 7 | Astra S1 | examples[0].notes: 'destabilize the C=O' should be about relative stability. | accepted | Reworded. | high |
| 8 | Astra S2, Gemini S1 | examples[1]: product is enriched, not fully labeled; solvent should be the labeled water. | accepted | Correct. | high |
| 9 | Astra S3 | summary: the catalyst changes rate, not equilibrium. | accepted | One sentence added. | high |
| 10 | Astra S4 | competes_with: ketones can do aldol too. | accepted | Correct. | high |
| 11 | Astra S5 | related notes for Jones and PCC: limit to primary alcohols. | accepted | Correct. | high |
| 12 | Gemini S2 | examples[0]: say chloral needs no added catalyst. | accepted | Correct. | high |
| 13 | Gemini S4 | evidence: add NMR and UV measurement of the equilibrium, and pH–rate profiles. | partly accepted | Added NMR and UV in plain words. Left out pH–rate profiles. | medium |
| 14 | Gemini S5 | related: add imine-formation and aldol-addition. | rejected | Optional and rated medium by Gemini; the file already has four links. | medium |
| 15 | Gemini S6 | Add safety for chloral and chloral hydrate. | accepted | Said 'controlled in many countries', without naming a US schedule. | high |

## Needs a person

None.

## Outside this file

- Gemini S5: `pcc-oxidation` has no link back to this file.
- Gemini (schema): `steps` can't hold two parallel mechanisms or mark a step reversible; the line between `tetrahedral-collapse` and `heterolysis` for losing water to an oxocarbenium ion should be stated in the vocabulary.
