# Gemini (gemini-4-carbon): review of carbocation-1-2-shift

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/carbocation-1-2-shift.yaml`](../../reactions/v1/carbocation-1-2-shift.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 41 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`fails_when[0]`**
   - **What it says:** `No shift can give a more stable cation. Shifts still happen, but they don't change the product.`
   - **What is wrong:** This conflates three distinct cases and makes two wrong predictions for students:
     1. When every conceivable 1,2-shift is **uphill** to a much less stable carbocation (for example, `tert`-butyl cation `(CH₃)₃C⁺` → primary isobutyl cation, or tertiary `2-methylbutan-2-yl` → secondary), 1,2-shifts **do not happen** on the timescale of nucleophile capture or E1 deprotonation under ordinary reaction conditions.
     2. When an adjacent shift is **thermoneutral between constitutionally non-equivalent cations of comparable stability** (most notably secondary-to-secondary hydride shifts such as `pentan-2-yl ⇌ pentan-3-yl` in HX addition to `pent-1-ene` or acid treatment of `pentan-2-ol`), no shift gives a *more* stable cation, yet the shift **does happen and changes the product**, giving regioisomeric mixtures (`(±)-2-halopentane` and `3-halopentane`).
     3. Only **degenerate** shifts in symmetric cations (such as `propan-2-yl` or `2,3-dimethylbutan-2-yl`) occur rapidly without changing an unlabeled achiral product (and even there, isotopic labels scramble, as `evidence[2]` notes).
   - **Corrected text:** `Every available 1,2-shift would give a significantly less stable carbocation (such as tertiary to secondary or primary), so nucleophile capture or β-proton loss outruns rearrangement. (Degenerate shifts between identical cations still occur rapidly without changing an unlabeled product, whereas thermoneutral shifts between non-equivalent secondary cations, such as pentan-2-yl ⇌ pentan-3-yl, can occur and give regioisomeric mixtures.)`
   - **Confidence:** `high`

2. **`examples[0].product`**
   - **What it says:** `2-chloro-2,3-dimethylbutane (major) and 3-chloro-2,2-dimethylbutane (minor)`
   - **What is wrong:** `3-chloro-2,2-dimethylbutane` (`(CH₃)₃C–CH(Cl)–CH₃`) has a stereocenter at C3 (bonded to `-Cl`, `-C(CH₃)₃`, `-CH₃`, and `-H`) and forms from achiral `3,3-dimethylbut-1-ene` + `HCl` via a planar secondary carbocation as a racemate. Omitting `(±)-` here is directly misleading because `examples[1].product` immediately below writes `(±)-2-chloro-3-methylbutane (minor)` for the analogous unrearranged minor product, implying by contrast that `3-chloro-2,2-dimethylbutane` is achiral. (`2-chloro-2,3-dimethylbutane` is achiral.)
   - **Corrected text:** `2-chloro-2,3-dimethylbutane (major) and (±)-3-chloro-2,2-dimethylbutane (minor)`
   - **Confidence:** `high`

3. **`outcome.regiochemistry`**
   - **What it says:** `... A ring bond can also move, so a strained ring can expand, as when a cyclobutylmethyl cation becomes a cyclopentyl cation.`
   - **What is wrong:** `summary` explicitly frames this entry around reactions where a *free* carbocation forms, and MIT 5.12 / Clayden / Grossman teach that unstabilized **primary** carbocations such as the `cyclobutylmethyl cation` do not form as discrete free intermediates in solution (solvolysis of cyclobutylmethanol derivatives instead proceeds via concerted C–C participation, $k_\Delta$, as the leaving group departs). Using `1-cyclobutylethyl cation → 2-methylcyclopentyl cation` avoids teaching students to draw free primary carbocations and matches `examples[3]`.
   - **Corrected text:** `... A ring bond can also move, so a strained ring can expand, as when a secondary 1-cyclobutylethyl cation expands to a 2-methylcyclopentyl cation.`
   - **Confidence:** `high`

