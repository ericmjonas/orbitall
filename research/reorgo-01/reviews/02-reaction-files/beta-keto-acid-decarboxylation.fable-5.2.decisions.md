# Fable 5.2: decisions on the reviews of beta-keto-acid-decarboxylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/beta-keto-acid-decarboxylation.yaml`](../../reactions/v1/beta-keto-acid-decarboxylation.yaml), and what it changed
in [`reactions/v2/beta-keto-acid-decarboxylation.yaml`](../../reactions/v2/beta-keto-acid-decarboxylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E2 | steps[0] describes a proton transfer but doesn't tag it. | accepted | Added `proton-transfer`. | high |
| 2 | Astra E2, Gemini S1 | Saponification and acidification aren't part of the decarboxylation of a free acid; relabel ester-saponification as previous-step. | partly accepted | Kept the two steps, since examples[0] and both ester syntheses start from the ester, but marked steps[0] "only when starting from the ester". Kept `uses`, with a note, because the steps still include it. | medium |
| 3 | Gemini E2 | steps[3].via names the enol, which that step consumes. | accepted | Changed it to "protonated carbonyl". The enol is named in the text of steps[2], whose one `via` slot holds the transition state. | high |
| 4 | Gemini E3, Astra E1 | outcome.stereochemistry: "the more stable epimer, in a ring" is wrong; a ring isn't the criterion. | accepted | Epimers need a second stereocenter, ring or not. Rewrote: racemate if it's the only stereocenter, diastereomers otherwise, and a ketone can equilibrate afterwards. | high |
| 5 | Astra E3, Gemini S1 | Steps describe only the β-keto acid; a malonic acid gives an enol with two OH groups on one carbon, and needs no acidic solvent. | accepted | Widened steps[1] to steps[4] to cover both. | high |
| 6 | Astra E4 | evidence[0]: ketopinic acid supports the enol-forming path but doesn't prove a required intermediate. | accepted | Softened to "supports". Ketopinic acid is the right compound: its COOH is on the bridgehead next to the ketone. | high |
| 7 | Astra S1 | Add CIP priorities and achirality notes to the examples. | rejected | Correct but not needed. I checked that (±) is right for the substrate and that both products are achiral. | high |
| 8 | Astra S2 | examples[0].reagents: spell out the amounts of base and acid. | rejected | Lab detail. | high |
| 9 | Astra S3 | evidence[1]: name acetoacetic acid; not a universal ordering. | accepted | Named the acid. Left out "the carboxylate can still decarboxylate" as a distraction. | medium |
| 10 | Astra S4 | Scope the summary and fails_when to "the usual cyclic pathway". | rejected | fails_when[0] already says "this way". | medium |
| 11 | Astra S5 | Add a note that the hydrolyzed intermediate is what decarboxylates. | rejected | Already clear from the steps. | high |
| 12 | Gemini S2 | steps[2]: account for all three electron pairs; summary: malonic acids need stronger heat. | accepted | Added where the O–H pair goes, and fixed the summary so it agrees with examples[1]. | high |
| 13 | Gemini S3 | competes_with: retro-Claisen ("acid cleavage") with concentrated hydroxide. | accepted | A standard caveat of the acetoacetic ester synthesis. | high |
| 14 | Gemini S4 | evidence: halogen trapping of the enol (Pedersen) and solvent insensitivity (Westheimer and Jones). | accepted | Both are classic results I recognize. Stated them without names or the specific substrate. | medium |
| 15 | Gemini S5 | related: add acid-catalyzed-ester-hydrolysis, claisen-condensation, dieckmann-condensation; add revisited S2-W12. | partly accepted | Added the two condensations as `previous-step`. Left out the acid hydrolysis link, which is a weaker fit. `weeks` is not mine to change. | medium |
| 16 | Gemini S6 | safety: CO₂ pressure. | accepted | One short line. | high |

## Needs a person

- evidence[2] and evidence[3] (halogen trapping; small solvent effect) are from memory of Pedersen's and Westheimer and Jones's work on 2,2-dimethyl-3-oxobutanoic acid. Check them against a physical organic text before marking the file checked.

## Outside this file

- `weeks`: Gemini suggests `revisited: [S2-W12]`, where the Claisen and Dieckmann condensations feed this reaction.
- `ester-saponification.yaml` has no link back to this file (Gemini).
- Schema: one `via` per step can't hold both the cyclic transition state and the enol it leads to (Gemini). acetoacetic-ester-synthesis and malonic-ester-synthesis chose the enol; this file chose the transition state.
