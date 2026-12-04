# Fable 5.2: decisions on the reviews of williamson-ether-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/williamson-ether-synthesis.yaml`](../../reactions/v1/williamson-ether-synthesis.yaml), and what it changed
in [`reactions/v2/williamson-ether-synthesis.yaml`](../../reactions/v2/williamson-ether-synthesis.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, competes_with[0], evidence[1]: E2 competes at secondary halides rather than always taking over; secondary halides do give some ether. | accepted | Reworded all three. Kept the practical advice to use methyl or primary halides. | high |
| 2 | Astra E2 | examples[1].notes: "mostly but-2-ene" is too definite. | accepted | Now "would lose much of the material to E2, giving butenes (mainly but-2-ene)", and says iodomethane can't eliminate. | medium |
| 3 | Astra E3 | steps[1]: the leaving group may be a sulfonate. | accepted | Added. | high |
| 4 | Astra S1 | examples[1]: explain why the label stays (R). | partly accepted | One sentence. Checked: O > ethyl > methyl > H in both alcohol and ether. | high |
| 5 | Astra S2 | steps[0]: carbonate needn't deprotonate the phenol fully. | rejected | True, but "K₂CO₃ is enough" doesn't claim otherwise. | medium |
| 6 | Astra S3 | steps[1].via: describe the transition state further. | rejected | Covered in the sn2 file. | medium |
| 7 | Astra S4 | competes_with[1]: C-alkylation is condition-dependent; phenoxide is ambident. | partly accepted | Now "usually minor", with a sentence on the two reactive sites. | medium |
| 8 | Astra S5 | evidence[0]: the rate law holds for a preformed alkoxide and doesn't distinguish SN2 from E2; add inversion. | accepted | Added "with a preformed alkoxide" and a separate inversion item. | high |
| 9 | Astra S6 | Add dry THF, venting H₂, fume hood. | rejected | Lab detail; safety already covers NaH and iodomethane. | medium |
| 10 | Astra S7 | related: lengthen the epoxide note. | rejected | The existing note is enough. | medium |
| 11 | Fable | fails_when[1]: a neopentyl halide has no β-H, so it is slow without eliminating. | fixed | Stops students inferring E2 from hindrance alone (Astra E1 mentions this in passing). | high |

## Needs a person

None.

## Outside this file

- `weeks.revisited` is `[S1-W7]`, which is before the taught week S2-W4; the schema says revisited weeks are later ones. Left as is, since weeks are curriculum decisions.
- sn2's v2 file now links here as `step-of` rather than `variant`.
