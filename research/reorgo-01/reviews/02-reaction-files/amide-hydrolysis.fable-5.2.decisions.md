# Fable 5.2: decisions on the reviews of amide-hydrolysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/amide-hydrolysis.yaml`](../../reactions/v1/amide-hydrolysis.yaml), and what it changed
in [`reactions/v2/amide-hydrolysis.yaml`](../../reactions/v2/amide-hydrolysis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, steps[4]: protonating the amine doesn't make a step "irreversible" | partly accepted | Reworded: the ammonium ion is not a nucleophile, so the reaction is effectively irreversible. The original idea was right. | high |
| 2 | Astra E2 | examples[1].notes: "expels NH₂⁻ only as it is protonated" is confused | accepted | Rewrote: nitrogen leaves with a proton from water, as NH₃. Didn't use Astra's "formal NH₂⁻" bookkeeping. | high |
| 3 | Astra E3, Gemini E1 | examples[1]: reagents include the acid workup but the product is the pre-workup mixture | accepted | Removed "then H₃O⁺" from reagents, so reagents match the product, as in example 1. | high |
| 4 | Gemini E2, E3 | steps[2] and steps[4] each describe two proton transfers but list one | accepted | The vocabulary asks for one primitive per event. Text now says they go through the solvent, not O to N directly. | high |
| 5 | Gemini E4, Astra S6 | evidence[1]: ¹⁸O exchange is the result for basic hydrolysis, seen in recovered amide | accepted | Bender's exchange is for benzamide in base; in acid little or none is seen. v1 placed it under an acid mechanism. | high |
| 6 | Gemini E5 | related: "the same steps with an alcohol leaving" hides that ester hydrolysis is catalytic and reversible | accepted | Changed the note; kept `variant`. | high |
| 7 | Gemini S1, Astra S2 | Say both versions need a full equivalent of acid or base, and that steps are for acid | accepted | A key difference from ester hydrolysis. | high |
| 8 | Gemini S2 | weeks: move to S2-W10 or add `revisited` | rejected here | Curriculum decision; see Outside this file. | high |
| 9 | Gemini S3 | evidence[0]: say how NMR shows O-protonation; add the [OH⁻]² kinetics | partly accepted | Added the DMF N-methyl observation. Left out the second-order hydroxide term as too advanced. | medium |
| 10 | Gemini S4 | Add related links | partly accepted | Added lialh4-amide-reduction, boc-deprotection and carbodiimide-amide-coupling. Skipped eas-ortho-para-activator. | medium |
| 11 | Gemini S5, Astra S5 | Tidy competes_with; make fails_when concrete; add safety | partly accepted | Reworded competes_with and named groups in fails_when. No safety entry: hot acid and base are generic hazards. | medium |
| 12 | Astra S1 | "Least reactive acyl derivatives" is too broad (β-lactams, enzymes) | partly accepted | Now "least reactive of the common carboxylic acid derivatives". The exceptions are beyond this file. | high |
| 13 | Astra S3 | Expand the step texts | partly accepted | Only the proton-transfer step was expanded (row 4). | medium |
| 14 | Astra S4 | Note that a kept configuration may still change its R/S label | rejected | True but pedantic here; no example needs it. | high |
| 15 | Astra S7 | Anhydride link note: say it's acetic anhydride and the first example | accepted | Clearer. | high |

## Needs a person

- evidence[0]: the DMF N-methyl NMR argument for O-protonation is from memory; check the wording against Clayden or a physical organic text.
- evidence[1]: "little or no exchange in acid" follows Bender; later work found a small amount. The wording allows for that.

## Outside this file

- Gemini S2: `taught` may belong in S2-W10, or add `revisited: [S2-W10]`.
- Gemini S4: acid-catalyzed-ester-hydrolysis and gabriel-synthesis lack matching links back to this file.
- Gemini (schema): nitrile-hydrolysis shows the basic mechanism and links here with `uses`, while this file's steps are for acid.
