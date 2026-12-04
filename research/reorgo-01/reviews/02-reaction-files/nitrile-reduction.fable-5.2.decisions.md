# Fable 5.2: decisions on the reviews of nitrile-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/nitrile-reduction.yaml`](../../reactions/v1/nitrile-reduction.yaml), and what it changed
in [`reactions/v2/nitrile-reduction.yaml`](../../reactions/v2/nitrile-reduction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[1].via: 'N,N-dialuminum amide' claims two Al atoms on N. | accepted | Renamed to an aluminum-bound amide without specifying the metals. | medium |
| 2 | Astra E2 | steps cover only LiAlH₄; the DIBAL-H path branches after step 1. | partly accepted | The schema allows one list of steps, so the steps are labeled as the LiAlH₄ path and the DIBAL-H workup is written out in example 2's notes. | high |
| 3 | Astra E3 | fails_when: other reducible groups stop selectivity, not the reduction. | accepted | Reworded. | high |
| 4 | Astra E4 | evidence[0]: the product alone doesn't prove the intermediate. | accepted | Now 'fits', not 'shows'. | high |
| 5 | Astra E5 | related dibal-ester-reduction: 'in the same way' is wrong; maybe contrast. | partly accepted | Fixed the note: a tetrahedral intermediate there, an imine here. Kept 'variant', which Astra calls defensible. | high |
| 6 | Astra E6 | related imine-formation: not the reverse of nitrile reduction. | accepted | Changed to contrast with a corrected note. | high |
| 7 | Astra S1 | summary: spell out R–X to R–CH₂NH₂. | partly accepted | Summary now gives the mapping and the extra carbon. Left out the SN2 stereochemistry, which belongs to that file. | high |
| 8 | Astra S2 | steps: say where the C–H and N–H hydrogens come from. | accepted | Added to the workup step. | high |
| 9 | Astra S3 | examples and safety: reflux isn't required; stoichiometry; controlled quench. | partly accepted | Added the quench to safety. Kept reflux, a normal condition for benzonitrile, and left out the stoichiometry remark. | medium |
| 10 | Astra S4 | competes_with: complete the route to the secondary amine. | accepted | Added loss of ammonia and hydrogenation. | high |
| 11 | Astra S5 | related nitrile-grignard-ketone note. | accepted | Note now says the product is a ketone. | high |

## Needs a person

None.

## Outside this file

- Astra E2: the schema has no way to show a branch in `steps`, so the DIBAL-H path sits in a note.
