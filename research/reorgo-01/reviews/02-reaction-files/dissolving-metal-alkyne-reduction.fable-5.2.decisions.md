# Fable 5.2: decisions on the reviews of dissolving-metal-alkyne-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/dissolving-metal-alkyne-reduction.yaml`](../../reactions/v1/dissolving-metal-alkyne-reduction.yaml), and what it changed
in [`reactions/v2/dissolving-metal-alkyne-reduction.yaml`](../../reactions/v2/dissolving-metal-alkyne-reduction.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1; Astra E1 | outcome.stereochemistry: the geometry isn't "set at the vinyl radical and vinyl anion". Gemini: the radical inverts fast and the anion keeps its shape. Astra: stay agnostic, and drop the (E) labels. | partly accepted | Vinyl radicals invert with a very low barrier and vinyl anions are configurationally stable on this timescale, so I followed Gemini's account, without its barrier numbers. Kept the (E) labels on the intermediates, which lead to the product shown. Note that McMurry and Clayden put the choice at the anion; see "Needs a person". | medium |
| 2 | Gemini E2; Astra E2 | fails_when[1]: "alkenes are not reduced" is why the reaction works, not a failure. | accepted | Moved to the summary. | high |
| 3 | Gemini E2 | fails_when: add other reducible groups, and medium-ring cycloalkynes giving (Z). | partly accepted | Added the reducible groups. Left out the cycloalkyne claim, which I couldn't confirm. | medium |
| 4 | Gemini S1 | steps[1]: say how the (E) vinyl radical arises. | accepted | Added to the step text. | medium |
| 5 | Gemini S2 | related: add catalytic-hydrogenation and acetylide-alkylation. | accepted | Both are real course connections, and both ids exist. | high |
| 6 | Gemini S3; Astra S1 | examples[0]: two equivalents of Na, and the quench. | accepted | Two electrons per alkyne is plain stoichiometry. NH₄Cl is the usual quench. Left out the cosolvent remark. | high |
| 7 | Gemini S4 | also_known_as: add Li/NH₃. | accepted | Li is used interchangeably in textbooks. | high |
| 8 | Gemini S5 | evidence: ND₃ labeling, EPR, and the 3:2 stoichiometry with terminal alkynes. | rejected | Plausible, but I couldn't confirm the specific experiments, and the brief says not to add unverified detail. | medium |
| 9 | Astra S2 | fails_when[0]: the ammonium salt is a modified procedure, not a general recipe. | accepted | Reworded. | high |
| 10 | Astra S3 | evidence: say "mainly", and that the evidence is about net addition. | partly accepted | Added "mainly" and what the observation rules out. The second bullet is fine as it was. | high |
| 11 | Astra S4 | related: add the alcohol proton source to the Birch note. | accepted | Correct and short. | high |
| 12 | Astra S1 | examples[0]: confirm the (E) label. | no change | I checked: each alkene carbon carries ethyl and H, and the ethyls are on opposite sides, so (E)-hex-3-ene is right. | high |
| 13 | Gemini fit 1–3 | No chemoselectivity field; no primitive for inversion; no stoichiometry field. | rejected | Schema points. See "Outside this file". | high |

## Needs a person

- Where the trans geometry is chosen. v2 says the vinyl radical inverts quickly and prefers trans, and the vinyl anion keeps that shape. McMurry and Clayden explain it at the vinyl anion instead. Decide which account the course should teach, or whether to say both.
- Whether medium-ring cycloalkynes give (Z) cycloalkenes under these conditions (Gemini E2). I left it out.

## Outside this file

- Gemini suggests an `outcome.chemoselectivity` field, which would hold "stops at the alkene".
