# Fable 5.2: decisions on the reviews of diene-hbr-1-4-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diene-hbr-1-4-addition.yaml`](../../reactions/v1/diene-hbr-1-4-addition.yaml), and what it changed
in [`reactions/v2/diene-hbr-1-4-addition.yaml`](../../reactions/v2/diene-hbr-1-4-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1, Gemini E3 | summary, outcome.stereochemistry: disubstituted alkene, (E) and "no stereocenter" are true of buta-1,3-diene, not of dienes in general. | accepted | Scoped to butadiene. Added that other dienes can give a racemic stereocenter and that the 1,4-adduct isn't always the more stable one. | high |
| 2 | Gemini E1 | Example given: cyclohexa-1,3-diene gives (±)-4-bromocyclohex-1-ene and only the cis alkene. | rejected | Wrong compound: both 1,2- and 1,4-addition to cyclohexa-1,3-diene give 3-bromocyclohexene. Not used. | high |
| 3 | Gemini E2 | steps[2]: re-ionization and recapture are two events and need two steps, with a via. | accepted | Split into a heterolysis step and a cation-capture step, as the vocabulary asks. | high |
| 4 | Gemini E4 | examples[1].reagents: "heat" isn't a reagent; use catalytic HBr. | accepted | The temperature field already carries the heat. | high |
| 5 | Astra E2 | fails_when[0]: low temperature stops equilibration, not 1,4-capture. | accepted | Correct. Reworded. | high |
| 6 | Astra E3, Gemini S5 | evidence[0]: conversion on warming shows equilibration, not uniquely the pathway; either adduct gives the same mixture. | accepted | Reworded to "fits" and added convergence from either adduct, a standard textbook statement. | high |
| 7 | Gemini S5 | evidence: add DBr labeling on symmetrical allylic systems. | rejected | Research-level detail I couldn't verify. | medium |
| 8 | Astra S1, Gemini S1 | 3-bromobut-1-ene should be (±). | accepted | C3 has Br, vinyl, CH₃ and H. Checked (E) for 1-bromobut-2-ene as well: CH₂Br and CH₃ are opposite. | high |
| 9 | Gemini S1, Astra S3 | examples[0]: note the sealed vessel, the absence of peroxides, and that 40 °C alone isn't a full procedure. | partly accepted | Added a short note without boiling points. | medium |
| 10 | Astra S2, Gemini S2 | outcome.regiochemistry: explain the numbering change and add the rule for unsymmetrical dienes. | accepted | Both help. Also scoped "faster to C2" to butadiene. | high |
| 11 | Gemini S3 | fails_when and competes_with: add dienes whose 1,2-adduct is more stable; add radical addition and a second addition. | partly accepted | Added all three, with 4-methylpenta-1,3-diene as the example. Dropped the cyclohexadiene and 1-phenylbutadiene examples and polymerization. | medium |
| 12 | Gemini S4 | safety: add a section. | accepted | Butadiene, HBr and allylic bromides are all hazardous. Kept it to two lines. | high |
| 13 | Astra S4 | evidence[1]: this is a rationale, not a separate experiment. | accepted | Reworded as the observed preference agreeing with alkene stability. | high |
| 14 | Astra S5 | related sn1 note: the link covers ionization and recapture. | accepted | Reworded. | high |
| 15 | Gemini S6 | related: add michael-addition, alkene-hydrohalogenation and radical-hbr-addition. | partly accepted | Added the last two. The cuprate link already makes the Michael point. | medium |
| 16 | Astra U1 | examples[1]: is neat 3-bromobut-1-ene with a trace of HBr at 40 °C a documented recipe? | partly accepted | Textbooks say the mixture equilibrates on warming to 40 °C with HBr present. Kept the example but see below. | medium |

## Needs a person

- `examples[1]`: the solvent ("none") and catalytic HBr are a reasonable reading of the textbook statement, not a sourced procedure.
- `fails_when[1]`: the 4-methylpenta-1,3-diene claim rests on alkene substitution (trisubstituted 1,2-adduct against disubstituted 1,4-adduct). Check it against a source.

## Outside this file

- Gemini: `steps` can't mark a step as reversible or show branching from a shared intermediate.
- Gemini: `reagents` needs at least one item, which pushes "heat" into it for thermal reactions.
