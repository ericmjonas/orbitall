# Gemini (gemini-4-carbon): review of directed-aldol-lda

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/directed-aldol-lda.yaml`](../../reactions/v1/directed-aldol-lda.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 47 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`summary`**
   - **What it says:** `"One partner is turned completely into its lithium enolate with LDA at −78 °C, and only then is the second carbonyl compound added. The first partner alone can act as the nucleophile, so the crossed aldol gives one main product even when both partners have α-H."`
   - **What is wrong:** Writing `"One partner"` without restriction misleads students into thinking *either* partner of an enolizable ketone + enolizable aldehyde pair (such as `propanal` in `examples[0]`) can be converted cleanly into its lithium enolate with LDA at −78 °C. Unhindered enolizable aldehydes are so electrophilic that as soon as any aldehyde enolate forms, it attacks remaining un-deprotonated aldehyde faster than LDA completes deprotonation, causing rapid self-aldol addition rather than quantitative enolate formation. Only ketones (or esters/amides) serve cleanly as the LDA-preformed lithium enolate partner (whereas aldehyde nucleophiles require lithiated imines / aza-enolates). Note that `outcome.regiochemistry` (`"With an unsymmetrical ketone..."`) and `steps[1].text` (`"The added aldehyde..."`) already assume this polarity.
   - **Corrected text:** `"A ketone (or ester or amide) is turned completely into its lithium enolate with LDA at −78 °C, and only then is the second carbonyl compound (typically an aldehyde) added. The preformed enolate alone acts as the nucleophile, so the crossed aldol gives one main product even when both partners have α-H."`
   - **Confidence:** high

2. **`examples[0].substrate`**
   - **What it says:** `substrate: butan-2-one + propanal` alongside `reagents: [LDA, then propanal, then NH₄Cl (aq)]`.
   - **What is wrong:** `propanal` is listed in both `substrate` and `reagents`. Read together as a reaction scheme, this depicts co-mixing `butan-2-one + propanal` in the flask *before* adding `LDA` (and then adding a second portion of `propanal` afterward), which double-counts the aldehyde and directly contradicts the core requirement of the reaction (`fails_when[0]` — LDA would react with `propanal` immediately if present at the start). Because `then propanal` is already placed in addition order inside `reagents`, `substrate` should name only the starting ketone placed in the flask initially.
   - **Corrected text:** `substrate: butan-2-one` (keeping `reagents: [LDA, then propanal, then NH₄Cl (aq)]`, or `LDA (1 equiv)` to emphasize stoichiometric base).
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model this reaction with **minor strain** in four places:

1. **Sequential bimolecular coupling in `examples` (`substrate` + `reagents`):** Because `examples[*]` provides a single `substrate: text` string alongside `reagents: text[] (in addition order)`, reactions where two organic coupling partners must be combined *sequentially* (ketone + LDA $\to$ lithium enolate, *then* aldehyde, *then* aqueous workup) force an awkward choice: either put both organic reactants in `substrate` (`butan-2-one + propanal`), which clashes with `then propanal` in `reagents` and implies fatal co-mixing prior to LDA addition, or put only `butan-2-one` in `substrate` and bury the second carbon-contributing reactant inside `reagents`. Similarly, a single `temperature: −78 °C` string spans both cryogenic enolate generation/addition and the final aqueous `NH₄Cl (aq)` workup.
2. **Single `via` slot per step (`steps[1].via`):** Step 2 (`[nucleophilic-addition]`) both traverses a stereodetermining `transition-state` (`Zimmerman–Traxler chair transition state`) and generates a persistent `intermediate` (`chelated lithium alkoxide / aldolate`) that remains in solution at −78 °C until aqueous workup in `steps[2]` and is referenced in `competes_with[0]`. Allowing only one `via` object per step forces choosing the transition state and omitting the aldolate intermediate from `via` (whereas `aldol-addition` uses `via` on its addition step for `alkoxide (aldolate)`).
3. **No `chemoselectivity` field in `outcome`:** A directed crossed aldol governs two distinct non-stereochemical selectivities — *chemoselectivity / partner role* (which carbonyl compound acts as nucleophile vs electrophile) and *regioselectivity* (which α-carbon of an unsymmetrical ketone reacts). Because `outcome` allows only `regiochemistry` and `stereochemistry`, both must be combined inside `outcome.regiochemistry`.
4. **Lewis-acid coordination in `primitives`:** `steps[1].text` describes coordination of the aldehyde oxygen to $\text{Li}^+$ prior to C–C bond formation, but `vocabulary.yaml` restricts empty-orbital `nucleophilic-addition` to `B, Al, Si or P` (and tagging THF displacement on $\text{Li}^+$ as `ligand-exchange` would be overly pedantic for an undergraduate mechanism). Folding $\text{Li}^+$ coordination into `[nucleophilic-addition]` is a clean pragmatic compromise, and `area`, `weeks`, and `relations` fit cleanly.

## Suggestions

1. **`fails_when`**
   - **Current state:** Lists only `"The enolate is not formed completely before the electrophile is added."`
   - **Suggested change:** Add the two classic undergraduate synthesis pitfalls for LDA-directed aldols:
     - `"An unhindered enolizable aldehyde is treated with LDA as the nucleophile precursor: aldehydes are so electrophilic that newly formed enolate attacks remaining aldehyde faster than LDA finishes deprotonation, giving rapid self-aldol addition (lithiated imines / aza-enolates are used when an aldehyde nucleophile is needed)."`
     - `"Protic solvents, moisture, or unprotected acidic groups (OH, NH, CO₂H) are present, which quench LDA and the lithium enolate immediately."`
   - **Confidence:** high

2. **`steps[1].text`**
   - **Current state:** `"The added aldehyde coordinates to lithium, and the enolate carbon adds to the aldehyde carbonyl carbon through a six-membered chair transition state."`
   - **Suggested change:** Name the resulting intermediate explicitly in `text` (since `steps[1].via` is occupied by the transition state) so that `steps[2].text` (`"protonates the lithium alkoxide"`) and `competes_with[0]` (`"if the lithium aldolate is warmed"`) have an explicit antecedent, and note that ketones can also serve as the electrophile: `"The added aldehyde (or ketone) coordinates to lithium, and the enolate carbon adds to its carbonyl carbon through a six-membered chair transition state, forming a chelated lithium alkoxide (aldolate)."`
   - **Confidence:** high

3. **`evidence`**
   - **Current state:** Contains one bullet supporting kinetic enolate formation (`Me₃SiCl` trapping matches aldol regiochemistry), with no experimental support for `steps[1].via` (the cyclic Zimmerman–Traxler chair transition state).
   - **Suggested change:** Add a second bullet supporting the closed lithium-chelated Zimmerman–Traxler transition state — for example, ketones that form exclusively `(Z)`-lithium enolates (established by `Me₃SiCl` trapping, such as bulky ethyl *tert*-butyl ketone) react with aldehydes at −78 °C to give predominantly the *syn* aldol predicted by a six-membered chair transition state, whereas adding $\text{Li}^+$-sequestering agents (crown ethers or HMPA) disrupts this selectivity by breaking up lithium chelation.
   - **Confidence:** high

4. **`competes_with`**
   - **Current state:** Lists only `"Equilibration through retro-aldol and proton exchange if the lithium aldolate is warmed before workup."`
   - **Suggested change:** Add minor internal-enolate formation with weakly differentiated unsymmetrical ketones (e.g., methyl *n*-alkyl ketones such as `butan-2-one` give predominantly the terminal methyl enolate with LDA at −78 °C alongside a minor internal methylene enolate, whereas α-branched methyl ketones such as `3-methylbutan-2-one` give near-exclusive methyl deprotonation), as well as competitive α-deprotonation (proton exchange) when the added electrophile is a hindered, enolizable ketone.
   - **Confidence:** high

5. **`related`**
   - **Current state:** Links out to `kinetic-enolate-formation` (`uses`), `aldol-addition` (`variant`), `boron-aldol-zimmerman-traxler` (`variant`), and `enolate-alkylation` (`contrast`). `aldol-condensation` currently links *in* to `directed-aldol-lda` as `contrast` without a reciprocal outgoing link, `enolate-alkylation` lacks a reciprocal link back, and there is no `next-step` dehydration link.
   - **Suggested change:** Add `{id: aldol-condensation, relation: contrast, note: catalytic base with dehydration; cannot cleanly cross two enolizable partners}` (restoring reciprocity with `aldol-condensation`) and `{id: e1cb-dehydration, relation: next-step, note: dehydrates the β-hydroxy ketone to a regioselectively crossed enone}` (and add the reciprocal `contrast` link in `enolate-alkylation.yaml`).
   - **Confidence:** high

6. **`safety`**
   - **Current state:** Lists only `"n-BuLi, used to make LDA, is pyrophoric."`
   - **Suggested change:** Also cover the hazards of the reagents actually listed in `examples[0]`: `"LDA solutions are strongly basic, flammable (and pyrophoric at high concentrations in hydrocarbon solvents), and react violently with water, requiring anhydrous inert-atmosphere technique; THF can form explosive peroxides."`
   - **Confidence:** high

## Claims I couldn't verify

None.
