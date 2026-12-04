# Fable 5.2: decisions on the reviews of e1cb-dehydration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/e1cb-dehydration.yaml`](../../reactions/v1/e1cb-dehydration.yaml), and what it changed
in [`reactions/v2/e1cb-dehydration.yaml`](../../reactions/v2/e1cb-dehydration.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1 | stereochemistry: reversible enolate formation doesn't explain E selectivity | accepted | The enolate forms before the alkene does, so its reversibility can't equilibrate E and Z. Used Gemini's explanation: rotation in the enolate, then loss through the less crowded transition state. | high |
| 2 | Astra E2, Astra U1 | evidence[0]: the D₂O exchange is stated as a result with no substrate | partly accepted | Rewrote it as the test and what a positive result means. Didn't add Astra's caveat that exchange alone proves nothing. | medium |
| 3 | Astra E3, Gemini E3 | related: aldol-addition should be `previous-step` | accepted | It makes this reaction's starting material, which is what `previous-step` means. | high |
| 4 | Astra E4 | related[2].note: E2 "needs" antiperiplanar is too strong | accepted | Now "strongly prefers". | high |
| 5 | Gemini E2 | examples[1] can dehydrate only one way, so it doesn't show regiochemistry; "far side of the ketone" is wrong | accepted | True: C1 has no leaving group near it and the ring carbon has no H. Kept the example for E selectivity with a corrected note, and added Gemini's 3-hydroxy-3-methylcyclohexan-1-one, which has other hydrogens next to the C–OH. | high |
| 6 | Astra S1, Astra S3, Gemini S1 | hydroxide is catalytic; enolate is at low concentration | accepted | Added to the summary, step 1 and the reagents. | high |
| 7 | Gemini S1 | make the phenyl example the main one; acetaldol gives tar in hot NaOH | partly accepted | Kept 3-hydroxybutanal first, as it's the standard textbook equation, and added a note that crotonaldehyde condenses further in hot base. | medium |
| 8 | Astra S2 | examples: products and labels are right | rejected | No change needed. I checked both (E) labels and both (±) labels; they're right. | high |
| 9 | Astra S4, Gemini S3 | which α carbon needs the H | accepted | Said so in step 1 and fails_when. | high |
| 10 | Astra S5 | other anion-stabilizing groups also allow E1cB; evidence[1] is a trend | partly accepted | Added "(or other anion-stabilizing group)" and softened to "fits". | high |
| 11 | Gemini S2 | evidence: the rate law is second order, like E2 | accepted | For reversible E1cB, rate = k[aldol][HO⁻]. | high |
| 12 | Gemini S4 | add a reciprocal link in e1-alcohol-dehydration | not changed | Outside this file. | high |
| 13 | Gemini S5 | add safety | accepted | Crotonaldehyde is a toxic lachrymator. | high |
| 14 | Astra U2 | 60–80 °C in example 1 is unsourced | accepted | Replaced by "heat". | high |
| 15 | Fable | competes_with: further condensation of the product | fixed | Follows from point 7. | medium |

## Needs a person

- The new example: check that base (not acid) is the usual way to dehydrate 3-hydroxy-3-methylcyclohexan-1-one. It's the aldol intermediate in the base-mediated cyclization of heptane-2,6-dione, so I believe so.
- Main example: whether to make the cleaner phenyl example the first one, as Gemini suggests.

## Outside this file

- Gemini E3: `aldol-addition` should get a `next-step` link to `e1cb-dehydration`.
- Gemini S4: `e1-alcohol-dehydration` should link back here as `contrast`.
- Gemini: no primitive fits loss of a leaving group β to a carbanion (the reverse of `nucleophilic-addition`); `heterolysis` is defined around cation formation.
