# Fable 5.2: decisions on the reviews of sandmeyer-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sandmeyer-reaction.yaml`](../../reactions/v1/sandmeyer-reaction.yaml), and what it changed
in [`reactions/v2/sandmeyer-reaction.yaml`](../../reactions/v2/sandmeyer-reaction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: the nitrogens, halogen and nitrile carbon aren't ring atoms | accepted | Rewritten: one group replaces another on the same sp² ring carbon. | high |
| 2 | Astra E2 | examples[1]: the reagent line reads as CuCN added to the acid | accepted | The standard procedure (Organic Syntheses, o-tolunitrile) neutralizes the diazonium solution and adds it to a copper(I) cyanide solution. Reagents and notes now say so. | high |
| 3 | Astra E3, Astra U1 | evidence[0]: an ortho alkene isn't enough by itself; the experiment isn't identified | partly accepted | Added "suitably placed" and what the result shows. Kept the item; see "Needs a person". | medium |
| 4 | Astra S1 | steps[0–1]: electron transfer and N₂ loss may not be separate | accepted | One sentence in step 2. Kept both steps. | medium |
| 5 | Astra S2 | steps[2]: CN isn't an atom | accepted | Said the CN group is passed from copper through its carbon. Kept the `atom-transfer` tag for the chloride case shown. | medium |
| 6 | Astra S3 | summary: "can't" is too absolute | accepted | Now "can't easily give", with the reason. | high |
| 7 | Astra S4 | examples[1].notes: name the hydrolysis and reduction products | accepted | "Reduced to the amine" could be read as the aniline. Now names (2-methylphenyl)methanamine. | high |
| 8 | Astra S5 | evidence[1]: biaryls are consistent with radicals, not proof | accepted | Changed "points to" to "is consistent with". | high |
| 9 | Astra S6 | fails_when: reword as a scope limit | rejected | Taste. The line is correct and clear. | medium |
| 10 | Astra S7 | safety: don't dry the salt; allow for N₂ | accepted | Short additions. | high |

## Needs a person

- evidence[0]: I believe radical-clock diazonium salts (such as ortho-allyloxy ones) have been shown to give cyclized products under copper-mediated Sandmeyer conditions, but I didn't check a source. Find the reference or drop the item.

## Outside this file

None.
