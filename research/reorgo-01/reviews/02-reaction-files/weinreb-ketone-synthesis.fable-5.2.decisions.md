# Fable 5.2: decisions on the reviews of weinreb-ketone-synthesis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/weinreb-ketone-synthesis.yaml`](../../reactions/v1/weinreb-ketone-synthesis.yaml), and what it changed
in [`reactions/v2/weinreb-ketone-synthesis.yaml`](../../reactions/v2/weinreb-ketone-synthesis.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[2]: nitrogen must be protonated before the amine can leave | accepted | Without it the leaving group would be an amide anion. Added the protonation and the final loss of the O–H proton, and a second `proton-transfer` primitive. | high |
| 2 | Astra E2 | summary: "only in the acidic workup" and "no tertiary alcohol" are too absolute | partly accepted | Changed to "aqueous acid workup" and "little or no", to agree with the evidence field. Kept "only in the workup", which is the point of the reaction. | high |
| 3 | Astra E3 | fails_when[0]: "attacks the N-methoxy group" misdescribes the side reaction | accepted | The known path is removal of an O-methyl proton with N–O cleavage, giving formaldehyde and the N-methylamide. Separated it from α-deprotonation. | medium |
| 4 | Astra E4 | related: acid-chloride-aminolysis is `previous-step`, not `uses` | accepted | This reaction starts from the amide. | high |
| 5 | Astra S1 | outcome.stereochemistry: say why the α-stereocenter is only "usually" kept | accepted | Added the condition, and that no stereocenter forms at the carbonyl carbon. | high |
| 6 | Astra S2 | steps[0]: lithium chelates in the same way | accepted | One sentence. | high |
| 7 | Astra S3 | examples[0]: add dry conditions and the base needed to make the amide | rejected | Lab detail; the note already names pyridine. | high |
| 8 | Astra S4 | summary: "the same way" blurs reduction and C–C bond formation | accepted | Now says hydride adds and the chelated adduct gives the aldehyde on workup. | high |
| 9 | Astra S5 | evidence[0]: the result doesn't prove that no ketone is present | accepted | Now "no significant amount of ketone is present while the reagent is still there". | high |
| 10 | Astra U1 | competes_with[0]: warming as the cause isn't verified for this substrate | partly accepted | Reworded as a risk ("can happen if the mixture is warmed"), which is the general textbook statement. | medium |

## Needs a person

- Row 3: check the O-methyl deprotonation path (formaldehyde and N-methylamide by-products) against a source; I recall it from Graham and Scholz, Tetrahedron Lett. 1990, but didn't look it up.

## Outside this file

None.
