# ChatGPT (gpt-6.2-astra): review of boc-protection

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/boc-protection.yaml`](../../reactions/v1/boc-protection.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 31 s (2087 input and 1258 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary` — “The nitrogen is no longer basic or nucleophilic” treats a large **decrease** in reactivity as its complete loss. **Corrected text:** “Delocalization of the nitrogen lone pair into the carbonyl makes a neutral carbamate nitrogen much less basic and nucleophilic than the starting amine. It therefore does not behave like a free amine under ordinary synthetic conditions.” **Confidence: high.**
2. `summary` — “The Boc group survives base, nucleophiles and hydrogenation” is too broad. Compatibility with ordinary basic conditions does not imply compatibility with strongly nucleophilic reagents that can attack a carbamate carbonyl. **Corrected text:** “Boc is generally stable to mild base, many common nucleophiles, and routine catalytic hydrogenation. It is readily cleaved with acid, for example TFA.” **Confidence: high.**
3. `examples[1].notes` — “Alcohols need DMAP” makes one useful catalyst a requirement. The relevant fact for this example is the **relative rate** of N- and O-acylation without activation. **Corrected text:** “Under ordinary uncatalyzed conditions, the free amine reacts much faster than the neutral alcohol. DMAP can promote O-Boc formation, but it is not the only way to activate an alcohol toward Boc protection.” **Confidence: high.**
4. `related[1].relation` — `variant` identifies ordinary acid chloride aminolysis as another Boc protection. The note correctly identifies a shared mechanism, but an ordinary carboxylic acid chloride gives an amide, not a Boc carbamate. **Corrected text:** `relation: contrast`; note: “Both are nucleophilic acyl substitutions. The acid chloride expels chloride and gives an amide; Boc₂O expels tert-butyl carbonate and gives a carbamate.” **Confidence: medium** (the classification depends on whether the file groups reactions by transformation or by mechanism).

## Suggestions

1. `steps[0]` and `examples[0].reagents` — “The amine nitrogen adds” is correct for the **free amine**, not for the ammonium salt actually listed. **Add:** “For the hydrochloride, provide at least one equivalent of Et₃N to neutralize the HCl equivalent and make free amine available (`proton-transfer`). The free amine then attacks either of the equivalent Boc₂O carbonyls, giving a zwitterionic tetrahedral intermediate with O⁻ and N⁺.” Boc₂O/Et₃N in CH₂Cl₂ at room temperature is appropriate; no special workup is needed to form the carbamate. **Confidence: high.**
2. `steps[1–3]` and `evidence[0]` — The stated collapse, fragmentation and deprotonation are a valid formal route, and the primitive tags fit it. The evidence line is also sound: CO₂ evolution is established. It does **not**, however, establish that free tert-butoxide forms before proton transfer. **Add:** “Collapse as drawn gives an N-protonated carbamate and tert-butyl carbonate anion. Proton transfer to the carbonate can instead precede CO₂ loss, giving tert-butyl hydrogen carbonate, which decomposes to tert-butanol and CO₂. The net byproducts for protection of a free amine are tert-butanol and CO₂.” **Confidence: high.**
3. `outcome.stereochemistry` and `examples[0]` — The stated retention and both **(S)** labels are correct. **Add:** “At Cα the priorities before and after protection are N > ester carbonyl carbon > benzyl CH₂ > H: the tied carbon atoms compare as [O,O,O] versus [C,H,H]. Neither the arrangement nor the priority order changes, so the specified L ester gives the single (S) product, not a racemate.” The general principle is retention of the arrangement at an unaffected stereocenter; retention of an R/S *label* requires checking priorities. **Confidence: high.**
4. `outcome.regiochemistry`, `examples[1]` and absent `competes_with` — The N-Boc product of ethanolamine is correctly named and is achiral. The selectivity statement should give its conditions. **Add:** “With free ethanolamine and about one equivalent of Boc₂O under mild conditions, N-protection predominates and the OH remains free. With excess reagent and acyl-transfer catalysis, O-carbonate formation can compete. In aqueous media, hydrolysis of Boc₂O can also consume reagent.” Both listed solvent options are reasonable. **Confidence: high.**
5. `fails_when` — The warning about slow reaction of electron-poor anilines is reasonable, but omits a more fundamental substrate limit. **Add:** “Ordinary Boc protection applies to primary and secondary amines. A tertiary amine has no N–H proton to lose and cannot furnish the neutral N-Boc carbamate by this sequence.” **Confidence: high.**
6. `related[0]` and `related[2]` — `reverse` and `contrast`, respectively, are appropriate. **Add to `related[0]`:** “Acidic Boc deprotection reverses the *net protecting-group transformation*; it is not the microscopic reverse of aminolysis of Boc₂O and does not regenerate Boc₂O.” **Confidence: high.**

## Claims I couldn't verify

None.
