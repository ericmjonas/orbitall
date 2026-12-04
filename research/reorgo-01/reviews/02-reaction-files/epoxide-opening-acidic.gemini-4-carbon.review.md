# Gemini (gemini-4-carbon): review of epoxide-opening-acidic

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/epoxide-opening-acidic.yaml`](../../reactions/v1/epoxide-opening-acidic.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 58 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`related[1]`** (`anti-dihydroxylation`)
   - **What it says:** `id: anti-dihydroxylation`, `relation: variant`, `note: the same reaction with water as the nucleophile`.
   - **What is wrong:** `anti-dihydroxylation` is not epoxide opening with water (which `summary` already includes inside `epoxide-opening-acidic`); it is the two-step conversion of an **alkene** to an *anti*-1,2-diol via peroxyacid epoxidation followed by aqueous acidic epoxide opening. Consistent with that, `anti-dihydroxylation` links back to `epoxide-opening-acidic` with `relation: uses`. Marking `anti-dihydroxylation` as `variant` breaks directional reciprocity (`uses` ↔ `step-of`) and misstates its substrate and scope.
   - **Corrected text:**
     ```yaml
     - id: anti-dihydroxylation
       relation: step-of
       note: aqueous acid opening of the epoxide is the second step after peroxyacid epoxidation of an alkene
     ```
   - **Confidence:** `high`

2. **`summary`**
   - **What it says:** `"Acid protonates the epoxide oxygen, and a weak nucleophile such as methanol or water opens the ring. When one carbon is tertiary or benzylic, attack goes mainly there, because that carbon carries most of the positive charge. The attack is still from the back, so the product is trans, and there is no free carbocation."`
   - **What is wrong:** (a) `"The attack is still from the back, so the product is trans"` is false and student-misleading for acyclic epoxides — including both `examples[0]` (`2,2-dimethyloxirane` → achiral `2-methoxy-2-methylpropan-1-ol`) and `examples[1]` (`(R)-2-phenyloxirane` → acyclic `(S)-2-methoxy-2-phenylethan-1-ol`). Backside attack causes **inversion of configuration at the attacked carbon**, which gives a *trans* product specifically when the epoxide is **cyclic**. (b) `"tertiary or benzylic"` omits `allylic`, which is included in `outcome.regiochemistry`.
   - **Corrected text:** `"Acid protonates the epoxide oxygen, and a weak nucleophile such as methanol or water opens the ring. When one carbon is tertiary, benzylic, or allylic, attack goes mainly there, because that carbon carries most of the positive charge. Attack is still from the back with inversion at the attacked carbon (giving trans products from cyclic epoxides), without a free carbocation."`
   - **Confidence:** `high`

3. **`outcome.regiochemistry` and `steps[1].text`**
   - **What it says:** `outcome.regiochemistry`: `"At a tertiary, benzylic or allylic carbon, the nucleophile attacks the more substituted carbon. For a primary/secondary epoxide such as propylene oxide, there is no reliable preference and a mixture forms."` (And `steps[1].text`: `"Methanol attacks the more substituted carbon from the back..."`)
   - **What is wrong:** Equating a tertiary, benzylic, or allylic carbon with `"the more substituted carbon"` fails whenever a benzylic or allylic carbon is equally (or less) substituted than the other epoxide carbon — for example, in a 1,2-disubstituted epoxide such as `2-methyl-3-phenyloxirane` or `2-methyl-3-vinyloxirane`, both ring carbons are secondary, yet nucleophilic attack occurs selectively at the benzylic or allylic carbon because it better stabilizes developing positive charge.
   - **Corrected text:** For `outcome.regiochemistry`: `"When one carbon is tertiary, benzylic, or allylic, the nucleophile attacks that carbon — the one better able to stabilize developing positive charge. For a primary/secondary alkyl epoxide such as propylene oxide, neither electronic bias nor steric hindrance dominates, and a mixture of regioisomers forms."` (And in `steps[1].text`: `"A weak nucleophile (such as methanol or water) attacks the carbon that better stabilizes positive charge from the back..."`)
   - **Confidence:** `high`

4. **`evidence[1]` and `evidence[2]`**
   - **What it says:**
     - `evidence[1]`: `"Carbocation rearrangement products are not seen, so there is no free carbocation."`
     - `evidence[2]`: `"Regiochemistry follows cation stability only when one carbon is tertiary or benzylic."`
   - **What is wrong:**
     - `evidence[1]` is overbroad and misidentifies the key evidence: strained terpene epoxides (e.g., α-pinene oxide), aryl epoxides, and hindered epoxides in strongly acidic or poorly nucleophilic media *do* give Wagner–Meerwein or 1,2-hydride/alkyl-shift carbonyl rearrangement products, whereas simple substrates like `2,2-dimethyloxirane` have no exothermic alkyl shift available anyway. The classic experimental proof against a free planar carbocation in standard alkyl epoxide solvolysis is **stereospecific inversion even at a tertiary stereocenter** (e.g., `1-methylcyclohexene oxide` gives exclusively the *trans* product, with none of the *cis* diastereomer a planar tertiary carbocation would give) together with **nucleophile participation in the rate law** (borderline A-2 kinetics: rate increases with added stronger nucleophiles at fixed pH, with negative ΔS‡ and ΔV‡).
     - `evidence[2]` (`"only when one carbon is tertiary or benzylic"`) directly contradicts `outcome.regiochemistry` by excluding **allylic** epoxides (e.g., `2-vinyloxirane`, which opens predominantly at the allylic carbon under acidic methanolysis/hydrolysis), and states a regioselectivity rule rather than how substituent effects provide mechanistic evidence.
   - **Corrected text:**
     ```yaml
     evidence:
       - Chiral and cyclic epoxides open with complete inversion even at tertiary alkyl carbons (for example, 1-methylcyclohexene oxide gives exclusively the trans product with no cis isomer), ruling out a free planar carbocation and proving backside attack.
       - Reaction rates increase with the concentration and nucleophilicity of the attacking species at constant pH (with negative ΔS‡ and ΔV‡), supporting a bimolecular (borderline SN2 / A-2) rate-determining step rather than unimolecular C–O heterolysis.
       - Product distributions across substituted epoxides show competition between δ+ stabilization and steric hindrance: tertiary, benzylic, and allylic carbons direct attack to the δ+-stabilized carbon, whereas primary/secondary alkyl epoxides give mixtures because secondary alkyl stabilization is too weak to override sterics.
     ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction with **minor strain** in three specific places:

