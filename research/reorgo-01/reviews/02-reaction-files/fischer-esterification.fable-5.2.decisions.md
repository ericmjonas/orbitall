# Fable 5.2: decisions on the reviews of fischer-esterification

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/fischer-esterification.yaml`](../../reactions/v1/fischer-esterification.yaml), and what it changed
in [`reactions/v2/fischer-esterification.yaml`](../../reactions/v2/fischer-esterification.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: either of the acid's oxygens can leave as water. | accepted | The tetrahedral intermediate has two equivalent OH groups. | high |
| 2 | Astra E2 | summary: 'the equilibrium constant is near 1' is not universal. | partly accepted | Now 'not strongly to either side (about 4 for acetic acid and ethanol)', a standard textbook value. Also added that the catalyst doesn't change the equilibrium. | high |
| 3 | Astra E3, Gemini E3 | examples[0].notes: a Dean–Stark trap doesn't work in ethanol. | accepted | Ethanol and water mix. The note now says a water-immiscible solvent such as toluene is needed. Left out the Soxhlet and sieves detail. | high |
| 4 | Astra E4 | fails_when[0]: tertiary alcohols. | partly accepted | Now says they ionize and mostly eliminate, and that tertiary esters are acid-labile. Left out the remark about ester by cation capture. | high |
| 5 | Gemini E1, Astra S1 | steps[2]: one tag for plural proton transfers; the proton doesn't jump directly between oxygens. | accepted | Split into two proton transfers through the neutral tetrahedral intermediate, with via names. | high |
| 6 | Gemini E2 | steps name ethanol while the rest is general. | accepted | Steps now say 'the alcohol'. | high |
| 7 | Astra S2 | outcome.stereochemistry: note it has no consequence for ethanol. | rejected | The v1 line is correct as a general rule, and the new second example shows it. | high |
| 8 | Astra S3 | competes_with[1]: separate alkene formation from ether formation. | accepted | Reworded by alcohol class. | high |
| 9 | Astra S4 | fails_when[1]: reword 'acid-sensitive groups'. | rejected | The longer wording says the same thing less clearly. | high |
| 10 | Astra S5 | evidence[0]: say the label is in the alkoxy oxygen. | accepted | Correct. | high |
| 11 | Astra S6 | examples[0]: add the workup. | rejected | The workup doesn't bear on the chemistry being taught. | medium |
| 12 | Astra S7 | related acetal-formation note: state the difference. | accepted | Note now mentions the oxocarbenium ion and second alcohol. | high |
| 13 | Gemini S1 | Add a second example with (R)-octan-2-ol, TsOH and a Dean–Stark trap. | accepted | I checked the label: O > hexyl > methyl > H before and after, and the C–O bond is untouched, so R stays R. | medium |
| 14 | Gemini S2 | evidence: add kinetics, the hindered-acid result and Bender's exchange. | partly accepted | Added 2,4,6-trimethylbenzoic acid and Bender's ¹⁸O exchange. Left out the rate law and the acylium route. | medium |
| 15 | Gemini S3 | fails_when: add phenols and hindered acids. | accepted | Both are standard limits. | high |
| 16 | Gemini S4 | related: add mitsunobu-reaction; link back to acid-chloride-formation and ester-saponification. | partly accepted | Added the Mitsunobu contrast. The other two are covered by existing links from those files. | medium |
| 17 | Gemini S5 | weeks: add revisited S2-W10. | rejected | Weeks are a curriculum decision. See 'Outside this file'. | high |

## Needs a person

- `examples[1]`: the (R)-octan-2-ol esterification is a constructed example from Gemini's suggestion. The chemistry is ordinary, but I have no literature procedure for it. Check that a secondary alcohol with catalytic TsOH in refluxing toluene is a fair example, or replace it.
- `summary`: the value of about 4 for acetic acid and ethanol is from memory of the textbooks.

## Outside this file

- Gemini S5: consider `revisited: [S2-W10]`.
- Gemini S4: `acetal-formation` has no link back to this file.
- Gemini (schema): no way to mark a reaction or step as reversible.
