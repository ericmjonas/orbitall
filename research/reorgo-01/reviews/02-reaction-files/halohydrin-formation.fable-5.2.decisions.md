# Fable 5.2: decisions on the reviews of halohydrin-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/halohydrin-formation.yaml`](../../reactions/v1/halohydrin-formation.yaml), and what it changed
in [`reactions/v2/halohydrin-formation.yaml`](../../reactions/v2/halohydrin-formation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | "Racemic trans" mixes two conclusions: anti opening gives trans; the racemate needs an achiral alkene. | accepted | Separated the two in `outcome.stereochemistry`, and softened `evidence[0]` from "so" to "as expected if". | high |
| 2 | Astra E2 | In aqueous DMSO, DMSO's oxygen can open the bromonium ion, so the NBS example may not follow the listed steps. | partly accepted | I recall Dalton's work on bromohydrins in DMSO proposing this, but not its details. Kept McMurry's standard example and added a hedged note. | medium |
| 3 | Astra E3 | "More substituted carbon" is a proxy for the carbon that better stabilizes positive charge. | accepted | Reworded throughout, keeping "usually the more substituted one". | high |
| 4 | Gemini S1 | Add links to `epoxide-opening-acidic`, `allylic-bromination-nbs`, `alkene-hydrohalogenation`. | partly accepted | Added the first two. The NBS contrast is a common confusion. | high |
| 5 | Gemini S2 | Add `safety` for Br₂ and DMSO. | partly accepted | Added Br₂. The DMSO point is marginal. | high |
| 6 | Gemini S3, Astra S3 | Add bromoether formation in alcohols, and `fails_when` for electron-poor and strongly cation-stabilizing alkenes. | partly accepted | Added the bromoether and the electron-poor alkene. Left out the cation-stabilized case, which is beyond the course. | high |
| 7 | Gemini S4, Astra S1 | `steps[0]` should show the bridge forming and what leaves. | accepted | Wrote out both for Br₂ and for NBS. | high |
| 8 | Gemini S5 | Mention Cl₂/chlorohydrins; say (E) and (Z) alkenes give different diastereomers, never meso. | partly accepted | Added both. Left out "never meso", which is true but needs explaining. | high |
| 9 | Gemini S6 | Sharpen `evidence[1]`; add the Bartlett–Tarbell competition experiments. | partly accepted | Stated the inference in `evidence[1]`. I recall Bartlett and Tarbell's work as bromination in methanol, not as Gemini describes it, so left it out. | medium |
| 10 | Gemini S7 | Add `revisited: [S2-W4]`. | rejected | `weeks` is a curriculum decision. See "Outside this file". | high |
| 11 | Astra S2 | Spell out CIP priorities and (R,R)/(S,S) labels. | rejected | Too much detail. I checked: trans-2-bromocyclohexan-1-ol is a chiral (R,R)/(S,S) pair, not meso, and the styrene product has one stereocenter, so both (±) labels are right. | high |
| 12 | Astra S4 | Qualify the oxymercuration note; check what `epoxidation` covers. | rejected | `epoxidation` is the peracid reaction of an alkene, so `contrast` and its note are right. The oxymercuration note is already limited to the opening step. | high |

## Needs a person

- Row 2: check the mechanism of bromohydrin formation with NBS in wet DMSO (Dalton, Dutta and Jones, J. Am. Chem. Soc. 1968) and decide whether the note should stay, go, or become a step.

## Outside this file

- Gemini S7: halohydrins come back in S2-W4, as epoxide precursors, so `weeks.revisited: [S2-W4]` may be worth adding.
- There's no file for closing a halohydrin to an epoxide with base. `williamson-ether-synthesis` may cover it as the intramolecular case.
- Gemini (schema fit): the same `via` limitation as in `epoxide-opening-acidic`. This file names the intermediate; that one names the transition state.
