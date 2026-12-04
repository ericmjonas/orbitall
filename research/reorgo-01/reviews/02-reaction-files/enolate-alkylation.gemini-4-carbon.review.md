# Gemini (gemini-4-carbon): review of enolate-alkylation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/enolate-alkylation.yaml`](../../reactions/v1/enolate-alkylation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 18 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`outcome.stereochemistry`**
   - **What it says:** `"A new α stereocenter forms as a racemate. In a ring, the two faces of the enolate give a mixture of diastereomers, which base can equilibrate. The alkyl halide carbon is inverted, as in any SN2, though this is seldom seen because good substrates are primary."`
   - **What is wrong:** Attributing diastereomer formation to being `"In a ring"` confuses ring geometry with π-face topicity and directly contradicts `examples[0]`, where `cyclohexanone` *is* in a ring yet its enolate has enantiotopic faces and gives a racemate (`(±)-2-methylcyclohexan-1-one`), not diastereomers. Conversely, an acyclic ketone with a preexisting stereocenter is not in a ring yet has diastereotopic enolate faces and gives diastereomers. In addition, `"which base can equilibrate"` applies only to a separate subsequent equilibration step when an α-H remains at that stereocenter (not to quaternary α-carbons or the aprotic `[LDA, then MeI]` reaction medium itself).
   - **Corrected text:** `"When the two faces of the enolate are enantiotopic (as in cyclohexanone or an achiral acyclic ketone), a new α stereocenter forms as a racemate. When the two faces are diastereotopic (from an existing stereocenter or another substituent on a ring), alkylation gives a mixture of diastereomers, which subsequent treatment with base in a protic solvent can equilibrate if an α-H remains. The alkyl halide carbon is inverted, as in any SN2, though this is seldom seen because good substrates are primary."`
   - **Confidence:** `high`

2. **`examples[1].notes`**
   - **What it says:** `"Alkylation at C6, not C2. Base equilibrates the diastereomers toward cis, with both methyl groups equatorial."`
   - **What is wrong:** Under the stated conditions (`reagents: [LDA, then MeI]`, `solvent: THF`, `temperature: −78 °C, then warm to rt`), base does **not** equilibrate the *cis* and *trans* diastereomers. Stoichiometric LDA is consumed completely prior to `MeI` addition (leaving only neutral diisopropylamine), and aprotic kinetic alkylation conditions are specifically designed to prevent reversible enolate–ketone proton transfer—which in the presence of `MeI` leads to dialkylation (`competes_with[0]`) and loss of regiospecificity rather than clean epimerization. Writing `"Base equilibrates..."` in the present tense implies that the `LDA` in `reagents` equilibrates the product *in situ*; clean equilibration toward *meso*-*cis* requires a separate subsequent treatment with reversible base (such as `NaOMe` in `MeOH`).
   - **Corrected text:** `"Alkylation occurs at the less hindered C6 carbon, not C2, giving a kinetic mixture of meso-cis and (±)-trans diastereomers. Subsequent treatment with base (such as NaOMe in MeOH) can equilibrate the mixture toward meso-cis, which places both methyl groups equatorial."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` handle the two-step stoichiometric sequence (`[proton-transfer]` then `[backside-substitution]`), curriculum placement (`enols-enolates`, `S2-W11`), and `uses`/`variant`/`contrast` relations well, with three points of minor structural strain:
1. **Overloaded single `steps[*].via` slot:** Because `via` allows at most one `{kind, name}` entry per step and conflates the transition state traversed *during* a step with the reactive intermediate formed *after* it, `steps[0]` must record `{kind: intermediate, name: lithium enolate}` and drop `{kind: transition-state, name: cyclic six-membered (Ireland) deprotonation transition state}` (which `kinetic-enolate-formation` uses for the identical elementary step).
2. **Addition order between `substrate` and `reagents` in `examples[*]`:** Separating `substrate` from `reagents: [LDA, then MeI]` cannot represent inverse addition—adding the ketone dropwise to a cold THF solution of LDA at −78 °C rather than adding LDA to the ketone—which is essential in the lab to keep ketone out of excess and prevent both self-aldol reaction and equilibration to the thermodynamic enolate.
3. **No `chemoselectivity` or ambident-selectivity slot in `outcome`:** `outcome.regiochemistry` has to carry both α- vs α'-carbon positional regioselectivity (set in Step 1) and C- vs O-alkylation ambident selectivity (set in Step 2, where C- vs O-attack gives different functional groups: ketone vs enol ether), while incompatibility with protic groups (`-OH`, `-NH`) or more reactive carbonyls has no home in `outcome`.

