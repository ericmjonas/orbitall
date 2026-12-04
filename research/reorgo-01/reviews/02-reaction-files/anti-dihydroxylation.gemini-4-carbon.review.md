# Gemini (gemini-4-carbon): review of anti-dihydroxylation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/anti-dihydroxylation.yaml`](../../reactions/v1/anti-dihydroxylation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 24 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`outcome.regiochemistry`**
   - **What it says:** `Not applicable to the diol, since both atoms added are OH. With an unsymmetrical epoxide, water attacks the carbon that better carries positive charge.`
   - **What is wrong:** Stating unconditionally that water attacks the carbon better able to carry positive charge in *any* unsymmetrical epoxide is inaccurate for primary/secondary epoxides (such as propylene oxide, where steric hindrance at the secondary carbon offsets weak $\delta^+$ stabilization so $\mathrm{H_2{}^{18}O}$ attacks both carbons with little preference) and directly contradicts `epoxide-opening-acidic`, which restricts selective attack at the more substituted carbon to tertiary, benzylic, or allylic positions.
   - **Corrected text:** `Not applicable to the unlabelled diol, since both atoms added are OH. In the epoxide-opening step (relevant with isotopic labeling or chiral substrates), water selectively attacks the more substituted carbon when it is tertiary, benzylic, or allylic, whereas primary/secondary epoxides give mixtures.`
   - **Confidence:** high

2. **`related[1]` (reciprocity with `epoxide-opening-acidic`)**
   - **What it says:** `anti-dihydroxylation` has `{id: epoxide-opening-acidic, relation: uses}`, while `epoxide-opening-acidic` links back with `relation: variant` (`the same reaction with water as the nucleophile`).
   - **What is wrong:** `uses` requires a reciprocal `step-of` link (matching `epoxidation`, which links back with `step-of`). Because `anti-dihydroxylation` goes from alkene $\to$ epoxide $\to$ 1,2-diol, `epoxide-opening-acidic` is its second step, not a `variant` of the overall transformation.
   - **Corrected text:** Keep `relation: uses` in `reactions/anti-dihydroxylation.yaml` (optionally adding `note: second step, with water as the nucleophile`, paired with `note: first step` on `related[0]`), and update the reciprocal entry in `reactions/epoxide-opening-acidic.yaml` from `variant` to `step-of` (`note: acidic hydrolysis with water is its second step`).
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit the core chemistry well (`alkenes` taught in `S1-W10` and revisited in `S2-W4`, `uses`/`contrast` relations, and the four elementary `primitives`), but show **minor strain** in three places:

1. **Overloaded single `via` per step (`transition-state` vs resulting `intermediate`):** Because each `steps[*]` entry accepts only one `via` object, composing multi-step sequences forces the author to drop transition-state descriptions present in the component reactions. In `epoxidation.yaml`, `[concerted-addition]` carries `via: {kind: transition-state, name: butterfly transition state}`, whereas here `steps[0]` must use `via` for `{kind: intermediate, name: epoxide}`; likewise, `epoxide-opening-acidic.yaml` records `via: {kind: transition-state, name: loose, SN1-like SN2 transition state}` on `[backside-substitution]`, whereas `steps[2]` here overwrites `via` with `{kind: intermediate, name: oxonium ion}`.
2. **Two-pot sequences in `examples` and `steps`:** `examples[*]` has a single `solvent` string and a flat `reagents` array rather than per-operation stages, pushing `"in CH₂Cl₂"` into `reagents[0]` and `"then ..."` prose into both `reagents[1]` and `solvent`, while the linear `steps` array has no structural pot/workup boundary between organic-phase epoxidation (`steps[0]`) and aqueous-acid hydrolysis (`steps[1..3]`).
3. **No `outcome.chemoselectivity` field:** There is no dedicated `outcome` slot to note that peroxyacids selectively epoxidize more electron-rich alkenes (and oxidize sulfides/amines faster than alkenes) while step 2 cleaves acid-labile groups.

## Suggestions

