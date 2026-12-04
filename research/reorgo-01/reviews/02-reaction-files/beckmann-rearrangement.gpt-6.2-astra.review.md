# ChatGPT (gpt-6.2-astra): review of beckmann-rearrangement

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/beckmann-rearrangement.yaml`](../../reactions/v1/beckmann-rearrangement.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 34 s (2206 input and 1313 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `steps[0]` and `steps[1]` — The file tags both activation routes as `proton-transfer` and says water leaves in both. Tosylation forms an O–S bond; the resulting O-tosyl oxime loses tosylate, not water. **Corrected text:** “Acid route: protonate the oxime OH (`proton-transfer`). Sulfonylation route: TsCl and base convert the oxime OH to OTs (`ligand-exchange` at sulfur and `proton-transfer`). The anti group then migrates with its bonding pair as the N–O bond breaks, expelling water or tosylate, respectively, and forming the nitrilium ion (`1-2-shift`).” The departure and migration are concerted; do not insert a separate ionization step. **Confidence: high.**

2. `examples[0].reagents`, `examples[0].solvent`, and `steps[2]` — “Concentrated H₂SO₄, or PCl₅” with “solvent: none” makes the reagents look interchangeable through the water-capture step. Concentrated sulfuric acid can itself be the reaction medium. PCl₅ is a valid activator, but under anhydrous chlorinating conditions the rearranged material can be an imidoyl chloride; hydrolysis is needed to obtain the stated amide. **Corrected text:** “Use concentrated H₂SO₄ as reagent and medium, followed by aqueous workup. Alternatively, activate with PCl₅ under anhydrous conditions, then hydrolyze the imidoyl chloride on aqueous workup.” Label `steps[2]`–`steps[4]` as the water-capture pathway, not a required sequence in the dry PCl₅ medium. **Confidence: high.**

3. `competes_with[0]` — “E/Z isomerization … gives a mixture of amides” makes a possible outcome inevitable. It also does not apply to cyclohexanone oxime, whose two ring paths at the oxime carbon are equivalent. **Corrected text:** “For an unsymmetrical ketoxime, acid-catalyzed E/Z isomerization before migration can erode product selectivity. The amide distribution depends on which isomers undergo rearrangement, not just on whether isomerization occurs.” **Confidence: high.**

4. `related[3].note` — “What happens to the amide in hot acid if the reaction runs too long” suggests that prolonged exposure to the listed rearrangement medium is sufficient for hydrolysis. Hot concentrated acid or oleum is not equivalent to hot aqueous acid. **Corrected text:** Keep `contrast`; use “The amide or lactam can subsequently be hydrolyzed by prolonged heating in aqueous acid.” **Confidence: high.**

## Suggestions

1. `summary`, `outcome.regiochemistry`, and `evidence[0]` — The anti-migration rule and the geometric-isomer evidence are established for the usual stereospecific ketoxime rearrangement. The key geometry is that of the **reacting** isomer. **Suggested text:** “For an unsymmetrical ketoxime that rearranges without prior isomerization, each geometric isomer gives the amide resulting from migration of the group opposite the N–O substituent across C=N.” Specify *ketoxime* rather than implying that every oxime gives an amide; aldoximes commonly undergo dehydration to nitriles. **Confidence: high.**

2. `examples[0].substrate`, `examples[0].product`, and `examples[0].notes` — The assignments are correct. **Suggested addition:** “Phenyl outranks methyl at the oxime carbon: after the directly attached carbon tie, phenyl presents carbon atoms whereas methyl presents hydrogens. At nitrogen, OH outranks the lone pair. Thus phenyl opposite OH is **E**. Phenyl migration gives CH₃C(O)NHPh (acetanilide); methyl migration from the **Z** isomer gives PhC(O)NHCH₃ (N-methylbenzamide).” Neither product has a stereocenter. **Confidence: high.**

3. `outcome.stereochemistry` and `evidence[1]` — Retention is an established experimental result. **Suggested text:** “Migration occurs with retention of spatial configuration **at the migrating atom**. Its R/S descriptor need not remain the same, because the new bond to nitrogen can change CIP priorities.” **Confidence: high.**

4. `steps[2]`–`steps[4]` — The stated carbon attack, imidic acid intermediate, order of proton transfers, and primitive tags are appropriate for aqueous acidic conditions. **Suggested addition:** “Water attacks carbon to give an O-protonated imidic acid. Deprotonation gives the neutral imidic acid; protonation at N followed by deprotonation at O gives the amide as C=N becomes C=O.” These are medium-assisted proton transfers, not a direct intramolecular hydrogen shift. **Confidence: high.**

5. `examples[1]` — The substrate, sulfuric acid/oleum activation, seven-membered product azepan-2-one (ε-caprolactam), and nylon-6 connection are correct. **Suggested addition:** “Migration of either equivalent adjacent ring C–C bond inserts nitrogen into the ring and gives the same achiral lactam. Aqueous workup and neutralization recover the free lactam from the acidic medium.” **Confidence: high.**

6. `related[2]` — `contrast` is reasonable if the linked file describes ordinary imine formation rather than oxime formation itself. **Suggested note:** “Ketoxime preparation is analogous to imine formation: hydroxylamine adds through nitrogen to a ketone, followed by dehydration. This prepares the substrate; it is not the Beckmann migration.” Use `previous-step` only if the linked reaction actually includes formation of the oxime. The Hofmann and Baeyer–Villiger `contrast` links are appropriate as written. **Confidence: high.**

## Claims I couldn't verify

None.
