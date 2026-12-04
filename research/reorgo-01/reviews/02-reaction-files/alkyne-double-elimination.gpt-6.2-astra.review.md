# ChatGPT (gpt-6.2-astra): review of alkyne-double-elimination

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/alkyne-double-elimination.yaml`](../../reactions/v1/alkyne-double-elimination.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 41 s (2141 input and 1209 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “Each E2 step needs an anti-periplanar H and halide.” Anti elimination is preferred, not obligatory. The distinction matters in `examples[1]`: anti elimination from the meso dibromide puts the two phenyl groups **cis** in the vinyl bromide, leaving the H and Br for the second elimination **syn**. The intermediate is *(E)*-1-bromo-1,2-diphenylethene: Br has priority over phenyl at C1, and phenyl has priority over H at C2. **Corrected text:** “The triple bond has no E/Z stereochemistry. Anti-periplanar E2 is preferred. In a vinyl halide the C=C bond fixes the H/halide geometry; syn vinylic elimination is possible, though generally less favorable.” **Confidence: high.**

## Suggestions

1. `summary`, `steps[0]`, `outcome.regiochemistry` — “The first gives a vinyl halide” describes the productive pathway but does not identify which β-H to remove. **Addition:** “To form the alkyne, the first elimination must make a C=C bond with a halogen still attached to one of its carbons. For 1,2-dibromohexane, that bond is C1=C2. Loss of Br from C2 and H from C3 would instead give an allylic bromide.” **Confidence: high.**
2. `summary`, `steps[1]` — “Needs a strong base or heat” and “because the C–H is on an sp² carbon” are incomplete explanations. Heat is not a substitute for base, and sp² C–H is not intrinsically *less acidic* than sp³ C–H. **Corrected text:** “Vinylic elimination generally has a higher activation barrier than the first alkyl-halide elimination; the stronger vinylic C–X bond contributes. Use a sufficiently strong base, such as NaNH₂; for suitable substrates, hot concentrated base such as KOH in refluxing ethylene glycol also works.” **Confidence: high.**
3. `examples[0].substrate` — “1,2-dibromohexane” is correct but leaves C2 stereochemically unspecified. **Addition:** “Either enantiomer, or a racemate, gives the same achiral hex-1-yne. The unspecified substrate name does not itself mean racemic.” The three equivalents of NaNH₂, liquid NH₃ at its normal boiling point, and subsequent water workup are appropriate. **Confidence: high.**
4. `examples[1].reagents` — KOH in refluxing ethylene glycol is an established preparation of diphenylacetylene from stilbene dibromide, but the base is consumed, not catalytic. **Corrected text:** “KOH (at least two equivalents for double elimination; normally used in excess).” The meso substrate has opposite configurations at C1 and C2, and the diphenylethyne product is achiral. **Confidence: high.**
5. `evidence[0]` — Isolation of a vinyl halide followed by its conversion to an alkyne is an established observation. **Addition:** “This supports a vinyl-halide intermediate; by itself it does not establish the transition-state geometry or prove that each elimination is concerted.” The `concerted-elimination` tags are appropriate for the E2 pathway depicted, and the two `proton-transfer` tags are correct. **Confidence: high.**
6. `related[2].note` — `contrast` is appropriate, but “another way to make an alkyne” leaves the key distinction implicit. **Corrected text:** “Acetylide alkylation forms a C–C bond using an existing triple bond; double dehydrohalogenation creates the triple bond without extending the carbon skeleton.” The `uses` link to E2 and `previous-step` link to alkene bromination are correct. **Confidence: high.**
7. `safety` — “NaNH₂ reacts violently with water” is correct and should be connected explicitly to the listed workup. **Addition:** “Water is a post-reaction proton source, not a cosolvent. Any residual sodium amide makes quenching hazardous; use a supervised, controlled workup.” **Confidence: high.**

## Claims I couldn't verify

None.
