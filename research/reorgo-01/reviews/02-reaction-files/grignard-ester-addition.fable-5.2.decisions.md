# Fable 5.2: decisions on the reviews of grignard-ester-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/grignard-ester-addition.yaml`](../../reactions/v1/grignard-ester-addition.yaml), and what it changed
in [`reactions/v2/grignard-ester-addition.yaml`](../../reactions/v2/grignard-ester-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1; Gemini E1 | steps[1]: "methoxide" and "ketone (benzophenone)" fit only example 1; a formate ester gives an aldehyde. | accepted | Steps describe the general reaction. Made step 2 general, kept the main example's species as an illustration, and added the formate case to the summary. | high |
| 2 | Gemini E2 | weeks: `revisited: [S1-W13]` is before `taught: S2-W10`. | not changed | The point is right, but weeks are a curriculum decision. See "Outside this file". | high |
| 3 | Astra E2 | related: grignard-addition should be `uses`, since it is the second step. | accepted | The note itself says the second addition is the ketone addition, which is what `uses` means. | medium |
| 4 | Gemini S1 | outcome.stereochemistry: "formate esters give secondary alcohols" isn't stereochemistry and misleads there. | accepted | Moved to the summary. The field now says no stereocenter forms in either case. | high |
| 5 | Gemini S2 | related: add grignard-formation (`uses`) and dibal-ester-reduction. | partly accepted | Added both, but grignard-formation as `previous-step`: it makes the reagent and isn't a step of this mechanism. | medium |
| 6 | Gemini S3; Astra S1 | examples: say which groups come from the ester and which from the Grignard reagent. | accepted | Added notes to both examples. Kept triphenylmethanol, the classic teaching-lab example. I checked ethyl formate + 2 EtMgBr: HC(OH)Et₂ is pentan-3-ol, through propanal. | high |
| 7 | Gemini S4 | steps[3]: the workup also protonates the expelled alkoxide and quenches excess reagent. | accepted | Correct. Wrote "cold dilute acid", since acid can dehydrate some tertiary alcohols. | high |
| 8 | Gemini S5; Astra S3 | competes_with, fails_when: reduction by hindered Grignard reagents; enolization needs an α-H and also happens at the ketone; more acidic groups; other electrophiles. | accepted | All standard. Left out the pKa values. | high |
| 9 | Gemini S6; Astra S2 | evidence: "mostly tertiary alcohol" misleads with one equivalent; tie it to when the intermediate collapses. | accepted | One equivalent can convert only half the ester. Reworded, and added that collapse happens during the reaction. | high |
| 10 | Astra S4 | related: expand the LiAlH₄ note. | rejected | The existing note already says it. | high |
| 11 | Astra S5 | safety: cool before quenching; ignition sources. | accepted | Short and correct. | high |
| 12 | Gemini fit | No `previewed` week; no chemoselectivity field; no workup marker. | rejected | Schema points. See "Outside this file". | high |

## Needs a person

None.

## Outside this file

- `weeks` has `taught: S2-W10` and `revisited: [S1-W13]`, and S1-W13 comes first (Gemini E2). Either the reaction is taught in S1-W13 and revisited in S2-W10, or the `revisited` entry should go. I agree it needs fixing.
- `grignard-formation` links here as `step-of`; this file now links back as `previous-step`. One of the two should change so they match.
