# Gemini (gemini-4-carbon): review of friedel-crafts-alkylation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/friedel-crafts-alkylation.yaml`](../../reactions/v1/friedel-crafts-alkylation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 18 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **Field:** `summary` and `fails_when[0]`
   - **What it says:**
     - `summary`: `"...and deactivated rings don't react at all."`
     - `fails_when[0]`: `"The ring is deactivated (NO₂, C=O, CN, SO₃H, NR₃⁺). Nitrobenzene is inert enough to be used as a solvent for these reactions."`
   - **What is wrong:** Halobenzenes (`C₆H₅F`, `C₆H₅Cl`, `C₆H₅Br`, `C₆H₅I`) are **deactivated** aromatic rings (taught in the same week `S1-W14` under `eas-halogen-director`), yet halobenzenes **do** undergo Friedel–Crafts alkylation (and acylation) smoothly to give *ortho*- and *para*-alkylhalobenzenes. Only rings **more deactivated than halobenzenes** — specifically rings bearing *meta*-directing electron-withdrawing groups (`NO₂`, `C=O`, `CO₂R`, `CN`, `SO₃H`, `CF₃`, `NR₃⁺`) — fail to react. Stating unqualifiedly in `summary` that `"deactivated rings don't react at all"` directly reinforces a classic undergraduate EAS misconception.
   - **Corrected text:**
     - `summary`: `"An alkyl halide and a Lewis acid such as AlCl₃ give a carbocation, or a strongly polarized complex, which an aromatic ring attacks. It makes an aryl–alkyl C–C bond. It has three classic limits: the cation can rearrange, the product is more reactive than the starting arene so it alkylates again, and strongly deactivated rings (those more deactivated than halobenzenes) don't react."`
     - `fails_when[0]`: `"The ring carries a meta-directing electron-withdrawing group (NO₂, C=O, CN, SO₃H, CF₃, NR₃⁺) — that is, any ring more deactivated than a halobenzene. Halobenzenes still react, whereas nitrobenzene is inert enough to be used as a solvent for these reactions."`
   - **Confidence:** `high`

2. **Field:** `steps[0].text`
   - **What it says:** `"A chlorine lone pair donates into the empty orbital on aluminum, and the C–Cl bond breaks, giving a carbocation and AlCl₄⁻. A tertiary halide gives an essentially free tert-butyl cation. A primary halide gives a polarized RCl–AlCl₃ complex that can rearrange by a 1,2-hydride shift."`
   - **What is wrong:** Two issues:
     1. A general `"tertiary halide"` gives a **tertiary carbocation**, not specifically a `"tert-butyl cation"` (only *tert*-butyl halides give a *tert*-butyl cation; e.g., 2-chloro-2-methylbutane gives a *tert*-pentyl cation).
     2. Sentence 1 states unconditionally that `"the C–Cl bond breaks, giving a carbocation and AlCl₄⁻"`, which contradicts Sentence 3 for primary halides (where a free primary carbocation does not form; instead `R–Cl⁺–AlCl₃⁻` either undergoes direct attack by the ring or rearranges by a 1,2-hydride **or alkyl** shift as `AlCl₄⁻` departs, as with neopentyl chloride).
   - **Corrected text:** `"A chlorine lone pair donates into the empty orbital on aluminum to form a polarized RCl–AlCl₃ complex. For a secondary or tertiary halide, the C–Cl bond breaks to give a carbocation and AlCl₄⁻; a tertiary halide such as tert-butyl chloride gives an essentially free tertiary cation. For a primary halide, a free primary carbocation does not form; instead, the RCl–AlCl₃ complex either reacts directly with the ring or rearranges by a 1,2-hydride or 1,2-alkyl shift (as AlCl₄⁻ leaves) to give a more stable carbocation."`
   - **Confidence:** `high`

