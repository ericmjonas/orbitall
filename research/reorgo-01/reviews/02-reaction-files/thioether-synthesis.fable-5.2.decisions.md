# Fable 5.2: decisions on the reviews of thioether-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/thioether-synthesis.yaml`](../../reactions/v1/thioether-synthesis.yaml), and what it changed
in [`reactions/v2/thioether-synthesis.yaml`](../../reactions/v2/thioether-synthesis.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | safety: 'quench with bleach' is not safe general advice. | partly accepted | Bleach is the normal way to deodorize glassware and small residues, so kept it for that and said not to add it to the reaction mixture or mixed waste. | medium |
| 2 | Astra E2 | summary: 'even secondary halides give mostly substitution' is too general. | partly accepted | Now 'an unhindered secondary halide usually'. Kept 'works better', which is fair. | high |
| 3 | Astra E3 | related sulfide-oxidation: not the usual next step; remove. | partly accepted | Kept the link, which is useful, and softened the note to 'a common follow-up'. | medium |
| 4 | Astra S1 | steps[0]: carbonate needn't deprotonate fully; step is skipped in both examples. | partly accepted | Added 'as in both examples'. Left out the equilibrium remark. | high |
| 5 | Astra S2 | steps[1]: don't tie the step to bromide. | accepted | Reworded for any leaving group. | high |
| 6 | Astra S3 | examples[1].notes: give the priorities. | accepted | I checked: Br > hexyl > methyl > H and SPh > hexyl > methyl > H, so inversion turns R into S. | high |
| 7 | Astra S4 | fails_when: add neopentyl halides. | accepted | Standard SN2 limit. | high |
| 8 | Astra S5 | evidence: name the species in the rate law. | accepted | Reworded. | high |
| 9 | Astra U1 | examples[1]: 'little E2' not verified for this exact case. | rejected | Kept. Thiolates with unhindered secondary halides are a textbook case of substitution over elimination. Listed below. | medium |

## Needs a person

- `examples[1]`: 'with little E2' for (R)-2-bromooctane and PhSNa in DMF is the expected result, not a cited one.

## Outside this file

None.