4. **`examples[3].notes`, `examples[3].reagents`, and `examples[3].solvent`**
   - **What it says:**
     - `reagents: [concentrated H₂SO₄ or H₃PO₄]`
     - `solvent: none (the acid itself)`
     - `notes: Loss of water gives a secondary cation next to the cyclobutane ring. A ring C–C bond moves to it, expanding the strained four-membered ring to a five-membered one and giving a secondary cyclopentyl cation. A hydride shift then gives the tertiary 1-methylcyclopentyl cation, which loses a proton. Our own example from standard textbook problems, not from the reviews.`
   - **What is wrong:**
     1. An internal editorial audit note (`Our own example from standard textbook problems, not from the reviews.`) leaked into the student-facing `notes` field.
     2. Calling the ring-expanded intermediate `a secondary cyclopentyl cation` literally names unsubstituted `C₅H₉⁺` rather than the `2-methylcyclopentyl cation`, making it easy for students to lose track of the methyl group before the hydride shift.
     3. Heating an alcohol in **neat concentrated (98%) `H₂SO₄`** as the solvent (`none (the acid itself)`) severely oxidizes, sulfonates, and polymerizes/chars acid-sensitive trisubstituted cycloalkenes like `1-methylcyclopentene`; standard preparative E1 cycloalkene dehydration uses `85% aqueous H₃PO₄` (with distillation) or catalytic `H₂SO₄` / `p-TsOH`.
   - **Corrected text:**
     - `reagents: [85% H₃PO₄]` (or `[catalytic H₂SO₄ or 85% H₃PO₄]`)
     - `solvent: water (from 85% H₃PO₄)` (or `none (neat 85% H₃PO₄)`)
     - `notes: Loss of water gives the secondary 1-cyclobutylethyl cation. A ring C–C bond moves to the cationic carbon, expanding the strained four-membered ring to a five-membered one and giving the secondary 2-methylcyclopentyl cation. A 1,2-hydride shift then gives the tertiary 1-methylcyclopentyl cation, which loses a β-proton.`
   - **Confidence:** `high`

5. **`related[4]` and missing reciprocal link to `friedel-crafts-alkylation`**
   - **What it says:** `related[4]` links to `e1-alcohol-dehydration` with `relation: contrast`, and `related` has no entry for `friedel-crafts-alkylation`.
   - **What is wrong:** Reciprocity is broken in two places: `e1-alcohol-dehydration` links back to `carbocation-1-2-shift` with `relation: uses` (`when a more stable cation is one shift away`), whose directional inverse in `vocabulary.yaml` is `step-of` (not `contrast`), and `friedel-crafts-alkylation` links to `carbocation-1-2-shift` with `relation: uses` (`in the 1-chloropropane example`) with no reciprocal link here at all.
   - **Corrected text:** Change `related[4]` to `{id: e1-alcohol-dehydration, relation: step-of, note: E1 cations rearrange the same way}` (or harmonize `e1-alcohol-dehydration` to `contrast` if `contrast` is preferred across all carbocation reactions), and append `{id: friedel-crafts-alkylation, relation: step-of, note: haloalkane electrophiles rearrange when a 1,2-shift gives a more stable cation}` to `related`.
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain** because a carbocation 1,2-shift is a reusable *elementary step* (`primitives: [1-2-shift]`) rather than a standalone synthetic transformation with one fixed class of substrate and reagent:

- **Whole-reaction linear `steps` wrapper vs. diverse host reactions:** Because `examples` must go from neutral substrates to neutral products, `steps` has to wrap `[1-2-shift]` inside one host pathway—here HX alkene addition (`[electrophilic-addition]` → `[1-2-shift]` → `[cation-capture]`). Consequently, `examples[2]` (SN1 of an alcohol via `[proton-transfer]` → `[heterolysis]`) does not follow `steps[0]`, and `examples[3]` (E1 dehydration with *two* sequential `[1-2-shift]` steps ending in `[proton-transfer]`) follows neither `steps[0]` nor `steps[2]`. The file has to work around this by putting SN1/E1 entry and exit steps into parenthetical prose inside `steps[0].text` and `steps[2].text` that does not match those steps' `primitives` tags.
- **Single `via` per step:** In `steps[1]`, both the **3-center 2-electron bridged transition state** (which governs suprafacial retention of configuration at the migrating group) and the **rearranged carbocation intermediate** (which governs subsequent planar capture) are central, but `via` allows only one `{kind, name}` object, forcing the bridged transition state into prose while `via` names the resulting intermediate.
- **`relations` ambiguity for conditional branch steps:** `step-of` / `uses` does not distinguish obligatory elementary steps from substrate-dependent branching steps, which is why linked carbocation reactions in the catalog split inconsistently between `contrast` (`alkene-hydrohalogenation`, `acid-catalyzed-hydration`, `sn1`) and `uses` (`e1-alcohol-dehydration`, `friedel-crafts-alkylation`).
- **`area` vs. `weeks`:** `area: rearrangements` maps to `S2-W13` in `vocabulary.yaml` while `weeks.taught` is `S1-W9` (and `sn1`/`e1-alcohol-dehydration` already mention rearrangements in `S1-W7`/`S1-W8`); `weeks.revisited: [S2-W13]` bridges the gap adequately, though `by-area.md` files a core `S1-W9` topic under a late Semester 2 heading.

## Suggestions

1. **`summary` and `outcome.regiochemistry` (1,2-aryl shifts, driving forces, migratory aptitude, and stereoelectronic alignment)**
   - **Current state:** `summary` says a shift happens next to `a carbon with a better substitution pattern` and mentions only `an H or an alkyl group` in `(HX addition, acid hydration, SN1, E1)`; `outcome.regiochemistry` omits 1,2-aryl shifts, why H shifts rather than alkyl when both reside on the adjacent carbon (as in `examples[1]` and `examples[3]`), and stereoelectronic alignment in rigid rings.
   - **Suggested change:** In `summary`, include aryl groups (`an H, alkyl, or aryl group`), mention Friedel–Crafts alkylation alongside HX addition/hydration/SN1/E1, and frame the driving force as forming a more stable carbocation (by substitution, resonance, or ring-strain relief, not substitution pattern alone). In `outcome.regiochemistry`, add a short note that aryl groups also migrate (via bridged phenonium-like transition states), that H generally migrates in preference to alkyl when doing so leaves alkyl groups behind to stabilize the new cationic center, and that in rigid rings only a bond coplanar with the empty *p* orbital can shift.
   - **Confidence:** `high`

