# Fable 5.2: decisions on the reviews of wolff-kishner-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/wolff-kishner-reduction.yaml`](../../reactions/v1/wolff-kishner-reduction.yaml), and what it changed
in [`reactions/v2/wolff-kishner-reduction.yaml`](../../reactions/v2/wolff-kishner-reduction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | "C=O becomes CH₂" is wrong for aldehydes, which give CH₃. | accepted | Summary, outcome and last step reworded. | high |
| 2 | Astra E2 | summary: "moves the N–H protons to carbon, and N₂ is lost" has the order wrong. | accepted | The second C–H forms after N₂ is lost. Summary now follows the steps. | high |
| 3 | Astra E3 | also_known_as: Huang-Minlon is a modification, not a synonym. | accepted | Removed from `also_known_as` and described in the example's notes. | high |
| 4 | Astra E4 | area should be a carbonyl reduction, not aromatic-substitution. | not changed | Agree on the chemistry, but `area` is a curriculum decision; see Outside this file. | high |
| 5 | Astra E5, U1 | evidence[0]: "two deuteriums" from "a deuterated solvent" isn't a verified result. | accepted | Now says deuterium appears on the former carbonyl carbon when the exchangeable hydrogens of the medium are deuterium. No count claimed. | medium |
| 6 | Astra E6 | related friedel-crafts-acylation should be previous-step. | accepted | It makes the ketone, as the note says. | high |
| 7 | Astra S1 | steps[0]: say how OH becomes a leaving group; use tetrahedral-collapse. | partly accepted | Text now mentions the proton transfers. Kept `heterolysis`: water leaves to give a cation, and no C=O is reformed. | medium |
| 8 | Astra S2 | "This is the slow step" should be scoped; steps 4–5 may be drawn together; glycolate may be the base. | partly accepted | Now "usually taken to be the slow step". Left the steps and hydroxide as they are, which is the textbook drawing. | medium |
| 9 | Astra S3 | Use excess hydrazine against azine formation. | accepted | Added to reagents and competes_with. | high |
| 10 | Astra S4 | The rearrangement comparison is specific to this case. | accepted | Notes and the related note now speak of primary halides. See row 14. | high |
| 11 | Astra S5 | Only an enolizable α-stereocenter epimerizes; Clemmensen needs acid-stable substrates. | accepted | Both added in a few words. | high |
| 12 | Astra S6 | evidence[1]: N₂ alone doesn't identify the intermediate. | accepted | Reworded to "can be an intermediate". | high |
| 13 | Astra S7 | safety: the distillate contains hydrazine. | accepted | Added. Didn't add the IARC class. | high |
| 14 | Fable | (my own find) examples[0].notes said alkylation with 1-chloropropane gives "mainly isopropylbenzene". The ratio depends on temperature, and propylbenzene can be the larger part. | fixed | Now "a mixture with much isopropylbenzene". | medium |

## Needs a person

- evidence[0]: find a cited deuterium-labeling experiment, or drop the line.
- examples[0].notes: check the propylbenzene to isopropylbenzene ratio from 1-chloropropane and AlCl₃ against the course text.

## Outside this file

- Astra E4: `area: aromatic-substitution` and week S1-W14 file this carbonyl reduction with the Friedel–Crafts sequence. `carbonyl-addition` would describe the reaction itself.
