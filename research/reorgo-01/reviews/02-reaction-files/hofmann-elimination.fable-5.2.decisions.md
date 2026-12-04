# Fable 5.2: decisions on the reviews of hofmann-elimination

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/hofmann-elimination.yaml`](../../reactions/v1/hofmann-elimination.yaml), and what it changed
in [`reactions/v2/hofmann-elimination.yaml`](../../reactions/v2/hofmann-elimination.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E2 | Trimethylamine is the leaving group only when nitrogen isn't in a ring; in example 2 nitrogen stays | accepted | v1's summary and step contradicted its own second example. Now "a neutral amine". | high |
| 2 | Astra E3 | steps[0]: the last methylation has no N–H to remove | accepted | A tertiary amine goes straight to the quaternary salt. | high |
| 3 | Astra U1 | (E) > (Z) among the minor but-2-enes is unsupported | accepted | Onium eliminations often don't favor (E); I can't confirm the order, so I removed it. | medium |
| 4 | Astra E1 | Anti-periplanar isn't absolute; syn Hofmann elimination is known; "trans-diaxial" is for cyclohexane chairs | partly accepted | Now "normally", with syn elimination mentioned, and "cyclohexane chair". Added the no-β-hydrogen failure but kept the anti-periplanar one, reworded. | high |
| 5 | Astra E4 | The Hofmann rule is a preference; conjugation can override it | accepted | Added "mainly"/"usually" and the acidic β-hydrogen exception (phenyl or C=O). | high |
| 6 | Astra S1 | Counterion exchange and E2 are separate operations | partly accepted | Kept one step, since no primitive fits ion exchange, but the text now says it changes no bond in the cation. | medium |
| 7 | Astra S2 | evidence[0]: the isotope effect is for the elimination stage | accepted | Small scope fix. | high |
| 8 | Astra S3 | Add CIP bookkeeping to example 1 | rejected | The names are right and the detail adds nothing. | high |
| 9 | Astra S4 | Say what repeating the sequence gives | accepted | Added: trimethylamine and penta-1,4-diene. | high |
| 10 | Fable | (my own find) example 1's product omitted trimethylamine | fixed | Added it, to contrast with example 2 where none forms. | high |
| 11 | Fable | (my own find) the penta-1,4-diene can isomerize to penta-1,3-diene | fixed | Added as "can isomerize"; this is why piperidine historically gave piperylene. | medium |

## Needs a person

- The E/Z ratio of the minor but-2-enes: find a product analysis if the file should give one.
- examples[1].notes: confirm the isomerization to penta-1,3-diene (piperylene).
- examples[1].solvent: "H₂O" for the methylation of 1-methylpiperidine is unverified; I left it.
- evidence[1]: a named example (menthyl versus neomenthyl ammonium salts) would be stronger, but I wasn't sure enough of the product ratios to add it.

## Outside this file

- `revisited: [S1-W8]` is earlier than `taught: S2-W8`, which looks odd; weeks are not mine to change.
