# ChatGPT (gpt-6.2-astra): review of acid-chloride-aminolysis

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/acid-chloride-aminolysis.yaml`](../../reactions/v1/acid-chloride-aminolysis.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 31 s (2201 input and 1026 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary` — “The tertiary amine base is not [a nucleophile]” confuses its intended role with its chemical capability. A tertiary amine can attack an acid chloride to form an acylammonium ion; it need not do so for the reaction shown to work. **Corrected text:** “Methylamine supplies the nitrogen of the product amide. Et₃N is added as an acid scavenger.” **Confidence: high.**
2. `summary` — “The product amide is at the bottom of the reactivity ladder, so it doesn't react further” makes an unconditional claim from a relative reactivity trend. **Corrected text:** “The amide carbonyl is much less susceptible to nucleophilic acyl substitution than the acid chloride, and the amide nitrogen is much less nucleophilic than the starting amine. The reaction normally stops at the amide under these conditions.” **Confidence: high.**
3. `evidence[0]` — Acid chlorides do ordinarily undergo aminolysis much more readily than comparable esters, but that observation does not establish a tetrahedral intermediate or show that the rate is controlled by leaving-group departure. Changing Cl to OR changes the electrophilicity of the carbonyl as well as the leaving group. **Corrected text:** “Acid chlorides readily acylate amines under mild conditions in which comparable unactivated esters react much more slowly. This reactivity comparison is consistent with nucleophilic acyl substitution but does not distinguish a stepwise pathway from a concerted one.” **Confidence: high.**
4. `related[3]` — Making a Weinreb amide “this way” is possible, but Weinreb ketone synthesis is not a usual `next-step` for the products of this entry. Neither example gives a Weinreb amide. **Corrected text:** “Omit the generic `next-step` link. For a variant using N,O-dimethylhydroxylamine to give an N-methoxy-N-methylamide, Weinreb ketone synthesis is a valid `next-step`.” **Confidence: high.**

## Suggestions

1. `outcome.stereochemistry` and `examples[1].product` — The **S** product is correct. Make explicit that retention of spatial arrangement at carbon does not by itself guarantee retention of an R/S descriptor. **Suggested addition:** “In this example the priorities at the stereocenter are N > phenyl > methyl > H both before and after acylation: N outranks C, and the phenyl ipso carbon outranks the methyl carbon at the next comparison. Thus the single (S) enantiomer gives the (S) amide.” The first example has no stereocenter; neither example needs an E/Z label. **Confidence: high.**
2. `steps[0–2]` — The three primitives, their order, and the protonated amide are appropriate for the pathway drawn. The first intermediate’s charges and the possibility of a different proton-transfer order are worth showing. **Suggested addition:** “In the stepwise model, attack by neutral amine gives a tetrahedral intermediate with O⁻ and N⁺. As drawn, collapse precedes deprotonation; alternatively, base can deprotonate the tetrahedral intermediate before it collapses.” **Confidence: high.**
3. `summary`, `examples[0].reagents`, and `fails_when[0]` — The acid-scavenging rationale is correct. “Half of the amine is lost” is a useful stoichiometric limit under the stated HCl-trapping assumption, not a universal measured yield or a prediction of no reaction. **Suggested text:** “For each equivalent of acid chloride, supply one equivalent of free amine for incorporation and one equivalent of base capacity for acid neutralization. If the amine serves both roles, use two equivalents. With only one equivalent and no other acid scavenger, formation of ammonium chloride ordinarily prevents full conversion.” **Confidence: high.**
4. `examples[1].notes` and `competes_with[0]` — The biphasic conditions are appropriate, and hydrolysis is the right competitor. “Faster than water or hydroxide” is best understood as effective competition under the preparative conditions, not as a general ordering of rate constants. **Suggested text:** “Aqueous NaOH keeps the amine available as the free base. With good mixing and controlled addition of benzoyl chloride, benzoylation can outcompete hydrolysis; some acid chloride can nevertheless be lost to benzoate.” **Confidence: high.**

## Claims I couldn't verify

None.