1. **Single `via` per step (`steps[1].via`):** `reaction.schema.yaml` allows only one `via: {kind: intermediate | transition-state, name: text}` object per step, conflating the *transition state traversed during* an elementary step with the *intermediate produced at the end* of that step. Here `steps[1]` passes through a pedagogically crucial transition state (`loose, SN1-like SN2 transition state`) **and** generates a discrete cationic intermediate (`protonated β-methoxy alcohol / oxonium ion`) deprotonated in `steps[2]`. Choosing `transition-state` here leaves the oxonium ion unnamed until `steps[2].text` suddenly refers to `"The oxonium ion on the new methoxy group"`, whereas sibling files `anti-dihydroxylation` and `halohydrin-formation` make the opposite compromise (`via: {kind: intermediate, name: oxonium ion}`) and lose the transition-state label.
2. **Coarse `backside-substitution` primitive:** Among the 24 primitives in `vocabulary.yaml`, `[backside-substitution]` is the only valid choice for concerted backside ring opening (since `[heterolysis, cation-capture]` would falsely imply a discrete carbocation), so `epoxide-opening-acidic` and `epoxide-opening-basic` carry identical primitive sequences on the ring-opening step (`[backside-substitution]`) despite opposite electronic polarization and regioselectivity.
3. **Chronological direction of `weeks.revisited`:** `epoxide-opening-acidic` is properly filed in `ethers-epoxides-sulfides` (`taught: S2-W4`), yet students first encounter aqueous acidic epoxide opening earlier in `S1-W10` inside `anti-dihydroxylation` (`uses: epoxide-opening-acidic`); `weeks` models later revisits after `taught`, not earlier previews inside composite reactions.

