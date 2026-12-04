# Gemini (gemini-4-carbon): review of diazonium-to-iodide

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/diazonium-to-iodide.yaml`](../../reactions/v1/diazonium-to-iodide.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 32 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`related[1]`**
   - **What it says:** `{id: diazotization, relation: uses}`
   - **What is wrong:** In `vocabulary.yaml`, `uses` means *"The linked reaction is a step of this one,"* whereas `previous-step` means *"The linked reaction usually comes before, making this reaction's starting material."* Here, `name` (*"Arenediazonium salts to aryl iodides with KI"*), `summary`, `outcome`, and `steps` all start from the preformed arenediazonium ion (`ArN₂⁺`), not from the primary arylamine (`ArNH₂`); `diazotization` is not a constituent step of `steps`, it prepares this reaction's starting material (even when carried out *in situ* immediately beforehand as in `examples[0]`). In addition, `diazotization` currently has no reciprocal link back to `diazonium-to-iodide`.
   - **Corrected text:** `{id: diazotization, relation: previous-step, note: prepares the arenediazonium salt in situ from a primary arylamine}` (and add reciprocal `{id: diazonium-to-iodide, relation: next-step}` in `reactions/diazotization.yaml`).
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit the core elementary events (`electron-transfer`, `homolysis`, `atom-transfer`), `area: amines`, and `weeks: {taught: S2-W8}` well, but show minor strain in three places:

1. **Flat linear `steps` array vs. radical chain + inorganic halide equilibria:** Iododediazoniation proceeds via a radical chain coupled to rapid trihalide/radical-anion equilibria (`I· + I⁻ ⇌ I₂⁻·`, `I₂⁻· + ArN₂⁺ -> I₂ + ArN₂·` or `2 I₂⁻· ⇌ I₃⁻ + I⁻`, and `Ar· + I₃⁻ -> ArI + I₂⁻·`). Because `steps` has no `initiation` / `propagation` / `equilibrium` structure (and `vocabulary.yaml` has no primitive that cleanly describes 2-center-3-electron radical–anion complexation `I· + I⁻ -> I₂⁻·`), initiation (`I⁻` electron transfer) and propagation (`I₂`/`I₃⁻` atom transfer) are compressed into three linear steps where `I₂`/`I₃⁻` appears unintroduced in `steps[2]`.
2. **Single `via` object per step:** `steps[0]` simultaneously generates two reactive radicals (`Ar–N=N·` and `I·`/`I₂⁻·`), both of which participate downstream, but `via` can record only `aryldiazenyl radical (Ar–N=N·)`.
3. **Unisolated *in situ* starting materials (`steps` vs. `examples`):** Because aqueous arenediazonium salts are almost never isolated, `steps` starts at `ArN₂⁺` while `examples[0]` practically starts from `4-bromoaniline`, leading to the hybrid string `4-bromoaniline (as 4-bromobenzenediazonium hydrogen sulfate)` and two-stage reagents packed into one string.

## Suggestions

1. **`steps[2].text`**
   - **Current state:** `"The aryl radical takes an iodine atom from I₂ or I₃⁻, which forms in the solution, giving the aryl iodide."`
   - **Suggested change:** Briefly explain where `I₂`/`I₃⁻` comes from and close the radical chain so students can follow the stoichiometry: e.g., `"Iodine atoms combine with excess I⁻ to give I₂⁻·, which reduces another diazonium ion (or disproportionates) to form I₂ and I₃⁻. The aryl radical abstracts an iodine atom from I₂ or I₃⁻ to give the aryl iodide and regenerate I·/I₂⁻·, propagating the chain."`
   - **Confidence:** high

2. **`examples[0].reagents` and `examples[0].temperature` (plus workup/synthetic note)**
   - **Current state:** `reagents: [NaNO₂ and H₂SO₄ at 0–5 °C, then aqueous KI]`, `temperature` omitted.
   - **Suggested change:** `reaction.schema.yaml` defines `reagents` as `text[]` in addition order rather than a single `"then"` string. Split into ordered additions, include warming after `KI` addition, and note the standard reductive workup used to destroy brown `I₂`/`I₃⁻` side products: e.g., `reagents: ["NaNO₂, H₂SO₄", "aqueous KI", "then aqueous NaHSO₃ or Na₂S₂O₃ (workup)"]` and `temperature: "0–5 °C, then rt"`. In `examples[0].notes`, consider noting that `1-bromo-4-iodobenzene` retains the C–Br bond intact and allows chemoselective cross-coupling or halogen–metal exchange at C–I (or add a second example such as `3-bromoaniline -> 1-bromo-3-iodobenzene` to illustrate a *meta* substitution pattern completely inaccessible by direct EAS on bromobenzene).
   - **Confidence:** high

3. **`safety` (missing field)**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety` covering the two major undergraduate lab hazards of this transformation:
     - `"Never isolate or allow arenediazonium salts (such as chlorides, nitrates, or hydrogen sulfates) to dry out; dry diazonium salts are shock- and heat-sensitive explosives. Generate cold (0–5 °C) in solution and use immediately."`
     - `"Adding KI releases stoichiometric N₂ gas rapidly and can cause vigorous foaming; add KI slowly in an open, vented flask with ample headspace."`
   - **Confidence:** high

