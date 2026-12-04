# ChatGPT (gpt-6.2-astra): review of radical-halogenation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/radical-halogenation.yaml`](../../reactions/v1/radical-halogenation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 50 s (2442 input and 1455 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` and `evidence[1]` — They say that loss of configuration at a radical carbon makes the product “racemic there.” Racemic describes a mixture of enantiomers, not an individual site. If another stereocenter remains, the two faces of the radical can be diastereotopic, and trapping need not give equal amounts of the two products. **Corrected text:** “An ordinary alkyl radical is approximately planar or inverts rapidly, so substitution can erase the original configuration at that carbon. If trapping creates the sole stereocenter and the two faces are equivalent in an achiral environment, the product is racemic.” For the evidence line: “Loss of stereochemical memory is consistent with a planar or rapidly inverting radical; it does not distinguish those possibilities.” **Confidence: high.**

2. `outcome.regiochemistry` — “The halogen replaces the hydrogen whose radical is most stable” states a per-hydrogen preference as a product rule. Less favored sites also react, and the number of equivalent hydrogens matters for **both** halogens. **Corrected text:** “For ordinary alkane C–H bonds, the abstraction rate per hydrogen generally follows tertiary > secondary > primary. The amount of each initial monohalogenation product depends on that rate multiplied by the number of hydrogens giving that product. The per-hydrogen preference is much stronger for bromination than for chlorination.” **Confidence: high.**

3. `steps[1].via` — “Tertiary alkyl radical” identifies the intermediate for the major bromination pathway of 2-methylpropane, not for the general propagation step as written. Even in that example, abstraction at a methyl group gives a primary radical. **Corrected text:** “Alkyl radical at the site of H abstraction (tert-butyl radical for the major pathway in `examples[0]`).” **Confidence: high.**

4. `fails_when[0]` — The field implies that the presence of O₂ necessarily prevents halogenation. O₂ can intercept carbon radicals and inhibit the chain or divert it to oxygenated products; it need not stop conversion altogether. **Corrected text:** “Radical traps can suppress halogenation. O₂ can intercept alkyl radicals to form peroxyl radicals; the extent of inhibition or competing oxidation depends on the conditions.” **Confidence: high.**

## Suggestions

1. `examples[0].product`, `examples[1].product`, and `competes_with[0]` — The names and major-product assignments are correct. Clarify what is being compared. **Suggested addition:** “These are distributions among **monohalogenation** products under ordinary photochemical conditions. The nine equivalent primary H atoms in 2-methylpropane outweigh chlorine’s per-H tertiary preference, but not bromine’s. Excess alkane relative to X₂ limits, rather than excludes, further substitution.” Both monohalides in each comparison are achiral. **Confidence: high.**

2. `examples[2]` — The stereochemical prediction is correct and illustrates precisely the special case in which “racemic” applies. **Suggested addition:** “At C2 of the substrate the CIP order is CH₂Cl > CH₂CH₃ > CH₃ > H. Abstraction of the C2 hydrogen removes the only stereocenter. In the C2-chlorinated product the order is Cl > CH₂Cl > CH₂CH₃ > CH₃; trapping from the two enantiotopic faces gives the (2R) and (2S) products in equal amounts under achiral conditions. This prediction applies to the named constitutional product, not to the entire chlorination mixture.” **Confidence: high.**

3. `summary` and `steps[0–3]` — The bromination steps are in the right order and all four primitive tags fit. The Hammond comparison explains only the bromine side explicitly. **Suggested addition:** “The chlorine chain has the same two propagation steps with Cl in place of Br. For ordinary alkane sites, H abstraction by Cl• is more exothermic, or closer to thermoneutral, than abstraction by Br•. Its earlier transition state is less sensitive to the stability of the developing alkyl radical.” **Confidence: high.**

4. `evidence[0–2]` — High quantum yields and the greater site selectivity of bromination are established observations. The former is evidence for chain propagation; the latter is consistent with the Hammond interpretation, not an independent measurement of transition-state structure. **Suggested clarification for `evidence[0]`:** “A product quantum yield substantially greater than one means that more than one product molecule forms per photon absorbed, as expected when propagation repeats after photoinitiation.” **Confidence: high.**

5. `related` — On the supplied descriptions, all three relation types fit. **Suggested addition to `related[0].note`:** “In standard NBS allylic bromination, NBS maintains a low concentration of Br₂; Br• abstracts allylic H, and the allylic radical takes Br from Br₂.” This explains why the entry is a `variant` without implying that NBS is itself the usual Br-atom donor in propagation. **Confidence: high.**

6. `safety` and `examples[0–1].solvent` — No added solvent is needed for a gas-phase example, but “excess alkane” should not suggest an ordinary open-flask liquid reaction: 2-methylpropane is a gas at room temperature and atmospheric pressure. **Suggested addition:** “These are illustrative photochemical gas-reaction conditions. Irradiated chlorine–hydrocarbon mixtures can react violently; the hydrogen halides formed are also corrosive.” **Confidence: high.**

## Claims I couldn't verify

I recognize the stereochemical behavior in `evidence[1]` as an established feature of ordinary alkyl-radical chemistry. I cannot verify that chlorination of the **specific** enantiopure substrate in `examples[2]` was experimentally shown to give a racemate of the named dichloride. It is a sound mechanistic prediction, but should not be presented as a measured result for that substrate without a source.
