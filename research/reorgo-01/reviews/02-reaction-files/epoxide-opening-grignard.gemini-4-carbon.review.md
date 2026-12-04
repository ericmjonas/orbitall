# Gemini (gemini-4-carbon): review of epoxide-opening-grignard

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/epoxide-opening-grignard.yaml`](../../reactions/v1/epoxide-opening-grignard.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 45 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`summary`**
   - **What it says:** `"A carbon nucleophile opens an epoxide by SN2 at the less hindered carbon, making a C–C bond and an alcohol two carbons away."`
   - **What is wrong:** Grammatically, `"an alcohol two carbons away"` takes `"a C–C bond"` as its antecedent, placing the hydroxyl group at the γ position relative to the new C–C bond (an oxetane disconnection — a frequent student carbon-counting mistake in retrosynthesis). Epoxide opening places the `-OH` on the **adjacent** carbon: one carbon over from the carbon that formed the new C–C bond (`1,2`-relationship on the former epoxide carbons, β to the incoming carbon group). In addition, `summary` never mentions Grignard reagents (`RMgX`) or organocuprates (`R₂CuLi`), even though both are in `name` and `S2-W4` is the first week in the syllabus where cuprates appear.
   - **Corrected text:** `"A Grignard reagent (RMgX) or lithium dialkylcuprate (R₂CuLi) opens an epoxide by SN2 at the less hindered carbon, making a C–C bond with the OH on the adjacent carbon (β to the added group). With ethylene oxide this adds a CH₂CH₂OH unit, a standard two-carbon chain extension. LiAlH₄ opens epoxides the same way, delivering hydride to the less hindered carbon."`
   - **Confidence:** `high`

2. **`steps[0]` (`steps[0].text` and `steps[0].via`)**
   - **What it says:** `text: "Magnesium coordinates the epoxide oxygen, and the carbanion-like carbon of the Grignard reagent attacks the less hindered epoxide carbon from the back, opening the ring."` and `via: {kind: intermediate, name: magnesium alkoxide}`.
   - **What is wrong:** (a) Referring to `"the Grignard reagent"` in the singular implies that a single `RMgX` molecule coordinates the epoxide oxygen on one face and simultaneously attacks carbon `180°` opposite the `C–O` bond (`from the back`), which is geometrically impossible across an oxirane ring; Lewis-acidic coordination to oxygen and backside (*anti*) nucleophilic delivery involve two separate metal species. (b) Both `text` and `via` specify magnesium exclusively, contradicting `name` (`...and cuprates`) and `examples[1]`, which uses `(CH₃)₂CuLi` (no magnesium is present; `Li⁺` coordinates oxygen and the intermediate before workup is a lithium alkoxide).
   - **Corrected text:** `text: "A Lewis-acidic metal ion (Mg²⁺ or Li⁺) coordinates the epoxide oxygen while a molecule of the Grignard or cuprate reagent attacks the less hindered epoxide carbon from the back, opening the ring."` and `via: {kind: intermediate, name: magnesium or lithium alkoxide}`.
   - **Confidence:** `high`

3. **`related[1]`, `related[2]`, and `related[3]` (reciprocal link mismatches with target files)**
   - **What they say:**
     - `related[1]`: `{id: grignard-addition, relation: contrast}` (reciprocal in `grignard-addition`: `variant`)
     - `related[2]`: `{id: cuprate-conjugate-addition, relation: contrast}` (reciprocal in `cuprate-conjugate-addition`: missing)
     - `related[3]`: `{id: grignard-formation, relation: previous-step}` (reciprocal in `grignard-formation`: `step-of`)
   - **What is wrong:** All three outgoing links have broken reciprocity in the reaction graph:
     - `grignard-addition` (`[nucleophilic-addition]` to a `C=O` π bond, placing `-OH` α to the incoming group) and `epoxide-opening-grignard` (`[backside-substitution]` at an epoxide `C–O` σ bond, placing `-OH` β to the incoming group) are distinct reactions compared in retrosynthesis, so `contrast` here is right and `grignard-addition`'s reciprocal `variant` is wrong.
     - `cuprate-conjugate-addition` lacks its symmetric `contrast` link back to `epoxide-opening-grignard`.
     - `previous-step` and `step-of` belong to different inverse pairs (`previous-step` ↔ `next-step` vs `uses` ↔ `step-of`). Because `R–X + Mg → RMgX` is a separate preceding synthetic step rather than an internal mechanistic step of epoxide opening (and is not used at all with cuprates), `previous-step` here is right and `grignard-formation`'s reciprocal `step-of` should be `next-step`.
   - **Corrected text:** Keep `related[1]`, `related[2]`, and `related[3]` in `epoxide-opening-grignard.yaml`, and update the reciprocal links in `grignard-addition.yaml` (`variant` → `contrast`), `cuprate-conjugate-addition.yaml` (add `{id: epoxide-opening-grignard, relation: contrast}`), and `grignard-formation.yaml` (`step-of` → `next-step`).
   - **Confidence:** `high`

## Schema and vocabulary fit

Modeling this card exposes **`minor-strain`** in `reaction.schema.yaml` and `vocabulary.yaml` across five specific places:
1. **Single linear `steps` array for mechanistically distinct reagents (`RMgX` vs `R₂CuLi`):** Grouping Grignard reagents and Gilman cuprates (plus `LiAlH₄` in `summary`) into one `S2-W4` card is pedagogically sensible, but a single `steps` array forces a single mechanism. Whereas `RMgX` acts via Lewis-acid-assisted `[backside-substitution]`, `R₂CuLi` mechanistically opens epoxides via `Li⁺`-assisted backside `Cu(I)` `[oxidative-addition]` (with inversion) to an alkylcopper(III) intermediate followed by retentive `[reductive-elimination]` — the exact `[oxidative-addition]` → `[reductive-elimination]` primitive sequence that `cuprate-conjugate-addition` uses one week later (`S2-W5`).
2. **No primitive for Lewis-acid coordination:** `vocabulary.yaml` provides `proton-transfer` for Brønsted activation of an epoxide (used in `epoxide-opening-acidic`), while `nucleophilic-addition` is restricted to π acceptors or empty orbitals on `B, Al, Si or P`. Coordination of `Mg²⁺` or `Li⁺` to the epoxide oxygen therefore cannot be tagged as an elementary primitive and has to be folded into the prose of `[backside-substitution]`.
3. **Overloaded `via` (`transition-state` vs product `intermediate`) and unmarked separate workup:** Compare `epoxide-opening-basic` (`[backside-substitution]` `via` `transition-state: SN2 transition state at the less hindered carbon` → `[proton-transfer]`) with `epoxide-opening-grignard` (`[backside-substitution]` `via` `intermediate: magnesium alkoxide` → `[proton-transfer]`). Because `via` is a single optional object per step, parallel cards use it inconsistently for either the step's transition state or the intermediate persisting before separate workup, and `steps[1]` has no structural flag showing that `[proton-transfer]` occurs in a separate quench stage (`then aqueous NH₄Cl`) rather than in situ.
4. **No `outcome.chemoselectivity`:** A major synthetic reason to choose `R₂CuLi` (or `RMgX` + catalytic `CuI`) over bare `RMgX` is chemoselectivity (avoiding `MgX₂` side reactions and tolerating ketones, esters, and nitriles), which must be split across `competes_with`, `fails_when`, and `examples[1].notes` because `outcome` permits only `regiochemistry` and `stereochemistry`.
5. **`previous-step` wording for reagent preparation:** `vocabulary.yaml` defines `previous-step` as `"making this reaction's starting material"`, which cleanly describes substrate synthesis (`epoxidation`) but strains reagent preparation (`grignard-formation`), directly explaining why `epoxide-opening-grignard` chose `previous-step` while `grignard-formation` chose `step-of`.

## Suggestions

1. **`related` (missing high-value links)**
   - **Current state:** Links `epoxide-opening-basic`, `grignard-addition`, `cuprate-conjugate-addition`, and `grignard-formation`, but omits `epoxide-opening-acidic` (taught in the same week `S2-W4`) and `epoxidation`.
   - **Suggested change:** Add `{id: epoxide-opening-acidic, relation: contrast, note: acid catalysis opens tertiary or benzylic epoxides at the more substituted carbon}` and `{id: epoxidation, relation: previous-step, note: makes the epoxide starting material from an alkene}` (and optionally `{id: sharpless-asymmetric-epoxidation, relation: previous-step, note: makes enantioenriched epoxides for stereospecific opening}`).
   - **Confidence:** `high`

2. **`examples[0].notes` and `examples[1].temperature` (catalytic `CuI` and cuprate temperature)**
   - **Current state:** `examples[0]` uses bare `PhMgBr` with `(R)-2-methyloxirane` with no `notes`; `examples[1]` uses `(CH₃)₂CuLi` in `diethyl ether` with no `temperature`.
   - **Suggested change:** Add `notes` to `examples[0]` noting that catalytic `CuI` (5–10 mol%, typically at −30 to 0 °C in THF) is routinely added to `RMgBr` openings of substituted epoxides to suppress `MgBr₂`-derived bromohydrin formation (`competes_with[0]`), bridging `examples[0]` and `examples[1]`. Add `temperature: 0 °C` (or `-20 to 0 °C`) to `examples[1]`, since `(CH₃)₂CuLi` decomposes thermally above ~0 °C in diethyl ether.
   - **Confidence:** `high`

3. **`fails_when` (incompatible electrophilic carbonyl groups)**
   - **Current state:** Lists only acidic protons (`O–H, N–H, CO₂H`) and steric hindrance at both epoxide carbons.
   - **Suggested change:** Add reactive carbonyl groups: `"With Grignard reagents, the molecule also contains an unprotected aldehyde, ketone, acid chloride, or ester, which reacts competitively or faster than the epoxide (cuprates tolerate ketones, esters, and nitriles much better, though aldehydes and acid chlorides still react)."`
   - **Confidence:** `high`

4. **`evidence` (acyclic stereospecificity and retention of enantiopurity)**
   - **Current state:** Lists `trans` products from cyclic epoxides and attack at the less hindered carbon.
   - **Suggested change:** Add stereospecific acyclic evidence: `"Enantiopure monosubstituted epoxides such as (R)-2-methyloxirane give products with full retention of enantiopurity at the unattacked carbon, showing its C–O bond never breaks, while diastereomeric cis- and trans-1,2-disubstituted epoxides open stereospecifically with inversion at the attacked carbon."`
   - **Confidence:** `high`

5. **`safety` (carcinogenicity of ethylene oxide)**
   - **Current state:** `"Grignard reagents react violently with water. Ethylene oxide is a toxic, flammable gas."`
   - **Suggested change:** Note that ethylene oxide is also a mutagenic alkylating agent and known human carcinogen, and that exothermic Grignard reactions in low-boiling `diethyl ether` or `THF` present a serious fire hazard.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