## Suggestions

1. **`examples[1].product`**
   - **Current state:** `2,6-dimethylcyclohexan-1-one (cis and trans)`
   - **Suggested change:** `meso-cis- and (±)-trans-2,6-dimethylcyclohexan-1-one` — `examples[0].product` and `examples[1].substrate` explicitly specify `(±)`, whereas `examples[1].product` omits the key MIT 5.12/5.13 stereochemical distinction that `(2R,6S)`-*cis*-2,6-dimethylcyclohexan-1-one has an internal mirror plane and is achiral (`meso`), while `(2R,6R)`/`(2S,6S)`-*trans*-2,6-dimethylcyclohexan-1-one is chiral (`C2` symmetry) and formed as a racemate `(±)` from racemic starting material.
   - **Confidence:** `high`

2. **`steps[1].text`**
   - **Current state:** `"The α carbon of the enolate attacks the alkyl halide from the side opposite the halogen, and halide leaves, giving the α-alkyl ketone."`
   - **Suggested change:** `"Oxygen reforms the C=O π bond as the α carbon of the enolate attacks the alkyl halide from the side opposite the halogen, expelling halide to give the α-alkyl ketone."` — Since lithium enolates are drawn in their major oxyanion resonance contributor (`C=C–O⁻ Li⁺`), explicitly stating that oxygen reforms `C=O` while the `C=C` π system attacks from `Cα` teaches accurate curved-arrow pushing.
   - **Confidence:** `high`

3. **`safety`**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety` entries noting that: (a) reactive SN2 methylating/alkylating agents such as iodomethane (`MeI`) are volatile, toxic alkylating agents (suspected carcinogens) that must be handled in a fume hood; and (b) `LDA` is a moisture-sensitive strong base (typically prepared from pyrophoric *n*-BuLi) requiring anhydrous THF and inert-atmosphere (`N2` or `Ar`) technique.
   - **Confidence:** `high`

4. **`related`**
   - **Current state:** Six outgoing links (`kinetic-enolate-formation`, `sn2`, `malonic-ester-synthesis`, `acetoacetic-ester-synthesis`, `stork-enamine-reaction`, `acetylide-alkylation`); missing reciprocal links to `directed-aldol-lda` and `cuprate-conjugate-addition` (both of which already link incoming to `enolate-alkylation` as `contrast`) and a `contrast` link to `thermodynamic-enolate-formation`.
   - **Suggested change:** Add:
     - `{id: directed-aldol-lda, relation: contrast, note: the same preformed lithium enolate trapped with an aldehyde or ketone instead of an alkyl halide}` (reciprocates incoming link and connects directly to `fails_when[1]`).
     - `{id: thermodynamic-enolate-formation, relation: contrast, note: forms the more substituted enolate when reaction at the other α carbon is wanted}`.
     - `{id: cuprate-conjugate-addition, relation: contrast, note: conjugate addition generates a regiospecific lithium enolate that can be alkylated in the same pot}` (reciprocates incoming link).
   - **Confidence:** `high`

5. **`fails_when` and `summary`**
   - **Current state:** `fails_when` covers tertiary/aryl/vinyl halides and weak bases causing aldol reaction; `summary` mentions primary or methyl alkyl halides.
   - **Suggested change:** Add to `fails_when` that **aldehydes** generally fail under direct LDA enolate alkylation because aldehyde enolates undergo rapid self-aldol addition with remaining aldehyde during deprotonation (enamine or metalloenamine methods are used instead). Also consider noting in `summary` or `outcome.regiochemistry` that **allylic and benzylic halides** are especially reactive primary SN2 electrophiles that minimize competing proton exchange and dialkylation.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
