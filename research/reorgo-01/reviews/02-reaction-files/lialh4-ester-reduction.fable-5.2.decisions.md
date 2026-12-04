# Fable 5.2: decisions on the reviews of lialh4-ester-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/lialh4-ester-reduction.yaml`](../../reactions/v1/lialh4-ester-reduction.yaml), and what it changed
in [`reactions/v2/lialh4-ester-reduction.yaml`](../../reactions/v2/lialh4-ester-reduction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | regiochemistry: a formate ester gives methanol, not RCH₂OH | accepted | True, though a corner case. Added in parentheses, and wrote the general RCO₂R′ to RCH₂OH + R′OH. | high |
| 2 | Astra E2 | stereochemistry: "not touched" is too flat; the R/S label can change | partly accepted | Said why the arrangement is kept and that the label must be rechecked. Didn't add an epimerization caveat: it isn't a real problem in this reduction. | high |
| 3 | Astra E3 | related: "NaBH₄ ... not esters" is an absolute | accepted | Now "most esters too slowly to be useful", which matches the summary. | high |
| 4 | Astra E4 | related: grignard-ester-addition should be `contrast` | rejected | Addition, collapse, addition with a different nucleophile is what `variant` means here. Astra itself gave medium confidence. | medium |
| 5 | Astra S1 | example 2: the (S) label is right; add methanol and the CIP reason | accepted | I checked: CO₂CH₃ (O,O,O) and CH₂OH (O,H,H) both outrank phenyl (C,C,C), so the order of groups, and the label, is unchanged. Added methanol to the product and a one-sentence note. | high |
| 6 | Astra S2 | reagents and safety: hydride count, controlled quench | partly accepted | Added a short note to example 1 and "giving off hydrogen" to safety. | high |
| 7 | Astra S3 | fails_when[0]: cold DIBAL alone doesn't guarantee the aldehyde | partly accepted | Now "one equivalent of DIBAL-H at −78 °C". The rest belongs in `dibal-ester-reduction`. | high |
| 8 | Astra S4 | competes_with: "halides" is too broad | accepted | Now "alkyl halides". Also added aldehydes to the list (my addition). | high |
| 9 | Astra S5 | evidence: the OH hydrogen comes from workup; faster aldehyde reduction is the explanation, not the observation | accepted | Reworded both lines. The observation is that no aldehyde is isolated even with a deficiency of LiAlH₄. | high |

## Needs a person

None.

## Outside this file

- Astra S3: the limits of the DIBAL-H method (stoichiometry, warming) should be covered in `dibal-ester-reduction`.
