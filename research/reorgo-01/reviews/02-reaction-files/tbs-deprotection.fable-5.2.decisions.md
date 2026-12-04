# Fable 5.2: decisions on the reviews of tbs-deprotection

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/tbs-deprotection.yaml`](../../reactions/v1/tbs-deprotection.yaml), and what it changed
in [`reactions/v2/tbs-deprotection.yaml`](../../reactions/v2/tbs-deprotection.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | fails_when[0]: "other silicon groups … are cleaved too" is too broad | accepted | Now "other silyl ethers", and says TBS can sometimes be removed selectively. | high |
| 2 | Astra E2 | steps[0–1] should be one `ligand-exchange` step | rejected | The vocabulary allows nucleophilic addition to Si, and the pentacoordinate intermediate is the point being taught. | medium |
| 3 | Astra E3 | evidence[1]: bond strength alone doesn't set the free energy in solution | partly accepted | Now "the main reason the reaction is favorable". The solvation caveat is beyond the course. | medium |
| 4 | Astra E4 | fails_when[1]: HCl in MeOH isn't "aqueous acid" | accepted | Now "acid", with "if the substrate tolerates it". | high |
| 5 | Astra S1 | Add the CIP check for example 1 | rejected | I checked it: (S) → (S) is right (O > hexyl > methyl > H). Not needed in the file. | high |
| 6 | Astra S2 | Say fluoride is used up; add room temperature | partly accepted | Added the stoichiometry note. No temperature. | high |
| 7 | Astra S3 | The TASF anion shows such species exist; it isn't this reaction's intermediate | accepted | Added, with the formula Me₃SiF₂⁻. | high |
| 8 | Astra S4 | AcOH changes fluoride speciation | rejected | Too fine a point. | medium |
| 9 | Astra S5 | tbs-protection is the reverse overall, not mechanistically | accepted | Added as the link note. | high |

## Needs a person

- Row 2: decide whether substitution at silicon should be two steps (as here) or one `ligand-exchange` step, and make tbs-protection consistent.

## Outside this file

None.
