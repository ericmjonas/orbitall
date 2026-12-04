# Gemini (gemini-4-carbon): review of cyanohydrin-formation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/cyanohydrin-formation.yaml`](../../reactions/v1/cyanohydrin-formation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 35 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`summary` and `examples[0].reagents`**
   - **What it says:**
     - `summary`: `"so it is run with a cyanide salt and less than one equivalent of acid."`
     - `examples[0].reagents`: `["NaCN", "H₂SO₄ or HCl, added slowly and less than one equivalent, so some cyanide stays free"]`
   - **What is wrong:** Two stoichiometry/acid–base errors combine here:
     1. **Proton balance relative to the carbonyl substrate:** Forming 1 equiv of cyanohydrin (`RCHO + CN⁻ + H⁺ -> RCH(OH)CN`) consumes **1 full equivalent of `H⁺`** as well as `CN⁻`. Water cannot supply the stoichiometric proton (`RCHO + CN⁻ + H₂O ⇌ RCH(OH)CN + HO⁻` has $K \approx 10^{-3}$ to $10^{-4}$ because $\mathrm{p}K_\mathrm{a}(\text{HCN}) = 9.2 \ll \mathrm{p}K_\mathrm{w} = 14.0$; accumulating $\text{HO}^-$ reverses cyanohydrin formation as noted in `fails_when[2]` and promotes benzoin condensation with benzaldehyde). Unqualified `"less than one equivalent of acid"` means $<1\text{ equiv}$ relative to the limiting aldehyde, which caps conversion stoichiometrically below 100%. Full conversion requires **$\ge 1\text{ equiv}$ of $\text{H}^+$ relative to the carbonyl**, paired with **excess cyanide salt** (e.g., $\sim 1.2\text{ equiv}$ `NaCN` and $1.0\text{ equiv}$ `HCl`), so that acid is less than one equivalent *relative to `NaCN`*.
     2. **Diprotic `H₂SO₄`:** Both protons of `H₂SO₄` ($\mathrm{p}K_{\mathrm{a}1} \approx -3$, $\mathrm{p}K_{\mathrm{a}2} = 1.99$) transfer quantitatively to $\text{CN}^-$ ($\mathrm{p}K_\mathrm{a}(\text{HCN}) = 9.2$). Adding $0.5\text{–}0.9\text{ equiv}$ of `H₂SO₄` per $1.0\text{ equiv}$ of `NaCN` ("less than one equivalent") delivers $1.0\text{–}1.8\text{ equiv}$ of $\text{H}^+$, protonating *all* of the cyanide and driving the solution strongly acidic (`fails_when[1]`).
   - **Corrected text:**
     - `summary`: `"It needs both free cyanide (the nucleophile) and a stoichiometric proton source, so it is run with a slight excess of cyanide salt and one equivalent of acid (less H⁺ than cyanide, so some CN⁻ stays free)."`
     - `examples[0].reagents`:
       ```yaml
       reagents:
         - NaCN (slight excess, ~1.2 equiv)
         - HCl (~1 equiv, added slowly; less than the molar amount of NaCN so some cyanide stays free)
       ```
   - **Confidence:** `high`

