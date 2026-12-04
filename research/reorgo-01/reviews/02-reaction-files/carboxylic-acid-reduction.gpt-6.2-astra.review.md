# ChatGPT (gpt-6.2-astra): review of carboxylic-acid-reduction

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/carboxylic-acid-reduction.yaml`](../../reactions/v1/carboxylic-acid-reduction.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 52 s (2282 input and 1578 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `fails_when[1]` — “With BH₃, the molecule has alkenes, which are hydroborated.” An alkene is a competing site for borane, not a reason the acid cannot be reduced. Nor is alkene hydroboration inevitable under all acid-reduction conditions. **Correction:** Move this to `competes_with`: “BH₃ can also hydroborate an alkene. If the alkene must be retained, selectivity depends on the substrate, borane charge and reaction conditions.” **Confidence: high.**

2. `evidence[0]` — “One equivalent of H₂ is given off before any reduction.” The stoichiometry is right **per mole of CO₂H groups undergoing protonolysis**. The timing claim is too strong: protonolysis precedes carbonyl reduction for an individual acid group in the mechanism shown, but that does not require all the acid in the flask to undergo protonolysis before any carbonyl is reduced. **Correction:** “Reaction of the acid O–H group with hydride evolves one equivalent of H₂ per CO₂H group. This accounts for hydride consumption in addition to the hydride needed to reduce the carbonyl.” **Confidence: high.**

## Suggestions

1. `outcome.stereochemistry` — “An α-stereocenter is not touched” correctly indicates that no bond at Cα is broken in the depicted mechanism. It does not guarantee retention of an **R/S label**: replacing CO₂H by CH₂OH can change CIP priorities or even make two substituents identical. **Addition:** “The carboxyl carbon becomes CH₂OH, not a new stereocenter. In the absence of epimerization, the spatial arrangement at Cα is retained; reassess stereogenicity and CIP priorities in the product.” Both named substrates and both products are achiral, with no E/Z assignment. **Confidence: high.**

2. `steps[1–3]` — The addition–collapse–addition sequence and its primitive tags are appropriate for the textbook LiAlH₄ mechanism. The important distinction is between reduction of an **Al-bound carboxylate** and attack on a free carboxylate ion. Likewise, “giving the aldehyde” does not mean that free aldehyde accumulates. **Addition:** “These steps depict the net changes at the acyl carbon; the aldehyde intermediate can remain coordinated and is reduced more readily than the carboxylate precursor, so it is not normally isolable.” The proton-transfer tags for protonolysis and final workup are also suitable. **Confidence: high.**

3. `examples[1].reagents`, `examples[1].notes` — The structures and para substitution are correct: the free acid becomes CH₂OH and the methyl ester remains CO₂Me. BH₃·THF is a suitable reagent, but the preference is kinetic, not ester immunity. **Addition:** “Use dry THF and a controlled amount of BH₃·THF sufficient for acid reduction; avoid a large excess or prolonged exposure if the ester must survive. Workup releases the alcohol from boron.” **Confidence: high.**

4. `summary`, `fails_when[0]`, `related[1].note` — “NaBH₄ doesn't reduce acids” is the appropriate prediction for **ordinary, unactivated NaBH₄ conditions**. **Addition:** “The acidic proton consumes borohydride with H₂ evolution, and the resulting carboxylate is resistant to reduction by ordinary NaBH₄. Systems that deliberately activate the acid or generate borane from borohydride are different reagents in practice.” **Confidence: high.**

5. `evidence[1]` — The useful established observation is that borane can reduce a free carboxylic acid preferentially to an ester. That is consistent with acyloxyborane formation, but a rate preference alone does not establish a particular hydride-transfer mechanism. **Correction/addition:** “BH₃ can reduce CO₂H while leaving CO₂Me intact under controlled conditions. This is consistent with rapid acid–borane protonolysis and subsequent reduction of the acyloxyborane-derived acyl group. LiAlH₄ readily reduces esters and is not the corresponding acid-selective reagent.” **Confidence: high.**

6. `examples[0].reagents`, `safety[0]` — Benzoic acid to benzyl alcohol with LiAlH₄ in dry THF is correct; reflux is workable, not a universal requirement. “Then aqueous acid workup” names the final operation but could be misread as an instruction to add acid directly to excess active hydride. **Addition:** “Cool and use an approved, controlled quench for residual reagent before completing aqueous workup. Allow for heat and flammable H₂ evolution during acid addition to the reagent as well as during quenching.” **Confidence: high.**

7. `related[3]` — `previous-step` is a valid **synthetic sequence** provided the carboxylation includes workup. **Addition to note:** “Grignard addition to CO₂ followed by acidic workup makes the carboxylic acid; the subsequent hydride reduction is a separate operation under dry conditions.” The ester-reduction `variant` and the two `contrast` links are appropriate as described. **Confidence: high.**

## Claims I couldn't verify

- `evidence[1]`: I recognize the borane acid-over-ester chemoselectivity, but not the unqualified phrase “the opposite of LiAlH₄'s order” as a specific experimental rate comparison. Rapid consumption of LiAlH₄ by an acid proton is not a measurement of the rate of reduction at the acyl carbon. I would not present the inverse ordering as experimental evidence without a source specifying what was compared.
- `examples[1]`: The transformation and stated temperature range are chemically credible. I cannot confirm the exact substrate and conditions as a documented preparation, as distinct from a teaching example of an established selectivity.
