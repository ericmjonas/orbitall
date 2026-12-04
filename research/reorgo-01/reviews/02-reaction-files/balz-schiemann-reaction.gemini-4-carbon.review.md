# Gemini (gemini-4-carbon): review of balz-schiemann-reaction

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/balz-schiemann-reaction.yaml`](../../reactions/v1/balz-schiemann-reaction.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 4 min 31 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model this reaction with **minor strain** in three places:

1. **Two-stage isolate-and-pyrolyze protocol in `examples[*]`:** Because `examples[*]` provides only one `solvent` string, one optional `temperature` string, and `reagents: text[] (in addition order)` with no separate workup/isolation structure, a sequence that runs aqueous diazotization at `0–5 °C`, filters and dries an intermediate salt (`ArN₂⁺ BF₄⁻`), and then pyrolyzes the dry solid neat cannot cleanly separate reagents, workup, solvents, and stage temperatures. Here, reagents, temperatures, and solid isolation are all compressed into a single prose string in `reagents[0]`, `temperature` is omitted, and `solvent` has to explain both stages (`H₂O for the diazotization; the dry salt is heated without solvent`).
2. **Delegated multistep stage (`uses: diazotization`) vs. `steps`:** `steps` only allows elementary primitive steps and cannot reference a linked reaction as a preparatory stage. As a result, `summary`, `outcome.regiochemistry`, and `steps` start mid-sequence from preformed `ArN₂⁺ BF₄⁻`, whereas `examples[0]` (`4-methylaniline` → `4-fluorotoluene`), `fails_when`, `safety` (`HBF₄`), and `related[1]` (`uses: diazotization`) treat the reaction as starting from `ArNH₂`.
3. **Fluoride abstraction from an ate counterion (`BF₄⁻`) in `primitives`:** In `steps[1]`, `Ar⁺` abstracts `F⁻` from `BF₄⁻` (`Ar⁺ + F–BF₃⁻ → Ar–F + BF₃`), simultaneously forming the `C–F` bond and cleaving a `B–F` σ bond to release `BF₃`. Tagging this as `[cation-capture]` is the best match in `vocabulary.yaml` (analogous to `BH₄⁻` counting as `nucleophilic-addition`), since adding `heterolysis` could imply unassisted pre-dissociation of `BF₄⁻`, but none of the 24 primitives directly represents concerted halide/hydride abstraction from a complex counterion.

## Suggestions

1. **`outcome.stereochemistry`**
   - **Current state:** `Not applicable.`
   - **Suggested change:** `Not applicable. Substitution occurs at a planar sp² aromatic ring carbon.` (`reaction.schema.yaml` specifies writing `"Not applicable."` plus a short reason when stereochemistry does not apply, matching `sandmeyer-reaction`.)
   - **Confidence:** `high`

2. **`related` (missing reciprocal link to `diazonium-to-iodide`, reciprocity/note on `diazotization`, and link to `snar`)**
   - **Current state:** Links out to `diazonium-to-phenol` (`variant`), `diazotization` (`uses`, without a `note`, and unreciprocated by `diazotization.yaml`), and `sandmeyer-reaction` (`contrast`), while `diazonium-to-iodide` already links incoming to `balz-schiemann-reaction` as `contrast` without a reciprocal outgoing link here.
   - **Suggested change:** Add `{id: diazonium-to-iodide, relation: contrast, note: KI gives aryl iodides without Cu(I), through electron transfer and an aryl radical}` so all four halide syntheses from `ArN₂⁺` cross-reference reciprocally; add `note: in aqueous HBF₄, to precipitate the ArN₂⁺ BF₄⁻ salt` on `related[1]` (`diazotization`) and add the reciprocal `step-of` link in `reactions/diazotization.yaml`; and consider adding `{id: snar, relation: next-step, note: aryl fluorides are the fastest leaving-group substrates in SNAr}` since `snar` is taught in the same week (`S2-W8`).
   - **Confidence:** `high`

3. **`summary` (align starting point with `examples[0]`, `fails_when`, and `uses: diazotization`)**
   - **Current state:** Begins with `An arenediazonium tetrafluoroborate is isolated as a solid and heated...` without mentioning how the salt is made from a primary arylamine.
   - **Suggested change:** Mention preparation from the arylamine up front so `summary` connects cleanly to `examples[0]` and `fails_when`: `Diazotizing a primary arylamine in aqueous HBF₄ precipitates an arenediazonium tetrafluoroborate, which is isolated as a dry solid and heated. N₂ leaves, and the aryl cation takes fluoride from BF₄⁻, giving the aryl fluoride and BF₃. It is the classic way to put fluorine on a ring, since electrophilic fluorination is hard to control.`
   - **Confidence:** `high`

4. **`evidence` (add direct physical-organic support for the aryl cation mechanism)**
   - **Current state:** `The products are those expected from the same aryl cation as in phenol formation, and BF₃ is given off.`
   - **Suggested change:** Add concrete mechanistic evidence for unimolecular `C–N` heterolysis (`SN1Ar` / `DN + AN`): (a) thermal dediazoniation of `ArN₂⁺ BF₄⁻` in low-nucleophilicity solvents is first-order in `[ArN₂⁺]` and nearly independent of external nucleophile concentration; (b) `¹⁵N`-labeled `Ar–¹⁵N≡¹⁴N⁺ BF₄⁻` undergoes partial internal `¹⁵N` scrambling (`Ar–¹⁵N≡¹⁴N⁺ ⇌ Ar–¹⁴N≡¹⁵N⁺`) during decomposition, showing reversible cleavage to a tight `[Ar⁺ · N₂]` pair prior to fluoride capture; and (c) ring-substituted substrates (such as 4-methylbenzenediazonium tetrafluoroborate) give exclusively *ipso* substitution without *cine* isomers, ruling out a benzyne intermediate.
   - **Confidence:** `high`

5. **`competes_with` and `fails_when` (residual moisture and strongly electron-withdrawing or *ortho*-nucleophilic groups)**
   - **Current state:** `competes_with` mentions nucleophilic solvents (`if the salt is heated in a solvent that has them`); `fails_when` mentions only high solubility preventing precipitation of `ArN₂⁺ BF₄⁻`.
   - **Suggested change:** In `competes_with[0]`, explicitly include residual water in an incompletely dried `ArN₂⁺ BF₄⁻` salt (which traps the aryl cation to give the phenol — the main practical side reaction). In `fails_when`, add a bullet noting that strongly electron-withdrawing substituents (especially `-NO₂`) destabilize aryl cation formation and require high decomposition temperatures that risk violent decomposition and poor yields, and that nucleophilic *ortho* groups (`-NH₂`, `-OH`, `-CO₂H`) can intercept the diazonium ion or aryl cation intramolecularly.
   - **Confidence:** `high`

6. **`examples[0].temperature` and `safety[1]`**
   - **Current state:** `examples[0]` omits `temperature` (embedding `0–5 °C` and `heat` inside `reagents[0]`); `safety[1]` states `BF₃ and HBF₄ are toxic and corrosive.`
   - **Suggested change:** Populate `temperature: 0–5 °C for diazotization, then heat` on `examples[0]` (and split `reagents` into ordered items `[aqueous HBF₄, NaNO₂, isolate and dry ArN₂⁺ BF₄⁻]`), and note in `safety[1]` that pyrolysis must be carried out in a fume hood with gas trapping because evolved `BF₃` gas hydrolyzes in moist air to corrosive `HF`.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