2. **`steps[0].via.name` and `steps[1].via.name`**
   - **Current state:** `steps[0].via.name` is `secondary carbocation` and `steps[1].via.name` is `tertiary carbocation`.
   - **Suggested change:** Broaden `steps[1].via.name` to `more stable carbocation (often tertiary)` (and optionally `steps[0].via.name` to `less stable carbocation (often secondary)`), matching `outcome.regiochemistry` (allylic/benzylic cations) and the first shift of `examples[3]` (which forms a *secondary* `2-methylcyclopentyl cation`).
   - **Confidence:** `high`

3. **`examples[1].notes`**
   - **Current state:** No `notes` field on `3-methylbut-1-ene + HCl`.
   - **Suggested change:** Add `notes: Chloride capture of the secondary cation and the 1,2-hydride shift have comparable rates here, so the rearranged and unrearranged chlorides form in roughly similar amounts.` This matches the classic textbook pedagogical point (McMurry highlights this reaction as giving nearly a 1:1 mixture) so students do not expect `major` to mean near-exclusive rearrangement.
   - **Confidence:** `high`

4. **`examples[2]` and `examples[3].substrate` (racemic chiral starting alcohols and SN1 conditions)**
   - **Current state:** `examples[2]` has `substrate: 3,3-dimethylbutan-2-ol`, `reagents: [concentrated aqueous HBr]`, `solvent: water`, and no `temperature`; `examples[3]` has `substrate: 1-cyclobutylethan-1-ol`.
   - **Suggested change:** Write `(±)-3,3-dimethylbutan-2-ol` in `examples[2].substrate` and `(±)-1-cyclobutylethan-1-ol` in `examples[3].substrate` (both starting alcohols have a stereocenter at the carbinol carbon, even though it is destroyed in the achiral products); add `temperature: heat` to `examples[2]` (standard for SN1 substitution of hindered secondary alcohols with aq. HBr); and write `solvent: water (from the reagent)` (or `reagents: [HBr]`, `solvent: water`) so it does not imply diluting concentrated aqueous HBr with extra water.
   - **Confidence:** `high`

5. **`related` (missing `hydroboration-oxidation` link) and `weeks.revisited`**
   - **Current state:** `evidence[1]` explicitly cites *both* oxymercuration and hydroboration of `3,3-dimethylbut-1-ene` as alkene functionalizations that avoid rearrangement, yet `related` links `oxymercuration-demercuration` (`related[2]`) without `hydroboration-oxidation`. `weeks.revisited` lists only `[S2-W13]`.
   - **Suggested change:** Add `{id: hydroboration-oxidation, relation: contrast, note: anti-Markovnikov hydration without rearrangement}` to `related`, and consider adding `S1-W14` to `weeks.revisited` (`[S1-W14, S2-W13]`) where Friedel–Crafts alkylation rearrangements are taught. Also consider whether `S1-W7` (`sn1`) and `S1-W8` (`e1-alcohol-dehydration`) need coordination with `weeks.taught: S1-W9`, since those earlier weeks already invoke 1,2-shifts.
   - **Confidence:** `high`

6. **`evidence` (low-temperature NMR spectroscopy)**
   - **Current state:** Covers product connectivity, non-rearranging control reactions, and deuterium labeling, but omits direct spectroscopic observation.
   - **Suggested change:** Add an item noting that low-temperature $^{1}\text{H}$ and $^{13}\text{C}$ NMR of persistent carbocations in superacid media directly shows rapid 1,2-hydride and 1,2-alkyl shifts with very small activation barriers (Olah, Saunders).
   - **Confidence:** `high`

## Claims I couldn't verify

- **`examples[1].product` (`2-chloro-2-methylbutane (major) and (±)-2-chloro-3-methylbutane (minor)` specifically in `CH₂Cl₂`):** Classic neat/ether HCl additions to `3-methylbut-1-ene` give roughly 50:50 to 60:40 mixtures (McMurry 9th ed. reports ~50% of each isomer); without literature access I could not verify whether `2-chloro-2-methylbutane` is reproducibly the strict major product specifically when run in `CH₂Cl₂`.
- **`examples[3]` exact preparative selectivity:** While `1-methylcyclopentene` is unambiguously the thermodynamic and expected major E1 product from `1-cyclobutylethan-1-ol` in acid, I could not verify a primary-literature procedure and isomer distribution (e.g., vs. minor `methylenecyclopentane`) specifically in neat `H₃PO₄`.