2. **`outcome.stereochemistry`**
   - **What it says:** `"An aldehyde or an unsymmetrical ketone gives a new stereocenter. Cyanide adds to either face of the planar carbonyl at the same rate, so the product is racemic."`
   - **What is wrong:** Two overgeneralizations:
     1. **Formaldehyde** (`H₂C=O`) is an aldehyde, yet gives achiral 2-hydroxyacetonitrile (glycolonitrile, `HOCH₂CN`) with no stereocenter.
     2. Equal-rate attack on the two faces to give a racemate holds **only when the starting aldehyde or ketone (and reaction environment) is achiral**, making the *Re* and *Si* faces enantiotopic. When the aldehyde or unsymmetrical ketone already contains a stereocenter (e.g., α-chiral carbonyls from `S1-W6` or aldoses in the Kiliani–Fischer cyanohydrin synthesis), the carbonyl faces are **diastereotopic**, cyanide attacks them at unequal rates, and the product is a mixture of diastereomers rather than a racemate. (Compare `grignard-addition`, which explicitly specifies `"when the carbonyl compound and the reagent are achiral"` and separates formaldehyde from other aldehydes.)
   - **Corrected text:**
     ```yaml
     stereochemistry: >
       An aldehyde (other than formaldehyde) or an unsymmetrical ketone gives a
       new stereocenter. When the starting carbonyl compound and reagents are
       achiral, the two faces of the planar C=O are enantiotopic; cyanide adds
       to each at the same rate (and the enantiomeric cyanohydrins have equal
       stability), so the product is racemic. Chiral substrates have
       diastereotopic faces and give diastereomers.
     ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`vocabulary.yaml` models the elementary bond changes cleanly (`nucleophilic-addition` via `intermediate: tetrahedral alkoxide`, then `proton-transfer`), and `area`, `weeks`, and `relations` fit naturally. However, `reaction.schema.yaml` shows minor strain in three places on this reaction:
1. **Indistinguishable catalytic equilibrium vs stoichiometric workup in `steps`:** Structurally, `[nucleophilic-addition] -> [proton-transfer]` is identical to `grignard-addition`. Because `steps` lacks both a `reversible` flag and any structural distinction between an in-situ catalytic turnover step (where step 2 regenerates the step 1 nucleophile in the same pot) and a separate post-reaction quench (`then H₃O⁺`), all of the core `S1-W12` vs `S1-W13` mechanistic contrasts—reversibility of *both* steps, one-pot buffering, and catalytic `CN⁻` regeneration—must be carried in free-text prose.
2. **No structured stoichiometry/buffering in `examples[*].reagents`:** Because cyanohydrin formation hinges on maintaining `moles(CN⁻ salt) > moles(H⁺) ≥ moles(C=O)`, the author had to pack a stoichiometry explanation directly into a `reagents` string, contributing to the substrate-vs-reagent equivalent ambiguity above.
3. **No `chemoselectivity` / `equilibrium` slot in `outcome`:** Equilibrium substrate selectivity (`aldehydes > unhindered aliphatic ketones >> hindered or aryl ketones`) is a central lesson of reversible carbonyl additions, but `outcome` only allows `regiochemistry` and `stereochemistry`, scattering equilibrium trends across `summary`, `examples[1].shows`, and `fails_when`.

## Suggestions

1. **`related` and `weeks.revisited`**
   - **Current state:** `related` links only to `carbonyl-hydration` (`contrast`) and `grignard-addition` (`contrast`); `weeks` has no `revisited` entry.
   - **Suggested change:** Add `next-step` links to `nitrile-hydrolysis` (acidic hydrolysis of a cyanohydrin gives an α-hydroxy carboxylic acid such as mandelic or lactic acid) and `nitrile-reduction` (reduction of a cyanohydrin gives a β-amino alcohol), with reciprocal `previous-step` links on those entries, and add `revisited: [S2-W10]` where nitrile reactions are taught. These two transformations are the primary reason cyanohydrin formation is taught as a core C–C bond-forming reaction in MIT 5.12/5.13, Clayden, and McMurry.
   - **Confidence:** `high`

2. **`fails_when[0]`**
   - **Current state:** `"The ketone is hindered. The equilibrium then lies on the ketone side."`
   - **Suggested change:** Expand to include conjugated **aryl ketones** alongside sterically hindered ketones: `"The ketone is sterically hindered (such as di-tert-butyl ketone) or conjugated with an芳/aryl ring (such as acetophenone or benzophenone). Steric crowding in the tetrahedral product or conjugation stabilizing the C=O shifts the equilibrium to the ketone side."` (Drop "芳/"; i.e., `"conjugated with an aryl ring"`.) Both steric hindrance and aryl conjugation are standard textbook scope limits (McMurry Ch. 19.6; Clayden Ch. 6).
   - **Confidence:** `high`

3. **`steps[1].text`**
   - **Current state:** `"HCN (or water) protonates the alkoxide, which gives the cyanohydrin and regenerates cyanide. So cyanide is a catalyst in the addition of HCN."`
   - **Suggested change:** Clarify that this step is also reversible and tighten the proton-transfer bookkeeping (since protonation by `H₂O` forms `HO⁻`, which only regenerates `CN⁻` after a subsequent proton transfer from `HCN`, whereas `HCN` directly gives `CN⁻` in one step): `"HCN reversibly protonates the alkoxide to give the cyanohydrin and regenerate cyanide (if water protonates the alkoxide instead, the resulting HO⁻ immediately deprotonates HCN to regenerate CN⁻). Thus cyanide is a catalyst in the addition of HCN."`
   - **Confidence:** `high`

4. **`evidence[0]`**
   - **Current state:** `"The reaction is slow with HCN alone and fast once a little base or cyanide salt is added, so CN⁻, not HCN, is the nucleophile. This was the first carbonyl addition whose mechanism was worked out this way (Lapworth)."`
   - **Suggested change:** Explicitly state the experimental rate law ($\text{rate} = k[\text{carbonyl}][\text{CN}^-]$), which shows not only that $\text{CN}^-$ is the active nucleophile, but also that nucleophilic attack of $\text{CN}^-$ is rate-determining prior to fast protonation.
   - **Confidence:** `high`

5. **`competes_with`**
   - **Current state:** Lists only the benzoin condensation of aromatic aldehydes.
   - **Suggested change:** Consider adding a second bullet noting that with α,β-unsaturated ketones (enones), reversible 1,2-cyanohydrin formation is often outcompeted by irreversible 1,4-conjugate addition of cyanide to give β-cyano ketones (a classic thermodynamic vs kinetic selectivity contrast revisited in `S2-W5`).
   - **Confidence:** `high`

6. **`safety[0]` and `examples[0].temperature`**
   - **Current state:** `safety[0]` warns about `HCN` gas and cyanide salts; `examples[0]` omits `temperature`.
   - **Suggested change:** Note in `safety[0]` that `HCN` boils near room temperature ($26\ ^\circ\text{C}$) and that isolated cyanohydrins themselves (such as mandelonitrile and acetone cyanohydrin) are also acutely toxic by skin absorption or ingestion because they release `HCN`. Optionally add `temperature: 0 °C to room temperature` on `examples[0]` to reflect cooling that keeps `HCN` in solution during slow acidification.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
