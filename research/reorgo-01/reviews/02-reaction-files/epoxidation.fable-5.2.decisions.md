# Fable 5.2: decisions on the reviews of epoxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/epoxidation.yaml`](../../reactions/v1/epoxidation.yaml), and what it changed
in [`reactions/v2/epoxidation.yaml`](../../reactions/v2/epoxidation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini S5 | evidence[0]: stereospecificity doesn't by itself prove one step | accepted | It rules out a rotating open intermediate. Reworded. Left out Gemini's solvent-effect addition. | high |
| 2 | Astra E2 | regiochemistry: "more electron-rich (more substituted)" is too flat | partly accepted | Added "usually" and "generally", and said why there's no regiochemistry for one alkene. Kept it short. | high |
| 3 | Astra E3, Gemini S3 | stereochemistry: less hindered face isn't a rule; an allylic OH directs syn | accepted | The Henbest effect is standard (Clayden). | high |
| 4 | Astra E4 | competes_with[0]: "prevents" is too strong | accepted | Now "suppresses". | high |
| 5 | Astra E5 | competes_with[1]: "though more slowly" is unconditional | partly accepted | Now "usually more slowly than an electron-rich alkene is epoxidized". | high |
| 6 | Astra S1, Gemini S1 | steps[0]: account for all the electron pairs; "the old C=O becomes the new O–H" is unclear | accepted | Rewrote: the O–O electrons become the new C=O, and the old carbonyl O becomes the O–H. | high |
| 7 | Astra S2 | examples: add descriptors and meso reasoning | partly accepted | Checked: O > ring C (O,C,H) > phenyl (C,C,C) > H, so cis is (2R,3S), meso, and trans is the (2R,3R)/(2S,3S) pair. Added the descriptors to the note only. | high |
| 8 | Astra S3 | examples: add stoichiometry and workup | rejected | Lab detail. The quench went into `safety` (row 13). | high |
| 9 | Astra S4 | fails_when: name the alternative for enones | accepted | H₂O₂/NaOH, by conjugate addition of HOO⁻. | high |
| 10 | Astra S5 | evidence[1]: qualify the rate trend | rejected | The item already says only what the kinetics show. | high |
| 11 | Astra S6 | related: the halohydrin note | accepted | Reworded: halohydrin, then base, is another route. | high |
| 12 | Gemini S2 | related: add next-step links to the epoxide openings, and contrast links to cyclopropanations and sulfide oxidation | partly accepted | Added `epoxide-opening-basic` and `epoxide-opening-acidic` as `next-step`. The others would crowd the list. | medium |
| 13 | Gemini S6 | safety: quench leftover peroxyacid | accepted | Standard practice. | high |
| 14 | Gemini S4 | examples: add a diene to show selectivity; add temperatures | partly accepted | Added (R)-limonene with one equivalent of mCPBA, which gives the ring (1,2-) epoxide as both diastereomers. No temperatures: they don't change the outcome. | medium |

## Needs a person

- The limonene example: check that the cis/trans mixture of limonene 1,2-oxide (about equal amounts, as I recall; I gave no ratio) is how a textbook presents it.

## Outside this file

- Gemini: `sulfide-oxidation` tags the analogous oxygen transfer `[backside-substitution, proton-transfer]`, while this file tags `[concerted-addition]` alone. The vocabulary doesn't say when to co-tag the internal proton transfer.
- Gemini: `simmons-smith-cyclopropanation`, `dichlorocarbene-cyclopropanation` and `sulfide-oxidation` link here without a link back.
- Gemini: `outcome` has no field for selectivity between two alkenes.
