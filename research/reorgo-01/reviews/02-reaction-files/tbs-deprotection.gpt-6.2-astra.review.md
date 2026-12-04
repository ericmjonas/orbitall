# ChatGPT (gpt-6.2-astra): review of tbs-deprotection

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/tbs-deprotection.yaml`](../../reactions/v1/tbs-deprotection.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 27 s (2142 input and 1039 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `fails_when[0]` — “Other silicon groups … are cleaved too” is too broad. Even among silyl **ethers**, different cleavage rates can permit selective removal of TBS; the mere presence of silicon does not predict cleavage. **Corrected text:** “Other fluoride-labile groups may also react. TIPS and TBDPS ethers are often slower to cleave than TBS ethers, so selective deprotection may be possible, but it depends on the substrate and conditions.” **Confidence: high.**
2. `steps[0–1]` — The electron flow shown is a suitable textbook account, but the two tags conflict with the supplied definition of `ligand-exchange`, which explicitly covers substitution at Si *instead of splitting it into addition and loss*. **Corrected text:** Use one step tagged `[ligand-exchange]`: “Fluoride attacks silicon; in the usual associative mechanism, the resulting pentacoordinate fluorosilicate loses alkoxide by Si–O cleavage, forming TBSF.” Keep the subsequent `[proton-transfer]` step. The combined tag does not imply a concerted mechanism. **Confidence: high.**
3. `evidence[1]` — “The Si–F bond is much stronger than the Si–O bond, which makes the reaction strongly downhill.” The bond-strength comparison is qualitatively sound, but it does not establish the solution free energy for substitution of one anion by another. **Corrected text:** “Formation of a strong Si–F bond favors desilylation. Bond strengths alone do not quantify the driving force in solution; solvation of fluoride and alkoxide also matters.” **Confidence: high.**
4. `fails_when[1]` — “Aqueous acid (AcOH/H₂O or HCl in MeOH)” misclassifies methanolic HCl, which need not be aqueous. Base sensitivity is a reason to *consider* acidic cleavage, not enough to choose it. **Corrected text:** “If basic TBAF conditions damage the substrate, consider acidic cleavage (e.g., AcOH/H₂O or methanolic HCl) or an acidic fluoride reagent such as HF·pyridine, provided the substrate tolerates those conditions.” **Confidence: high.**

## Suggestions

1. `examples[0]`, `outcome.stereochemistry` — The stated `(S)` → `(S)` result is correct. **Suggested addition:** “At C2 the priorities are O > hexyl > methyl > H both before and after cleavage: the hexyl attachment carbon has attached atoms [C,H,H], versus [H,H,H] for methyl. The geometry and the descriptor therefore both stay the same.” The specified single enantiomer gives a single enantiomer, not a racemate. The benzyl ether in `examples[1]` correctly gives achiral benzyl alcohol. **Confidence: high.**
2. `examples[*].reagents`, `steps[2]` — TBAF in THF is standard, and the proton-transfer tag is correct. **Suggested addition:** “Use a stoichiometric amount or a modest excess of TBAF per TBS ether, typically at room temperature, followed by an aqueous workup.” This makes clear that fluoride is consumed and that a proton source, not Si–O cleavage itself, gives the neutral alcohol. **Confidence: high.**
3. `evidence[0]` — The TASF identification is correct and is the stronger evidence line. **Suggested addition:** “The isolable anion in TASF is \([{\rm Me_3SiF_2}]^-\). It demonstrates that pentacoordinate fluorosilicates exist; it is not the alkoxyfluorosilicate proposed during cleavage of a TBS ether.” **Confidence: high.**
4. `competes_with[0]`, `summary` — The side reactions listed are credible exceptions to the usual functional-group tolerance. **Suggested addition:** “AcOH can moderate basicity and protonate the liberated alkoxide, but it also changes fluoride speciation and can alter the cleavage rate.” This presents AcOH as a substrate-dependent option, not a guaranteed remedy. **Confidence: high.**
5. `related[0]` — `reverse` is appropriate for the **net protecting-group transformation**. **Suggested addition:** “Protection reinstalls TBS on the alcohol; ordinary TBS protection is not the microscopic reverse of fluoride cleavage.” Both `contrast` links are appropriate as described. **Confidence: high.**

## Claims I couldn't verify

None.
