# Fable 5.2: decisions on the reviews of sulfonium-salt-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sulfonium-salt-formation.yaml`](../../reactions/v1/sulfonium-salt-formation.yaml), and what it changed
in [`reactions/v2/sulfonium-salt-formation.yaml`](../../reactions/v2/sulfonium-salt-formation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: a stereogenic sulfur forms as a racemate only if it's the sole stereocenter. | accepted | With another stereocenter present, the two configurations at sulfur are diastereomers. | high |
| 2 | Astra E2 | fails_when[0]: sulfides aren't weak nucleophiles, and they don't cause elimination. | accepted | v1 was wrong: sulfides are good nucleophiles and weak bases. The limit is steric hindrance at carbon. | high |
| 3 | Astra S1 | summary: "an ether is not" holds for iodomethane, not for stronger alkylating agents. | accepted | Added that an ether needs a far stronger alkylating agent. | high |
| 4 | Astra S2 | examples[0]: say the product is achiral. | accepted | One sentence in the note. | high |
| 5 | Astra S3 | examples[0].notes, safety: name the epoxide; NaH/DMSO is hazardous. | accepted | 1-Oxaspiro[2.5]octane is the right name for the spiro epoxide of cyclohexanone. NaH/DMSO is the classic Corey condition and a known thermal hazard. | high |
| 6 | Astra S4 | evidence[0]: resolution also shows that inversion at sulfur is slow. | accepted | Correct and worth saying. | high |

## Needs a person

None.

## Outside this file

- A separate Corey–Chaykovsky reaction file was suggested in the first round (Gemini 4 Carbon) and is still only a note here.
