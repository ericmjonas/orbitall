# ChatGPT (gpt-6.2-astra): review of directed-aldol-lda

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/directed-aldol-lda.yaml`](../../reactions/v1/directed-aldol-lda.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 34 s (2167 input and 1417 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `examples[0].notes`, `fails_when` — The file says that preformation makes the first partner the *only* possible nucleophile and guarantees one main product. Preformation controls the intended donor and acceptor; it does not preclude proton transfer from an enolizable acceptor, erase a mixture of donor enolates, or guarantee a single diastereomer. Incomplete preformation compromises selectivity rather than necessarily preventing reaction. **Corrected text:** “Preform the donor lithium enolate before adding the acceptor. In this example, the methyl-side enolate of butan-2-one is the intended nucleophile and propanal is the intended electrophile. This order favors crossed addition; residual donor ketone or excess LDA can compromise selectivity.” **Confidence: high.**

2. `outcome.regiochemistry`, `steps[0]` — “With an unsymmetrical ketone, the kinetic (less substituted) enolate reacts” and “LDA removes the less hindered α-H completely and irreversibly” conflate extent of deprotonation with regioselectivity. Even essentially quantitative deprotonation can give two regioisomeric enolates. *Kinetic* means formed faster, not necessarily less substituted. **Corrected text:** “Under cold, kinetically controlled conditions, LDA deprotonates the ketone essentially to completion. For butan-2-one, abstraction on the less hindered methyl side is favored. Aldol connectivity reflects the site of enolization.” The `proton-transfer` tag and lithium enolate intermediate are correct. **Confidence: high.**

3. `outcome.stereochemistry` — “New stereocenters form as racemates” is not a general stereochemical rule: racemic describes a mixture of enantiomeric **molecules**, not an individual center. A chiral substrate can give diastereoselective addition, and achiral partners can give several diastereomers, each chiral product type formed as an enantiomeric pair under achiral conditions. **Corrected text:** “In the example, addition to the two enantiotopic faces of propanal gives racemic 5-hydroxyheptan-3-one. When both the donor α-carbon and the alcohol carbon become stereogenic, syn/anti selectivity is a separate question from enantioselectivity.” **Confidence: high.**

4. `outcome.stereochemistry`, `steps[1]` — The file requires a Zimmerman–Traxler chair for lithium enolates and presents boron as invariably much more selective. The chair is a useful model, not an established unique pathway for the stated example. Lithium coordination, aggregation, solvent, substrate and enolate geometry can affect the pathway and selectivity. **Corrected text:** “The enolate α-carbon bonds to the aldehyde carbonyl carbon, forming a lithium aldolate. A lithium-coordinated six-membered chair is a possible transition-state model. Where syn/anti selectivity is applicable, geometrically defined boron enolates often give predictable, high selectivity.” Keep `nucleophilic-addition`; qualify the `via` assignment as a model or omit it. **Confidence: high.**

## Suggestions

1. `examples[0].product`, `examples[0].shows` — The product name and racemate designation are correct. **Add:** “The major connectivity is CH₃CH₂C(=O)CH₂CH(OH)CH₂CH₃. At C5 the priorities are OH > CH₂C(=O)CH₂CH₃ > CH₂CH₃ > H: the two CH₂ groups tie initially, but the carbonyl carbon outranks the methyl carbon at the next comparison. The product is the (5R)/(5S) pair. C4 is CH₂, so there is no syn/anti pair; the terminal donor enolate has no E/Z designation.” **Confidence: high.**

2. `examples[0].reagents`, `examples[0].solvent`, `examples[0].temperature`, `steps[2]` — LDA, THF, −78 °C and aqueous NH₄Cl are appropriate. Order and stoichiometry matter; −78 °C describes enolate formation and addition, not a requirement for an aqueous workup at that temperature. **Add:** “Under dry, inert conditions, add butan-2-one to approximately one equivalent of preformed LDA in cold THF. Allow enolate formation before adding propanal. Quench the aldolate with aqueous NH₄Cl before allowing the unquenched mixture to warm.” The last step is correctly tagged `proton-transfer`; no dehydration is required. **Confidence: high.**

3. `competes_with` — Warming before quench can compromise kinetic control, but retro-aldol cleavage and proton exchange have different consequences. **Add:** “Retro-aldol cleavage reverses C–C bond formation. Proton exchange involving enolate and a proton donor, such as residual enolizable carbonyl compound, can redistribute enolates before capture.” **Confidence: high.**

4. `evidence[0]` — Silylation is an established way to probe enolate regiochemistry, but the wording reports a specific matched trapping result without identifying the experiment. **Corrected text unless a source is supplied:** “A parallel Me₃SiCl trap can probe the site of enolization. Agreement between the trapped enol silane connectivity and the aldol connectivity would support reaction of the assigned enolate.” Agreement would not establish the chair transition state. **Confidence: high.**

5. `related[1].note` — `variant` is appropriate, but “both partners can act as nucleophile” needs a substrate qualification. **Corrected text:** “Under catalytic base, either partner can supply an enolate **if both are enolizable**.” The other relations are appropriate as described: the directed aldol `uses` enolate formation, the boron aldol is a `variant`, and alkyl-halide trapping is a `contrast`. **Confidence: high.**

## Claims I couldn't verify

`evidence[0]`: I do not recognize a specific reported experiment comparing Me₃SiCl trapping of the stated butan-2-one enolate solution with propanal addition under the same conditions. The comparison is chemically plausible, but I would not present it as an observed result without a source.
