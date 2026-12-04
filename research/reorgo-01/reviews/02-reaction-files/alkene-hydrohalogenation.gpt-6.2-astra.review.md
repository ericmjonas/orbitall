# ChatGPT (gpt-6.2-astra): review of alkene-hydrohalogenation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/alkene-hydrohalogenation.yaml`](../../reactions/v1/alkene-hydrohalogenation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 34 s (2204 input and 1505 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.regiochemistry`, `steps[0].text`, and `steps[0].via` — These say that H goes to the less substituted carbon and that the intermediate is secondary or tertiary. Substitution is a useful predictor for ordinary alkyl-substituted alkenes, not the deciding criterion. Resonance can favor one protonation direction even when the alkene carbons are equally substituted. Also, after a rearrangement, X need not end up on either original alkene carbon. **Correction:** “In the ionic pathway, protonation favors the direction that better stabilizes the developing positive charge. For a simple unsymmetrical alkyl-substituted alkene, this usually puts H on the less substituted carbon. Halide traps the cationic center present at capture.” Name the intermediate “carbocation (possibly resonance-stabilized).” **Confidence: high.**

2. `outcome.stereochemistry` — “A new stereocenter forms as a racemate” does not follow from planarity alone. An existing stereocenter can make the faces of the carbocation diastereotopic; capture can then give diastereomers in unequal amounts. **Correction:** “Addition is not stereospecific. When capture on the two faces gives enantiomers, they form in equal amounts under achiral conditions. No stereocenter forms if the product carbon has two identical substituents.” **Confidence: high.**

3. `examples[0].notes` — “1-Bromopropane forms only if peroxides start the radical chain” incorrectly makes peroxides the only possible initiators. It also states an absolute claim about product formation rather than identifying the favored product. **Correction:** “2-Bromopropane is the major ionic product. Under radical-chain conditions, initiated for example by a peroxide, 1-bromopropane is favored instead.” **Confidence: high.**

4. `fails_when[0]` — Ethene is presented as a failure because its formal protonation product is a primary carbocation. Ethene does add HX to give a haloethane. Slower reaction is not failure, and drawing an ethyl cation does not establish a free primary carbocation as an intermediate. **Correction:** Remove ethene from `fails_when`. Use it as a scope note: “Ethene can add HX; its two alkene carbons are equivalent, so no regiochemical choice arises.” **Confidence: high.**

5. `related[0].relation` — `contrast` does not describe the role given in the note: a 1,2-shift can be a step *within* hydrohalogenation. **Correction:** `uses`, with the qualification “on the rearranged pathway only.” **Confidence: high.**

6. `related[2].relation` — Acid-catalyzed hydration is listed as a `variant`. It shares the protonation step, but it is a different net reaction: it adds water rather than HX, gives an alcohol rather than a halide, and regenerates the acid. **Correction:** `contrast`; “Both can proceed through a carbocation. In hydration, water traps it and the resulting oxonium ion loses a proton.” **Confidence: medium.**

## Suggestions

1. `steps[0]`, `steps[1]`, and `competes_with[0]` — The two primitives are appropriate and in the right order for the unrearranged pathway. Make explicit what the shift competes with: **direct halide capture**, not HX addition as a whole. **Suggested addition:** “During protonation, the π electrons form C–H as the H–X bonding pair goes to X. Protonation is normally the slow step in this model. Before `cation-capture`, an optional `1-2-shift` can relocate the positive charge; halide capture then gives a rearranged addition product.” **Confidence: high.**

2. `examples[0]` and `examples[1]` — Both substrate–product pairs are correct. **Suggested addition:** “2-Bromopropane is achiral because C2 bears two methyl groups. In 2-bromobutane the C2 priorities are Br > ethyl > methyl > H: the ethyl carbon is attached to C,H,H, whereas the methyl carbon is attached to H,H,H. The product is an equal mixture of (2R)- and (2S)-2-bromobutane.” Neither terminal alkene has an E/Z designation. **Confidence: high.**

3. `examples[*].reagents` and `examples[*].solvent` — HBr in CH₂Cl₂ is a reasonable choice for the stated ionic outcomes. **Suggested addition:** Specify peroxide-free, non-radical conditions. HX is consumed, not catalytic; no particular temperature or product-forming workup is missing from these reaction schemes. **Confidence: high.**

4. `evidence[0]` — Skeletal rearrangement of the stated substrate is a recognized textbook observation. The inference “so a carbocation forms” is useful but stronger than the observation alone. **Suggested text:** “With HBr, 3,3-dimethylbut-1-ene can give 2-bromo-2,3-dimethylbutane. A 1,2-methyl shift from the carbon adjacent to the initially developing secondary cationic center accounts for the changed skeleton.” This supports a cationic pathway without proving a long-lived, free initial carbocation. **Confidence: high.**

5. `evidence[1]` — The rate trend is established for comparable simple alkenes, not a universal ranking by substitution count. **Suggested text:** “Under comparable ionic conditions, simple alkyl-substituted alkenes generally react faster when protonation leads toward a better-stabilized carbocation. This is consistent with positive charge developing in the protonation transition state.” **Confidence: high.**

6. `competes_with[1]`, `related[1]`, and `related[3]` — The radical HBr `contrast` and conjugated-diene `variant` are appropriate. **Suggested addition:** “The usual radical anti-Markovnikov chain addition is characteristic of HBr, not HCl or HI. In the ionic diene variant, the allylic cation also permits 1,4-capture, so 1,2-addition need not be the only outcome.” **Confidence: high.**

## Claims I couldn't verify

`summary` says this is the *first* place students meet a rearrangeable carbocation. That is a claim about the course sequence, not the chemistry; the supplied file does not establish it.
