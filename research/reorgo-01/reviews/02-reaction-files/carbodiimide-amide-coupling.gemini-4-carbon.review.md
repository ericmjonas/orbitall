# Gemini (gemini-4-carbon): review of carbodiimide-amide-coupling

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/carbodiimide-amide-coupling.yaml`](../../reactions/v1/carbodiimide-amide-coupling.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 5 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`steps[2]` (`primitives`, `text`, and `via`)**
   - **What it says:** `primitives: [nucleophilic-addition, tetrahedral-collapse]`, `text: HOBt adds to the acyl carbon, and the tetrahedral intermediate expels the urea, giving the OBt active ester.`, `via: {kind: intermediate, name: HOBt active ester}`.
   - **What is wrong:** Two issues:
     1. **Missing `proton-transfer` (proton/charge imbalance and wrong leaving-group chemistry):** At the end of `steps[1]`, the neutral *O*-acylisourea (`R-C(=O)-O-C(=NR')-NHR'`) has only **one** N–H proton, whereas the neutral urea expelled in `steps[2]` (`O=C(NHR')₂`) has **two** N–H protons. You cannot convert neutral *O*-acylisourea + neutral `HOBt` into the neutral OBt ester + neutral urea without a `proton-transfer` from `HOBt` (`pKa ≈ 4.6`) to the basic imine nitrogen (`=NR'`) of the *O*-acylisourea. Mechanistically, that protonation is why the urea is a good leaving group: unprotonated *O*-acylisourea would have to expel a high-energy deprotonated ureide anion (`pKa` of urea ≈ 27 in DMSO) rather than neutral urea, and the same proton transfer converts `HOBt` into the much stronger nucleophile `OBt⁻`.
     2. **Telescoped elementary steps and inconsistent `via`:** `vocabulary.yaml` specifies that `steps` represent *"single events, not multistep pathways"*. Even `steps[2].text` explicitly invokes a discrete **tetrahedral intermediate** between nucleophilic addition and tetrahedral collapse (compare `acid-chloride-aminolysis` and `boc-protection`, which separate `[nucleophilic-addition]` `via: tetrahedral intermediate` and `[tetrahedral-collapse]`), yet `steps[2]` merges them into one step and assigns `via` to the post-collapse product (`HOBt active ester`) rather than the tetrahedral intermediate.
   - **Corrected text:** Replace `steps[2]` with three elementary steps:
     ```yaml
     - primitives: [proton-transfer]
       text: HOBt protonates the imine nitrogen of the O-acylisourea, generating the OBt⁻ anion and making the urea a neutral leaving group.
       via: {kind: intermediate, name: protonated O-acylisourea}
     - primitives: [nucleophilic-addition]
       text: The OBt⁻ anion adds to the acyl carbon of the protonated O-acylisourea.
       via: {kind: intermediate, name: tetrahedral intermediate}
     - primitives: [tetrahedral-collapse]
       text: The tetrahedral intermediate collapses, reforming C=O and expelling the neutral urea.
       via: {kind: intermediate, name: HOBt active ester}
     ```
   - **Confidence:** `high`

2. **`steps[4]` (`primitives` and `text`)**
   - **What it says:** `primitives: [tetrahedral-collapse, proton-transfer]`, `text: The C=O reforms, HOBt leaves, and loss of the N–H proton gives the amide.`
   - **What is wrong:** Two issues:
     1. **Wrong departing species / charge imbalance:** When the zwitterionic tetrahedral intermediate `R-C(O⁻)(OBt)(N⁺H₂R')` from `steps[3]` collapses, the **benzotriazolate anion (`OBt⁻`)** leaves—not neutral `HOBt`. Saying *"HOBt leaves, and loss of the N–H proton gives the amide"* implies neutral `HOBt` departs before the `N–H` proton is removed (impossible from an unprotonated `-OBt` group without violating atom and charge balance), obscures *why* `-OBt` is a good leaving group (`HOBt` has `pKa ≈ 4.6`, so `OBt⁻` is a stabilized anion), and hides how `OBt⁻` is subsequently reprotonated to regenerate `HOBt`.
     2. **Telescoped elementary steps:** `tetrahedral-collapse` and `proton-transfer` are sequential elementary steps, not one concerted event (compare `acid-chloride-aminolysis`: `[tetrahedral-collapse] -> [proton-transfer]`).
   - **Corrected text:** Split `steps[4]` into two elementary steps:
     ```yaml
     - primitives: [tetrahedral-collapse]
       text: The C=O reforms and the OBt⁻ anion leaves.
       via: {kind: intermediate, name: protonated amide}
     - primitives: [proton-transfer]
       text: OBt⁻ (or an added tertiary amine base) removes the N–H proton to give the amide and regenerate HOBt.
     ```
   - **Confidence:** `high`

3. **`also_known_as[1]`**
   - **What it says:** `Steglich esterification (with an alcohol and DMAP)`
   - **What is wrong:** Steglich esterification is a different reaction—esterification of a carboxylic acid with an alcohol using a carbodiimide and catalytic DMAP (via an *N*-acylpyridinium intermediate)—not an alternative name for carbodiimide *amide* coupling. Listing it in `also_known_as` tells students that carbodiimide amide coupling is also called Steglich esterification.
   - **Corrected text:** `also_known_as: [peptide coupling, DCC coupling, EDC coupling]`
   - **Confidence:** `high`

4. **`related[1]`**
   - **What it says:** `{id: boc-protection, relation: contrast, note: protects the amino acid's nitrogen}`
   - **What is wrong:** Wrong `relation` kind. As the note itself states (*"protects the amino acid's nitrogen"*) and `examples[0]` shows (`N-Boc-L-phenylalanine`), `boc-protection` prepares this reaction's *N*-protected amino acid starting material—matching `vocabulary.yaml`'s exact definition of `previous-step` (*"The linked reaction usually comes before, making this reaction's starting material"*), not `contrast`. (`boc-protection` also lacks the reciprocal `next-step` link back to `carbodiimide-amide-coupling`.)
   - **Corrected text:**
     ```yaml
     - id: boc-protection
       relation: previous-step
       note: protects the amino acid's nitrogen before coupling
     ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`minor-strain` — All elementary bond-making and bond-breaking events map cleanly onto existing `vocabulary.yaml` primitives (`proton-transfer`, `nucleophilic-addition`, `tetrahedral-collapse`), so no new primitives are required once `steps` is properly expanded. However, several schema constraints visibly strain on this reaction:
- **Single-event `steps` verbosity and linearity:** Writing two consecutive acyl-transfer cycles (`O`-acylisourea → `HOBt` active ester → amide) at true elementary-step granularity takes 8 steps, which pushed the author to telescope `steps[2]` and `steps[4]` and broke `via` semantics (`via` has no schema-enforced rule distinguishing an intermediate traversed *within* a telescoped step from the intermediate *formed* by an elementary step). In addition, a single linear `steps` array cannot represent that `HOBt` is an optional catalytic additive (simple non-racemizing acids couple directly via the protonated *O*-acylisourea without `HOBt`) or give structured representation to the off-cycle *O*→*N* acyl migration and oxazolone epimerization pathways.
- **`outcome` lacks `chemoselectivity`:** Regioselectivity at a single acyl carbon is `"Not applicable"`, whereas chemoselectivity—selective acylation of amines over unprotected alcohols without DMAP, and the requirement for orthogonal *N*- and *C*-protection when coupling two amino acids—has no dedicated field under `outcome`.
- **`examples` lacks `substrates: text[]` and `workup`:** Two distinct coupling partners must be concatenated into one `substrate` string, and the signature practical difference between EDC and DCC (aqueous wash workup vs filtration of precipitated dicyclohexylurea) has to live in free-text `notes`.
- **Closed-world `related` targets:** Because `related` can only reference existing catalog IDs and `steglich-esterification` is not in the 149-reaction catalog, there was no clean field to mention the alcohol + DMAP variant, tempting the author to misuse `also_known_as`.

## Suggestions

1. **`examples[0].reagents` and `examples[0].notes`**
   - **Current state:** `reagents: [EDC·HCl, HOBt, i-Pr₂NEt]`; `notes` contrasts EDC's water-soluble urea with DCC's precipitating dicyclohexylurea, without explaining why `i-Pr₂NEt` is present when `steps` uses no tertiary amine base.
   - **Suggested change:** Put `HOBt` (and `i-Pr₂NEt`) before `EDC·HCl` (`reagents: [HOBt, i-Pr₂NEt, EDC·HCl]`), since `reaction.schema.yaml` defines `reagents` *"in addition order"* and in lab practice `HOBt` and base are present before `EDC·HCl` is added at `0 °C` so the *O*-acylisourea is intercepted immediately rather than rearranging to *N*-acylurea, and so `Gly-OMe·HCl` is deprotonated in situ. In `notes`, add a sentence explaining that α-amino esters are stored as stable HCl salts (`Gly-OMe·HCl`) to prevent self-condensation, so `i-Pr₂NEt` is added to liberate the nucleophilic free amine in situ, and an aqueous wash removes both the EDC urea and ammonium salts.
   - **Confidence:** `high`

2. **`outcome.stereochemistry`**
   - **Current state:** `The α-stereocenter of an N-protected amino acid is usually kept. Overactivated acids can racemize through an oxazolone; HOBt reduces this.`
   - **Suggested change:** Clarify that **carbamate** *N*-protecting groups (`Boc`, `Cbz`, `Fmoc`)—unlike simple *N*-acyl/amide groups (`Ac`, `Bz`, or an existing peptide bond)—suppress oxazolone formation (which is why peptides are synthesized from the C-terminus to the N-terminus using carbamate-protected monomers), and note that any stereocenter on the amine partner is completely kept because no bond to it is broken.
   - **Confidence:** `high`

3. **`weeks`**
   - **Current state:** `weeks: {taught: S2-W9, order: 9}` (no `revisited`).
   - **Suggested change:** Add `revisited: [S2-W10, S2-W14]`. `examples[0]` uses `N-Boc-L-phenylalanine`, whose protection (`boc-protection`) is taught in `S2-W10` alongside amides and protecting groups, and multistep peptide coupling / chemoselectivity returns in `S2-W14`.
   - **Confidence:** `high`

4. **`fails_when`**
   - **Current state:** Lists only very hindered or very weakly nucleophilic amines.
   - **Suggested change:** Add a second bullet noting that coupling unprotected bifunctional substrates—such as two unprotected amino acids, or substrates carrying another unprotected primary/secondary amine—gives self-coupling and oligomer mixtures unless one partner is *N*-protected and the other *C*-protected (directly reinforcing why `examples[0]` uses both `Boc` and `-OMe`).
   - **Confidence:** `high`

5. **`evidence`**
   - **Current state:** Lists isolation of the *N*-acylurea by-product without amine/additive and isolation/competence of `HOBt` active esters.
   - **Suggested change:** Add ¹⁸O-labeling evidence: coupling an ¹⁸O-labeled carboxylic acid (`RC¹⁸O₂H`) transfers one ¹⁸O atom into the urea carbonyl (`¹⁸O=C(NHR')₂`) while keeping the other in the amide, directly proving that the carboxylate oxygen attacks the central carbon of the carbodiimide.
   - **Confidence:** `high`

6. **`related` (missing links and reciprocity)**
   - **Current state:** Links only to `acid-chloride-aminolysis`, `boc-protection`, and `proton-transfer-equilibrium`; `boc-protection` has no reciprocal link back.
   - **Suggested change:**
     - Add `{id: amide-hydrolysis, relation: reverse, note: cleaves the amide back to the carboxylic acid and amine}`.
     - Add `{id: boc-deprotection, relation: next-step, note: removes the N-Boc group after coupling to extend the peptide chain}`.
     - Add `{id: acid-chloride-formation, relation: contrast, note: converts the acid to an acid chloride with SOCl₂, generating HCl that cleaves acid-sensitive groups like Boc}`.
     - Add the reciprocal link `{id: carbodiimide-amide-coupling, relation: next-step, note: couples the N-Boc amino acid with an amine}` in `reactions/boc-protection.yaml`.
   - **Confidence:** `high`

## Claims I couldn't verify

- **`summary`:** *"This is how peptides and most amides in medicinal chemistry are made, without an acid chloride."* While in-flask carboxylic acid activation with coupling reagents broadly (carbodiimides such as EDC plus aminium/uronium reagents such as HATU/HBTU and phosphonium/T3P reagents) accounts for the majority of amide syntheses in medicinal chemistry, I cannot confirm without survey data in front of me whether **carbodiimides specifically** (DCC or EDC alone, excluding HATU/HBTU/etc.) exceed 50% ("most").
