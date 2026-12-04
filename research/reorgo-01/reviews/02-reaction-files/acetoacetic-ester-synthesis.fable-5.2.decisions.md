# Fable 5.2: decisions on the reviews of acetoacetic-ester-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acetoacetic-ester-synthesis.yaml`](../../reactions/v1/acetoacetic-ester-synthesis.yaml), and what it changed
in [`reactions/v2/acetoacetic-ester-synthesis.yaml`](../../reactions/v2/acetoacetic-ester-synthesis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S1 | steps[2]: saponification should end at the carboxylate, with a proton transfer | accepted | In aqueous NaOH the acid is deprotonated at once; otherwise step 4 ("acidifying") has nothing to protonate. | high |
| 2 | Gemini E2 | steps[5]: tautomerization is two proton transfers | accepted | The vocabulary says so. Listed `proton-transfer` twice in the one step. | high |
| 3 | Gemini E3, Astra E2 | competes_with[2]: "acetate and a carboxylic acid" mixes protonation states | accepted | Both are carboxylates in base and acids after workup. | high |
| 4 | Gemini E4, Astra E1, Astra U1 | evidence[0]: β-keto acid "loses CO₂ only when heated" | accepted | Acetoacetic acids decarboxylate slowly at room temperature; heat only speeds it. Reworded; step 5 now says "on warming". | high |
| 5 | Astra E3 | related: enolate-alkylation should be `uses`, not `variant` | rejected | Either label is defensible. `variant` matches malonic-ester-synthesis, and the note contrasts the base needed. | medium |
| 6 | Astra E4 | outcome.stereochemistry: say when the α carbon is a stereocenter | partly accepted | Added that monoalkylation gives CH₂ and that two different groups are needed. Left out the diastereotopic-face caveat as too fine for this file. | high |
| 7 | Gemini S1 | examples[1]: reverse the order to EtI then MeI; add "then"; write "dilute" | partly accepted | Added "then" and "dilute". The order of the two halides is a matter of taste; both give the same product. | medium |
| 8 | Gemini S2, Astra S5 | add E2 with secondary halides and transesterification | accepted | Both standard (McMurry). | high |
| 9 | Gemini S3 | evidence: SN2 pattern; bromine trapping of the enol (Pedersen); Bredt's-rule acids resist decarboxylation | accepted | All three are established. Wrote them without naming the specific acids or author. | medium |
| 10 | Gemini S4 | related: add ester-saponification, dieckmann-condensation, michael-addition, stork-enamine-reaction | partly accepted | Added ester-saponification (`uses`) and michael-addition (`contrast`). No vocabulary relation fits Dieckmann or Stork well here. | medium |
| 11 | Gemini S5 | add safety for benzyl bromide and MeI | accepted | Real teaching-lab hazards. | high |
| 12 | Gemini S6 | SN2 inversion at the halide carbon; `via` for step 2 | accepted | Correct and matches malonic-ester-synthesis. | high |
| 13 | Astra S2 | examples: products are right; add CIP working | rejected | No change needed. I checked both products: PhCH₂ gives 4-phenylbutan-2-one, and 3-methylpentan-2-one has one stereocenter, formed racemic. | high |
| 14 | Astra S3 | one equivalent of base per alkylation | accepted | Added one sentence to step 1. | high |
| 15 | Astra S4 | steps[4]: spell out the electron flow | rejected | The step already says cyclic transition state and enol product. | high |
| 16 | Astra S6 | related[4].note: "runs it backwards" is loose | accepted | Reworded to say hydroxide reverses the C–C bond formation. | high |

## Needs a person

- Evidence item 3 (bromine trapping at a rate independent of bromine) is from memory of Pedersen's work on dimethylacetoacetic acid. Check it against a textbook or the original paper.

## Outside this file

- Gemini: `dieckmann-condensation` links here; a reciprocal link would need a relation such as "makes a substrate for".
- Gemini: the schema allows one `via` per step, so this file and `beta-keto-acid-decarboxylation` record the same step differently (enol and transition state).
