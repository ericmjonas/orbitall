# Fable 5.2: decisions on the reviews of amine-alkylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/amine-alkylation.yaml`](../../reactions/v1/amine-alkylation.yaml), and what it changed
in [`reactions/v2/amine-alkylation.yaml`](../../reactions/v2/amine-alkylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E4 | examples[1]: benzyltrimethylammonium iodide has no β-hydrogen, so it can't be "the first stage of the Hofmann elimination" | accepted | Correct: the only β-carbon is the ring's ipso carbon. Changed the example to (±)-butan-2-amine giving (±)-N,N,N-trimethylbutan-2-aminium iodide, the substrate of `hofmann-elimination`. | high |
| 2 | Gemini E2 | steps[1].via names the species the step consumes | accepted | Removed the via and named the ammonium salt in step 1's text. | high |
| 3 | Gemini E3, Astra S1 | steps[2]: primitives leave out the last SN2 to the quaternary salt | accepted | Now [backside-substitution, proton-transfer, backside-substitution], with the text saying the last SN2 has no proton to lose. Kept the step. | high |
| 4 | Gemini E4, Astra E1 | also_known_as: Menshutkin means a tertiary amine giving a quaternary salt | accepted | Fixed the name's scope, and the summary now gives the tertiary amine case. | high |
| 5 | Astra E2 | outcome: "needs a large excess" treats a tactic as a requirement | partly accepted | Reworded to "favors". Kept fails_when[1], which is right as written. | medium |
| 6 | Astra E3, Gemini U1 | examples[1].notes: "each N-methylation makes the next one at least as easy" isn't general | accepted | Tertiary amines are often less nucleophilic than secondary ones. Removed the rate claim; softened the summary's too. | high |
| 7 | Astra E5 | fails_when[0]: "E2 instead" promises an outcome | partly accepted | Now "no SN2; elimination usually takes over". | medium |
| 8 | Astra E6 | evidence[0]: second-order kinetics apply to each step, not the whole mixture | partly accepted | Now says "each alkylation step". Didn't add the long caveat. | medium |
| 9 | Astra S2 | examples: add workup and extraction detail | rejected | Lab detail that doesn't help with the chemistry. | medium |
| 10 | Astra S3 | outcome: note that inversion needn't change the descriptor, and that the products aren't chiral | rejected | The file already says nothing is seen in the main example. That point belongs in `sn2`. | medium |
| 11 | Gemini S1 | add safety for CH₃I and benzyl bromide | accepted | Both hazards are real and relevant. | high |
| 12 | Gemini S2 | steps: write in general terms, not only the main example | accepted | Steps now cover both examples, with the main example's species named. | high |
| 13 | Gemini S3 | related: add sulfonium-salt-formation and lialh4-amide-reduction | accepted | Both are useful comparisons. | high |
| 14 | Gemini S4 | examples: say methylamine is used as a solution; add rt to example 2 | partly accepted | Added the solution note (methylamine is a gas). Didn't add a temperature I'm not sure of. | medium |
| 15 | Gemini S5 | evidence: faster in polar solvents (Menshutkin solvent effect) | accepted | Classic result: charge develops in the transition state. Stated without numbers. | high |

## Needs a person

None.

## Outside this file

- Gemini (schema): one `via` per step can't hold both a transition state and the intermediate it leads to; `steps` is linear, so repeated alkylation has to be bundled into one step; `outcome` has no field for how many times nitrogen is alkylated.