1. **`safety` (missing field)**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety` noting that organic peroxyacids (`mCPBA`, peroxyacetic acid) are strong oxidizers and heat-/shock-sensitive peroxides when concentrated or contaminated with transition metals, and that excess peroxyacid should be quenched (e.g., with aqueous sodium sulfite or bisulfite) before concentrating organic extracts.
   - **Confidence:** high

2. **`examples[0].notes` and `competes_with`**
   - **Current state:** `examples[0].notes` says `Peroxyacetic acid in aqueous acetic acid does both steps in one pot.` and `competes_with` mentions only alcohol solvents.
   - **Suggested change:** Note that in acetic or formic acid media (`CH₃CO₃H` in `AcOH`, or `H₂O₂` in `HCO₂H`), the carboxylic acid competes with water to open the protonated epoxide to a *trans* hydroxy ester (glycol monoacetate or monoformate), so preparative procedures typically follow with aqueous `NaOH` hydrolysis (or heating in dilute aqueous mineral acid) to convert the ester completely to the 1,2-diol.
   - **Confidence:** high

3. **`examples[0..1].reagents` and `examples[1].temperature`**
   - **Current state:** Both examples list `reagents: [mCPBA in CH₂Cl₂, then dilute aqueous H₂SO₄]` with `solvent: CH₂Cl₂, then water`, and neither specifies `temperature`.
   - **Suggested change:** Change `reagents` to `[mCPBA, then dilute aqueous H₂SO₄]` (avoiding duplication with `solvent`, and noting workup of `CH₂Cl₂`/*m*-chlorobenzoic acid between stages or use of a miscible cosolvent such as THF or dioxane for water-insoluble epoxides), and add `temperature: 0 °C (first step), then rt` on `examples[1]` since `(Z)-but-2-ene` boils at 3.7 °C and is a gas at room temperature.
   - **Confidence:** high

4. **`steps[2].via` and `steps[3].text`**
   - **Current state:** `steps[2].via` is `{kind: intermediate, name: oxonium ion}`, and `steps[3].text` says `Water removes a proton from the oxonium ion, giving the diol.`
   - **Suggested change:** Rename `steps[2].via` to `{kind: intermediate, name: protonated diol (oxonium ion)}` (and update `steps[3].text` to `from the protonated diol, giving the diol and regenerating H₃O⁺`) so students do not confuse the ring-opened oxonium ion with the closed-ring `protonated epoxide` in `steps[1]` (which `epoxide-opening-acidic` calls `protonated epoxide (oxonium ion)`) and can see explicitly that acid is catalytic in ring opening.
   - **Confidence:** high

5. **`fails_when` (missing field)**
   - **Current state:** Omitted.
   - **Suggested change:** Add `fails_when` noting that aryl-substituted or polyalkyl alkenes whose epoxides can open via a discrete resonance-stabilized carbocation ($S_N1$, e.g., styrenes, stilbenes, 1-phenylcyclohexene) lose *anti* stereospecificity (giving *syn*/*anti* diol mixtures) or undergo acid-catalyzed Meinwald/pinacol-type rearrangement to aldehydes or ketones.
   - **Confidence:** high

6. **`related` (missing links)**
   - **Current state:** Links `epoxidation`, `epoxide-opening-acidic`, `syn-dihydroxylation`, and `alkene-bromination`.
   - **Suggested change:** Add `{id: epoxide-opening-basic, relation: contrast, note: "aqueous HO⁻ also opens unhindered epoxides to trans-1,2-diols, attacking the less hindered carbon"}` (an important S2-W4 comparison, especially on enantiopure unsymmetrical epoxides where acidic vs basic opening gives opposite enantiomers) and optionally `{id: pinacol-rearrangement, relation: next-step, note: "stronger dehydrating acid rearranges 1,2-diols to ketones or aldehydes"}`.
   - **Confidence:** high

7. **`evidence`**
   - **Current state:** Lists stereospecificity on cyclic and *(Z)*/*(E)* alkenes plus isolation/competence of the epoxide intermediate.
   - **Suggested change:** Consider adding a third bullet noting that hydrolyzing the intermediate epoxide in $\mathrm{H_2{}^{18}O}$ incorporates exactly one $^{18}\mathrm{O}$ atom into the 1,2-diol, proving C–O bond cleavage by nucleophilic attack of water and revealing which carbon is attacked in unsymmetrical epoxides.
   - **Confidence:** high

## Claims I couldn't verify

None.
