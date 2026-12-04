# Fable 5.2: decisions on the reviews of electrocyclic-photochemical

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/electrocyclic-photochemical.yaml`](../../reactions/v1/electrocyclic-photochemical.yaml), and what it changed
in [`reactions/v2/electrocyclic-photochemical.yaml`](../../reactions/v2/electrocyclic-photochemical.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | examples[1].notes: "the cyclobutene does not absorb" is unqualified and is not why closure happens | partly accepted | Selective absorption explains why the less stable cyclobutene builds up; that was the note's point. Reworded with "at the wavelength used" and "hardly". | high |
| 2 | Astra E2 | steps[0].via: an "excited-state transition state" isn't established | accepted | Photochemical pericyclic reactions return to the ground state through a conical intersection, not over an ordinary barrier. Removed `via` (it is optional) and added a sentence that the orbital picture predicts only the sense of rotation. Gemini thought the simplification acceptable; removing is safer. | medium |
| 3 | Astra E3 | fails_when[0]: product absorption limits build-up, it isn't failure | accepted | Reworded: "it then reopens or reacts further, and doesn't build up". | high |
| 4 | Astra S1 | name previtamin D₃; say openings follow the same rules; the LUMO picture is a mnemonic | accepted | All correct. 7-Dehydrocholesterol opens to previtamin D₃, which becomes vitamin D₃ by a thermal [1,7]-H shift. | high |
| 5 | Astra S2 | add the outward-methyl reasoning and R/S labels | partly accepted | Added the outward-methyl sentence to example 1 and "meso" for the thermal cis product. No R/S labels. | high |
| 6 | Astra S3, Gemini S1 | evidence[0]: "the same substrate" is ambiguous, and doesn't apply to the 4π example | accepted | Now names the octatriene. Didn't add Gemini's claim about the (2E,4Z)-hexadiene giving the trans-cyclobutene: I'm not sure that experiment is clean. | high |
| 7 | Astra S4 | say the solvent and vessel must transmit the light | rejected | Lab detail, not needed here. | medium |
| 8 | Gemini S2 | steps[0]: cover ring opening | accepted | Added. | high |
| 9 | Gemini S3 | fails_when: unreachable geometry; triplet sensitizers | accepted | Both correct and useful. Kept short. | medium |
| 10 | Gemini S4 | competes_with[0]: E/Z isomerization erodes stereospecificity | accepted | Correct. | high |
| 11 | Fable | (my own check) stereodescriptors in both examples | no change | (2E,4Z,6E)-triene, conrotatory: trans-5,6-dimethyl, chiral, so (±). Thermal disrotatory: cis, meso. (2E,4E)-diene, disrotatory: cis-3,4-dimethylcyclobutene, meso. ψ3 and ψ4 are the right orbitals. All correct in v1. | high |

## Needs a person

- Row 2: decide whether you want a `via` here. If the course teaches an "excited-state transition state", it could go back in, but it isn't accurate.
- Example 2: the photochemical closure of (2E,4E)-hexa-2,4-diene to cis-3,4-dimethylcyclobutene is the standard textbook illustration, but in practice it is inefficient and E/Z isomerization dominates. Consider whether to say so more strongly.

## Outside this file

- Gemini fit: the vocabulary has no primitive for light absorption and no `via` kind for an excited state or conical intersection. The same gap affects `photochemical-2-2-cycloaddition`.
- Gemini fit: the compiled pages show only `examples[0]`, so the 4π example is hidden there. The thermal reactions have separate 4π and 6π files.
