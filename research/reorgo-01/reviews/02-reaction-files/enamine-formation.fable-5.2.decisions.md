# Fable 5.2: decisions on the reviews of enamine-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/enamine-formation.yaml`](../../reactions/v1/enamine-formation.yaml), and what it changed
in [`reactions/v2/enamine-formation.yaml`](../../reactions/v2/enamine-formation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1; Gemini S1 | summary, fails_when: the carbonyl compound needs an α-hydrogen. | accepted | Without one the iminium ion can't become an enamine. Added to the summary and fails_when. | high |
| 2 | Astra E2; Gemini S3 | outcome.regiochemistry: "less substituted is major" isn't universal; not every amine is a ring; say why sterics beat alkene stability. | accepted | Reworded to "usually", "groups on nitrogen", and added the lone-pair twisting reason. Narrowed the kinetic-enolate note to this ketone. | high |
| 3 | Astra E3; Gemini E1, S2 | outcome.stereochemistry, examples[1]: "the remaining stereocenter is racemic" is unclear; the substrate should be marked racemic. | accepted | Wrote (±)-2-methylcyclohexanone and explained that the product is racemic because the ketone is, and that reversible formation of the minor enamine would racemize a single enantiomer. | high |
| 4 | Gemini E1 | outcome.stereochemistry: add (E)/(Z) for open-chain enamines, with (E) favored. | accepted | Correct in general: N outranks C at one end, so the isomer with the far substituent away from nitrogen is (E), and it is the less crowded one. Stated briefly as "usually". | medium |
| 5 | Gemini E2; Astra S1 | steps[1]: the N-to-O proton move is two transfers through the solvent, not one direct shift. | partly accepted | Rewrote the text to say so. Didn't list the primitive twice: no v1 file does that, and `imine-formation` tags the same step once. | high |
| 6 | Astra E4; Gemini fit 1 | steps[2]: use `tetrahedral-collapse` in place of `heterolysis`. | rejected | `imine-formation` and `acetal-formation` tag this same loss of water as `heterolysis`, and the files should agree. Gemini's claim that the other iminium files use `tetrahedral-collapse` is false: I checked, and none does. The text now says the lone pair forms C=N⁺ as water leaves. | medium |
| 7 | Astra E5 | fails_when[0]: "the equilibrium then lies on the ketone side" is too absolute. | partly accepted | Added "usually" and the reason. Kept it as a failure case, which it is in practice. | high |
| 8 | Astra E6 | evidence[1]: "loses whichever proton it has" is wrong, since a primary amine's iminium ion has both kinds. | accepted | Reworded: it loses N–H when it has one, α-C–H when it doesn't. | high |
| 9 | Gemini S1 | fails_when: too much strong acid protonates all the amine. | accepted | Standard point about the pH dependence. | high |
| 10 | Gemini S4 | steps[0]: add the zwitterionic adduct as `via`. | accepted | Matches `imine-formation`. | high |
| 11 | Gemini S5 | related: add reductive-amination and mannich-reaction. | accepted | Both ids exist and both notes are correct. | medium |
| 12 | Gemini S6 | evidence: D₂O exchange, or isolated iminium salts with an IR range. | rejected | True in outline, but I'm not sure enough of the specifics to add them. | medium |
| 13 | Gemini S7 | weeks.revisited: add S2-W8. | not changed | Curriculum decision. See "Outside this file". | n/a |
| 14 | Astra S2 | examples: names are right; discuss CIP descriptors. | no change | I checked both names. The less substituted enamine has C=C between C1 (N) and C2, and methyl on C6: 1-(6-methylcyclohex-1-en-1-yl)pyrrolidine. Ring alkenes need no E/Z label. | high |
| 15 | Astra S3 | examples: acid is catalytic so the amine stays free; no aqueous acid workup. | accepted | Added as a note on example 1. | high |
| 16 | Astra S4, S5 | Expand evidence[0] and the Stork link note. | rejected | Correct but adds nothing a student needs here. | high |

## Needs a person

- The (E) preference for open-chain enamines (row 4) is stated generally. It holds for aldehyde enamines; ketone enamines are more varied.

## Outside this file

- Gemini suggests `weeks.revisited: [S2-W8, S2-W12]`, since the iminium ion comes back in reductive amination.
- Water loss pushed by a lone pair is tagged `heterolysis` in `acetal-formation`, `imine-formation` and here, but `tetrahedral-collapse` in `fischer-esterification` (per Gemini's acetal review). The vocabulary should say which one covers it.