4. **`evidence`**
   - **Current state:** Single item: `"Iodide reacts without a catalyst while chloride and bromide need copper(I), which fits iodide's much lower oxidation potential."`
   - **Suggested change:**
     - Add direct mechanistic evidence distinguishing the **aryl radical** path from unimolecular loss of `N₂` to an **aryl cation**: (a) radical-clock trapping — e.g., *2-(allyloxy)benzenediazonium* reacts with `KI` via fast intramolecular 5-*exo*-*trig* cyclization of the 2-(allyloxy)phenyl radical before iodine transfer to give *3-(iodomethyl)-2,3-dihydrobenzofuran*; and (b) reaction rates at 0–25 °C depend on `[I⁻]` and are much faster than unimolecular `N₂` loss in water (phenol hydrolysis).
     - Clarify `"much lower oxidation potential"` in `evidence[0]` (e.g., `"iodide is much easier to oxidize — has a much less positive reduction potential E°(X·/X⁻) and E°(X₂/X⁻) — than bromide or chloride"`), because general chemistry courses define $E^\circ_{\text{ox}} = -E^\circ_{\text{red}}$ (making $\text{I}^-$ *higher*, i.e. less negative, than $\text{Br}^-$ and $\text{Cl}^-$), whereas organic voltammetry uses the anodic electrode potential vs. reference (making $\text{I}^-$ *lower*, i.e. less positive).
   - **Confidence:** high

5. **`outcome.stereochemistry`**
   - **Current state:** `"Not applicable."`
   - **Suggested change:** Add a brief reason per schema convention (matching `sandmeyer-reaction`): `"Not applicable. Substitution occurs at an sp² aromatic ring carbon."`
   - **Confidence:** high

6. **`fails_when`**
   - **Current state:** `["Chloride or bromide is used in place of iodide. They don't react without copper(I)."]`
   - **Suggested change:** Add primary aliphatic amines (`R–NH₂`), a classic exam pitfall: `"Primary alkylamines are used instead of arylamines; alkanediazonium ions lose N₂ uncontrollably even at 0 °C to give carbocations and mixtures of substitution, elimination, and rearrangement products."` Also consider sharpening `fails_when[0]` to note that without Cu(I), aqueous `Cl⁻` or `Br⁻` does not undergo this radical substitution at 0–25 °C (and warming gives predominantly phenol via the aryl cation).
   - **Confidence:** high

7. **`related` (missing high-value links and reciprocity) and `weeks.revisited`**
   - **Current state:** Links `sandmeyer-reaction` (`variant`), `diazotization` (`uses`), and `balz-schiemann-reaction` (`contrast`; missing reciprocal).
   - **Suggested change:**
     - Add `{id: diazonium-to-phenol, relation: contrast, note: warming in water without iodide gives unimolecular N₂ loss to an aryl cation and phenol}` (links the exact competing reaction named in `competes_with[0]`).
     - Add `{id: suzuki-coupling, relation: next-step, note: aryl iodides undergo Pd(0) oxidative addition faster than aryl bromides or chlorides}` (directly highlights why making aryl iodides — especially `1-bromo-4-iodobenzene` in `examples[0]` — matters in synthesis, and consider adding `revisited: [S2-W14]` under `weeks`).
     - Optionally add `{id: diazonium-deamination, relation: contrast, note: copper-free radical dediazoniation to Ar–H with H₃PO₂}`.
     - Add reciprocal `{id: diazonium-to-iodide, relation: contrast}` in `reactions/balz-schiemann-reaction.yaml`.
   - **Confidence:** high

## Claims I couldn't verify

None.
