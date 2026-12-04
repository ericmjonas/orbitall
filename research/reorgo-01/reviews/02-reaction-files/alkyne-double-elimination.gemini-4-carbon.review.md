# Gemini (gemini-4-carbon): review of alkyne-double-elimination

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/alkyne-double-elimination.yaml`](../../reactions/v1/alkyne-double-elimination.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 47 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`outcome.stereochemistry` (and its inconsistency with `steps[1]` and `examples[1]`)**
   - **What it says:** `Not applicable to the alkyne product. Each E2 step needs an anti-periplanar H and halide.` (paired with `steps[1]` describing the second elimination solely as `A second E2` with `primitives: [concerted-elimination]`, and `examples[1]` using `meso-1,2-dibromo-1,2-diphenylethane` with `KOH` in refluxing ethylene glycol).
   - **What is wrong:** As already taught in `e2` (`examples[1]`), anti-periplanar E2 of `meso-1,2-dibromo-1,2-diphenylethane` stereospecifically gives `(E)-1-bromo-1,2-diphenylethene`, in which the two phenyl groups are *cis* to each other and therefore the remaining vinylic H and Br are **cis (`syn-periplanar`)**, not anti-periplanar. Because the C=C bond cannot freely rotate, `(E)-1-bromo-1,2-diphenylethene` has **no** anti-periplanar H and Br. A student applying `outcome.stereochemistry` literally to `examples[1]` would conclude that `meso-1,2-dibromo-1,2-diphenylethane` must stop at `(E)-1-bromo-1,2-diphenylethene` and cannot form `diphenylethyne`. In reality, while anti-periplanar elimination (*trans* H and X, as in `(Z)-1-bromo-1,2-diphenylethene` from `(±)-1,2-dibromo-1,2-diphenylethane`) is orders of magnitude faster, *syn*-disposed vinyl halides still eliminate under vigorous conditions (such as `KOH` in refluxing ethylene glycol at ~197 °C, or `NaNH₂`) via a slower *syn* / stepwise E1cB (vinyl carbanion) pathway.
   - **Specific correction:** Change `outcome.stereochemistry` to state: `Not applicable to the alkyne product. The first E2 step requires an anti-periplanar H and halide. In the vinyl halide intermediate, anti-periplanar (trans H and X) E2 is much faster, though cis (syn) H and X still eliminate more slowly under vigorous heating or with a very strong base (often with E1cB vinyl-anion character, as in the meso-stilbene dibromide example).` Update `steps[1].text` (and/or `examples[1].notes`) accordingly so `examples[1]` does not contradict the mechanism and stereochemical rule.
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `alkyne-double-elimination` with **minor strain** in three places:

1. **Single linear `steps` array across divergent substrate classes and mechanisms:** `steps[2]` (deprotonation by a third equivalent of `NaNH₂`) and `steps[3]` (protonation by `H₂O` in workup) occur **only** for terminal alkynes (`examples[0]`) and do not occur at all in `examples[1]` (`meso-1,2-dibromo-1,2-diphenylethane` + `KOH` → `diphenylethyne`). Conversely, inside `steps[1]`, vinyl halides with *trans* H and X react by `[concerted-elimination]`, whereas vinyl halides locked with *cis* H and X (such as the `(E)-1-bromo-1,2-diphenylethene` intermediate in `examples[1]`) eliminate via a two-step E1cB sequence (`[proton-transfer]` then `[heterolysis]`, as modeled in `benzyne-substitution`) or syn-elimination. Because `steps` has no conditional/branching support, the author has to pack caveats into prose (`"With a terminal alkyne..."`).
2. **Workup steps mixed into in-pot `steps` without a stage marker:** `examples[0].reagents` separates reaction and quench via `"then H₂O"`, but `step` objects lack a `workup: true` or stage attribute, placing `steps[3]` (`Water in the workup...`) alongside steps run in liquid `NH₃` with `NaNH₂` (where water cannot be present).
3. **One `via` object per `step`:** Because `step.via` holds either a transition state *or* the resulting intermediate (not both), `steps[0]` uses `via: {kind: intermediate, name: vinyl halide}` and cannot also tag the `anti-periplanar E2 transition state` that `e2.yaml` records on the same elementary event.

## Suggestions

1. **`steps[1].text`**
   - **Current state:** `A second E2 removes H and halide from the vinyl halide. This step is slower, because the C–H is on an sp² carbon and the C–X bond is stronger.`
   - **Suggested change:** Clarify why hybridization slows this step without colliding with the `sp³ < sp² < sp` C–H acidity trend taught in `S1-W3` and `acetylide-alkylation` (`S1-W11`): although a vinylic `C(sp²)–H` is actually *more acidic* (`pKa` ≈ 44 vs ≈ 50 for `sp³`), breaking the stronger `C(sp²)–X` (and `C(sp²)–H`) σ bonds to form the weaker second π bond of an alkyne has a much higher barrier (and shifts the transition state toward carbanion/E1cB character).
   - **Confidence:** high

2. **`steps[2]` (`text` and `via`)**
   - **Current state:** `text: With a terminal alkyne, a third equivalent of NaNH₂ deprotonates it to the acetylide, which drives the reaction.` (no `via` field).
   - **Suggested change:** Add `via: {kind: intermediate, name: sodium acetylide}` (or `acetylide anion`, matching `acetylide-alkylation`) to name the persistent intermediate present before workup, and note that because terminal alkyne deprotonation (`pKa` ≈ 25) is faster than elimination from the dihalide/vinyl halide, all 3 equivalents of `NaNH₂` are stoichiometrically required for full conversion (with 2 equivalents, conversion caps at two-thirds).
   - **Confidence:** high

3. **`examples[0].substrate` and `examples[1].reagents` / `examples[1].notes`**
   - **Current state:** `examples[0].substrate: 1,2-dibromohexane`; `examples[1].reagents: [KOH]` with no `notes`.
   - **Suggested change:** Write `(±)-1,2-dibromohexane` in `examples[0].substrate` (C2 is a stereocenter, and `reaction.schema.yaml` specifies `Use (±) and (E)/(Z) where they apply`). In `examples[1]`, write `[KOH (excess)]` (or `[KOH (≥2 equivalents)]`, paralleling `NaNH₂ (3 equivalents)` in `examples[0]`) and add `notes` tying back to `e2` (`examples[1]`): the first anti-E2 gives `(E)-1-bromo-1,2-diphenylethene` (two phenyls cis, H and Br syn), explaining why refluxing ethylene glycol (~197 °C) is required to drive the second elimination.
   - **Confidence:** high

4. **Missing `fails_when` (and `competes_with` addition)**
   - **Current state:** `fails_when` is omitted; `competes_with` lists triple-bond migration and stopping at the vinyl halide.
   - **Suggested change:** Add `fails_when` covering: (a) small and medium rings (`< 8`-membered rings, such as `(±)-trans-1,2-dibromocyclohexane` from `alkene-bromination` `examples[0]`, because a linear 180° `C≡C` unit is too angle-strained to isolate below cyclooctyne and elimination gives a 1,3-diene instead), and (b) dihalides lacking two eliminable hydrogens across the two carbons (e.g. `2,3-dibromo-2,3-dimethylbutane`). In `competes_with`, consider adding formation of allenes or conjugated dienes when internal dihalides have adjacent `CH₂` groups.
   - **Confidence:** high

5. **`priority`**
   - **Current state:** `priority: optional`
   - **Suggested change:** Consider raising to `recommended` (or `core`). Every other reaction in `area: alkynes` is `core`, and across all 149 files this is the *only* reaction that forms a C≡C triple bond from a non-alkyne (`acetylide-alkylation` only elongates an existing alkyne), making `alkene → vicinal dibromide → alkyne` a staple MIT 5.12 synthesis sequence.
   - **Confidence:** medium

6. **`evidence`**
   - **Current state:** Single bullet on isolating the vinyl halide under milder conditions and converting it to the alkyne with stronger base.
   - **Suggested change:** Consider adding one or both classic mechanistic lines of evidence: (a) `(Z)-1-bromo-1,2-diphenylethene` (from `(±)-1,2-dibromo-1,2-diphenylethane`, with *trans* H and Br) eliminates HBr orders of magnitude faster than `(E)-1-bromo-1,2-diphenylethene` (from the `meso` dibromide, with *cis* H and Br), showing the strong preference for anti-periplanar geometry in vinylic E2; and (b) quenching the `NaNH₂` reaction of a terminal-alkyne precursor with `D₂O` yields the 1-deuterioalkyne (`R–C≡C–D`), confirming the acetylide intermediate prior to workup.
   - **Confidence:** high

7. **`related` (missing links and cross-file reciprocity)**
   - **Current state:** Links to `e2` (`uses`), `alkene-bromination` (`previous-step`), and `acetylide-alkylation` (`contrast`).
   - **Suggested change:** Consider adding `proton-transfer-equilibrium` (`uses`, for the `pKa` ≈ 25 vs 38 acetylide deprotonation that traps terminal alkynes, matching `acetylide-alkylation`), `lindlar-hydrogenation` / `dissolving-metal-alkyne-reduction` (`next-step`, completing the classic alkene → alkyne → `(Z)`/`(E)`-alkene sequence), and/or `benzyne-substitution` (`contrast`, where `NaNH₂` in liquid `NH₃` eliminates HX from an aryl `sp²` halide via stepwise E1cB to a strained triple bond). Also note for cross-file consistency that `alkene-bromination.yaml` currently links back to `alkyne-double-elimination` as `contrast` rather than the reciprocal `next-step`, and `e2.yaml` lacks a reciprocal `step-of` link despite mentioning diphenylacetylene formation in `examples[1].notes`.
   - **Confidence:** high

8. **`safety`**
   - **Current state:** `NaNH₂ reacts violently with water.`
   - **Suggested change:** Match sibling files (`acetylide-alkylation`, `benzyne-substitution`, `dissolving-metal-alkyne-reduction`) by noting that aged/yellowed `NaNH₂` can form explosive peroxides/oxidation products and that liquid `NH₃` (`−33 °C`) is toxic and causes frostbite.
   - **Confidence:** high

## Claims I couldn't verify

None.
