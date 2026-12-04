# Fable 5.2: decisions on the reviews of diazonium-to-phenol

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diazonium-to-phenol.yaml`](../../reactions/v1/diazonium-to-phenol.yaml), and what it changed
in [`reactions/v2/diazonium-to-phenol.yaml`](../../reactions/v2/diazonium-to-phenol.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S2 | examples[0]: "4-methylaniline (as … diazonium hydrogen sulfate)" conflates precursor and intermediate; two stages in one reagent string | accepted | Substrate is now the aniline, the diazonium salt is in the notes, and the stages are separate reagents. | high |
| 2 | Gemini E2, Astra E3 | related: diazotization should be `previous-step`, not `uses` | accepted | The steps start from the diazonium ion, so diazotization makes the starting material. | high |
| 3 | Astra E1 | Another nucleophile lowers the yield; it doesn't make the reaction fail | partly accepted | Reworded fails_when, competes_with and the note. Kept a fails_when entry for a large amount of another nucleophile. | high |
| 4 | Astra E2 | evidence[1]: "all compete with little selectivity" isn't a general result | partly accepted | Moved the solid part (products change, rate doesn't) into evidence[0]; kept low selectivity as a weaker statement. | medium |
| 5 | Gemini S1 | Add safety: dry diazonium salts explode; N₂ evolution | accepted | A real hazard that matters for teaching. Left out phenol toxicity. | high |
| 6 | Gemini S2 | outcome.stereochemistry: give a reason | accepted | The schema asks for one. | high |
| 7 | Gemini S3 | Name the aryloxonium ion and the base in the last step | accepted | steps[2] referred to an ion no step had named. | high |
| 8 | Gemini S4 | Add links to azo-coupling, benzyne-substitution or snar | partly accepted | Added azo-coupling and snar. Benzyne is covered in evidence instead. | medium |
| 9 | Gemini S5 | evidence: ipso only, no cine product, no D uptake from D₂O | partly accepted | Added ipso-only. Left out the D₂O claim, which I can't confirm. | medium |
| 10 | Gemini S6 | fails_when: acid- or heat-labile groups; ortho-NH₂ | partly accepted | Added the first. The benzotriazole case belongs to diazotization. | high |
| 11 | Astra S1 | Add solvent-cage wording; say ionization is rate-determining | partly accepted | Added "rate-determining" and that the π electrons aren't involved. Solvent-cage detail is beyond the course. | medium |
| 12 | Astra S3 | Acid also suppresses azo coupling by keeping the phenol un-ionized | accepted | Correct and useful. | high |
| 13 | Astra S4 | Sharpen the related notes (in-plane orbital; BF₄⁻ supplies fluoride) | accepted | Both are right; the old Balz–Schiemann note implied free fluoride. | high |

## Needs a person

- The free aryl cation is the standard teaching model, but the mechanism of dediazoniation in water is still debated. Decide whether the file should say so.
- evidence[1] (low selectivity among nucleophiles) is from memory of Swain's work; check it.

## Outside this file

- Gemini E2: diazotization links here as `contrast`; it should be `next-step`.
- Gemini S4: sn1 has no link back to this file.
