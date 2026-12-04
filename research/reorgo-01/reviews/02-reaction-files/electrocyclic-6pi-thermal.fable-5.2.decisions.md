# Fable 5.2: decisions on the reviews of electrocyclic-6pi-thermal

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/electrocyclic-6pi-thermal.yaml`](../../reactions/v1/electrocyclic-6pi-thermal.yaml), and what it changed
in [`reactions/v2/electrocyclic-6pi-thermal.yaml`](../../reactions/v2/electrocyclic-6pi-thermal.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini S1 | Add a contrast link to sigmatropic-1-5-hydrogen-shift. | accepted | Another six-electron thermal reaction; the file exists. | high |
| 2 | Gemini S2 | steps: start from s-cis,s-cis and say where the bonds go; fails_when: a locked s-trans bond. | accepted | Applying disrotation to an s-trans drawing is a common mistake. | high |
| 3 | Gemini S3, Astra S1 | outcome: (Z,Z,Z) also gives cis; the central bond needs the ends on the same side, which E/Z only tracks in simple cases. | accepted | Disrotation of Z,Z,Z gives cis; it is slow because both groups point inward. | high |
| 4 | Gemini S4 | competes_with: add hydrogen shifts; note when reverse opening wins. | partly accepted | Added hydrogen shifts in general terms and "ring strain can shift the balance". Left out the named valence tautomers. | medium |
| 5 | Astra S3 | competes_with[0]: frame stability as an equilibrium for a given pair. | accepted | Merged with row 4. | high |
| 6 | Gemini S5 | examples[1]: add about 180 °C and say why it is slower; add safety. | partly accepted | Added the reason (inward methyl) without a temperature I can't confirm. Safety on air and pressure is generic; left out. | medium |
| 7 | Gemini S6 | evidence: first-order kinetics, ΔS‡, and opposite stereochemistry under light. | partly accepted | Added the photochemical result (OpenStax 30.2 confirms (2E,4Z,6E) gives trans under UV) and first-order kinetics. Left out ΔS‡ and inhibitor claims. | high |
| 8 | Astra S2 | Add R/S descriptors: cis is meso (5R,6S); trans is (5R,6R)/(5S,6S). | accepted | Follows from symmetry: the cis isomer has a mirror plane, the trans a C₂ axis only. | high |
| 9 | Astra S4 | Say the solvent must boil above the reaction temperature. | rejected | Lab advice, not chemistry of the reaction. | high |
| 10 | Astra U1 | examples[0]: "about 150 °C" can't be verified. | not settled | I remember about 130 °C from the original work, but a web search (OpenStax, LibreTexts) gave only "heated". Kept v1's figure; see below. | low |
| 11 | Fable | (my own check) cis from (E,Z,E) and trans from (E,Z,Z); meso and (±). | no change | Worked through disrotation; all correct. | high |

## Needs a person

- examples[0].temperature: "about 150 °C". The literature value I remember is about 130 °C (Marvell; Vogel). Check and correct.

## Outside this file

- Gemini (schema fit): "heat" has to be listed as a reagent, and a solvent must be given even for a neat or gas-phase reaction.
