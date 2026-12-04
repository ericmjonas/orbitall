# ChatGPT (gpt-6.2-astra): review of proton-transfer-equilibrium

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/proton-transfer-equilibrium.yaml`](../../reactions/v1/proton-transfer-equilibrium.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 30 s (2302 input and 1080 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.regiochemistry` — “A limited amount of base removes the most acidic [proton]” confuses equilibrium selectivity with kinetic selectivity. Limiting the amount of base does not ensure that proton removal is reversible. **Corrected text:** “If the singly deprotonated forms equilibrate, the site with the lower site-specific pKa is favored. Under kinetic control, the proton removed fastest can be at a different site, for example the less hindered α-position of a ketone.” **Confidence: high.**

2. `outcome.stereochemistry` — “Gives a planar enolate, so the stereocenter racemizes” conflates loss of a stereocenter with formation of a racemic product. There is no R/S center at the deprotonated carbon of the enolate; the product distribution depends on *reprotonation*. **Corrected text:** “Enolization erases the configuration at the α-carbon. If it was the only stereocenter, reprotonation at carbon from either face can lead to racemization under achiral, equilibrating conditions. If another stereocenter remains, reprotonation can instead give a mixture of epimers, not necessarily in equal amounts.” **Confidence: high.**

3. `examples[1].notes` — “Carbonic acid (pKa about 6.4)” assigns the apparent aqueous pKa of the dissolved CO₂/H₂CO₃ system to molecular H₂CO₃. The predicted organic product is correct. **Corrected text:** “Bicarbonate neutralizes the carboxyl group, with net formation of CO₂ and water; escape of CO₂ favors the reaction. The apparent first pKa of the aqueous CO₂/H₂CO₃ system is about 6.4, well below the phenolic pKa. With one equivalent of bicarbonate the principal organic species is the monoanion, with its phenolic O–H intact.” **Confidence: high.**

4. `evidence[1]` — The Eigen result is recognizable, but “downhill” alone does not imply diffusion-controlled transfer, and charge spreading onto other atoms is neither necessary for carbon deprotonation nor a universal explanation of its rate. **Corrected text:** “Classical relaxation measurements show that many sufficiently favorable proton transfers between accessible oxygen or nitrogen sites in water approach the diffusion limit. Proton removal from carbon can be much slower at comparable driving force; for example, enolate formation requires changes in geometry and bonding as well as solvent reorganization.” **Confidence: high.**

## Suggestions

1. `summary`, `evidence[0]` — The pKa-difference rule is correct. The evidence line could distinguish a thermodynamic identity from an empirical rate or selectivity rule. **Suggested text:** “For HA + B ⇌ A⁻ + BH⁺, \(K=K_a(\mathrm{HA})/K_a(\mathrm{BH^+})=10^{\mathrm{p}K_a(\mathrm{BH^+})-\mathrm{p}K_a(\mathrm{HA})}\) when the constants use activities in the same solvent and consistent standard states. Rounded tabular values give an estimate. This predicts equilibrium, not how fast it is reached.” **Confidence: high.**

2. `examples[0]` — The acetylide and ammonia are the correct products, and NaNH₂ in liquid NH₃ at the stated temperature is standard. The familiar tabular pKas should not be presented as measurements in liquid ammonia. **Suggested addition:** “Use one equivalent of NaNH₂ per terminal alkyne proton under dry conditions. The quoted pKas indicate the direction qualitatively; do not use them to calculate a quantitative liquid-ammonia equilibrium constant. Do not apply an aqueous workup if the acetylide is the desired species: water protonates it back to hex-1-yne.” Neither example requires an R/S or E/Z designation. **Confidence: high.**

3. `fails_when[0–1]` — Both entries identify useful failure modes, but they describe failure to accumulate the desired conjugate base, not failure of proton transfer itself. **Suggested clarification:** “An unfavorable equilibrium gives little product unless a subsequent process consumes it. A protic solvent can also quench the intended base: water converts amide to ammonia and hydroxide, and hydroxide is too weak to generate appreciable acetylide in water.” **Confidence: high.**

4. `related[1]` — `step-of` is appropriate for the deprotonation event, but “a base chosen by pKa” omits what makes enolate formation *kinetic*. **Suggested note:** “α-Proton removal forms the enolate; a sufficiently strong, bulky base at low temperature commonly favors rapid removal at the less hindered site, with little equilibration.” The other two `step-of` links are appropriate for the usual acid- or base-catalyzed tautomerization and the alkylation sequence beginning with a terminal alkyne, respectively. **Confidence: high.**

## Claims I couldn't verify

None.
