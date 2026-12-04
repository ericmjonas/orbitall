# Fable 5.2: decisions on the reviews of azo-coupling

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/azo-coupling.yaml`](../../reactions/v1/azo-coupling.yaml), and what it changed
in [`reactions/v2/azo-coupling.yaml`](../../reactions/v2/azo-coupling.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1 | steps[1].via: the phenoxide adduct is neutral, not an arenium ion | accepted | An anion plus a cation gives a neutral cyclohexadienone. Renamed, and said so in the step. | high |
| 2 | Astra E2, Gemini S5 | evidence[1]: isotope effects and base catalysis do occur in azo coupling | partly accepted | v1's "usually" was right, so kept it. Added Zollinger's hindered-coupler result. Rejected Astra's fully conditional rewrite, which tells a student nothing. | medium |
| 3 | Astra E3 | evidence[0]: separate reactive species from total concentrations | accepted | Reworded: proportional to phenoxide and diazonium ion; pH dependence at fixed total concentrations. | high |
| 4 | Astra E4 | outcome.stereochemistry: (E) isn't a stereospecific outcome | partly accepted | Changed "forms as (E)" to "is isolated as the (E) isomer". The rest is pedantic. | high |
| 5 | Astra E5 | outcome.regiochemistry: para preference stated as unconditional | partly accepted | Added "usually". Didn't add the caveat about blocked para. | high |
| 6 | Astra E6, Gemini S3 | fails_when[0]: anisole couples with very electrophilic diazonium ions | accepted | Qualified with "ordinary arenediazonium ions" and the 2,4-dinitro example. | medium |
| 7 | Astra E7, Gemini S3 | fails_when[1], competes_with[0], examples[1].notes: no sharp pH cutoff; "lost" is wrong; add strong acid for amines | accepted | Dropped "above about pH 12", said "suppresses", and said the ion is converted to diazotate. | high |
| 8 | Astra E8, Gemini S4 | examples[1].reagents: sodium acetate alone isn't acidic | accepted | Now an acetic acid and sodium acetate buffer. Didn't add a pH range I'm not sure of. | high |
| 9 | Astra E9, Gemini E2 | related: diazotization is `previous-step`, not `uses` | accepted | The coupling starts from the diazonium ion. | high |
| 10 | Gemini E3, Astra S3 | examples[0].reagents: the acid workup of step 4 is missing | accepted | Added "then dilute HCl on workup" and a note. Left out Gemini's pKa of 8.2. | high |
| 11 | Gemini S1 | Add safety notes on dry diazonium salts and carcinogenic azo dyes | accepted | Both are standard hazards; butter yellow is a known carcinogen. | high |
| 12 | Gemini S2, Astra S4 | Contrast with N₂-losing diazonium reactions; phenol formation competes on warming | accepted | Added two links and one competes_with entry. | high |
| 13 | Astra S1, Gemini S5 | steps[1]: make the electron flow explicit | accepted | Added the O⁻ push and the N≡N π pair. | high |
| 14 | Astra S2 | steps: the sequence fits only the phenol; describe the amine case | partly accepted | Reworded step 3, and put the amine's cationic adduct in example 2's notes. | high |
| 15 | Astra S4 | competes_with: triazenes don't apply to the tertiary amine example | rejected | The entry already says primary and secondary arylamines. | high |
| 16 | Astra U1 | evidence isn't a measurement on benzenediazonium plus phenol | rejected | The evidence field is about the reaction class, and doesn't claim otherwise. | high |
| 17 | Fable | steps[3]: "on neutralizing" in a basic solution | fixed | Changed to "on acidifying". | high |

## Needs a person

- Row 2: check the wording on Zollinger's isotope-effect work (hindered naphtholsulfonic acid couplers show a primary isotope effect and base catalysis) against a source such as Zollinger's own reviews or March.
- Row 6: confirm that anisole couples with 2,4-dinitrobenzenediazonium ion.

## Outside this file

- Gemini: `steps` can't show the two coupler classes (phenoxide and neutral amine) side by side, and `substrate` has to hold both partners in one string.
