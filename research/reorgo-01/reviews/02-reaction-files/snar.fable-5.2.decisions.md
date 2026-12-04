# Fable 5.2: decisions on the reviews of snar

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/snar.yaml`](../../reactions/v1/snar.yaml), and what it changed
in [`reactions/v2/snar.yaml`](../../reactions/v2/snar.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, outcome.regiochemistry, fails_when: ortho/para activation isn't an absolute requirement; meta groups still withdraw inductively; heteroarenes react without nitro groups. | partly accepted | Scoped the rule to benzene rings, added the inductive point and halopyridines. Kept the EAS comparison, qualified with "when ortho or para"; it's a useful and correct heuristic. Left out polyfluoroarenes. | high |
| 2 | Astra E2 | summary, steps[0], evidence[2]: the stepwise model is stated too generally; an amine gives a zwitterionic adduct. | partly accepted | Summary now says "in the usual picture". Evidence says the stepwise picture fits best for strongly activated rings with fluoride leaving. The zwitterion is in the piperidine example. | medium |
| 3 | Astra E3, Astra U1 | steps[0], evidence[0]: "is the slow step" and "so C–X breaking isn't in the slow step" are too strong. | partly accepted | Now "usually the slow step" and "this fits". Kept the standard halide order, scoped to activated aryl halides. | high |
| 4 | Astra E4 | safety: name 1-fluoro-2,4-dinitrobenzene as a sensitizer; don't classify the whole class. | accepted | It is a well-known potent contact sensitizer. | high |
| 5 | Astra S1 | examples[1]: piperidine needs a second equivalent or a base; describe the proton loss. | accepted | Added to reagents and notes. Didn't add a third step, since the steps describe the methoxide example. | high |
| 6 | Astra S2 | steps[1]: describe the arrows. | partly accepted | One clause added, and "no aryl cation is involved". | medium |
| 7 | Astra S3 | evidence[1]: isolation shows such complexes can exist, not that every reaction has one. | accepted | One sentence added. Left out the structural detail of the adduct. | high |
| 8 | Astra S4 | examples[1].notes: Sanger's reagent also labels lysine side chains. | accepted | Correct. | high |
| 9 | Astra S5 | outcome.stereochemistry: planarity isn't the reason. | partly accepted | Reason changed to "makes no stereocenter". | medium |

## Needs a person

- `evidence[2]`: the wording on when SNAr is concerted follows recent isotope-effect work as I recall it. Check it if the line is kept.

## Outside this file

None.
