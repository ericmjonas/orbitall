# Fable 5.2: decisions on the reviews of e1-alcohol-dehydration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/e1-alcohol-dehydration.yaml`](../../reactions/v1/e1-alcohol-dehydration.yaml), and what it changed
in [`reactions/v2/e1-alcohol-dehydration.yaml`](../../reactions/v2/e1-alcohol-dehydration.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E2 | outcome.regiochemistry: reversible deprotonation isn't the reason for Zaitsev selectivity, least of all when the alkene is distilled out. | accepted | Used Gemini's explanation (alkene character in the transition state; equilibration in hot acid adds to it). Astra's version explains nothing. | high |
| 2 | Gemini E2, Astra E5 | fails_when[1]: not removing the alkene doesn't make the reaction fail. | accepted | Rewrote as dilute acid, moderate temperature, nothing removed. The new stilbene example shows the water-removal alternative. | high |
| 3 | Gemini E3, Astra S2 | examples[0]: 3-methylcyclohexene is chiral and forms as a racemate. | accepted | C3 has four different groups (H, CH₃, the vinyl CH, CH₂). Added (±). | high |
| 4 | Gemini E4 | related[1]: carbocation-1-2-shift should be `contrast`, not `uses`. | rejected | That file is about the shift in any cation, E1 included, and the steps now contain an optional `1-2-shift`. Astra also found `uses` appropriate. | medium |
| 5 | Astra E1, Gemini S5 | outcome.stereochemistry: "no geometric requirement" is too broad; (E) isn't a stability ranking. | accepted | Now says the hydrogen needn't be anti to the leaving group but the C–H bond lines up with the empty p orbital, and "the more stable one, usually (E)". | high |
| 6 | Astra E3 | competes_with[0]: water capture reverses the loss of water, not the whole hydration. | accepted | Reworded. | high |
| 7 | Astra E4 | fails_when[0]: "primary" ignores benzylic and allylic cases; rearrangement isn't part of an E2-like step. | partly accepted | Now "an ordinary primary" alcohol, and "isomerized or rearranged" alkenes without tying that to the E2 step. Skipped the long caveats. | medium |
| 8 | Astra E6 | evidence[1]: rearranged alkenes don't prove a discrete secondary cation. | partly accepted | Softened "needs a carbocation" to "as expected from a carbocation". The timing of the methyl shift is beyond this course. | medium |
| 9 | Astra E7 | evidence[2]: "gives the same carbocation" misstates microscopic reversibility. | partly accepted | Reworded as the same path in opposite directions. Astra's replacement is harder to follow than the problem warrants. | medium |
| 10 | Astra S1 | Add the optional 1,2-shift step, which examples[1] needs. | accepted | Added as a step marked "only when it gives a more stable cation". Kept "sets the rate" for the ionization. | high |
| 11 | Astra S2 | examples[0]: spell out both racemic diastereomers with R/S; the tertiary cation can also give methylenecyclohexane. | partly accepted | Added the trace of methylenecyclohexane to the note. The substrate wording is already clear; Astra's labels (cis = 1R,2S/1S,2R; trans = 1R,2R/1S,2S) are correct but not needed. | medium |
| 12 | Astra S3, U1 | examples[1]: add CIP details; "a little 3,3-dimethylbut-1-ene" unverified. | partly accepted | Added that only that alkene keeps the skeleton. Kept "a little": a few percent is the usual report for this dehydration. | medium |
| 13 | Astra S4 | evidence[0]: it's ease of dehydration, not a measured rate series. | accepted | "Rates follow" became "Ease of dehydration follows". | high |
| 14 | Astra S5 | Add workup and "no solvent doesn't mean anhydrous" notes. | rejected | Lab detail. Added only that the last step returns the catalyst. | high |
| 15 | Astra S6 | competes_with[1]: ether formation from primary alcohols is SN2. | accepted | Added. | high |
| 16 | Gemini S1 | related: add e2-trans-diaxial-cyclohexane, e1cb-dehydration, wittig-reaction, and maybe sulfonate-ester-formation. | partly accepted | Added the first three as `contrast`. Left out the sulfonate link as less direct. | high |
| 17 | Gemini S2 | Replace examples[0] with a tertiary alcohol, or show (E) selectivity and TsOH conditions. | partly accepted | Kept 2-methylcyclohexanol, the standard teaching example. Added a third example, 1,2-diphenylethanol to (E)-stilbene with catalytic TsOH in toluene, which shows E/Z and a non-volatile alkene. This example is my choice, not Gemini's. | medium |
| 18 | Gemini S3 | competes_with: nucleophilic acids (HCl, HBr, HI) give alkyl halides. | accepted | Added, and named suitable acids in the summary. | high |
| 19 | Gemini S4 | evidence: no primary deuterium isotope effect; diastereomers converge. | rejected | Right in principle for E1, but I can't point to the experiment for alcohol dehydration, so I didn't state it as evidence. | low |
| 20 | Gemini S6 | Add safety. | accepted | One line. | high |
| 21 | Gemini S7 | weeks: add revisited S1-W9 and S1-W11. | rejected | Not mine to change; see below. | high |

## Needs a person

- examples[2] (new): 1,2-diphenylethan-1-ol with catalytic TsOH in refluxing toluene giving (E)-stilbene. The outcome is not in doubt, but I didn't look up a procedure; check the conditions.
- examples[1]: confirm that a little 3,3-dimethylbut-1-ene is reported under H₃PO₄ distillation conditions.
- Gemini S4's isotope-effect evidence could be added if someone finds the source.

## Outside this file

- `weeks`: Gemini suggests `revisited: [S1-W9, S1-W11]`.
- There's no general E1 file for alkyl halides; this file stands in for it (Gemini).
- `vocabulary.yaml`: loss of a β-proton from a cation is tagged `proton-transfer`, the same as protonating an OH; there's no reverse of `electrophilic-addition` (Gemini).