3. **Field:** `outcome.stereochemistry`
   - **What it says:** `"Not applicable. A stereocenter in the alkyl halide would be lost through the carbocation."`
   - **What is wrong:** When an enantioenriched secondary alkyl halide such as `(R)-2-chlorobutane` alkylates benzene, the product `2-phenylbutane` (`sec-butylbenzene`) **retains a stereocenter** (`PhCH(CH₃)CH₂CH₃`); what is lost is **configuration / enantiopurity (racemization)**, giving `(±)-2-phenylbutane` (or nearly racemic product with slight net inversion via an ion pair) because the planar carbocation is attacked on either face. Calling racemization `"a stereocenter ... would be lost"` misleads students into thinking the product becomes achiral. In addition, `"Not applicable."` should be scoped to the achiral examples shown here (matching `wolff-kishner-reduction`), since stereochemical outcome at a chiral alkylating carbon is well defined in general.
   - **Corrected text:** `"Not applicable for the achiral examples here. When a chiral secondary alkyl halide reacts through a planar carbocation, configuration at that stereocenter is lost, giving a racemic (or nearly racemic) alkylbenzene."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `friedel-crafts-alkylation` with **minor strain**:

- **Linear `steps` array vs substrate-dependent branching:** Friedel–Crafts alkylation spans three mechanistic variants across `examples[0]` and `examples[1]`: (1) ionization to a free carbocation (`[nucleophilic-addition, heterolysis]` -> `[electrophilic-addition]`, `examples[0]`), (2) direct attack of the ring on a polarized `R–Cl⁺–AlCl₃⁻` complex without prior `C–Cl` cleavage (`[nucleophilic-addition]` -> `[electrophilic-addition, heterolysis]`, minor `propylbenzene` product in `examples[1]`), and (3) concerted `[1-2-shift, heterolysis]` from `R–Cl⁺–AlCl₃⁻` to a secondary carbocation before ring attack (major `isopropylbenzene` product in `examples[1]`). Because `steps` is a single linear array with one `via` per step, `steps[0]` must combine both intermediates into `via.name: carbocation (or RCl–AlCl₃ complex)` while `steps[0].primitives: [nucleophilic-addition, heterolysis]` strictly models only the unrearranged secondary/tertiary carbocation path, offloading the rearrangement of `examples[1]` to `related` (`uses: carbocation-1-2-shift`).
- **Elementary primitive tagging of `AlCl₄⁻` deprotonation (`steps[2].primitives`):** Regenerating neutral 6-electron `AlCl₃` and `HCl` from `AlCl₄⁻` breaks an `Al–Cl` σ bond heterolytically (`heterolysis`) as `H⁺` transfers (`proton-transfer`), the microscopic reverse of `nucleophilic-addition` onto `Al` in `steps[0]`. Tagging `steps[2]` solely as `[proton-transfer]` (consistent with `friedel-crafts-acylation`) treats `AlCl₄⁻` as a masked `Cl⁻` base rather than explicitly encoding catalyst release.
- **Two-part regiochemistry in `outcome.regiochemistry`:** Unlike most reactions, Friedel–Crafts alkylation has regioselectivity both *within the alkyl electrophile* (branched/rearranged vs unbranched carbon) and *around a substituted aromatic ring* (*ortho*/*para* selectivity, steric *para* bias for bulky groups, and reversible *meta* isomerization under thermodynamic conditions). Both can be expressed in prose under `outcome.regiochemistry`, while `competes_with` and `fails_when` handle polyalkylation and Lewis-base catalyst poisoning cleanly.

## Suggestions

1. **Field:** `outcome.regiochemistry`
   - **Current state:** `"The alkyl group bonds to the ring through the carbon that best carries positive charge. A primary halide often gives the rearranged, more branched alkylbenzene."` (Covers alkyl-chain connectivity, but omits aromatic ring regioselectivity, unlike `friedel-crafts-acylation`.)
   - **Suggested change:** Include ring selectivity alongside alkyl-group connectivity: `"Not applicable on benzene itself; on a ring bearing an ortho/para director, substitution occurs ortho and para (mainly para for bulky electrophiles such as tert-butyl). Within the alkyl group, the ring bonds to the carbon that best carries positive charge, so a primary halide often gives the rearranged, more branched alkylbenzene."`
   - **Confidence:** `high`

2. **Field:** `steps[2].primitives`
   - **Current state:** `primitives: [proton-transfer]`
   - **Suggested change:** Consider `[proton-transfer, heterolysis]` (or `[heterolysis, proton-transfer]`) so that `Al–Cl` cleavage regenerating the empty orbital on `AlCl₃` is explicitly represented alongside `C–H` deprotonation; if changed, update `friedel-crafts-acylation` (and analogous `FeBr₄⁻` EAS reactions) in lockstep for catalog consistency.
   - **Confidence:** `high`

3. **Field:** `examples[0]` and `examples[1]` (`reagents` and `temperature`)
   - **Current state:** `examples[0].reagents` writes `AlCl₃ (catalytic)` while `examples[1].reagents` writes `AlCl₃` without `(catalytic)`, and neither example specifies `temperature`.
   - **Suggested change:** Change `examples[1].reagents` to `[1-chloropropane, AlCl₃ (catalytic)]` for consistency with `examples[0]` and `steps[2].text`, and consider adding `temperature: 0 °C to rt` to both examples (since heating Friedel–Crafts alkylations with `AlCl₃` promotes reversible transalkylation and polyalkylation).
   - **Confidence:** `high`

4. **Field:** `evidence`
   - **Current state:** Both items address only carbocation generation/rearrangement in `steps[0]`, with no evidence for stereochemical loss at carbon or for `steps[1]`/`steps[2]` timing.
   - **Suggested change:** Add:
     - `"Enantioenriched secondary alkyl halides (such as (S)-2-chlorobutane) give racemic or nearly racemic 2-phenylbutane, supporting a planar carbocationic intermediate."`
     - `"Benzene (C₆H₆) and hexadeuterobenzene (C₆D₆) react at essentially the same rate (kH/kD ≈ 1), showing that C–H bond cleavage from the arenium ion happens after the rate-determining step."`
   - **Confidence:** `high`

5. **Field:** `related` and `safety`
   - **Current state:** `related` lists `friedel-crafts-acylation` (`contrast`), `carbocation-1-2-shift` (`uses`), and `wolff-kishner-reduction` (`contrast`); `safety` notes water reactivity of `AlCl₃` and carcinogenicity of benzene.
   - **Suggested change:**
     - Consider adding `eas-ortho-para-activator` (`relation: next-step`, `note: the installed alkyl group activates the ring toward further ortho/para EAS, which also drives polyalkylation`) and/or `benzylic-oxidation` (`relation: next-step`, `note: oxidizes primary and secondary alkylbenzenes to benzoic acids, whereas tert-butylbenzene lacks a benzylic C–H and resists oxidation`). Also note that `carbocation-1-2-shift` currently lacks a reciprocal `step-of` link back to `friedel-crafts-alkylation`.
     - In `safety`, mention that stoichiometric `HCl` gas is evolved during the reaction itself (not only upon contact of `AlCl₃` with water), requiring a fume hood or gas trap: `"Corrosive HCl gas is evolved during the reaction, and AlCl₃ reacts violently with water to release more HCl. Benzene is a carcinogen."`
   - **Confidence:** `high`

## Claims I couldn't verify

None.
