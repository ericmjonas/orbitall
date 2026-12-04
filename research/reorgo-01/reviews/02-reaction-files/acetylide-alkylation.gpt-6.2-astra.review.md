# ChatGPT (gpt-6.2-astra): review of acetylide-alkylation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/acetylide-alkylation.yaml`](../../reactions/v1/acetylide-alkylation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 35 s (2168 input and 1137 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. `evidence[1]`, `fails_when[0]`, `competes_with[0]`, and `related[2].note` — “Methyl and primary halides give substitution, while secondary and tertiary halides give alkenes” is a useful trend, not a rule determined by substitution class alone. A neopentyl halide is primary but exceptionally slow in SN2, and it has no β-hydrogen for E2. Corrected text: “Methyl and unhindered primary alkyl halides favor SN2. Secondary halides generally favor E2 with an acetylide; tertiary halides do not undergo SN2. E2 requires a suitably oriented β-hydrogen.” **Confidence: high.**

2. `outcome.stereochemistry` — “At a stereocenter in the alkyl halide the SN2 would invert” does not specify **which** center. SN2 inverts the geometry at the carbon bearing the leaving group, not at a remote stereocenter. Corrected text: “Neither example has a stereochemical outcome to specify. If substitution occurs at a stereogenic carbon bearing the halide, its geometry inverts; this does not necessarily change its CIP label from R to S or vice versa.” **Confidence: high.**

## Suggestions

1. `examples[0]` and `examples[1]` — Both products are correct. To make the sequence checkable, add: “Methylation of but-1-yne gives CH₃–C≡C–CH₂CH₃, pent-2-yne. Alkylation of ethyne with 1-bromobutane first gives HC≡C–(CH₂)₃CH₃, hex-1-yne. It still has a terminal proton, so a second deprotonation followed by methylation gives CH₃–C≡C–(CH₂)₃CH₃, hept-2-yne.” Both products are achiral and neither admits an E/Z designation. **Confidence: high.**

2. `examples[*].reagents`, `solvent`, and `temperature` — Liquid ammonia near its normal boiling point (−33 °C) is a standard medium. Make the reason for “then” explicit: “Allow acetylide formation before adding the alkyl halide; each alkylation cycle consumes one equivalent of base per equivalent of alkyne alkylated. Keep the medium dry during the reaction.” No protonating workup is needed to *form* the neutral SN2 product. **Confidence: high.**

3. `outcome.regiochemistry` — “Only the terminal C–H is acidic enough” is correct for the hydrocarbon substrates shown. Qualify it: “In these substrates, amide selectively removes the terminal acetylenic proton. Other acidic groups, if present, can consume base or protonate the acetylide.” **Confidence: high.**

4. `steps[0]` and `steps[1]` — The order, intermediate, and primitive tags are correct. To distinguish the intermediate from the transition state, add: “The sodium alkynide, R–C≡C⁻ Na⁺, is the intermediate. Its attack passes through one SN2 transition state with a partially formed C–C bond and a partially broken C–halogen bond; no carbocation forms.” The quoted pKa values are conventional approximate teaching values, not measurements specified for liquid ammonia at −33 °C. **Confidence: high.**

5. `evidence[0]` and `fails_when[1]` — Base-catalyzed H/D exchange is established and is consistent with hydroxide being unsuitable for preparative acetylide formation. Add: “Exchange in D₂O requires only repeated, transient deprotonation; it does not show that an appreciable concentration of acetylide accumulates in water.” **Confidence: high.**

## Claims I couldn't verify

None.
