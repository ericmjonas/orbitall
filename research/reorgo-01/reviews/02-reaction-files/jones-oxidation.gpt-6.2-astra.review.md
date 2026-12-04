# ChatGPT (gpt-6.2-astra): review of jones-oxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/jones-oxidation.yaml`](../../reactions/v1/jones-oxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 24 s (2410 input and 1180 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `examples[0].notes` — “The orange Cr(VI) turns green Cr(III) … which shows when the oxidation is done.” Green Cr(III) can appear while substantial alcohol remains. Loss of orange shows consumption of **oxidant**, not exhaustion of **substrate**. Corrected text: “As oxidant is consumed, green Cr(III) forms. When adding Jones reagent in portions, persistence of the orange Cr(VI) color after mixing indicates excess oxidant; check substrate conversion separately if needed.” **Confidence: high.**

2. `outcome.regiochemistry` — “Only the carbinol carbon is oxidized” and “tertiary alcohols don't react” are too broad. The carbinol C–H requirement explains selectivity for the *alcohol-to-carbonyl step*; it does not establish that other oxidizable groups are inert or that a tertiary alcohol is stable to aqueous acid. Corrected text: “For a simple primary or secondary alcohol, oxidation occurs at the carbinol carbon: primary alcohols normally give carboxylic acids via aldehydes, and secondary alcohols give ketones. Tertiary alcohols lack the carbinol C–H needed for this oxidation, although they can undergo acid-promoted reactions such as dehydration.” **Confidence: high.**

## Suggestions

1. `steps[0]`, `steps[1]`, `steps[3]` — The sequence and the E2-like elimination tag are right. “Adds to Cr=O” would teach the electron flow more clearly if it identified the attacked atom, and the second esterification involves the same proton transfers as the first. Corrected text: “The alcohol oxygen attacks **chromium(VI)**; proton transfers and loss of water give a chromate ester. In the E2-like step, water abstracts the carbinol H as the C–H electrons form C=O and the O–Cr bond breaks. This step gives Cr(IV), not the final green Cr(III). For an aldehyde hydrate, esterification of one OH and the same elimination give the acid.” Use `[ligand-exchange, proton-transfer, concerted-elimination]` for the combined step in `steps[3]`. **Confidence: high.**

2. `steps[2]`, `steps[3]`, `related[2]` — Hydration and its `uses` link are correct, but only the primary-alcohol pathway requires these steps. Corrected text for `steps[2]`: “For a primary alcohol, the aldehyde undergoes reversible acid-catalyzed hydration: protonation of the carbonyl oxygen, water addition at carbon, and deprotonation give the geminal diol. The secondary-alcohol pathway ends at the ketone.” The existing hydration primitives are suitable. **Confidence: high.**

3. `competes_with` — “Stopping partly at the aldehyde, or forming esters” lists possible outcomes without distinguishing them from the normal aqueous Jones outcome. Corrected text: “With sufficient oxidant in aqueous Jones conditions, the aldehyde normally proceeds to the acid; insufficient oxidant can give incomplete conversion rather than a selective aldehyde synthesis. In some primary-alcohol oxidations, aldehyde and unreacted alcohol form a hemiacetal, which can itself be oxidized to an ester.” **Confidence: high.**

4. `examples[0]`, `examples[1]`, `outcome.stereochemistry` — Both substrate–product pairs, names, reagent systems and temperatures are appropriate. The cis/trans example could make the stereochemical result explicit. Corrected addition: “Both cis- and trans-4-tert-butylcyclohexan-1-ol give the same achiral 4-tert-butylcyclohexan-1-one. Oxidation removes the C1 substituent-face distinction; the two ring paths from C4 are equivalent. The product is not a racemate.” Butan-1-ol and butanoic acid are also achiral. No R/S or E/Z labels are needed in either example. The warning about possible epimerization applies to a stereogenic α-carbon that can enolize. **Confidence: high.**

5. `examples[0].reagents`, `examples[1].reagents`, `safety` — The reagent lists and cooling precaution are sound, but neither example specifies oxidant sufficiency or workup. Corrected addition: “Allow for two successive two-electron oxidations for primary alcohol → acid, versus one for secondary alcohol → ketone. After conversion, carefully quench residual Cr(VI), commonly with 2-propanol, before product isolation. Collect chromium-containing waste as hazardous waste.” The two-electron accounting does **not** mean two molar equivalents of CrO₃ per primary alcohol. **Confidence: high.**

6. `evidence[0]`, `evidence[1]` — Both observations are established. The classic Westheimer chromic-acid isotope-effect result concerns alcohol oxidation, notably that of 2-propanol; it need not be generalized to every substrate or to the entire alcohol-to-acid sequence. Corrected text: “A primary kinetic isotope effect on replacing the carbinol H of 2-propanol by D implicates C–H cleavage in the rate-limiting oxidation step under the conditions studied.” Dry PCC oxidation to aldehydes is a valid contrast; as the file says, it is **consistent with**, not independent proof of, the hydrate pathway. **Confidence: high.**

## Claims I couldn't verify

None.
