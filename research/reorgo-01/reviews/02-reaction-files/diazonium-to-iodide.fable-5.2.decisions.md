# Fable 5.2: decisions on the reviews of diazonium-to-iodide

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diazonium-to-iodide.yaml`](../../reactions/v1/diazonium-to-iodide.yaml), and what it changed
in [`reactions/v2/diazonium-to-iodide.yaml`](../../reactions/v2/diazonium-to-iodide.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E3 | related: diazotization is previous-step, not uses | accepted | The file's steps start from the diazonium ion, so diazotization makes its starting material. | high |
| 2 | Astra E1 | fails_when[0], evidence[0]: "don't react without copper" and the Cu comparison are too absolute | accepted | Now "give little aryl halide", and the comparison "fits" electron transfer without proving it. | high |
| 3 | Astra E2 | steps: the radical sequence, and I₂/I₃⁻ as iodine donor, are presented as settled | partly accepted | Kept the radical path (already flagged in provenance) but the summary now says the last step is less certain, and the step mentions direct combination with an iodine atom. Did not restructure into alternative steps. | medium |
| 4 | Gemini S1 | steps[2]: say where I₂/I₃⁻ comes from and close the chain | partly accepted | Added that I₂ forms from iodine atoms and gives I₃⁻ with iodide. Left out the I₂⁻· chain steps, which are beyond the course. | medium |
| 5 | Gemini S2, Astra S1 | examples[0]: split the reagents, add temperature, workup, and a note that the salt is not isolated | partly accepted | Added the temperature and the not-isolated note, and reworded the substrate. Kept one reagent string, as the model file does, and left out the thiosulfate wash. | high |
| 6 | Gemini S3 | safety: dry diazonium salts explode; N₂ foaming | accepted | The main hazards of this experiment. | high |
| 7 | Gemini S4(a) | evidence: radical-clock ring closure of 2-(allyloxy)benzenediazonium with iodide | accepted | Beckwith and Meijs. A web search confirmed J. Chem. Soc., Chem. Commun. 1981, 136: these salts give dihydrobenzofurans with NaI in acetone (pubs.rsc.org abstract). The search did not show the product's substituent; see Needs a person. | medium |
| 8 | Gemini S4(b) | evidence[0]: "lower oxidation potential" is ambiguous | accepted | Replaced by "much easier to oxidize" here and in the summary. | high |
| 9 | Gemini S5 | outcome.stereochemistry: give the reason | accepted | The schema asks for a short reason. | high |
| 10 | Gemini S6 | fails_when: primary alkylamines | rejected | That belongs in `diazotization`; this file starts from the arenediazonium salt. | high |
| 11 | Gemini S7 | related: add diazonium-to-phenol, suzuki-coupling, diazonium-deamination; revisited S2-W14 | partly accepted | Added the first two. Deamination is a weaker link. The week is a curriculum decision. | high |
| 12 | Astra S2 | competes_with[0]: name 4-bromophenol; warming after KI is normal | accepted | Added the phenol's name; the warming is in the new temperature field. | high |
| 13 | Astra S3 | outcome/notes: spell out that C–Br is retained | rejected | Already clear from the names. | high |
| 14 | Astra U1 | can't verify I₃⁻ as the atom donor | partly accepted | Covered by row 3: the step is now hedged. | medium |

## Needs a person

- Row 7: the evidence line says the product is a 3-(iodomethyl)-2,3-dihydrobenzofuran. I recall this from Beckwith and Meijs (also J. Org. Chem. 1987, 52, 1922) but the search only confirmed that dihydrobenzofurans form with NaI in acetone. Check the paper.
- Row 3: how much of the aryl iodide forms by atom transfer from I₂/I₃⁻ and how much by radical combination is not settled in what I know.

## Outside this file

- Gemini E1: `diazotization` should link here as `next-step`.
- Gemini S7: `balz-schiemann-reaction` has no link back; `weeks.revisited: [S2-W14]` was suggested.
- Gemini (schema section): `steps` has no way to mark a radical chain's initiation and propagation.
