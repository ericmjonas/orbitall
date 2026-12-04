# ChatGPT (gpt-6.2-astra): review of amide-hydrolysis

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/amide-hydrolysis.yaml`](../../reactions/v1/amide-hydrolysis.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 42 s (2336 input and 1384 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `steps[4]` — “Protonating the amine makes the reaction irreversible” confuses an acid–base equilibrium with an irreversible elementary step. The important point is that the concentration of nucleophilic free amine is very low in strongly acidic solution. **Corrected text:** “After collapse, proton transfer gives the neutral carboxylic acid and the ammonium ion. Trapping the amine in its protonated form strongly favors hydrolysis in aqueous acid; the reaction is effectively irreversible under the preparative conditions.” The `proton-transfer` tag is correct. **Confidence: high.**

2. `examples[1].notes` — “Expels NH₂⁻ only as it is protonated by water” conflates two descriptions of leaving-group departure and asserts a proton-transfer timing that is not necessary to explain the result. If nitrogen is protonated as it departs, the departing species is NH₃, not NH₂⁻. **Corrected text:** “Hydroxide adds to benzamide to form PhC(O⁻)(OH)NH₂. Collapse and proton transfer give benzoate and ammonia. In formal stepwise arrow-pushing, collapse gives PhCO₂H and NH₂⁻, followed immediately by proton transfer from the acid to NH₂⁻. This bookkeeping does not require free NH₂⁻ to persist in water.” **Confidence: high.**

3. `examples[1].product`, `examples[1].reagents` — The listed sequence includes acid workup, but the main product field describes the mixture *before* workup. Acidification changes the form of both products still in solution. **Corrected text:** “Reflux with aqueous NaOH: sodium benzoate and NH₃. Optional subsequent acidification: benzoic acid precipitates on cooling, and any ammonia remaining in solution is protonated to NH₄⁺.” **Confidence: high.**

## Suggestions

1. `summary`, `fails_when` — The reactivity ranking and heating requirement are useful for the two examples, but “least reactive acyl derivatives” and “needs” are too broad. **Suggested text:** “Ordinary, unactivated amides are among the least reactive common neutral carboxylic acid derivatives because of amide resonance and the poor leaving ability of unprotonated nitrogen. Preparative hydrolysis commonly uses prolonged heating with aqueous acid or base. These conditions are unsuitable if other groups cannot tolerate the chosen medium.” This need not apply to strained β-lactams or enzyme-catalyzed hydrolysis. **Confidence: high.**

2. `examples[0].reagents`, `examples[1].reagents` — Aqueous HCl at reflux and aqueous NaOH at reflux are appropriate. Concentration alone does not specify equivalents. **Suggested addition:** “Use sufficient HCl to retain the liberated aniline as anilinium chloride; basify if free aniline is wanted. Basic hydrolysis consumes one equivalent of OH⁻ per amide group in forming the carboxylate; excess base is commonly used.” Neither example has a stereocenter or an alkene requiring a stereochemical label. **Confidence: high.**

3. `steps[0]`–`steps[3]`, `steps` — The listed primitives and their order are appropriate for **acidic** hydrolysis. The named tetrahedral intermediate is an intermediate, not a transition state. **Suggested addition:** “O-protonation preserves N-to-C conjugation; important resonance contributors place the positive charge on O or N. Water addition gives a tetrahedral oxonium ion. Solvent-mediated proton transfers convert its –OH₂⁺ to –OH and protonate nitrogen. Collapse then releases a neutral nitrogen species and gives a protonated carboxylic acid.” Label this sequence “acidic hydrolysis”; for the basic example the formal sequence is `nucleophilic-addition`, `tetrahedral-collapse`, `proton-transfer`, without initial carbonyl protonation. **Confidence: high.**

4. `outcome.stereochemistry` — Retention at an unaffected stereocenter is the right default, but retention of spatial arrangement does not guarantee retention of an R/S descriptor. **Suggested text:** “Acyl substitution breaks the acyl C–N bond and does not itself invert a neighboring stereocenter. Reassign CIP priorities in the product. An enolizable α-stereocenter may lose stereochemical purity under the hydrolysis conditions.” **Confidence: high.**

5. `competes_with` — Hydrolysis of a coexisting ester is a valid warning; “other acyl derivatives … react faster” should not be read as a universal rate ranking. **Suggested text:** “More labile acyl groups, often including esters, may hydrolyze before the targeted amide. Check functional-group compatibility with the particular acid or base.” **Confidence: high.**

6. `evidence[0]`, `evidence[1]` — Both refer to established types of experimental result, but the conditions and the object of the isotope measurement matter. **Suggested text:** “NMR studies of simple amides in strongly acidic media support preferential O-protonation. Carbonyl-oxygen exchange with solvent has been observed in *recovered, unhydrolyzed amide* during partial hydrolysis. This supports reversible water or hydroxide addition: a tetrahedral adduct can return to amide with the other oxygen as its carbonyl oxygen.” Merely detecting solvent oxygen in the acid product would not demonstrate exchange in the substrate. **Confidence: high.**

7. `related` — The four relation types are defensible as written: ester saponification is a useful `contrast` in reactivity; amide hydrolysis is a `step-of` complete nitrile hydrolysis; anhydride acyl substitution is a `contrast`, not the microscopic reverse of hydrolysis; and acidic ester hydrolysis is a substrate-class `variant`. **Suggested clarification for the anhydride note:** “Acetic anhydride can acetylate aniline to make the acetanilide used in example 0.” Not every anhydride substitution installs an acetyl group on nitrogen. **Confidence: high.**

## Claims I couldn't verify

None.
