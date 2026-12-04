# Fable 5.2: decisions on the reviews of benzyne-substitution

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/benzyne-substitution.yaml`](../../reactions/v1/benzyne-substitution.yaml), and what it changed
in [`reactions/v2/benzyne-substitution.yaml`](../../reactions/v2/benzyne-substitution.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1; Gemini E1 | outcome.regiochemistry, examples[0].shows: "cine substitution" is used to mean "a mixture". | accepted | Cine means the new group is on the carbon next to the one that lost the leaving group. Rewrote the field and named the ipso and cine products in example 1. | high |
| 2 | Astra E2; Gemini E2 | competes_with[0]: "mixtures whenever the benzyne is unsymmetrical" contradicts example 2. | accepted | 3-Methoxybenzyne is unsymmetrical and gives one product. Reworded to "when neither end is clearly favored". | high |
| 3 | Gemini E2 | competes_with: replace with SNAr, diarylamine formation, and attack on other groups. | partly accepted | Added the diarylamine side reaction, and put base-sensitive groups in fails_when. Left out SNAr: an activated ring is a different substrate class, already covered by the `snar` link. | medium |
| 4 | Astra E3 | steps[0–1]: the stepwise anion isn't obligatory; the elimination can be E2-like. "Chloride leaves" doesn't fit the bromide. | partly accepted | Generalized to "the halide ion", added one sentence that bromide and iodide leave almost in concert, and softened the e2 note. Kept the stepwise drawing, which is the textbook one. | medium |
| 5 | Astra E4; Gemini S2, S4 | fails_when[0], evidence[1]: "doesn't react" should be limited to unactivated halides. | accepted | An activated 2,6-disubstituted halide can still react by SNAr. Added "unactivated" to both, and Gemini's example. | high |
| 6 | Astra S1; Gemini S1 | examples: NaNH₂ is used in excess, and the product is deprotonated, so a protonating workup is needed. | accepted | Aniline N–H is much more acidic than NH₃. Reagents now read "NaNH₂ (excess), then NH₄Cl", and step 4 explains it. Left out the pKa numbers. | high |
| 7 | Astra S2 | outcome.regiochemistry: check first which ortho hydrogens can be removed. | accepted | Added a sentence to the field and to example 2's note (only one ortho H, so one benzyne). | high |
| 8 | Astra S3 | evidence[0]: say what C1 and C2 mean in the product. | accepted | Short clarification added. | high |
| 9 | Astra U1 | examples[1].product: can't verify that the ortho isomer is absent. | rejected | 2-Bromoanisole to 3-methoxyaniline is the standard textbook example (Clayden, McMurry), given as the only product. | high |
| 10 | Gemini S2 | fails_when: aryl fluorides fail with NaNH₂ in NH₃; base-sensitive groups. | accepted | Roberts's result: fluorobenzene exchanges its ortho H but doesn't lose fluoride under these conditions. Left out the full halide rate order. | medium |
| 11 | Gemini S3 | steps[1] generalize the halide; steps[2] add the aryl anion as `via`. | accepted | That anion is the one the regiochemistry argument is about. | high |
| 12 | Gemini S5 | related: add sandmeyer-reaction or e1cb-dehydration. | rejected | Weak links; a matter of taste. | medium |
| 13 | Gemini fit | No primitive for loss of a leaving group from a carbanion; area and week don't match. | rejected | Not for this file. See "Outside this file". | high |
| 14 | Fable | (my own find) outcome.regiochemistry called OMe "an electron-withdrawing group" without saying it is so only through σ bonds. | fixed | Students know OMe as a π donor. Added why the π effect doesn't matter here: the anion's lone pair is in the ring plane. | high |

## Needs a person

- Step 2's sentence that bromide and iodide leave "close to concerted" follows Roberts's kinetic work as I remember it (deprotonation is rate-limiting for bromobenzene, reversible for chlorobenzene). Worth a check against a source.

## Outside this file

- Gemini notes that `heterolysis` is described as "giving a cation", which fits badly on the loss of halide from a carbanion (here and in `e1cb-dehydration`), and that `nucleophilic-addition` doesn't list arynes among its acceptors.
- The area `aromatic-substitution` lists only S1-W14 as its weeks, but this file is taught in S2-W13.
