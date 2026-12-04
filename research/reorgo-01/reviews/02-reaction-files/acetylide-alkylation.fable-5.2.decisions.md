# Fable 5.2: decisions on the reviews of acetylide-alkylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acetylide-alkylation.yaml`](../../reactions/v1/acetylide-alkylation.yaml), and what it changed
in [`reactions/v2/acetylide-alkylation.yaml`](../../reactions/v2/acetylide-alkylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | Substitution class alone doesn't decide SN2 against E2; neopentyl is primary but fails. | partly accepted | Wrote "unhindered primary" and added neopentyl to `fails_when`. Kept the simple secondary/tertiary rule, which is the textbook teaching point. | high |
| 2 | Astra E2, Gemini E1 | `outcome.stereochemistry` doesn't say which stereocenter inverts. | accepted | Inversion is only at the carbon carrying the leaving group; other stereocenters are untouched. Left out Astra's aside on CIP labels. | high |
| 3 | Gemini S1 | Rename the intermediate, and give the s-character reason. | accepted | "Sodium acetylide" strictly means HC≡CNa. 50% s character is the standard explanation. | high |
| 4 | Gemini S2, Astra S4 | Add the SN2 transition state to step 2. | accepted | Matches the other SN2 files. Used a plain name. | high |
| 5 | Gemini S3 | Give equivalents in the double alkylation; mention n-BuLi and sulfonates. | partly accepted | Added "1 equivalent" to each NaNH₂ and an n-BuLi note. Left sulfonates out, to keep the note short. | high |
| 6 | Gemini S4 | Add aryl, vinyl and neopentyl halides and acidic groups to `fails_when`; say hydroxide also consumes the halide. | partly accepted | Added the first two. The hydroxide side reaction is a distraction from the point of that line. | high |
| 7 | Gemini S5, Astra S5 | D₂O exchange seems to contradict hydroxide being too weak. | accepted | Added one sentence: exchange needs only a trace of acetylide. Added the deprotonate-then-D₂O quench as evidence. Left out the 10⁻⁹ figure. | high |
| 8 | Gemini S5 | Add second-order kinetics and inversion at an α-deuterated primary halide as evidence. | rejected | True of SN2 in general, and covered in `sn2`. I don't know of the labeling experiment being done with an acetylide. | medium |
| 9 | Gemini S6 | Add links to `enolate-alkylation`, `lindlar-hydrogenation`, `dissolving-metal-alkyne-reduction`, `williamson-ether-synthesis`. | partly accepted | Added the first three. The Williamson link adds little. | high |
| 10 | Gemini S7 | Add safety notes for liquid NH₃ and CH₃I. | accepted | Both are real teaching-lab hazards. | high |
| 11 | Astra S1 | Spell out the hex-1-yne intermediate in example 2. | accepted | Added as a note. Both products checked: pent-2-yne and hept-2-yne are right. | high |
| 12 | Astra S2 | Explain "then", the equivalents, and dry conditions. | partly accepted | Covered by the notes and equivalents in rows 5 and 11. | high |
| 13 | Astra S3 | Qualify "only the terminal C–H is acidic enough". | partly accepted | Left the sentence, which is right for hydrocarbons; the acidic-group caveat is now in `fails_when`. | high |

## Needs a person

None.

## Outside this file

None.
