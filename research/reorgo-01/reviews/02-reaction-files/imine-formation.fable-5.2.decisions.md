# Fable 5.2: decisions on the reviews of imine-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/imine-formation.yaml`](../../reactions/v1/imine-formation.yaml), and what it changed
in [`reactions/v2/imine-formation.yaml`](../../reactions/v2/imine-formation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | acid 'needed'; neutral conditions as failure; pH 4–5 as universal; Jencks's systems | partly accepted | Acid now 'speeds up' water loss; neutral solution is slow, not a failure; evidence names oxime and semicarbazone formation. Kept pH 4–5 as the textbook figure, marked 'about' and 'typical'. | high |
| 2 | Astra E2 | steps[3]: use tetrahedral-collapse, not heterolysis | rejected | Both fit the vocabulary. heterolysis ('leaving group departing to give a cation') matches the twin step in acetal-formation. Added to the text that the N lone pair forms C=N as water leaves, and 'usually' the slow step. | medium |
| 3 | Astra E3 | examples[1].shows: 'water must be removed' | accepted | Now 'water removed to pull the equilibrium over'. | high |
| 4 | Astra E4 | related[3]: Mannich should be contrast | partly accepted | Kept step-of, since the Mannich reaction does begin with these steps, but the note now says they are shared only as far as the iminium ion. | medium |
| 5 | Astra S1 | stereochemistry: when E/Z exists; example 2 has none | accepted | Added both. (E) for N-benzylideneaniline is right: Ph > H on C, Ph > lone pair on N, phenyls opposite. | high |
| 6 | Astra S2 | proton transfers go through solvent; a base removes the last proton | accepted | Small rewording of steps 2 and 5. | high |
| 7 | Astra S3 | longer procedure note on sieves and Dean–Stark | rejected | Procedure detail. | high |
| 8 | Astra S4 | α-hydrogen side reactions apply to ketones too; α C–H in the enamine note | accepted | Both right. | high |
| 9 | Astra S5 | hydrazines react at the NH₂ group | accepted | Added 'at their NH₂ group' to the summary. | high |

## Needs a person

- steps[3] primitive: heterolysis or tetrahedral-collapse. It should match acetal-formation and enamine-formation, whichever is chosen.
- The pH 4–5 optimum is the textbook figure (McMurry gives about 4.5); the real optimum depends on the amine.

## Outside this file

- If the water-loss primitive changes, change it in acetal-formation and enamine-formation too.
