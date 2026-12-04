# Gemini (gemini-4-carbon): review of halohydrin-formation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/halohydrin-formation.yaml`](../../reactions/v1/halohydrin-formation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 50 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model `halohydrin-formation` with **minor strain**:

1. **Single `via` per step (`steps[*].via`) conflates transition state traversed with intermediate formed:** In `steps[1]` (water opening the bromonium ion), two mechanistically distinct entities matter: the **loose, `SN1`-like `SN2` transition state** with substantial `δ+` at the more substituted carbon (which explains Markovnikov regioselectivity despite backside attack) and the resulting **alkyloxonium ion intermediate** (`R₂C(OH₂⁺)–CR₂Br`, deprotonated in `steps[2]`). Because each step has only one `{kind, name}` `via` slot, `halohydrin-formation` records `via: {kind: intermediate, name: oxonium ion}` and drops the transition state, whereas the closely analogous `epoxide-opening-acidic` records `via: {kind: transition-state, name: loose, SN1-like SN2 transition state}` on its ring-opening step and drops the protonated-diol intermediate.
2. **`backside-substitution` definition vs borderline `SN1`-like regioselectivity:** `vocabulary.yaml` defines `backside-substitution` as `"Concerted SN2 displacement, with the nucleophile attacking opposite the leaving group."` That captures the concertedness and 100% stereochemical inversion of bromonium opening, but its regioselectivity (attack at the *more* substituted carbon) is the exact opposite of normal steric `SN2` selectivity, so prose in `outcome.regiochemistry` and `steps[1].text` has to carry the electronic (`SN1`-like) qualification.
3. **Two reagent systems (`Br₂` vs `NBS`) in one linear `steps` array, and dual-role `H₂O` in `examples`:** `Br₂ + H₂O` produces stoichiometric `H₃O⁺ + Br⁻` (driving the dibromide side reaction), whereas `NBS + H₂O` releases succinimide anion as the ultimate proton sink (giving neutral succinimide and keeping `[Br⁻]` low); a single linear `steps` list handles both only by omitting or parenthetically branching the leaving group and final proton sink. Similarly, listing `H₂O` in `reagents` and `water` in `solvent` in both `examples` is slightly redundant structurally, though chemically justified because water is both stoichiometric nucleophile and bulk cosolvent.
4. **No `chemoselectivity` field in `outcome`:** As with `epoxidation`, in a diene or polyene the more electron-rich (more substituted) double bond reacts faster, which has nowhere dedicated to live in `outcome: {regiochemistry, stereochemistry}`.

## Suggestions

1. **`related`**
   - **Current state:** Outgoing links cover `alkene-bromination`, `oxymercuration-demercuration`, and `epoxidation`, but omit `epoxide-opening-acidic` (which already links here as `contrast`) and `allylic-bromination-nbs`.
   - **Suggested change:**
     - Add `{id: epoxide-opening-acidic, relation: contrast, note: protonated epoxides open with the same Markovnikov, anti selectivity}` to reciprocate the incoming `contrast` link from `epoxide-opening-acidic`.
     - Add `{id: allylic-bromination-nbs, relation: contrast, note: NBS with light or peroxide in nonpolar solvent brominates the allylic position by a radical chain instead of adding across C=C}` to address one of the most common Organic I reagent confusions (`NBS, H₂O, DMSO` vs `NBS, hν, CCl₄`).
     - Optionally add `{id: alkene-hydrohalogenation, relation: contrast, note: goes through a free carbocation rather than a bridged halonium ion, so rearrangements occur and addition is not stereospecifically anti}`.
   - **Confidence:** `high`

