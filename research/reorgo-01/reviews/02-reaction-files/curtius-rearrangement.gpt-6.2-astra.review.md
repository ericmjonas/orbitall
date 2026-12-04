# ChatGPT (gpt-6.2-astra): review of curtius-rearrangement

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/curtius-rearrangement.yaml`](../../reactions/v1/curtius-rearrangement.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 36 s (2158 input and 1238 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `examples[1].reagents` / `examples[1].product` — The last operation is “then aqueous acid,” but the product is written as the neutral amine. Acidic hydrolysis gives the **1-phenylethan-1-aminium salt**; the stereochemical label is not the error. **Correction:** “Then hydrolyze with aqueous acid; basify on workup to obtain (S)-1-phenylethan-1-amine.” **Confidence: high.**

2. `evidence[1]` — “The thermal reaction gives no C–H insertion products, which a free nitrene would form; photolysis does give them” turns a substrate-dependent mechanistic probe into a universal product prediction. C–H insertion is a *possible* reaction of an acyl nitrene, not an obligatory one. **Correction:** “For suitable acyl azides, C–H insertion products have been observed on photolysis but not in the corresponding thermal rearrangement. This contrast supports concerted migration and N₂ loss in the ordinary thermal Curtius reaction.” Photolysis can also give isocyanate. **Confidence: high.**

3. `fails_when[0]` — A free OH or NH group does not by itself make the rearrangement fail. The isocyanate can form normally; what changes is its fate, particularly if intramolecular trapping makes a favorable ring. **Correction:** Move to `competes_with`: “A suitably placed alcohol or amine can trap the isocyanate intramolecularly, giving a cyclic carbamate or urea instead of the intended external trapping product.” **Confidence: high.**

4. `related[1].relation` — `uses` makes acid chloride **formation** a step of the recorded mechanism. That mechanism starts with an already formed acid chloride, and the DPPA route does not require one at all. **Correction:** `previous-step`, with the note “can supply the starting material for the acid-chloride route.” **Confidence: high.**

## Suggestions

1. `outcome.stereochemistry` / `evidence[0]` / `examples[1]` — Retention is an established result. Specify **retention at the migrating atom**, not a rule that an R/S descriptor must stay the same. Here the labels really are both **S**: the acid priorities are CO₂H > phenyl > methyl > H (the carboxyl carbon compares as O,O,O against C,C,C), and the amine priorities are NH₂ > phenyl > methyl > H. Nitrogen takes the spatial position formerly occupied by the carboxyl carbon. Thus the stated single enantiomer, not a racemate, is expected from the stated enantiomer in the absence of racemization. **Confidence: high.**

2. `steps[0]` / `summary` — The tags correctly describe nucleophilic acyl substitution. The acyl azide is the **product of that substitution** and an intermediate in the overall sequence; the intermediate that actually collapses is the tetrahedral oxyanion. **Addition:** “Azide attacks the acyl carbon; the tetrahedral intermediate reforms C=O and expels chloride.” For the alternative described as “directly from a carboxylic acid,” add that activation is required: with DPPA/base the carboxylate attacks phosphorus, forming a mixed anhydride, and azide substitutes at the acyl carbon. **Confidence: high.**

3. `steps[1]` — The `1-2-shift` tag and isocyanate intermediate are appropriate. **Addition:** “The R–C bonding pair forms the R–N bond to the nitrogen directly attached to the carbonyl, through a concerted migration/N₂-loss transition state.” Do not insert a separate N₂-loss step or a nitrene intermediate. **Confidence: high.**

4. `steps[2]` / `summary` — The tags fit alcohol trapping. The other branches are correct but less fully explained. **Addition:** “Water addition and proton transfer give RNHCO₂H; decarboxylation gives RNH₂. An amine attacks the same isocyanate carbon and, after proton transfer, gives a substituted urea.” The carbon lost as CO₂ **only on the hydrolysis branch** is the original acid carbonyl carbon; it remains in the carbamate and urea. This also explains why the `competes_with` entry is correct: newly formed amine can itself act as the trap. **Confidence: high.**

5. `examples[0]` — The substrate, ethanol trap and product are correctly matched: PhCOCl gives PhNCO and then **PhNHCO₂Et**, not a carbamate with phenyl on oxygen. **Addition:** Make the solvent change explicit: the aqueous acyl-azide formation stage is separate from rearrangement in ethanol; water carried into the trapping stage competes with ethanol. Do not imply that an energetic acyl azide should be isolated dry. **Confidence: high.**

6. `safety` — The stated warnings are sound. **Addition:** “Keep azide waste out of metal plumbing: shock-sensitive heavy-metal azides can form. Do not acidify inorganic azide waste.” Distinguish the acidic **isocyanate hydrolysis** in example 1 from acidification of an azide-containing mixture. **Confidence: high.**

## Claims I couldn't verify

None.
