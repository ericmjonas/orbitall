# Fable 5.2: decisions on the reviews of pinacol-rearrangement

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/pinacol-rearrangement.yaml`](../../reactions/v1/pinacol-rearrangement.yaml), and what it changed
in [`reactions/v2/pinacol-rearrangement.yaml`](../../reactions/v2/pinacol-rearrangement.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, regiochemistry, steps: water loss and migration can be concerted; protonation isn't selective | partly accepted | Kept the stepwise mechanism, which is right for pinacol and is what the course teaches. Added the concerted possibility to the regiochemistry, and made steps[0] say protonation is reversible. Didn't add a merged step. | high |
| 2 | Astra E2 | fails_when[0]: a poor carbocation doesn't rule out rearrangement | partly accepted | Kept the entry and added "these rearrange only under forcing conditions". | medium |
| 3 | Astra E3 | competes_with[0]: one E1 step can't give a diene | accepted | Correct. The cation still has an OH, so losing H⁺ gives 2,3-dimethylbut-3-en-2-ol; the diene needs a second dehydration. | high |
| 4 | Astra E4 | evidence[0]: states an inference as an observation | accepted | Reworded: the products show which group moved, and usually fit the more stable cation. | high |
| 5 | Astra E5 | related: carbocation-1-2-shift should be `uses` | accepted | The shift is a step of this mechanism. | medium |
| 6 | Astra S1 | stereochemistry: name the migrating atom; antiperiplanar alignment | rejected | The v1 sentence already says both, more simply. | medium |
| 7 | Astra S2 | example 2: say why methyl, not phenyl, migrates | accepted | Added: both groups on the carbinol carbon are methyls; a phenyl shift needs the other OH to leave. | high |
| 8 | Astra S3 | example 1: acid is catalytic; pinacolone can be distilled out | rejected | steps[3] already says the acid is regenerated. Distillation is lab detail. | high |
| 9 | Astra U1 | evidence[1]: the crossover experiment isn't identifiable | accepted | I couldn't identify one either. Replaced it with the ¹⁸O exchange result: Reusch's Virtual Textbook (LibreTexts, 30.2 Pinacol Rearrangement) says the cation returns to pinacol in labeled water and that reversible water loss is "confirmed by isotopic oxygen exchange"; the original work is Bunton, Hadwick, Llewellyn and Pocker, J. Chem. Soc. 1958, 403 (title only seen). | medium |
| 10 | Astra U2, Fable | examples[1]: product unverified in "water or acetic acid" | fixed | The same LibreTexts page gives the methyl-shift product for this diol with cold sulfuric acid, and a phenyl shift with a Lewis acid in acetic anhydride. Changed the conditions to cold concentrated H₂SO₄, marked the product "(major)", and noted that conditions change the outcome. | medium |
| 11 | Fable | (my own check) names and stereochemistry | no change | Ph₂C(OH)–C(OH)Me₂, loss of the benzhydryl OH and a methyl shift give Ph₂C(Me)–COMe, 3,3-diphenylbutan-2-one. The phenyl-shift product would be PhCO–C(Me)₂Ph, 2-methyl-1,2-diphenylpropan-1-one. No stereocenters in any example. | high |

## Needs a person

- Row 10: check example 2 against a primary source or March's Advanced Organic Chemistry, which (from memory) reports methyl migration in cold concentrated H₂SO₄ and phenyl migration in acetic acid with a trace of H₂SO₄. The web source I found says acetic anhydride with a Lewis acid for the phenyl shift, so the file says "acetic acid or acetic anhydride". If this is too uncertain, a simpler second example would be safer.
- Row 9: the crossover claim is gone, so the file no longer has evidence that the shift is intramolecular. Add it back if you have a source.
- Row 2: ethane-1,2-diol does give acetaldehyde with hot acid, so "fails" is relative. Check the wording.

## Outside this file

- The v1 provenance says the file states "a free carbocation isn't always needed", but v1 didn't say so anywhere. v2 now does, in the regiochemistry.
