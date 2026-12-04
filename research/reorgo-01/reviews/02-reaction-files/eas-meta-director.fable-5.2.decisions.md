# Fable 5.2: decisions on the reviews of eas-meta-director

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/eas-meta-director.yaml`](../../reactions/v1/eas-meta-director.yaml), and what it changed
in [`reactions/v2/eas-meta-director.yaml`](../../reactions/v2/eas-meta-director.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1 | summary: NR₃⁺ doesn't withdraw by resonance. | accepted | Nitrogen in NR₃⁺ has no orbital to accept π electrons. Now 'by strong induction alone (NR₃⁺, CF₃)'. | high |
| 2 | Astra E2 | summary: 'the ring carbon next to the electron-poor group' is ambiguous. | accepted | Now names the ipso carbon, as the step text already did. | high |
| 3 | Astra E3 | evidence[0]: nitrobenzene as solvent doesn't show a lower rate at every position. | accepted | Dropped the inference; the per-position claim is now carried by partial rate factors. | high |
| 4 | Astra E4, Gemini E2 | evidence[1]: positive σ shows withdrawal, not a cationic transition state; that needs a negative ρ. | accepted | Replaced with partial rate factors (all below 1, meta largest) and a negative ρ. No numbers given. | high |
| 5 | Astra E5 | related snar note: name the ortho/para position and the anionic intermediate. | accepted | Reworded. | high |
| 6 | Astra S1 | Say the steps are for the nitration and describe the bromination's electrophile. | accepted | Added to steps[0] and to example 2's notes. | high |
| 7 | Astra S2 | examples[0]: cooling also controls the exotherm; add the ice quench. | accepted | Correct and short. | high |
| 8 | Astra S3 | Mark the bromination product as major; fix the stereochemistry wording. | accepted | Planarity is not the reason there is no stereochemistry. | high |
| 9 | Astra S4, Gemini S2 | fails_when: all meta-directed rings, ketones and esters included, fail Friedel–Crafts. | accepted | Correct; also why acylation stops after one group. | high |
| 10 | Astra S5, Gemini S5 | safety: cover the bromination. | accepted | Correct. | high |
| 11 | Gemini S1 | Split nitronium formation into two steps. | accepted | Matches the vocabulary's one-event rule and eas-nitration. | high |
| 12 | Gemini S3 | related: add nitroarene-reduction, eas-bromination and friedel-crafts-acylation. | partly accepted | Added the first two. Friedel–Crafts acylation as 'previous-step' is a stretch. | medium |
| 13 | Gemini S4 | weeks: add revisited S2-W8 and S2-W14. | rejected | Weeks are a curriculum decision. See 'Outside this file'. | high |

## Needs a person

None.

## Outside this file

- Gemini S4: consider `revisited: [S2-W8, S2-W14]`.
- Gemini S1: `eas-halogen-director` uses the same combined proton-transfer and heterolysis step; keep the two files alike.
- Gemini (schema): no primitive for Lewis acid coordination.
