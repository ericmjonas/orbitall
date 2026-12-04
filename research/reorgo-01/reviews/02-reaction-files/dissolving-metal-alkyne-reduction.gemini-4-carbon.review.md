# Gemini (gemini-4-carbon): review of dissolving-metal-alkyne-reduction

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/dissolving-metal-alkyne-reduction.yaml`](../../reactions/v1/dissolving-metal-alkyne-reduction.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 15 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`outcome.stereochemistry` (and parallel phrasing in `summary`)**
   - **What it says:** `"Anti overall, giving the (E) (trans) alkene. The geometry is set at the vinyl radical and vinyl anion, which take the trans shape to keep the alkyl groups apart. It is not a concerted anti addition of H₂."`
   - **What is wrong:** For unactivated dialkylalkynes in liquid NH₃ at −33 °C, the *trans* geometry is **not** set by equilibration of the vinyl anion. A bent *sp*² **vinyl radical** has a single electron in its nonbonding orbital and inverts rapidly (Δ*G*‡ ≈ 2–3 kcal/mol) at −33 °C to favor the less sterically hindered *(E)*-vinyl radical (and the preceding radical anion likewise prefers a *trans*-bent geometry). Once reduced by the second electron, however, an unstabilized dialkyl **vinyl anion** has a high inversion barrier (~23–27 kcal/mol) and is protonated by solvent NH₃ orders of magnitude faster than it can invert—so the vinyl anion **retains** the *(E)* configuration rather than equilibrating to it. Attributing equilibration to the vinyl anion misleads students on a key stereoelectronic distinction (rapid inversion of vinylic radicals vs. configurational retention of vinylic carbanions/vinyllithiums).
   - **Corrected text:** `"Anti overall, giving the (E) (trans) alkene. The geometry is set at the rapidly inverting vinyl radical (and trans-bent radical anion), which favors the trans shape to keep the alkyl groups apart; second electron transfer then gives the configurationally stable (E)-vinyl anion, which is protonated with retention. It is not a concerted anti addition of H₂."` (In `summary`, consider `"The vinyl radical equilibrates to the less hindered trans shape, which is retained in the vinyl anion."`)
   - **Confidence:** `high`

2. **`fails_when[1]`**
   - **What it says:** `"Simple alkenes are not reduced under these conditions, so the reaction stops at the alkene."`
   - **What is wrong:** Stopping cleanly at the alkene without over-reduction to the alkane is why dissolving-metal alkyne reduction **succeeds**, not a condition under which the reaction fails. Placing this statement under `fails_when` either frames a chemoselectivity advantage as a failure mode or implicitly changes the substrate class from an alkyne to an alkene. Actual failure/incompatibility cases for `dissolving-metal-alkyne-reduction` are substrates containing more easily reduced or strong-base-sensitive functional groups, or strained medium-ring cycloalkynes that cannot accommodate a *trans* double bond.
   - **Corrected text:** Move the explanation of why reduction stops at the alkene into `summary` (e.g., `"Isolated alkenes have a higher-energy π* orbital and are not reduced further."`, paralleling how `lindlar-hydrogenation` explains stopping at the alkene in `summary`), and replace `fails_when[1]` with genuine limitations:
     - `"The substrate contains other easily reduced or strong-base-sensitive groups (such as aldehydes, ketones, conjugated alkenes, nitro groups, or alkyl/aryl halides)."`
     - `"Medium-ring cycloalkynes such as cyclooctyne cannot accommodate an (E) double bond without severe ring strain and give the (Z) cycloalkene instead."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit the core electron–proton–electron–proton pathway well (`electron-transfer` and `proton-transfer` map cleanly onto the four elementary steps, and `area: alkynes` with `weeks.taught: S1-W11` and `revisited: [S2-W13]` matches the syllabus progression to `birch-reduction`), but three minor schema constraints show strain:

