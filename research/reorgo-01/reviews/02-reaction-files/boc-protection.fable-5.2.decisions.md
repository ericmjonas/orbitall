# Fable 5.2: decisions on the reviews of boc-protection

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/boc-protection.yaml`](../../reactions/v1/boc-protection.yaml), and what it changed
in [`reactions/v2/boc-protection.yaml`](../../reactions/v2/boc-protection.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S2 | summary, steps[2–3], evidence[0]: free tert-butoxide is unlikely; proton transfer comes before CO₂ loss; tert-butanol is never named | accepted | The N-protonated carbamate is a strong acid and tert-butyl carbonate salts are stable, so the carbonate is protonated first and then loses CO₂. Reordered the steps, named tert-butanol, and noted the common tert-butoxide drawing. | medium |
| 2 | Astra E1 | summary: "no longer basic or nucleophilic" is absolute | accepted | Now "far less basic and nucleophilic". | high |
| 3 | Astra E2 | summary: "survives base, nucleophiles and hydrogenation" is too broad | partly accepted | Changed to "most nucleophiles" and "catalytic hydrogenation"; kept the sentence short. | high |
| 4 | Astra E3 | examples[1].notes: alcohols don't strictly need DMAP | accepted | Reworded as "react only slowly without a catalyst such as DMAP". | high |
| 5 | Astra E4 | related: acid-chloride-aminolysis should be contrast, not variant | rejected | The vocabulary defines variant as the same reaction with a different reagent; N-acylation by another acylating agent fits. A matter of taste. | medium |
| 6 | Astra S1, Gemini S1 | examples[0]: say what Et₃N does with the hydrochloride | accepted | Added a note; steps[0] now says "free amine". | high |
| 7 | Astra S3 | add the CIP priority analysis for the (S) labels | rejected | Checked: both (S) labels are right (N > CO₂Me > CH₂Ph > H, unchanged). The analysis is not needed in the file. | high |
| 8 | Astra S4 | selectivity depends on conditions; O-acylation with DMAP and excess reagent | accepted | Added a competes_with entry (O-Boc and N,N-di-Boc, from Gemini S2) and "1 equiv" in example 2. | high |
| 9 | Astra S5, Gemini S2 | fails_when: tertiary amines can't give a carbamate | accepted | Correct, and it explains why Et₃N is a safe base. | high |
| 10 | Astra S6 | related[0]: say deprotection is not the microscopic reverse | rejected | The `reverse` relation is about the transformation; the note would distract. | high |
| 11 | Gemini S3 | safety: Boc₂O inhalation toxicity; vent CO₂ | accepted | Both are real teaching-lab hazards. | high |
| 12 | Gemini S4 | evidence: retention at the amino acid stereocenter; amine ≫ alcohol | partly accepted | Added the retention line. The rate comparison is already in outcome. | high |
| 13 | Gemini S5 | related: add carbodiimide-amide-coupling and anhydride-acyl-substitution | accepted | Added as next-step and variant. | high |

## Needs a person

- Row 1: textbooks differ on the order of proton transfer and CO₂ loss. The v2 file gives proton transfer first and mentions the other drawing; a person should confirm this matches how the course draws it.

## Outside this file

- Gemini S5: `acid-chloride-aminolysis` has no link back to this file.
- Gemini (schema section): no primitive fits loss of CO₂ from a carbonic or carbamic acid; `heterolysis` is used.
