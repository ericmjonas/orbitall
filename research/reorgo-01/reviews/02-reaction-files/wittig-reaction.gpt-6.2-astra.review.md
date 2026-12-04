# ChatGPT (gpt-6.2-astra): review of wittig-reaction

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/wittig-reaction.yaml`](../../reactions/v1/wittig-reaction.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 42 s (2717 input and 1488 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `evidence[1]` — “The E/Z ratio … matches the cis/trans ratio” has the correspondence backwards for the 1,2-disubstituted alkenes under discussion. It also makes an experimental correlation sound universal: the oxaphosphetane ratio initially formed need not be the ratio that fragments. **Corrected text:** “For an aldehyde and an ylide Ph₃P=CHR, stereospecific cycloreversion takes the oxaphosphetane with the two carbon substituents cis to Z alkene, and the trans isomer to E alkene. In the absence of stereochemical drift, the initial cis:trans ratio therefore matches the product Z:E ratio.” **Confidence: high.**

2. `steps[2]` — “For unstabilized ylides” gives the wrong boundary for dispensing with a discrete betaine. The important qualification is the absence of coordinating lithium salts, not just the class of ylide. This matters because the file itself uses n-BuLi with a phosphonium bromide, which leaves LiBr in the mixture. **Corrected text:** “Under lithium-salt-free conditions, draw an asynchronous [2+2] cycloaddition directly to the oxaphosphetane, without a discrete betaine. This model applies to stabilized as well as unstabilized ylides. Lithium salts can alter the pathway and stereoselectivity. Where oxaphosphetane formation is kinetically controlled and there is no subsequent stereochemical drift, this step sets the product ratio.” Keep `cycloaddition` for that concerted pathway. **Confidence: high.**

3. `fails_when[0]` — “The Horner–Wadsworth–Emmons reaction is used instead” suggests a general remedy for an unreactive ketone. A stabilized phosphonate anion can be more reactive than the corresponding stabilized phosphorane, but hindered ketones can be difficult HWE substrates too. **Corrected text:** “Stabilized ylides can react slowly or not at all with ketones, particularly hindered ones. For an electron-poor target alkene, consider the corresponding HWE olefination, but check precedent for the ketone.” **Confidence: high.**

4. `steps[0]` — “Displaces bromide from an alkyl halide” conflates a bromide with the whole halide class and leaves an important SN2 restriction unstated. **Corrected text:** “Ph₃P attacks an SN2-reactive alkyl halide, typically a methyl or primary bromide or iodide, displacing halide to give the phosphonium salt. For subsequent ylide formation, the P-bound carbon must retain a hydrogen.” The `backside-substitution` tag is correct. **Confidence: high.**

## Suggestions

1. `summary`, `outcome.regiochemistry` — “Exactly where the C=O was” correctly identifies the carbonyl **carbon**, but does not identify the other alkene carbon. **Addition:** “The carbonyl carbon retains its carbon substituents and becomes double-bonded to the ylide carbon; the carbonyl oxygen ends up in the phosphine oxide. Thus a specified carbonyl–ylide pair fixes the alkene connectivity without a choice of β-elimination sites.” **Confidence: high.**

2. `summary`, `steps[1]`, `fails_when[1]` — In situ generation and quenching by acidic groups are important for unstabilized ylides, but neither is universal. In particular, `examples[2]` uses a preformed reagent. **Addition:** “When starting from a phosphonium salt, provide a base equivalent to remove the P-bound carbon’s proton before adding the carbonyl substrate. Choose the base for the acidity of the particular salt. An acidic group can consume the base or protonate a basic ylide; a preformed stabilized ylide avoids the strong-base generation step and can tolerate some protic functionality.” `proton-transfer` is correct. **Confidence: high.**

3. `examples[0–2]`, `outcome.stereochemistry`, `steps[3]` — The named products and major-isomer assignments are correct. **Addition:** “Cyclohexanone gives the exocyclic =CH₂ product, which has no E/Z descriptor. In PhCH=CHMe, Ph and Me each outrank H on their respective carbons; those groups are on the same side in the major Z product. In PhCH=CHCO₂Et, Ph and CO₂Et each outrank H; they are on opposite sides in ethyl (E)-cinnamate.” None of the three examples creates an R/S center. The reverse `cycloaddition` tag is appropriate for fragmentation; the simple cis-to-Z mnemonic refers to the two non-H substituents in the aldehyde/Ph₃P=CHR case. **Confidence: high.**

4. `examples[0].notes`, `related[2].note` — The dehydration comparison is sound for this substrate, not a general rule for relocating a double bond. **Addition:** “For cyclohexanone, CH₃MgBr followed by aqueous workup gives 1-methylcyclohexan-1-ol. Ordinary acid-catalyzed dehydration favors the endocyclic 1-methylcyclohex-1-ene; Wittig methylenation fixes the exocyclic linkage instead.” **Confidence: high.**

5. `competes_with[1]`, `related[0].note` — Lithium salts are a condition affecting selectivity, not a competing product, and HWE E-selectivity is a tendency. **Suggested text:** “Formation of the other alkene geometrical isomer competes when E/Z isomerism is possible; lithium salts can erode the usual Z preference of unstabilized ylides.” For HWE: “A phosphonate-anion olefination, commonly E-selective with stabilized phosphonates, giving a phosphate salt by-product.” The relation types `variant`, `uses` and `contrast` are all appropriate for the links as described. **Confidence: high.**

## Claims I couldn't verify

None. Low-temperature ^31P NMR observation of oxaphosphetanes and their conversion to alkene and triphenylphosphine oxide on warming are established experimental results associated with Vedejs and coworkers. The problem with the second evidence line is its ratio assignment and scope, not the existence of stereospecific oxaphosphetane fragmentation.