1. **No `chemoselectivity` field in `outcome`:** Because `outcome` permits only `regiochemistry` and `stereochemistry` (`additionalProperties: false`), there is no dedicated field to explain *why* the reduction stops at the alkene without over-reducing to the alkane (isolated alkenes have a higher-energy π* LUMO than alkynes), which pushed the author into misplacing that chemoselectivity point inside `fails_when[1]`.
2. **No primitive or step metadata for rapid configurational equilibration or uphill pre-equilibria:** First electron transfer to an unactivated dialkylalkyne (`steps[0]`) is an endergonic pre-equilibrium pulled forward by protonation (`steps[1]`), while `steps[3]` is strongly irreversible; moreover, the stereochemistry-determining *cis*/*trans* inversion of the vinyl radical has no matching primitive in `vocabulary.yaml`, so `steps[1]` jumps directly from `radical anion` to `via.name: (E)-vinyl radical` without representing the equilibration step.
3. **Implicit stoichiometry and quench in `examples`:** `examples[0]` has `reagents: [Na]` with no structured field for stoichiometry (≥2 equiv Na consumed per alkyne, generating 2 equiv NaNH₂) or the preparative quench of residual Na/NaNH₂ (typically solid NH₄Cl or alcohol/water).

## Suggestions

1. **`steps[1].text`**
   - **Current state:** `"The radical anion takes a proton from NH₃."` with `via: {kind: intermediate, name: (E)-vinyl radical}`.
   - **Suggested change:** Explain how `(E)` arises in the step prose so the stereochemical descriptor in `via.name` does not appear out of nowhere: `"The radical anion takes a proton from NH₃, giving a bent vinyl radical that rapidly equilibrates to the less hindered (E) (trans) geometry."`
   - **Confidence:** `high`

2. **`related` (missing reciprocal and synthetic links)**
   - **Current state:** Links only to `lindlar-hydrogenation` (`contrast`) and `birch-reduction` (`variant`), leaving the incoming `contrast` link from `catalytic-hydrogenation` unreciprocated.
   - **Suggested change:**
     - Add `{id: catalytic-hydrogenation, relation: contrast, note: reduces alkynes and alkenes all the way to the alkane by syn H₂ addition on a metal surface}` to reciprocate the incoming symmetric `contrast` link and complete the `S1-W11` alkyne-reduction triad.
     - Add `{id: acetylide-alkylation, relation: previous-step, note: makes internal alkynes from terminal alkynes for stereoselective reduction to (E) alkenes}`, a core multi-step synthesis connection in `S1-W11`.
   - **Confidence:** `high`

3. **`examples[0]` (`notes` / stoichiometry / cosolvent & workup)**
   - **Current state:** `reagents: [Na]`, `solvent: liquid NH₃`, `temperature: −33 °C`, with no `notes`.
   - **Suggested change:** Add `notes` mentioning that 2 equiv of Na (or Li) are required per alkyne (producing 2 equiv NaNH₂), that preparative workup quenches residual Na and NaNH₂ (e.g., with solid NH₄Cl or cautious alcohol addition before water), and that THF or Et₂O is often added as a cosolvent for less soluble higher-molecular-weight alkynes.
   - **Confidence:** `high`

4. **`also_known_as`**
   - **Current state:** `[Na/NH₃ reduction of alkynes]`
   - **Suggested change:** Add `Li/NH₃ reduction of alkynes` (`Li` in liquid `NH₃` is used interchangeably with `Na` in McMurry and MIT 5.12/5.13 problem sets).
   - **Confidence:** `high`

5. **`evidence`**
   - **Current state:** Lists only *(E)*-alkene product stereochemistry and the deep blue color of solvated electrons.
   - **Suggested change:** Add deuterium-labeling and stoichiometric/spectroscopic support: (a) running the reduction in ND₃ gives the 1,2-dideuterio *(E)*-alkene (`(E)-RCD=CDR`), confirming ammonia as the source of both protons; and (b) EPR spectroscopy detects solvated electrons in Na/NH₃(l), while treating a terminal alkyne with Na in liquid NH₃ without added acid consumes alkyne and Na in a 3:2 ratio to give 1 equiv of alkene and 2 equiv of sodium acetylide without H₂ evolution, directly demonstrating that 2 equiv of NH₂⁻ are generated per reduced alkyne.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
