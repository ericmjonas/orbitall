# ChatGPT (gpt-6.2-astra): review of swern-oxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/swern-oxidation.yaml`](../../reactions/v1/swern-oxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 48 s (2333 input and 1467 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `fails_when[0]` — It says that activation fails unless the mixture is kept near −78 °C because chlorodimethylsulfonium ion decomposes above about −60 °C. −78 °C is a standard dry-ice-bath temperature, not a requirement. Swern oxidations also work with activation around −60 °C; the extent of competing decomposition depends on both temperature and time. **Corrected text:** “Prepare the activated DMSO cold and use it promptly. Excessive warming or delay before reaction with the alcohol can consume the activated reagent and favor side reactions.” **Confidence: high.**

2. `safety[0]` — “Bleach the glassware” is unsafe as an unqualified instruction. Glassware can still contain acidic or amine-containing residues incompatible with hypochlorite; adding bleach to acidic residues can release chlorine. **Corrected text:** “Work in a functioning fume hood and provide a safe outlet for the evolved gases; do not seal the apparatus. Collect residues as chemical waste. Do not add bleach to the reaction mixture or unquenched glassware; follow the laboratory’s approved cleaning procedure.” The advice in `safety[1]` to mix slowly and cold is correct. **Confidence: high.**

3. `related[0].relation`, `related[1].relation` — PCC and Dess–Martin oxidation give the same carbonyl products, but they are distinct named reactions, not variants of the Swern reaction. Neither proceeds by activated DMSO and a sulfur ylide. **Correction:** Use `contrast` for both; retain the notes comparing reagents and outcomes. The Jones `contrast` is correct for the usual aqueous Jones conditions. **Confidence: high.**

## Suggestions

1. `examples[0].reagents`, `examples[0].solvent` — The order of addition, CH₂Cl₂, and temperature sequence are standard. What is missing is that activation is conducted under dry conditions and that Et₃N is needed for acid neutralization as well as ylide formation. **Suggested addition:** “Use dry CH₂Cl₂. Add DMSO slowly to cold oxalyl chloride, then add the alcohol, then excess Et₃N. Warm after base addition and perform an aqueous workup.” The named transformation is correct: PhCH₂CH₂CH₂OH gives PhCH₂CH₂CHO, **3-phenylpropanal**. Neither structure requires an R/S or E/Z assignment. **Confidence: high.**

2. `steps[0]`–`steps[2]` — The order and primitives are appropriate, but “the oxalyl group leaves” obscures the identity and charge of the leaving group. **Suggested addition:** “O-acylation gives \([{\rm Me_2S^+–O–C(O)–C(O)Cl}]\,{\rm Cl^-}\). Chloride attacks sulfur, displacing chloroglyoxylate, \({\rm ^-O–C(O)–C(O)Cl}\), which fragments to CO₂, CO and Cl⁻. The resulting chlorodimethylsulfonium chloride reacts with ROH to give alkoxydimethylsulfonium chloride and HCl overall.” The gas evolution in `evidence[1]` is an established observation and occurs during activation, not during alcohol oxidation. **Confidence: high.**

3. `summary`, `steps[3]`–`steps[4]`, `evidence[0]` — The file correctly distinguishes the two hydrogen transfers. The isotope argument is useful, but transfer of H to sulfide is more directly demonstrated by the labeling result than is the geometry or intramolecularity of the transition state. **Suggested text for the evidence:** “With DMSO-d₆ and an unlabeled carbinol C–H, the characteristic sulfide is CD₃SCD₂H: base removes D from an S–CD₃ group, and the resulting ylide carbon acquires H from the carbinol carbon. This supports the ylide-transfer mechanism rather than simple abstraction of the carbinol H by Et₃N.” Retain `proton-transfer` followed by `concerted-elimination` and the five-membered **transition state**, not a cyclic intermediate. **Confidence: high.**

4. `outcome.stereochemistry` — The epimerization warning is sound, but changing base should not be taken as a guarantee of stereochemical retention. **Suggested text:** “Oxidation destroys any stereocenter at the carbinol carbon. A stereocenter α to the product aldehyde can epimerize by enolization if it bears H. Hindered iPr₂NEt in place of Et₃N can reduce this risk.” The regiochemical statement, the lack of ordinary carbonyl formation from a tertiary alcohol, and the methylthiomethyl ether side reaction on premature warming are correct. **Confidence: high.**

## Claims I couldn't verify

I recognize the deuterium-labeling result in `evidence[0]` as evidence for the mechanism of **activated-DMSO oxidations**. I cannot confirm that the underlying experiment specifically used **oxalyl chloride** as activator, rather than another activated-DMSO system.
