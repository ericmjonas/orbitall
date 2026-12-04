# Fable 5.2: decisions on the reviews of alkyne-hydroboration-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alkyne-hydroboration-oxidation.yaml`](../../reactions/v1/alkyne-hydroboration-oxidation.yaml), and what it changed
in [`reactions/v2/alkyne-hydroboration-oxidation.yaml`](../../reactions/v2/alkyne-hydroboration-oxidation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | steps[3–4]: a neutral enol can't give the aldehyde in one C-protonation | accepted | In aqueous NaOH the B–O cleavage releases the enolate, and water protonates it on carbon. One balanced proton transfer. | high |
| 2 | Gemini E2 | steps[0]: `(E)-alkenylborane` is wrong for hex-3-yne; steps are written for terminal alkynes only | accepted | Checked: at C3, C (ethyl) outranks B, so syn addition to hex-3-yne gives the (Z)-alkenylborane. Generalized the step and the `via`, and noted it on example 2. | high |
| 3 | Gemini E3, Astra S5 | fails_when: dialkylboranes don't reduce carboxylic acids; they lose B–H to O–H groups and reduce aldehydes and ketones | accepted | Sia₂BH has one B–H; acids and alcohols give H₂, and aldehydes and ketones are reduced. | medium |
| 4 | Gemini E4, Astra E4 | examples[0].notes: BH₃ adds twice even with excess alkyne; "it" is ambiguous; "stop" is too absolute | accepted | Reworded the note, and "stop" became "slow" in step 1. | high |
| 5 | Astra E2, Gemini S1 | regiochemistry: "less substituted carbon" doesn't cover internal alkynes | accepted | Added the symmetrical and unsymmetrical internal cases, and wrote the terminal case as RC≡CH. | high |
| 6 | Astra E3, Gemini S2 | stereochemistry: "the product has none" reads too broadly; summary should mention the enolate | accepted | Reworded both. | high |
| 7 | Astra S1 | steps[0]: say there's no vinyl cation | rejected | The four-center step already says it; nothing was wrong. | high |
| 8 | Astra S2 | steps[1–3]: add HOO⁻ formation and say which oxygen receives the group | partly accepted | Added both as phrases. Didn't add a separate proton-transfer step, to match hydroboration-oxidation. | high |
| 9 | Astra S3 | examples: add stoichiometry and dry conditions | rejected | Lab detail that the example doesn't need. | high |
| 10 | Astra S4, Gemini S4 | evidence: the acetic acid probe needs "with retention"; add ¹H NMR of the alkenylborane | partly accepted | Added the retention statement. Left out the NMR coupling constant: a number I'd rather not add unchecked. | high |
| 11 | Gemini S3 | competes_with: add alkene hydroboration, and aldol or over-oxidation of the aldehyde | partly accepted | Added the alkene. The aldol and pH-buffer detail is a lab refinement I'm less sure of. | medium |
| 12 | Gemini S5, Astra S6 | safety: the peroxide oxidation is exothermic | accepted | Standard hazard. | high |

## Needs a person

- fails_when: that Sia₂BH gives H₂ with a carboxylic acid but doesn't reduce it (from Brown's work, recalled, not looked up).

## Outside this file

- Gemini: `hydroboration-oxidation` gives the four-center transition state as the `via` of step 1 and this file gives the alkenylborane, because the schema allows only one `via`.
- Astra and Gemini: `1-2-shift` is defined as a shift to an "electron-poor atom", which fits the B-to-O shift loosely.
