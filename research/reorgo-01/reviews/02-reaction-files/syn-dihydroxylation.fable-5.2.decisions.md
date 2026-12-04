# Fable 5.2: decisions on the reviews of syn-dihydroxylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/syn-dihydroxylation.yaml`](../../reactions/v1/syn-dihydroxylation.yaml), and what it changed
in [`reactions/v2/syn-dihydroxylation.yaml`](../../reactions/v2/syn-dihydroxylation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, steps[1]: "cis diol" is not a general descriptor; the addition is syn | accepted | Now "1,2-diol", with "cis" kept for cycloalkenes. | high |
| 2 | Astra E2 | steps[1]: hydrolysis and reoxidation are merged under ligand-exchange, in a fixed order | partly accepted | Kept one step tagged for the hydrolysis, but the text now treats NMO's oxygen transfer separately and says its order isn't fixed. No vocabulary primitive fits the reoxidation. | high |
| 3 | Astra E3 | outcome: "adds to the less hindered face" is a preference, not a rule | accepted | Now "usually adds mainly to the less hindered one" when the faces differ. | high |
| 4 | Astra E4 | competes_with[0]: KMnO₄ is another reagent, not a competing pathway | partly accepted | Kept the warning, which students need, but said it applies when KMnO₄ replaces OsO₄ and not under OsO₄/NMO. | high |
| 5 | Astra E5 | evidence[0]: "cyclic alkenes give only cis diols" overgeneralizes | partly accepted | Now "cycloalkenes such as cyclohexene". The trans-cycloalkene objection is pedantic. | high |
| 6 | Astra E6 | safety: K₂OsO₄ is not a form of OsO₄ | accepted | It is an Os(VI) salt, K₂OsO₄·2H₂O, oxidized to OsO₄ in the flask. Corrected. | high |
| 7 | Astra S1 | add R/S for the meso products; the epoxide route means epoxidation then opening | partly accepted | Clarified the epoxide route. Checked both meso calls (cis-cyclohexane-1,2-diol; syn addition to (Z)-but-2-ene) and the (±) call for the anti route; left the descriptors out. | high |
| 8 | Astra S2 | spell out Upjohn conditions and the sulfite quench | rejected | The reagents are already listed; the quench is lab detail. | medium |
| 9 | Astra S3 | fails_when[0]: slow is not failure | rejected | The line already says "when the reaction is slow". | high |
| 10 | Astra S4 | evidence[2]: say what the [2+2] alternative was | accepted | Added "a [2+2] addition followed by rearrangement". | high |
| 11 | Astra S5 | related[0].note: "the other diastereomer" is not general | accepted | For but-2-ene the anti product is the racemate, not a diastereomer of a single compound. Note now uses cyclohexene. | high |
| 12 | Fable | (my own find) outcome gave only the (Z)-but-2-ene result | fixed | Added that (E)-but-2-ene gives (±)-butane-2,3-diol, which is what makes the reaction stereospecific. Worked out: syn addition to the E alkene gives the (2R,3R)/(2S,3S) pair. | high |

## Needs a person

None.

## Outside this file

- Astra E2: the vocabulary has no primitive for oxygen-atom transfer from an N-oxide to a metal.
