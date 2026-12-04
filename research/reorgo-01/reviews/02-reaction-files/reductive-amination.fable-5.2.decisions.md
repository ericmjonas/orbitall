# Fable 5.2: decisions on the reviews of reductive-amination

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/reductive-amination.yaml`](../../reactions/v1/reductive-amination.yaml), and what it changed
in [`reactions/v2/reductive-amination.yaml`](../../reactions/v2/reductive-amination.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: "the carbonyl compound survives" is absolute | accepted | Now "most of the carbonyl compound survives", and competes_with says aldehydes are more at risk. | high |
| 2 | Astra E2 | summary: "without the overalkylation" contradicts competes_with[1] | accepted | Now "each round adds one alkyl group ... much easier to control". | high |
| 3 | Astra E3 | steps[3]: heterolysis should be tetrahedral-collapse | rejected | `imine-formation` and the acetal files tag the same loss of water as `heterolysis`, and the vocabulary's wording fits a leaving group departing to give a cation. Kept for consistency; see Outside this file. | medium |
| 4 | Astra E4 | evidence[0]: reducing a premade imine doesn't prove the pathway | accepted | Softened to "fits". | high |
| 5 | Astra E5 | related: nabh4-reduction should be contrast, not variant | accepted | It gives an alcohol and makes no C–N bond; `nabh4-reduction` already links back as contrast. | medium |
| 6 | Astra E6 | related[3].note: enamine formation needs an α-H | accepted | Added "if it has one". | high |
| 7 | Astra S1 | say that a primary amine's iminium ion equilibrates with the imine | accepted | Added to steps[3]. | high |
| 8 | Astra S2 | stereochemistry: add priorities; chiral amines give diastereomers | partly accepted | Added the diastereomer case. Checked that (±)-N-benzylbutan-2-amine has one stereocenter and N-methylcyclohexanamine none; left the priorities out. | high |
| 9 | Astra S3 | competes_with[1]: not only aldehydes; excess amine suppresses it | accepted | Reworded. | high |
| 10 | Astra S4 | fails_when[1]: state the structural test plainly | accepted | The carbon newly bonded to N always carries an H. | high |
| 11 | Astra S5 | evidence[1]: "under the conditions used" is ambiguous; add citations | partly accepted | Now "each under its usual mildly acidic conditions". Did not add the citations. | high |

## Needs a person

None.

## Outside this file

- Astra E3: the vocabulary doesn't settle whether loss of water from a protonated hemiaminal (or hemiacetal) is `heterolysis` or `tetrahedral-collapse`. Whatever is chosen should be applied to `imine-formation`, `enamine-formation`, the acetal files and this one together.