2. **`safety`**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety` entries for elemental bromine and DMSO:
     - `Br₂ is a dense, volatile lachrymator that is toxic by inhalation and causes severe, slow-healing skin burns; handle in a fume hood with aqueous sodium thiosulfate available to quench spills (a major practical reason crystalline NBS is often used instead).`
     - `DMSO rapidly penetrates skin and many gloves, carrying dissolved electrophiles and bromohydrins across the skin barrier.`
   - **Confidence:** `high`

3. **`competes_with` and `fails_when`**
   - **Current state:** `competes_with` lists only `Br⁻` capture to give the vicinal dibromide, and `fails_when` is omitted.
   - **Suggested change:**
     - Add to `competes_with`: `"Nucleophilic cosolvents (such as alcohols or acetic acid) or tethered internal nucleophiles (γ- or δ-hydroxyalkenes, unsaturated carboxylic acids) open the bromonium ion competitively or faster than water, giving β-haloethers or halolactones."`
     - Add `fails_when`:
       - `"Strongly electron-poor alkenes (such as α,β-unsaturated carbonyls or nitriles) react too slowly with Br₂ or NBS."`
       - `"Alkenes bearing strong cation-stabilizing groups (such as p-alkoxystyrenes, 1,2-diarylalkenes, or enol ethers) open via a resonance-stabilized carbocation rather than a tight bromonium ion, eroding anti stereospecificity (or hydrolyzing to α-bromocarbonyls in the case of enol ethers)."`
   - **Confidence:** `high`

4. **`steps[0].text` and `steps[2].text`**
   - **Current state:** `steps[0].text` says `"The π bond attacks Br₂ or NBS, giving a bridged bromonium ion."` (omitting both the bromine lone-pair back-donation needed in curved-arrow pushing to form a three-membered ring and the departing `Br⁻` / succinimide anion needed for charge balance); `steps[2].text` says `"Water removes a proton from the oxonium ion, giving the bromohydrin."`
   - **Suggested change:** Expand `steps[0].text` to: `"The π bond attacks Br₂ or NBS while a bromine lone pair bonds back to the other alkene carbon, expelling Br⁻ (from Br₂) or succinimide anion (from NBS) to give a bridged bromonium ion."` This gives students the complete three-arrow step and directly connects `steps[0]` to why `Br⁻` builds up with `Br₂` (`competes_with`) but not with `NBS` (`examples[1].notes`, where the succinimide anion ultimately accepts the proton released in `steps[2]`).
   - **Confidence:** `high`

5. **`summary`, `also_known_as`, and `outcome.stereochemistry`**
   - **Current state:** The entry is titled `"Halohydrin formation from alkenes"`, yet `summary` and `steps` mention only `Br₂` and `NBS`; `outcome.stereochemistry` states `"Anti addition, stereospecific. Cyclic alkenes give the racemic trans halohydrin."`
   - **Suggested change:**
     - Add a brief sentence to `summary` (matching `alkene-bromination`): `"Cl₂ (or NCS) and water react the same way via a chloronium ion to give a chlorohydrin."` (And optionally add `Chlorohydrin formation` to `also_known_as`.)
     - Add one sentence to `outcome.stereochemistry` warning against a classic exam trap imported from `alkene-bromination`: `"Acyclic (E)- and (Z)-alkenes give complementary racemic diastereomers (never a meso product, since OH and Br are different groups)."`
   - **Confidence:** `high`

6. **`evidence`**
   - **Current state:** `evidence[1]` states `"OH ends up on the more substituted carbon, the one that would better carry a positive charge."` By itself, that observation also holds for free-carbocation hydration and does not state what mechanistic feature of the bromonium pathway it establishes.
   - **Suggested change:**
     - Sharpen `evidence[1]` to state the inference: paired with strict *anti* stereospecificity (and absence of Wagner–Meerwein rearrangements on alkenes that rearrange in `H₃O⁺`), Markovnikov OH placement shows that the bridged bromonium ion and its ring-opening transition state are unsymmetrically polarized with substantial `δ+` on the more substituted carbon.
     - Add the classic Bartlett–Tarbell competition/kinetics evidence: adding external nucleophiles (`Cl⁻`, `NO₃⁻`) to aqueous `Br₂` diverts part of the alkene to mixed `1-bromo-2-chloro` or `2-bromoalkyl nitrate` adducts without increasing the rate of `Br₂` consumption (`rate = k[alkene][Br₂]`), proving that water captures a cationic intermediate formed in an earlier rate-determining step.
   - **Confidence:** `high`

7. **`weeks.revisited`**
   - **Current state:** `weeks` specifies `taught: S1-W10, order: 4` without `revisited`.
   - **Suggested change:** Add `revisited: [S2-W4]`, where halohydrins return both as precursors to epoxides (`halohydrin + base → epoxide`, noted in `related[2]`) and in mechanistic comparison with `epoxide-opening-acidic`.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
