# Fable 5.2: decisions on the reviews of alkyne-double-elimination

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alkyne-double-elimination.yaml`](../../reactions/v1/alkyne-double-elimination.yaml), and what it changed
in [`reactions/v2/alkyne-double-elimination.yaml`](../../reactions/v2/alkyne-double-elimination.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1; Gemini E1 | outcome.stereochemistry: "each E2 step needs anti-periplanar H and halide" contradicts example 2, whose vinyl bromide has H and Br cis. | accepted | I worked it out with a Newman projection: anti loss of HBr from the meso dibromide puts the two phenyls cis, giving (E)-1-bromo-1,2-diphenylethene with H and Br cis. Rewrote the field and step 2, and added a note to example 2. | high |
| 2 | Astra S1 | steps[0]: say which H must go, since loss toward C3 gives an allylic bromide. | accepted | Added one sentence to step 1 and a competes_with entry. | high |
| 3 | Astra S2; Gemini S1 | steps[1], summary: "C–H is on an sp² carbon" is a wrong reason (vinylic C–H is more acidic than alkyl C–H), and heat doesn't replace base. | accepted | Replaced with the stronger C(sp²)–X bond and the weaker second π bond. Summary now says "very strong base such as NaNH₂, or hot concentrated KOH". Left out Gemini's pKa numbers. | high |
| 4 | Gemini S2 | steps[2]: name the acetylide intermediate and explain why three equivalents are needed. | accepted | Correct and useful. Stated qualitatively, without the "two-thirds" figure. | high |
| 5 | Astra S3; Gemini S3 | examples[0].substrate: C2 is a stereocenter. | accepted | Wrote (±)-1,2-dibromohexane, as the schema asks. Astra's caveat that either enantiomer works is true but not needed. | high |
| 6 | Astra S4; Gemini S3 | examples[1].reagents: KOH is consumed, so say excess; add a note on the intermediate. | accepted | Wrote "KOH (excess)" and added the note of row 1. Ethylene glycol boils at 197 °C, so "about 200 °C". | high |
| 7 | Astra S5 | evidence[0]: isolation of the vinyl halide doesn't prove concertedness. | rejected | The bullet only claims the eliminations are sequential, which is what the observation shows. | high |
| 8 | Astra S6 | related: sharpen the acetylide-alkylation note. | accepted | Reworded the note. | high |
| 9 | Astra S7; Gemini S8 | safety: tie NaNH₂ to the quench; add aged NaNH₂ and liquid NH₃ hazards. | accepted | All standard hazards. | high |
| 10 | Gemini S4 | Add fails_when (small rings, no eliminable H) and a diene/allene side reaction. | accepted | Cycloalkynes below cyclooctyne aren't isolable, and 1,2-dibromocyclohexane gives the 1,3-diene. | high |
| 11 | Gemini S5 | priority: raise to recommended or core. | not changed | Curriculum decision. See "Outside this file". | n/a |
| 12 | Gemini S6 | evidence: add the faster elimination of trans-H/X vinyl halides and the D₂O quench. | partly accepted | Added both, but stated the rate comparison for vinyl halides in general, not for the two bromostilbenes, whose relative rates I couldn't confirm. | medium |
| 13 | Gemini S7 | related: add proton-transfer-equilibrium, the two alkyne reductions, benzyne-substitution. | partly accepted | Added the two reductions as next-step. The others are weaker links. | medium |
| 14 | Gemini fit 1–3 | Steps can't branch; no workup marker; one via per step. | rejected | Schema points. Step 4 now says the water is added after the reaction is over. | high |

## Needs a person

- Evidence bullet 2 (trans-H/X vinyl halides eliminate much faster than cis) is stated generally. The classic data are for the 1,2-dihaloethenes and for chlorofumarate against chloromaleate. A person may want to name a specific pair with a source.

## Outside this file

- Gemini argues the priority should be `recommended` or `core`, since this is the only reaction in the set that makes a C≡C bond from a non-alkyne. I think `recommended` is reasonable.
- `alkene-bromination` links here as `contrast`; `next-step` would be the reciprocal of this file's `previous-step`. `e2` could link here with `step-of`.
