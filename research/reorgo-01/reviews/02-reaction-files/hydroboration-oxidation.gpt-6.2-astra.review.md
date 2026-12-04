# ChatGPT (gpt-6.2-astra): review of hydroboration-oxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/hydroboration-oxidation.yaml`](../../reactions/v1/hydroboration-oxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 40 s (2267 input and 1568 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “A new stereocenter forms as a racemate” treats racemate formation as automatic. A racemate is a mixture of **products**, not a property of a stereocenter. Some alkenes give achiral products; for a substrate that already has a stereocenter, attack on opposite faces can give diastereomers in unequal amounts. **Corrected text:** “H and OH add syn. Oxidation replaces C–B by C–O with retention of configuration at the migrating carbon. With achiral reagents, addition to the two enantiotopic faces of an achiral alkene gives a racemate if the product is chiral.” **Confidence: high.**

2. `steps[0]` → `steps[1]` — The mechanism shows one B–H addition, then proceeds to an oxidation sequence that assumes a trialkylborane. One addition of BH₃ gives R–BH₂, not R₃B. The origin of the hydroperoxide anion is also missing. **Corrected text:** “With BH₃ and sufficient unhindered alkene, the two remaining B–H bonds can each hydroborate another alkene, giving R₃B (`concerted-addition` each time). On addition of aqueous NaOH and H₂O₂, hydroxide deprotonates hydrogen peroxide to form HOO⁻ (`proton-transfer`). HOO⁻ then adds to boron (`nucleophilic-addition`).” The existing four-center transition state, tetracoordinate borate intermediate, and subsequent `1-2-shift` with O–O cleavage are correctly identified. **Confidence: high.**

3. `fails_when[0]` — Listing a carboxylic acid or aldehyde as a failure condition implies that the alkene cannot undergo hydroboration. The issue is competing consumption of borane and loss of functional-group selectivity. **Corrected text:** “An unprotected carboxylic acid or aldehyde can consume BH₃ and itself be reduced; do not assume selective hydration of the alkene with that group left intact.” **Confidence: high.**

## Suggestions

1. `examples[0].product` — “(±)-trans-2-methylcyclohexan-1-ol” is correct for the major product. **Suggested addition:** “The new H at C2 is **cis to OH** at C1, so the methyl at C2 is **trans to OH**. The pair is (1R,2R) and (1S,2S).” The CIP orders are OH > path through C2 > path through C6 > H at C1, and path through C1 > path through C3 > methyl > H at C2. **Confidence: high.**

2. `summary`, `outcome.regiochemistry`, `competes_with[0]` — The less-substituted-carbon rule is the right prediction for the examples, but it predicts a preference, not an exclusive outcome. “A minor amount” also need not describe every unsymmetrical alkene. **Suggested text:** “For typical unsymmetrical alkenes, B, and ultimately OH, preferentially bonds to the less substituted carbon. Regioselectivity depends on the alkene and borane and can be poor when the alkene carbons are similarly substituted.” “Without a carbocation, so nothing rearranges” should specifically mean **no carbocation skeletal rearrangement**; the oxidation itself requires a migration. **Confidence: high.**

3. `steps[3]` — Cleavage of the borate ester is correct, and `ligand-exchange` is a suitable net tag. **Suggested addition:** “Aqueous hydrolysis of B(OR)₃ replaces B–OR bonds by B–OH bonds, with proton transfer furnishing ROH. The C–O bond made in the migration stays intact.” No separate acidic workup is required to draw the neutral alcohol from aqueous NaOH. **Confidence: high.**

4. `examples[1]` — Hexan-1-ol is the correct major product and is achiral. The stated selectivity trend, including a few percent of hexan-2-ol with BH₃, is consistent with the established behavior of simple terminal alkenes. **Suggested addition:** “Unlike BH₃, 9-BBN has only one B–H bond per boron, so one boron equivalent hydroborates one equivalent of hex-1-ene.” The listed THF hydroborations followed by aqueous alkaline peroxide are standard; 0 °C to room temperature is reasonable for the main example. **Confidence: high.**

5. `evidence[0]` — The unrearranged product is the expected observation, but “so no free carbocation forms” is too strong as an inference from product identity alone. **Suggested text:** “Formation of 3,3-dimethylbutan-1-ol without skeletal rearrangement argues against a freely rearranging carbocation. The cis relationship of D and OH in cyclic-alkene deuterioboration–oxidation independently supports syn addition.” The latter is an established stereochemical labeling result. **Confidence: high.**

6. `safety[0]` — Flammability and hydrogen evolution are correctly noted, but the line does not distinguish the moisture-sensitive hydroboration stage from the deliberately aqueous oxidation. **Suggested addition:** “Keep water away during hydroboration. Residual B–H bonds can evolve flammable H₂ on aqueous workup, and alkaline peroxide oxidation can be exothermic.” **Confidence: high.**

## Claims I couldn't verify

`evidence[0]` — I recognize the unrearranged-skeleton result as a standard feature of alkene hydroboration, but I cannot identify a specific experimental report for the named 3,3-dimethylbut-1-ene example. Its predicted product is chemically sound.
