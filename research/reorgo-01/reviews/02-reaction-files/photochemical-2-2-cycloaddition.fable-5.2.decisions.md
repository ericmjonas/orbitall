# Fable 5.2: decisions on the reviews of photochemical-2-2-cycloaddition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/photochemical-2-2-cycloaddition.yaml`](../../reactions/v1/photochemical-2-2-cycloaddition.yaml), and what it changed
in [`reactions/v2/photochemical-2-2-cycloaddition.yaml`](../../reactions/v2/photochemical-2-2-cycloaddition.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, fails_when, evidence[0]: the selection rule is about the concerted path, not a prediction that light always works and heat never does. | partly accepted | Added "can", "ordinary" and "concerted". Evidence now cites the cinnamic acid photodimerization. Didn't add the supra–antara discussion beyond the ketene remark already there. | high |
| 2 | Astra E2 | related wittig note: "not a pericyclic one" is too categorical. | accepted | The salt-free Wittig is usually drawn as an asynchronous concerted [2+2]. Note reworded. | medium |
| 3 | Astra S1 | examples[0]: the name leaves the ring fusion unspecified; add descriptors and that base epimerizes at C1. | partly accepted | Product is now (±)-cis; note names C1. Didn't add R/S descriptors, which I couldn't check by machine and which aren't needed. | high |
| 4 | Astra U1 | examples[0].notes: a trans-fused fraction for ethylene in CH₂Cl₂ isn't verified. | accepted | Reworded as a general property of cyclohexenone photoadditions ("can give some"). | medium |
| 5 | Astra S2 | examples[1]: say more about the stereochemistry; the product is centrosymmetric and achiral. | accepted | Added the systematic name, the trans Ph/CO₂H relation and "center of symmetry, achiral". | high |
| 6 | Astra S3 | steps: separate absorption from intersystem crossing; the biradical can rotate or fragment. | accepted | Both added briefly. | high |
| 7 | Astra S4 | competes_with[0]: ethylene and cyclohexenone have no E/Z isomers to form. | accepted | Qualified; also added that excess alkene suppresses enone dimerization. | high |
| 8 | Astra S5 | evidence[1]: the two observations probe different things. | accepted | Split into which observation shows what. | high |
| 9 | Astra S6 | Add wavelength, vessel and gas-handling advice. | rejected | Lab procedure, not what the file is for. | high |

## Needs a person

- examples[0]: check the solvent and whether trans-fused product is seen with ethylene itself (it is well documented for cyclohexenone with substituted alkenes).

## Outside this file

None.
