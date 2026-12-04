# Fable 5.2: decisions on the reviews of dipolar-3-2-cycloaddition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/dipolar-3-2-cycloaddition.yaml`](../../reactions/v1/dipolar-3-2-cycloaddition.yaml), and what it changed
in [`reactions/v2/dipolar-3-2-cycloaddition.yaml`](../../reactions/v2/dipolar-3-2-cycloaddition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | fails_when[0]: implies copper helps alkenes and that all dipoles need activation. | accepted | CuAAC needs a terminal alkyne and an azide; ozone and nitrile oxides add to plain alkenes. Rewritten. | high |
| 2 | Gemini E2, Astra S1 | examples[0] is CuAAC, which doesn't follow the concerted step. | accepted | The concerted diazomethane example is now first; CuAAC is second and marked stepwise. | high |
| 3 | Gemini E3 | examples[1]: diazomethane listed in both substrate and reagents. | accepted | Substrate is now the alkene alone. | high |
| 4 | Gemini U1 | The maleate 1-pyrazoline may tautomerize to the 2-pyrazoline and lose its C3 stereocenter. | accepted | A real problem for a stereospecificity example. Replaced maleate with methyl tiglate, where C3 is quaternary and can't tautomerize. This is the Huisgen test case as I remember it; a web search did not confirm the citation (see below). | medium |
| 5 | Astra E2 | outcome.regiochemistry: the 1,4/1,5 mixture applies to terminal alkynes only. | accepted | Reworded. | high |
| 6 | Gemini S1 | outcome.regiochemistry: add the general rule for concerted cases. | partly accepted | Added that it depends on orbital coefficients and sterics, and the diazomethane/unsaturated ester case. Left out the nitrile oxide case to keep it short. | high |
| 7 | Astra E3 | competes_with[0]: N₂ loss follows the cycloaddition; it isn't a competitor. | accepted | Moved to the example's notes; `competes_with` removed, as nothing else was in it. | high |
| 8 | Gemini S4 | competes_with: add heat/light for N₂ loss, aziridines from triazolines, and pyrazoline tautomerization. | partly accepted | "On heating or irradiation" added. Tautomerization is handled by changing the example. Aziridines left out. | medium |
| 9 | Astra E4 | evidence[0]: stereoretention alone doesn't prove one step. | accepted | Softened to "fits ... but does not prove it alone". | high |
| 10 | Gemini S3 | evidence: add Huisgen's kinetics, ΔS‡ and small solvent effect. | accepted | Standard evidence against a zwitterion. No numbers. | high |
| 11 | Astra E5 | related diels-alder should be contrast, not variant. | accepted | A [4+2] is a different reaction; the vocabulary's `variant` means the same reaction. | medium |
| 12 | Gemini S2 | examples: add 0 °C for the diazomethane addition. | rejected | Not sure of the conditions for the new example. | medium |
| 13 | Gemini S5 | Add a contrast link to photochemical-2-2-cycloaddition. | accepted | Addresses the atom-count versus electron-count confusion. | high |
| 14 | Astra S1 | steps[0]: bonds form in one step but possibly asynchronously. | accepted | Added. | high |
| 15 | Astra S2 | CuAAC notes: ascorbate makes Cu(I); room temperature. | accepted | Correct and useful. Left out the copper triazolide detail. | high |
| 16 | Astra S3 | Add (3R,4S)/(3S,4R) descriptors for the maleate adduct. | rejected | Moot: the example changed. | high |
| 17 | Astra S4 | outcome.stereochemistry: cis stays cis; relative configuration only. | accepted | Added two short sentences. | high |
| 18 | Fable | (my own find) worked out the new example. Diazomethane's carbon bonds to the β-carbon, so the ester and one methyl are on C3 and the other methyl on C4. Methyl tiglate is (E) with its two methyls cis, so they are cis in the product. | fixed | Product named with the relative configuration in words, not R/S descriptors. | medium |

## Needs a person

- The new main example (diazomethane with methyl tiglate, and methyl angelate for the other diastereomer) is from my memory of Huisgen's stereospecificity study (Bihlmaier, Geittner, Huisgen and Reissig, Heterocycles 1978). A web search found neither the paper nor the conditions. Please check it against Carey and Sundberg or the original, and add rel-descriptors to the product name if wanted.

## Outside this file

- Gemini S5: `syn-dihydroxylation` has no link back to this file.
- Gemini (schema fit): CuAAC might deserve its own file, since it is not pericyclic. `reagents` can't be empty for an uncatalyzed two-partner reaction. `outcome` has no chemoselectivity slot.
