# Gemini (gemini-4-carbon): review of eas-nitration

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/eas-nitration.yaml`](../../reactions/v1/eas-nitration.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 4 min 34 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model `eas-nitration` well overall, with a few minor strains:

1. **Primitive granularity (`proton-transfer` and `heterolysis`):** `electrophilic-addition` explicitly covers arenium ion formation (`steps[2]`), but `proton-transfer` has to represent both a simple heteroatom Brønsted acid–base equilibrium (`steps[0]`, protonating $\mathrm{HNO_3}$) and electrofuge loss / carbocation rearomatization (`steps[3]`, removing $\mathrm{H^+}$ from the $sp^3$ ring carbon to restore the aromatic $\pi$ sextet). Likewise, `steps[1]` (`heterolysis`) captures $\mathrm{C/N-OH_2^+}$ bond cleavage well enough (matching `eas-meta-director` and `eas-halogen-director`), though it leaves implicit the simultaneous oxygen lone-pair push that forms the second $\mathrm{N=O}$ $\pi$ bond ($sp^2 \to sp$, unlike $sp^3 \to sp^2$ `tetrahedral-collapse`).
2. **Flattening pre-equilibrium electrophile generation and substrate reaction into a single linear `steps` array, plus `via` semantics:** Steps 0–1 are a reversible reagent-only pre-equilibrium generating $\mathrm{NO_2^+}$ (driven in conc. $\mathrm{H_2SO_4}$ by a spectator protonation of $\mathrm{H_2O}$ to $\mathrm{H_3O^+}$ that has to be omitted), before the organic substrate enters irreversibly in Step 2. Because `steps` has no distinction between reagent activation and substrate path (nor step-level reversibility/RDS fields), linked EAS files handle electrophile generation inconsistently: `eas-nitration` uses two steps (`[proton-transfer]`, `[heterolysis]`), `eas-meta-director` and `eas-halogen-director` compress it into one (`[proton-transfer, heterolysis]`), and `eas-bromination` and `eas-sulfonation` omit it from `steps`. In addition, `via: {kind: intermediate, ...}` on `steps[1]` and `steps[2]` is used to name the intermediate *formed at the end* of an elementary step rather than a species passed *through* within the step (creating ambiguity when multi-primitive steps like `[proton-transfer, heterolysis]` omit the internal $\mathrm{H_2O^+-NO_2}$ intermediate).
3. **`relations`, `outcome`, and required `solvent`:** Using `variant` both for reactions with different EAS electrophiles (`eas-bromination`) and for general substituent-directing-effect cards (`eas-meta-director`, `eas-halogen-director`) stretches a single relation kind across two different conceptual roles; `outcome` lacks a `chemoselectivity` slot (pushing functional-group incompatibilities like anilines to `fails_when`); and required non-blank `solvent` forces the sentinel string `"none (the acid mixture)"`.

## Suggestions

1. **`related` (missing reciprocal and directing-effect links)**
   - **Current state:** Links to `eas-bromination`, `eas-meta-director`, `eas-halogen-director`, and `nitroarene-reduction`, but omits `eas-sulfonation` (which already links to `eas-nitration` as `variant`) and omits `eas-ortho-para-activator` (even though `outcome.regiochemistry` explicitly tells students, *"For substituted rings, see the directing-effect reactions"*).
   - **Suggested change:**
     - Add `{id: eas-sulfonation, relation: variant, note: a different electrophile; unlike nitration, sulfonation is reversible}` to restore reciprocity on `variant` and highlight the reversible vs. irreversible EAS comparison in `S1-W14`.
     - Add `{id: eas-ortho-para-activator, relation: variant, note: substitution of an activated ring (ortho/para director)}` so all three directing-effect entries referenced by `outcome.regiochemistry` are linked (with a reciprocal `variant` link on `eas-ortho-para-activator` if not already present).
     - Optionally add `{id: snar, relation: next-step, note: on halobenzenes, installs an ortho/para NO₂ group to enable nucleophilic aromatic substitution}`.
   - **Confidence:** high

2. **`steps[2].text` (guarding against the pentavalent-nitrogen arrow-pushing mistake)**
   - **Current state:** `"The π electrons of the ring attack the nitrogen of NO₂⁺. This breaks the aromaticity and is the slow step. The positive charge in the arenium ion is spread over the two ortho carbons and the para carbon."`
   - **Suggested change:** Mention the second curved arrow explicitly: `"The π electrons of the ring attack the nitrogen of O=N⁺=O, pushing one N=O π bond onto oxygen. This breaks the aromaticity and is the slow step..."` Because `steps[1].text` writes `O=N⁺=O` with formal positive charge on an octet-complete nitrogen, the single most frequent undergraduate mechanism error in nitration is drawing attack on $\mathrm{N^+}$ without breaking an $\mathrm{N=O}$ $\pi$ bond, leaving five bonds on nitrogen.
   - **Confidence:** high

3. **`summary` (qualifying the rate-determining step when generalizing to all EAS)**
   - **Current state:** `"It is the model for every electrophilic aromatic substitution: make the electrophile, add it to the ring (the slow step), then lose H⁺."`
   - **Suggested change:** Change `(the slow step)` to `(usually the slow step)`. Ring attack is indeed rate-determining for benzene in mixed acid, but in `eas-sulfonation` (taught in the same week) proton loss is partially rate-limiting because $\mathrm{SO_3}$ loss from the arenium ion competes with deprotonation, and for strongly activated rings in nitration, $\mathrm{NO_2^+}$ generation or encounter/diffusion can become rate-limiting.
   - **Confidence:** high

4. **`fails_when` (clarifying aniline nitration behavior/workaround and unprotected phenols)**
   - **Current state:** `["The ring carries an amino group. In strong acid it is protonated to the meta-directing ammonium ion, and nitric acid also oxidizes anilines."]`
   - **Suggested change:** Note in `fails_when[0]` that protonation gives substantial *meta* nitration alongside *para* (via the tiny equilibrium trace of unprotonated aniline) in addition to oxidation, and that *N*-acylation to an amide before nitration is the standard synthetic fix. Optionally add a bullet noting that unprotected phenols undergo rapid polynitration and oxidation in concentrated $\mathrm{HNO_3/H_2SO_4}$ (dilute $\mathrm{HNO_3}$ is required for mononitration).
   - **Confidence:** high

5. **`weeks` (`revisited`)**
   - **Current state:** `weeks: {taught: S1-W14, order: 1}`
   - **Suggested change:** Add `revisited: [S2-W8]`, where arene nitration returns both as the entry into aniline and diazonium chemistry (`eas-nitration` $\to$ `nitroarene-reduction` $\to$ `diazotization`) and to install the ortho/para $-\mathrm{NO_2}$ group needed for `snar`.
   - **Confidence:** medium

## Claims I couldn't verify

None.
