# Fable 5.2: decisions on the reviews of ester-saponification

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/ester-saponification.yaml`](../../reactions/v1/ester-saponification.yaml), and what it changed
in [`reactions/v2/ester-saponification.yaml`](../../reactions/v2/ester-saponification.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | steps[1–2]: "ethoxide" is specific to one example, and hydroxide removing the acid's proton gives water, not the alcohol | accepted | Both right. Steps now say "the alkoxide", with the hydroxide case in parentheses. | high |
| 2 | Gemini E2, Astra S1 | examples[0].product: with H₃O⁺ in the reagents, the product is benzoic acid | accepted | Product now "benzoic acid and ethanol"; the note mentions sodium benzoate before workup. Also added "for each ester group" to the summary. | high |
| 3 | Astra E2 | related: fischer-esterification should be contrast, not previous-step | rejected | It does make the starting material, which is what previous-step means. A matter of taste. | low |
| 4 | Astra S2 | evidence[1]: explain how the carbonyl ¹⁸O label is lost | accepted | Added the proton swap between the two oxygens of the intermediate and the return to ester (Bender's experiment). | high |
| 5 | Astra S3 | example 2: state the CIP priorities | accepted | Checked: O > ethyl > methyl > H before and after, so (R) stays (R). | high |
| 6 | Astra S4 | evidence: qualify the rate law; say what the alkoxy label shows | rejected | The file already says what each experiment shows. The qualification is pedantic. | medium |
| 7 | Astra S5 | fails_when: other base-sensitive groups are a selectivity problem, not a failure | partly accepted | Reworded, and added the point to competes_with. | medium |
| 8 | Astra S6 | related: say how transesterification differs | accepted | Its product is another ester, so nothing drives it. Kept `variant`. | high |
| 9 | Gemini S1 | examples[0]: "with ethanol as a product" clashes with EtOH as cosolvent | accepted | Changed `shows` to mention the acid workup. Kept H₂O/EtOH, which is the right cosolvent for an ethyl ester. | medium |
| 10 | Gemini S2 | examples[1]: methanol lets methoxide compete; give the amount of NaOH | accepted | Solvent now H₂O/THF, so hydroxide is the only nucleophile. The outcome is the same either way. | medium |
| 11 | Gemini S3 | fails_when: hindered esters such as tert-butyl esters | accepted | They resist saponification and are cleaved with acid. | high |
| 12 | Gemini S4 | related: add step-of links to the malonic and acetoacetic ester syntheses and to decarboxylation; align transesterification | partly accepted | Added the two syntheses as step-of and decarboxylation as next-step. Kept transesterification as variant. | medium |
| 13 | Gemini S5 | add safety for hot NaOH | accepted | A real hazard in a teaching lab. | medium |

## Needs a person

None.

## Outside this file

- Gemini: add S2-W10 and S2-W11 to `weeks.revisited`. Not changed, as weeks are curriculum decisions.
- Gemini: `transesterification` links back as `contrast` while this file uses `variant`.
- Gemini (schema): no way to mark a step as workup or as reversible; `outcome` has no field for which bond breaks.
