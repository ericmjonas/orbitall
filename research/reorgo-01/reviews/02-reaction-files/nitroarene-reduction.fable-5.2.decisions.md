# Fable 5.2: decisions on the reviews of nitroarene-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/nitroarene-reduction.yaml`](../../reactions/v1/nitroarene-reduction.yaml), and what it changed
in [`reactions/v2/nitroarene-reduction.yaml`](../../reactions/v2/nitroarene-reduction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[3]: two electrons and two protons can't give the anilinium ion | accepted | ArNHOH + 2 e⁻ + 2 H⁺ gives ArNH₂ + H₂O; a seventh proton gives ArNH₃⁺. Fixed the text and added the proton-transfer. | high |
| 2 | Astra E2 | evidence[0]: the nitroso compound isn't isolated from these reductions | accepted | Zn/NH₄Cl stops at the hydroxylamine only. Added a separate line on why the nitroso stage is inferred. | high |
| 3 | Astra E3 | examples[1].notes: Fe or SnCl₂ 'leaves them alone' is a guarantee | accepted | Now 'doesn't reduce them, so it is usually chosen'. | high |
| 4 | Astra S1 | the stages are net stages; H₂/Pd is surface catalysis | partly accepted | Summary now says the steps are for the metal in acid and that H₂/Pd works on the catalyst surface. Didn't relabel each step. | high |
| 5 | Astra S2 | NH₂ versus NH₃⁺ directing effects | accepted | Added to the eas-meta-director note. | high |
| 6 | Astra S3 | specify stoichiometric metal, rt hydrogenation, catalyst removal | rejected | Procedure detail. | high |
| 7 | Astra S4 | how azoxy and azo compounds arise; fails_when is loss of selectivity | accepted | Both added. | high |
| 8 | Astra S5, U1 | catalytic-hydrogenation: variant or contrast | partly accepted | That file is alkene hydrogenation. Kept variant (same reagent, different substrate class) with a clearer note. | medium |
| 9 | Fable | evidence[1] (new): nitrosobenzene is reduced faster than nitrobenzene and gives aniline under the same conditions | fixed | Standard explanation for why the nitroso stage doesn't build up; replaces the wrong isolation claim. | medium |

## Needs a person

- The new evidence[1] line is standard textbook reasoning, but I have not tied it to a cited experiment.
- catalytic-hydrogenation link: variant or contrast is a judgment call.

## Outside this file

None.
