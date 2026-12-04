# Fable 5.2: decisions on the reviews of haloform-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/haloform-reaction.yaml`](../../reactions/v1/haloform-reaction.yaml), and what it changed
in [`reactions/v2/haloform-reaction.yaml`](../../reactions/v2/haloform-reaction.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | also_known_as: "iodoform test" isn't a synonym | rejected | It's the name students will search for, and the example note says it's the iodine version. | medium |
| 2 | Astra E2, Gemini E1 | "only the methyl side reacts" is wrong for butan-2-one; the real reason only methyl is cleaved is missing | accepted | Hydroxide deprotonates both α carbons. Only CH₃ can become CX₃, and only CX₃⁻ can leave. Rewrote regiochemistry and `shows`, and added the competitor. | high |
| 3 | Astra E3, Astra U1 | "each time faster than the last" is an unsupported rate ordering | partly accepted | It is the standard textbook statement (Clayden), so I kept it in evidence. In the step I softened "faster" to "more easily". | medium |
| 4 | Astra E4, Gemini S5 | alcohol oxidation is an entry to the reaction, not a competitor; mention ethanol and ethanal | accepted | Moved to the iodoform example's note, with ethanal and ethanol. Expanded fails_when. | high |
| 5 | Astra E5, Gemini S7 | related: the reaction doesn't use keto–enol tautomerization | accepted | The enolate is halogenated, never protonated on O. Relabeled `contrast` with a note. | medium |
| 6 | Gemini E2 | examples[1]: acidifying unquenched bleach gives Cl₂, against the file's own safety note; state excess reagent | accepted | Added the sulfite step and "excess". For the iodine example added only "excess" and that CHI₃ precipitates from base. | high |
| 7 | Astra S1 | add the stoichiometry (3 X₂, 4 OH⁻) | accepted | Balanced: RCOCH₃ + 3 X₂ + 4 OH⁻ → RCO₂⁻ + CHX₃ + 3 X⁻ + 3 H₂O. Added in words to step 2. | high |
| 8 | Astra S2, Gemini S2 | carboxylate in base, acid only after workup; workup is optional | accepted | Reworded the summary, step 5 ("effectively irreversible") and step 6. | high |
| 9 | Astra S3 | stereochemistry: an α stereocenter on the kept side can epimerize | accepted | True for any enolizable stereocenter in hydroxide. | high |
| 10 | Astra S4 | related[0].note: say the acid route goes through the enol | accepted | Short addition. | high |
| 11 | Gemini S1 | priority should be `recommended` | not changed | Curriculum decision. See "Outside this file". | high |
| 12 | Gemini S3 | bleach: HOCl is the chlorine source; name the quench | accepted | Added to the example note and safety. | high |
| 13 | Gemini S4 | add `via` to steps 4 and 5 | partly accepted | Added one to step 4. Step 5's product is just the product. | high |
| 14 | Gemini S6 | evidence: rate law zero order in halogen, same for Cl₂, Br₂, I₂; mono- and dihalo ketones react faster; trihalomethyl ketones cleave in hydroxide | partly accepted | Added the kinetics (the classic enolization result) and the cleavage of trihalomethyl ketones. Left out the match with H/D exchange and racemization rates to keep it short. | high |
| 15 | Gemini S7 | related: add ester-saponification and baeyer-villiger-oxidation as contrasts | partly accepted | Added ester-saponification, whose last three steps match. Baeyer–Villiger is too far from the point. | medium |

## Needs a person

- Point 3: whether to keep "each halogenation is faster than the one before" as evidence. It's the textbook claim, but neither I nor Astra can name the measurement.

## Outside this file

- Gemini S1: argues `priority` should be `recommended`, since `alpha-halogenation` points here for the base-promoted contrast. I think that's reasonable.
- Gemini: the definition of `electrophilic-addition` lists "enol" but not "enolate" or "enamine".
- Gemini: `steps` has no way to mark a repeated pair of steps.
