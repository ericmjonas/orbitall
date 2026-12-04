# Fable 5.2: decisions on the reviews of sigmatropic-1-5-hydrogen-shift

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sigmatropic-1-5-hydrogen-shift.yaml`](../../reactions/v1/sigmatropic-1-5-hydrogen-shift.yaml), and what it changed
in [`reactions/v2/sigmatropic-1-5-hydrogen-shift.yaml`](../../reactions/v2/sigmatropic-1-5-hydrogen-shift.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: 'and it is fast' is not general. | accepted | Fast in cyclopentadienes; open-chain dienes need strong heating. | high |
| 2 | Astra E2 | outcome.regiochemistry: C5 is the sp³ carbon next to the diene, not part of it. | accepted | Rewritten with the numbered chain. Fixed the summary's 'pentadienyl system' wording too. | high |
| 3 | Astra S1 | examples[0]: the 1-methyl isomer forms first, the 2-methyl from it; shifts are reversible. | accepted | I checked by moving the C5 hydrogen to C1 and renumbering. | high |
| 4 | Astra S2 | Dimerization is bimolecular and favored neat. | accepted | Added to competes_with. | high |
| 5 | Astra S3 | summary: only the concerted suprafacial [1,3] shift is forbidden; the antarafacial one can't be reached. | accepted | Correct. | high |
| 6 | Astra S4 | evidence[1]: name the substrate of the isotope effect. | accepted | (Z)-Penta-1,3-diene (Roth and König). No number given. | high |
| 7 | Astra U1 | evidence[0]: the 'chiral, deuterium-labeled diene' experiment isn't identified. | partly accepted | Described what Roth's experiment shows: the new stereocenter and the new double bond's geometry are correlated as same-face transfer requires. A web search confirmed the experiment exists (Imperial College pericyclic notes; Roth's 1970 Chimia review) but I could not confirm the compound's name, so I left it out. | medium |
| 8 | Fable | (my own find) fails_when: 'locked s-trans' is not the whole condition. | fixed | The double bond next to the C–H carbon must be (Z), and the diene must reach s-cis. | high |

## Needs a person

- `evidence[0]`: confirm the details of Roth, König and Stein's experiment (substrate, and whether a deuterium label is part of the stereochemical proof) against Clayden or Carey and Sundberg.

## Outside this file

None.
