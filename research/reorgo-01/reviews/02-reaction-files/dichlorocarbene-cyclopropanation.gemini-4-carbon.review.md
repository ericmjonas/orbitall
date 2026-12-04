# Gemini (gemini-4-carbon): review of dichlorocarbene-cyclopropanation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/dichlorocarbene-cyclopropanation.yaml`](../../reactions/v1/dichlorocarbene-cyclopropanation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 6 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`competes_with[0]`**
   - **What it says:** `"The carbene reacts with water or alcohol if it can't find an alkene, so the alkene is used in excess."`
   - **What is wrong:** This conflates solvent incompatibility with stoichiometry in a way that misleads students on both lab conditions and synthesis:
     1. Using excess alkene does not allow cyclopropanation in homogeneous water or unhindered alcohols (`MeOH`, `EtOH`); water rapidly hydrolyzes `:CCl₂` to formate (`HCO₂⁻`) and `CO`, and alcohols/alkoxides trap `:CCl₂` (e.g., to orthoformates `HC(OR)₃` or `RCl` + `CO`). Instead, water and nucleophilic alcohols must either be excluded (dry hydrocarbon solvent + bulky `KOtBu`) or kept in a separate phase via Makosza phase-transfer catalysis (`50% aq. NaOH` + catalytic `R₄N⁺Cl⁻`, where lipophilic `R₄N⁺ CCl₃⁻` generates `:CCl₂` in the organic phase away from water).
     2. In preparative synthesis on a valuable alkene, **`CHCl₃` and base are used in excess** so the alkene is the limiting reagent; only cheap, simple alkenes (such as cyclohexene or `(Z)`-but-2-ene under Doering–Hoffmann `KOtBu` conditions, where `t-BuOH`/`t-BuO⁻` formed in situ competes for `:CCl₂`) are used in excess.
   - **Corrected text:** `"Water hydrolyzes :CCl₂ to formate and CO, and unhindered alcohols or alkoxides trap it (for example to orthoformates), so the reaction is run in dry aprotic solvent with bulky KOtBu or under phase-transfer catalysis (where :CCl₂ forms in the organic phase away from aqueous NaOH). Because some carbene is still lost to t-BuOH/t-BuO⁻ or slow hydrolysis, excess CHCl₃ and base are used for valuable alkenes (or excess alkene when the alkene itself is cheap and volatile)."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model this reaction reasonably well overall, with three specific points of minor strain:

1. **`vocabulary.yaml` `primitives.concerted-addition` gloss:** `vocabulary.yaml` explicitly instructs tagging carbene cyclopropanation as `concerted-addition`, which keeps one-atom `syn` alkene additions (`dichlorocarbene-cyclopropanation`, `simmons-smith-cyclopropanation`, `epoxidation`) unified. However, its definition reads `"in one non-pericyclic step, as in hydroboration, peracid epoxidation and carbene addition"`. By Woodward–Hoffmann / FMO rules, concerted singlet carbene addition to an alkene *is* a pericyclic reaction — a thermally allowed nonlinear cheletropic ($[\pi 2_s + \omega 2_a]$) cycloaddition — so `"non-pericyclic"` in the `vocabulary.yaml` gloss is chemically inaccurate. (Similarly, `heterolysis` works well for α-elimination of `Cl⁻` from `CCl₃⁻`, though its gloss only mentions leaving-group departure to form a cation.)
2. **Missing `S2-W13` area for carbenes (`area` vs `weeks`):** `S2-W13` covers rearrangements, radicals, carbenes, and benzyne, and `vocabulary.yaml` provides `S2-W13` areas for `rearrangements` and `radicals` but none for `carbenes` (or `reactive-intermediates`). Filing `dichlorocarbene-cyclopropanation` under `area: alkenes` (`weeks: [S1-W9, S1-W10]`) with `weeks.taught: S2-W13` works for functional-group browsing on `by-area.md`, but creates a week mismatch with its home area.
3. **No `chemoselectivity` / `site-selectivity` in `outcome` and no `reversible` flag on `steps`:** Because `outcome` only has `regiochemistry` and `stereochemistry`, `:CCl₂`'s hallmark preference for the more electron-rich double bond in a polyene is either omitted (as here) or squeezed into `outcome.regiochemistry` (as in `epoxidation` and `simmons-smith-cyclopropanation`). Likewise, `steps[0]` cannot structurally encode the rapid pre-equilibrium reversibility of `CHCl₃` deprotonation that `evidence[1]` relies on, except in prose.

## Suggestions

1. **`outcome.regiochemistry`**
   - **Current state:** `"Not applicable. Both new C–C bonds go to the same carbon."`
   - **Suggested change:** Match `epoxidation` and `simmons-smith-cyclopropanation` by including polyene site-selectivity and 1,2- vs 1,4-selectivity: `"Not applicable for a single alkene, since both new C–C bonds go to the same carbon. In a molecule with multiple C=C bonds, electrophilic :CCl₂ reacts selectively at the more electron-rich (more substituted) alkene, and adds 1,2 rather than 1,4 to conjugated dienes."`
   - **Confidence:** `high`

2. **`outcome.stereochemistry` and `examples[1].notes`**
   - **Current state:** `outcome.stereochemistry` mentions only the `cis` case (`"...so a cis alkene gives a cis-disubstituted cyclopropane"`), omitting the `trans` case, steric facial selectivity, and racemate formation; `examples[1].notes` says `"(E)-But-2-ene gives the trans cyclopropane."` without noting `meso` vs `(±)` racemic stereochemistry.
   - **Suggested change:**
     - `outcome.stereochemistry`: `"Syn and stereospecific: cis alkenes give cis cyclopropanes and trans alkenes give trans cyclopropanes. :CCl₂ adds preferentially to the less hindered face (and, unlike Simmons–Smith reagents, is not directed syn by a nearby OH group); chiral cyclopropanes from achiral starting materials form as racemates."`
     - `examples[1].notes`: `"cis-1,1-Dichloro-2,3-dimethylcyclopropane is achiral (meso); (E)-but-2-ene gives (±)-trans-1,1-dichloro-2,3-dimethylcyclopropane as a racemate."`
   - **Confidence:** `high`

3. **`examples[1].temperature` and `examples[0].temperature`**
   - **Current state:** `temperature` is omitted in both examples.
   - **Suggested change:** Add `temperature: -10 to 0 °C` to `examples[1]` and `temperature: 0 °C` to `examples[0]`. `(Z)-But-2-ene` (bp 3.7 °C) and `(E)-but-2-ene` (bp 0.9 °C) are gases at room temperature (Skell & Garner condensed them below 0 °C), and ice-bath cooling is standard in the `cyclohexene` + `CHCl₃`/`KOtBu` reaction to control the exotherm.
   - **Confidence:** `high`

4. **`steps[0].text` and `steps[2]`**
   - **Current state:** `steps[0].text` does not mention that `CHCl₃` deprotonation is reversible; `steps[2]` omits `via` and does not connect the `summary`'s orbital description (`empty p orbital and a lone pair`) to the concerted cyclopropanation geometry.
   - **Suggested change:** State in `steps[0].text` that `tert-butoxide` *reversibly* removes the proton from `CHCl₃` (matching Hine's D₂O exchange result in `evidence[1]`), add `via: {kind: transition-state, name: nonlinear concerted transition state}` to `steps[2]` (paralleling `epoxidation` and `simmons-smith-cyclopropanation`), and note in `steps[2].text` that `:CCl₂` approaches sideways so the alkene π bond donates into the empty p orbital while the carbene lone pair donates into π* on the same face.
   - **Confidence:** `high`

5. **`safety`**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety` bullets noting that (a) `CHCl₃` is volatile, hepatotoxic, and a suspected human carcinogen (and oxidizes slowly in air/light to phosgene), and (b) mixing `CHCl₃` with strong base (`KOtBu` or concentrated `NaOH`) is strongly exothermic and hydrolysis of `:CCl₂` evolves toxic carbon monoxide (`CO`), requiring cooling and a fume hood.
   - **Confidence:** `high`

6. **`related`**
   - **Current state:** Links `simmons-smith-cyclopropanation` (`variant`, reciprocal) and `epoxidation` (`contrast`, currently unreciprocated in `epoxidation.yaml`).
   - **Suggested change:** Add `{id: e2, relation: contrast, note: "1,2- (β-) elimination gives a π bond; with no β-carbon, CHCl₃ undergoes two-step 1,1- (α-) elimination to a carbene"}` (or `e1cb-dehydration` as the reversible-carbanion 1,2-elimination analogue), and consider adding the reciprocal `contrast` link in `epoxidation.yaml`.
   - **Confidence:** `medium`

## Claims I couldn't verify

None.
