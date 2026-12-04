# Gemini (gemini-4-carbon): review of electrocyclic-photochemical

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/electrocyclic-photochemical.yaml`](../../reactions/v1/electrocyclic-photochemical.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 19 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction with **minor strain**:

1. **No photophysical primitives or conical-intersection `via` kind:** Physically, photochemical electrocyclization involves vertical electronic excitation ($S_0 \xrightarrow{h\nu} S_1$) to a singlet excited-state intermediate followed by conrotatory or disrotatory twisting through an $S_1/S_0$ conical intersection rather than a classic single-surface saddle point. Because `vocabulary.yaml` has no `photoexcitation` (or nonadiabatic decay / `intersystem-crossing`) primitive (`electron-transfer` is intermolecular donor–acceptor SET) and `via-kinds` allows only `intermediate` or `transition-state`, photon absorption and pericyclic bond reorganization have to be collapsed into one `[electrocyclic]` step via `{kind: transition-state, name: excited-state electrocyclic transition state}`. At the MIT 5.12/5.13 FMO level this simplification works well pedagogically, though the same gap affects `photochemical-2-2-cycloaddition`.
2. **Light modeled as a reagent:** `examples[*].reagents` (`minItems: 1`) requires listing `hν (UV light)` as a reagent since there is no dedicated irradiation/wavelength field.
3. **Bundling 4π and 6π (plus closure and opening) into one entry:** Unlike the split thermal entries (`electrocyclic-4pi-thermal` and `electrocyclic-6pi-thermal`), this file covers both 4π and 6π photochemical reactions. Because compiled overview pages render only `examples[0]`, the 4π disrotatory example (`examples[1]`) is hidden on single-example views, and the single `steps[0]` entry has to generalize across electron counts and reaction directions.

## Suggestions

1. **`evidence[0]`**
   - **Current state:** `The same substrate gives the opposite diastereomer under light and under heat, as orbital symmetry predicts.`
   - **Suggested change:** Clarify the 6π vs 4π distinction so students do not try to apply this statement literally to `examples[1]`, whose own note points out that the thermal reaction runs in the reverse direction (ring opening) rather than giving the `trans`-cyclobutene: e.g., `For 6π hexatrienes, the same substrate gives opposite cyclohexadiene diastereomers under light and under heat; for 4π diene closures (where the thermal reaction runs in reverse), (2E,4E)- and (2E,4Z)-hexa-2,4-diene stereospecifically give cis- and (±)-trans-3,4-dimethylcyclobut-1-ene at low conversion, ruling out a freely rotating biradical.`
   - **Confidence:** high

2. **`steps[0].text`**
   - **Current state:** Ends with `...so the termini rotate the other way to bond.` (describing ring closure only).
   - **Suggested change:** Include ring opening as well so `steps[0]` matches `summary` (7-dehydrocholesterol ring opening on the way to vitamin D) and `outcome.regiochemistry` ("the bond that forms or breaks"): e.g., `...so the termini rotate in the opposite sense from the thermal reaction as the σ bond forms (or, in ring opening of a cyclobutene or cyclohexadiene, breaks).`
   - **Confidence:** high

3. **`fails_when`**
   - **Current state:** Lists only product over-irradiation (`The product also absorbs at the wavelength used and reacts further.`).
   - **Suggested change:** Add conformational inability to bring the reactive termini together in ring closures, plus triplet sensitization:
     - `Ring closure fails when the polyene cannot adopt the reactive geometry—for example, a 1,3-diene locked s-trans across fused rings, or a 1,3,5-triene whose central alkene cannot adopt (or photoisomerize to) the (Z) geometry.`
     - `A triplet sensitizer is used instead of direct UV irradiation, populating T1 and diverting the polyene toward E/Z isomerization or stepwise biradical [2+2] pathways rather than concerted singlet electrocyclization.`
   - **Confidence:** high

4. **`competes_with[0]`**
   - **Current state:** `E/Z isomerization of the double bonds, which also happens in the excited state.`
   - **Suggested change:** Note its practical stereochemical consequence: `E/Z isomerization of the double bonds in the excited state; at high conversion, photoisomerized starting material can cyclize to the other diastereomer and erode apparent stereospecificity.`
   - **Confidence:** high

## Claims I couldn't verify

None.
