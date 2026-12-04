# Fable 5.2: decisions on the reviews of michael-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/michael-addition.yaml`](../../reactions/v1/michael-addition.yaml), and what it changed
in [`reactions/v2/michael-addition.yaml`](../../reactions/v2/michael-addition.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | `outcome.stereochemistry` implies a β stereocenter always forms, as a racemate. | accepted | Made it conditional, added the two-stereocenter case, and said the methyl vinyl ketone adduct is achiral. | high |
| 2 | Astra E2 | "Not the 1,2-adduct" and "does not accumulate" are stated as guarantees. | partly accepted | Added "generally" and "usually". The rule itself is the teaching point. | high |
| 3 | Astra E3 | `fails_when[1]` is wrong: simple ketone enolates do Michael additions, as in the Robinson annulation. | accepted | Correct. Reworded as a loss of selectivity, not a failure. | high |
| 4 | Astra S1 | Spell out the E/Z and CIP analysis for the chalcone example. | rejected | Too much detail. I checked: the product name is right and has one stereocenter (the former β carbon), so (±) is right. (E)-chalcone is right. | high |
| 5 | Astra S2 | The summary gives only one of the two ways the product enolate is protonated. | accepted | The summary now names both ethanol and the donor. | high |
| 6 | Astra S3 | Add advice on limiting the acceptor and on workup. | partly accepted | Added a note that the mono-adduct can react again. Left out the procedure. | high |
| 7 | Astra S4 | Hindrance is a warning, not an absolute. | accepted | Added "which makes the addition too slow". | high |
| 8 | Astra S5 | Qualify the cuprate and Stork `variant` notes. | rejected | The notes are short and correct as they stand. | high |
| 9 | Fable | (my own find) No `safety` entry, though methyl vinyl ketone is the main example. | fixed | It is very toxic and a lachrymator. | high |

## Needs a person

None.

## Outside this file

None.
