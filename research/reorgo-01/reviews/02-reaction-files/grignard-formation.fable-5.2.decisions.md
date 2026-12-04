# Fable 5.2: decisions on the reviews of grignard-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/grignard-formation.yaml`](../../reactions/v1/grignard-formation.yaml), and what it changed
in [`reactions/v2/grignard-formation.yaml`](../../reactions/v2/grignard-formation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E2 | competes_with[0]: a radical doesn't couple with a halide molecule to give R–R, and this contradicts evidence[1]. | accepted | Rewrote with both real paths (two radicals; RMgX with RX) without saying which one makes biphenyl. Reworded evidence[1] so it no longer claims biphenyl proves radicals. | high |
| 2 | Gemini E2, Astra E5 | related[0] to [3]: `step-of` should be `next-step`; add suzuki-coupling. | partly accepted | The linked files start from preformed RMgX (epoxide-opening-grignard already links back with `previous-step`), so `next-step` is right. Didn't add the Suzuki link, which is a weak comparison from this side. | high |
| 3 | Gemini E3, Astra E4 | examples[1] is a quench of PhMgBr, not a formation; "any proton source" is too broad. | partly accepted | Took Gemini's fallback: start from bromobenzene, `Mg, then D₂O`, with a note that the quench is a separate proton transfer. Reworded `shows`. Didn't take the (R)-2-bromobutane example: see row 4. | high |
| 4 | Gemini E3 | Add (R)-2-bromobutane giving (±)-sec-butylmagnesium bromide. | rejected | Loss of configuration is real but usually not total, and secondary Grignard reagents also invert slowly on their own, so a clean "(±)" claim isn't safe to teach as fact. | medium |
| 5 | Astra E1 | steps[1]: coupling with Mg(I) is one model, not an established step. | partly accepted | Added "In the usual picture". Didn't add the alternative second-electron-transfer model, which is too much for this course. | medium |
| 6 | Astra E3, U1 | evidence[0]: neither observation proves a free radical; the cyclopropyl claim is unverified. | partly accepted | Softened "show" to "the mark of" and "fits". Kept the cyclopropyl result: it's Walborsky's work on an optically active 1-bromo-1-methyl-2,2-diphenylcyclopropane, where the Grignard reagent is largely, not wholly, racemized. From memory, not looked up. | medium |
| 7 | Astra E6 | related[4]: the link to proton-transfer-equilibrium isn't a contrast; remove it. | rejected | The link is useful to students and no other relation fits better. | medium |
| 8 | Astra S1, Gemini S2 | steps[0]: say where •MgX comes from; the `via` name leaves out vinyl halides. | accepted | Rewrote the text and renamed the intermediate. | high |
| 9 | Astra S2 | outcome.stereochemistry: limit to alkyl centers; vinyl Grignards often keep their geometry. | partly accepted | Limited it to sp³ carbon and added "don't count on retention or inversion". Left out the vinyl claim, which I'm not sure enough of. | medium |
| 10 | Astra S3 | outcome.regiochemistry: add "without rearrangement". | rejected | Fussy; the cyclization is covered under evidence. | medium |
| 11 | Astra S4, Gemini S1 | Halide reactivity: fluorides fail, chlorides are sluggish, aryl and vinyl chlorides need THF; β leaving groups eliminate. | accepted | Standard textbook limits (McMurry). 1,2-Dibromoethane giving ethene is the well-known activator reaction. Skipped Astra's procedure notes. | high |
| 12 | Astra S5 | Mention aggregation and the Schlenk equilibrium. | rejected | Correct, but beyond what this file needs. | medium |
| 13 | Astra S6 | fails_when: say what fails; protect incompatible groups. | accepted | Added one short sentence to each of the two entries. | high |
| 14 | Astra S7, Gemini S3 | safety: delayed initiation; THF; peroxides. | accepted | Real hazards of this preparation. Left out Gemini's "5–10%". | high |
| 15 | Gemini S4 | related: add more next-step and previous-step links. | partly accepted | Added nitrile-grignard-ketone, grignard-enone-1-2-addition (next-step) and alcohol-to-bromide-pbr3 (previous-step). Skipped the rest to keep the list short. | medium |

## Needs a person

- evidence[0]: check the cyclopropyl halide result (Walborsky) and the 5-hexenyl result against a source.
- outcome.stereochemistry: whether to add that vinyl halides largely keep their E/Z geometry (Astra S2).

## Outside this file

- `area`: Gemini notes that this reaction has no carbonyl group but is filed under `carbonyl-addition`, since there's no organometallics area.
- `grignard-addition.yaml`, `grignard-carboxylation.yaml` and `grignard-ester-addition.yaml` should link back with `previous-step`, as `epoxide-opening-grignard.yaml` does. `suzuki-coupling.yaml` links here as `contrast`.
- `vocabulary.yaml`: no primitive for bond cleavage that follows electron transfer, and `radical-coupling` is glossed "chain termination", which doesn't fit here (Gemini).
