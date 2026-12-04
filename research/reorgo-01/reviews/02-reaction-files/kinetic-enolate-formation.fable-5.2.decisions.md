# Fable 5.2: decisions on the reviews of kinetic-enolate-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/kinetic-enolate-formation.yaml`](../../reactions/v1/kinetic-enolate-formation.yaml), and what it changed
in [`reactions/v2/kinetic-enolate-formation.yaml`](../../reactions/v2/kinetic-enolate-formation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, outcome.regiochemistry: complete deprotonation isn't the same as forming one enolate; kinetic doesn't mean less substituted by definition. | accepted | v2 says essentially all the ketone is deprotonated, mainly to the less substituted enolate, and that kinetic means formed faster. | high |
| 2 | Astra E2 | summary: "reacts with an electrophile at that side" doesn't describe the Me₃SiCl example. | accepted | Me₃SiCl bonds to oxygen. Reworded. | high |
| 3 | Astra E3 | outcome.stereochemistry: (E) with LDA in THF isn't general for acyclic ketones. | partly accepted | Limited to simple ethyl ketones such as pentan-3-one and said the ratio depends on ketone, base and solvent. Dropped the priority parenthesis: in a ketone enolate O outranks C by the ordinary CIP rules. | medium |
| 4 | Astra E4 | steps[0]: don't compare the pKa values quantitatively; the pKa gap doesn't by itself prevent equilibration. | partly accepted | Kept the two textbook pKa values, marked "about". v2 says the gap makes deprotonation complete, and that the order of addition is what prevents exchange. | high |
| 5 | Astra E5 | competes_with[0]: exchange needs neutral ketone; warming alone doesn't supply it. | accepted | Reworded. | high |
| 6 | Astra E6 | fails_when[1]: aldehydes are a risk, not a categorical failure. | partly accepted | Now "generally not made cleanly this way", with the reason. It remains the standard teaching. | medium |
| 7 | Astra S1 | examples[0]: explain the renumbering and that the stereocenter is retained. | accepted | Short note added. Checked the name and (±): right. | high |
| 8 | Astra S2 | steps[0].via: the Ireland model is a model. | partly accepted | Text now says "usually drawn as" and lists the six atoms. The via name stays. | medium |
| 9 | Astra S3 | examples[0]: add procedure detail and a silylation step tagged ligand-exchange. | rejected | Silylation isn't part of enolate formation, and the procedure detail doesn't belong in a reaction file. | medium |
| 10 | Astra S4, Astra U1 | evidence[0]: Me₃SiCl and D₂O give different readouts; the D₂O comparison isn't documented for this substrate. | accepted | Split into two lines. Only the silyl trapping carries the kinetic-versus-equilibrating comparison. | high |
| 11 | Astra S5 | related notes: scope them. | partly accepted | Changed the thermodynamic note to "the more stable enolate, usually the more substituted one". The tautomerization note was fine. | medium |

## Needs a person

- `outcome.stereochemistry`: confirm that pentan-3-one with LDA in THF gives mainly the (E)-enolate and that HMPA shifts it to (Z). I believe the selectivity is modest (roughly 3:1) but didn't look it up.

## Outside this file

None.
