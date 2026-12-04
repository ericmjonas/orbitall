# Fable 5.2: decisions on the reviews of eas-sulfonation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/eas-sulfonation.yaml`](../../reactions/v1/eas-sulfonation.yaml), and what it changed
in [`reactions/v2/eas-sulfonation.yaml`](../../reactions/v2/eas-sulfonation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | steps: the HSO₃⁺ path doesn't give an arenium ion with SO₃⁻, and wouldn't need the last protonation. | accepted | Charges didn't balance. Steps now follow SO₃, with a sentence on how the HSO₃⁺ path differs. | high |
| 2 | Astra E2 | evidence[1]: the isotope effect doesn't establish "about as fast". | partly accepted | The reversible-first-step explanation is the standard one, so kept it, but softened to "comparable" and "partly limits the rate". | medium |
| 3 | Astra E3 | related: nitration and bromination should be `contrast`, not `variant`. | rejected | `variant` covers the same reaction type with a different reagent, and eas-nitration uses it the same way. Added notes instead. | medium |
| 4 | Astra S1, Gemini S3 | outcome.regiochemistry: toluene also gives ortho; give the reason for para preference. | accepted | Added both, with no numbers. | high |
| 5 | Gemini S1, Astra S2 | examples[1].notes: para-blocking needs a ring with an ortho/para director; on benzene SO₃H directs meta. | accepted | A real source of student error. Kept the benzenesulfonic acid example and fixed the note. | high |
| 6 | Gemini S2 | related: add the directing-effect files; reciprocal links elsewhere. | partly accepted | Added eas-ortho-para-activator (`uses`) and eas-meta-director (`next-step`). Reciprocal links are outside this file. | medium |
| 7 | Gemini S4 | Add sulfone formation, polysulfonation, deactivated rings, acid-sensitive heterocycles, aniline. | partly accepted | Added sulfones and a second sulfonation, and furan/pyrrole with pyridine·SO₃. Deactivated rings are sulfonated with oleum, so "fail" would be wrong. | medium |
| 8 | Gemini S5 | safety: violent reaction with water. | accepted | Added. | high |
| 9 | Gemini S6 | weeks: add revisited S2-W14. | rejected | Curriculum decision; listed below. | high |
| 10 | Astra S3 | evidence[0]: other positions can also exchange. | accepted | Added in parentheses. | high |
| 11 | Astra S4 | fails_when: "the group comes off" sounds unconditional. | accepted | Reworded to name the conditions. | high |

## Needs a person

- The `uses` relation for eas-ortho-para-activator is a loose fit; a person may prefer `contrast` or no link.

## Outside this file

- Consider `revisited: [S2-W14]` for the blocking-group tactic (Gemini S6).
- Add reciprocal links to eas-sulfonation in `eas-nitration` and `eas-bromination` (Gemini S2).
- There is no desulfonation file for a `reverse` link (Gemini, schema section).
- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