## Suggestions

1. **`steps[1].text` and `steps[2].text` (explicit intermediate formation & general nucleophile wording)**
   - **Current state:** `steps[1].text` ends at the transition state without naming the resulting protonated ether intermediate, and both `steps[1].text` and `steps[2].text` hardcode `"Methanol"`, `"new methoxy group"`, and `"neutral ether"` even though `summary` covers weak nucleophiles generally (including water, which gives a 1,2-diol rather than an ether).
   - **Suggested change:** Close `steps[1].text` by stating that ring opening produces the hydroxyl group on the other carbon and a protonated alkoxy/oxonium group at the attacked carbon, and phrase `steps[1].text` and `steps[2].text` for `"a weak nucleophile (such as methanol or water)"` giving `"the neutral β-alkoxy alcohol or 1,2-diol"`.
   - **Confidence:** `high`

2. **`outcome.stereochemistry` and `competes_with[1]` (SN1 crossover for doubly stabilized cations & Brønsted-acid rearrangement)**
   - **Current state:** `outcome.stereochemistry` says `"Inversion at the attacked carbon, even at a tertiary one. Cyclic epoxides give trans products."`, and `competes_with[1]` says `"Rearrangement to an aldehyde or ketone with Lewis acids."`
   - **Suggested change:** Qualify `outcome.stereochemistry` as `"Inversion at the attacked carbon, even at a tertiary alkyl one; cyclic epoxides give trans products (trans-diaxial on six-membered rings). Epoxides that form an especially stable carbocation (such as tertiary benzylic 1-phenylcyclohexene oxide or p-alkoxybenzylic epoxides, or styrene oxide in strongly ionizing water) can open partly via a true carbocation, eroding inversion."` In `competes_with[1]`, expand to `"Rearrangement to an aldehyde or ketone (1,2-hydride or alkyl/aryl shift) with Lewis acids or strong Brønsted acids in poorly nucleophilic media."`
   - **Confidence:** `high`

3. **`fails_when` (basic nucleophiles & acid-labile groups)**
   - **Current state:** Lists only `"The epoxide has no tertiary, benzylic or allylic carbon and a single regioisomer is needed."`
   - **Suggested change:** Add two classic sophomore synthesis pitfalls:
     - `"Basic nucleophiles (such as amines, alkoxides, thiolates, cyanide, or organometallic reagents) are used — acid protonates and deactivates them instead of catalyzing ring opening."`
     - `"The substrate contains acid-labile groups (such as acetals, Boc carbamates, or TMS/TBS silyl ethers) that cleave under the reaction conditions."`
   - **Confidence:** `high`

4. **`related` (missing high-value links)**
   - **Current state:** Links to `epoxide-opening-basic`, `anti-dihydroxylation`, `ether-cleavage-hx`, and `halohydrin-formation`, omitting `epoxide-opening-grignard` and `epoxidation` (note also that `halohydrin-formation` lacks a reciprocal `contrast` link back to `epoxide-opening-acidic`).
   - **Suggested change:** Add `{id: epoxide-opening-grignard, relation: contrast, note: carbon nucleophiles attack the less hindered carbon under basic conditions}` (completing the `S2-W4` epoxide-opening trio) and `{id: epoxidation, relation: previous-step, note: peroxyacid epoxidation of alkenes makes the epoxide starting material}`.
   - **Confidence:** `high`

5. **`safety` (missing field)**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety`:
     - `"Low-molecular-weight epoxides and styrene oxide are electrophilic alkylating agents (mutagenic and suspected or known carcinogens), and volatile epoxides such as 2,2-dimethyloxirane are highly flammable; handle in a fume hood."`
     - `"Acid-catalyzed ring opening and polymerization of concentrated epoxides are strongly exothermic (~25 kcal/mol ring strain); add acid catalyst slowly to a dilute solution."`
   - **Confidence:** `high`

## Claims I couldn't verify

None.
