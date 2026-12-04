# Fable 5.2: decisions on the reviews of horner-wadsworth-emmons

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/horner-wadsworth-emmons.yaml`](../../reactions/v1/horner-wadsworth-emmons.yaml), and what it changed
in [`reactions/v2/horner-wadsworth-emmons.yaml`](../../reactions/v2/horner-wadsworth-emmons.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: "the E-selective partner of the Wittig reaction" implies the Wittig isn't E-selective, but stabilized ylides are. | accepted | The matching Wittig reagent (Ph₃P=CHCO₂Et) is also E-selective. Reworded the summary and the Wittig link's note. | high |
| 2 | Astra E2 | outcome.regiochemistry: names only one end of the new C=C. | accepted | Now says which two carbons are joined. | high |
| 3 | Astra E3 | outcome.stereochemistry and steps[1]: reversibility is stated as established and general; cyclohexanone gives no diastereomeric adducts. | partly accepted | Kept the reversible-addition explanation, which is the textbook one (Clayden), but labeled it "the usual explanation" and limited the diastereomers to aldehydes. | medium |
| 4 | Astra E4 | evidence[0]: the Still–Gennari result doesn't prove that ordinary adducts equilibrate. | partly accepted | Kept it as the evidence, added the conditions (KHMDS, 18-crown-6), and said it "fits the picture" and doesn't prove the rates. | high |
| 5 | Astra E5 | fails_when[1]: an acidic O–H isn't "attacked"; it's deprotonated, and it's not an absolute failure. | accepted | Reworded as proton transfer, with the remedy. | high |
| 6 | Astra S1 | Products: say that the cyclohexylidene product has no E/Z isomers. | accepted | Checked both names. Ethyl cinnamate: CO₂Et over H at C2 and Ph over H at C3, on opposite sides, so E. The cyclohexylidene carbon has two identical ring branches. Added a note and qualified `competes_with`. | high |
| 7 | Astra S2 | steps[2–3]: the oxaphosphetane has pentacoordinate P; say which bonds break. | accepted | Added to the text in plain words. Kept the primitives. | high |
| 8 | Astra S3 | examples: give the order of addition and the quench. | partly accepted | Added "then the carbonyl compound" and a note. Left out the quench procedure. | high |
| 9 | Astra S4 | summary and fails_when[0]: scope of the ketone claim; unstabilized phosphonates are also hard to deprotonate. | accepted | Added both, and a line on hindered ketones. | medium |

## Needs a person

- Whether the course wants reversible addition taught as the cause of E selectivity, or the more careful "relative rates" account that Astra prefers. I kept the textbook explanation, hedged.

## Outside this file

- The first `provenance.changes` entry still calls this "the E-selective partner of the Wittig reaction"; I left it because existing entries must be kept.
