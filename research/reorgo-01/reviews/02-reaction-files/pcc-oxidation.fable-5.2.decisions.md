# Fable 5.2: decisions on the reviews of pcc-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/pcc-oxidation.yaml`](../../reactions/v1/pcc-oxidation.yaml), and what it changed
in [`reactions/v2/pcc-oxidation.yaml`](../../reactions/v2/pcc-oxidation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry, fails_when[1]: tertiary alcohols aren't simply inert; tertiary allylic ones rearrange to enones. | partly accepted | True (Babler–Dauben oxidation). Added as a brief aside; the plain rule stays first. | high |
| 2 | Astra E2 | steps[0]: "losing chloride or water" mixes PCC with chromic acid. | accepted | With chlorochromate in dry CH₂Cl₂ the group lost is chloride. Also changed "adds to a Cr=O bond" to "attacks the Cr(VI) atom". | high |
| 3 | Astra S1 | summary, competes_with: "can't form a hydrate" is an idealization; it's the oxidant, not the water, that oxidizes. | accepted | Reworded both. | high |
| 4 | Astra S2, Astra U1 | steps[1]: make the electron flow explicit; the base's identity isn't established; Cr(IV) isn't the final product. | accepted | Now "a base (such as pyridine or chloride)", with the electron flow and a note on Cr(IV). | high |
| 5 | Astra S3 | outcome.stereochemistry: say the carbinol stereocenter is lost. | accepted | Clearer than "Not applicable". Left out the remark on descriptors changing. | high |
| 6 | Astra S4 | examples[0]: add stoichiometry, temperature and workup. | partly accepted | Added about 1.5 equiv, room temperature and filtration. Left out the rest of the workup. | medium |
| 7 | Astra S5 | fails_when[0]: acid sensitivity is a risk, not automatic failure. | accepted | Reworded. | high |
| 8 | Astra S6 | evidence: say what each observation shows. | partly accepted | Added that the isotope effect was measured for aqueous chromic acid. The second line was already scoped. | high |

## Needs a person

None.

## Outside this file

None.
