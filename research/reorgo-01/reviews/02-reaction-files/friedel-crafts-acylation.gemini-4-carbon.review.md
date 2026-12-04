# Gemini (gemini-4-carbon): review of friedel-crafts-acylation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/friedel-crafts-acylation.yaml`](../../reactions/v1/friedel-crafts-acylation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 39 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[4].primitives`**
   - **What it says:** `primitives: [proton-transfer]` (paired with `Water or dilute acid on workup breaks up the complex and frees the ketone.`)
   - **What is wrong:** In the `ketone–AlCl₃ complex` (`Ar(R)C=O⁺–Al⁻Cl₃`), the neutral ketone is coordinated to aluminum via an `O–Al` Lewis acid–base bond rather than deprotonated like an alkoxide or enolate. Aqueous workup does not transfer a proton onto the ketone; instead, water displaces the ketone (and chloride ligands) at aluminum (`Ar(R)C=O–AlCl₃ + 6 H₂O -> Ar(R)C=O + [Al(OH₂)₆]³⁺ + 3 Cl⁻`), returning the `O–Al` bonding pair to the carbonyl oxygen (dilute HCl keeps `[Al(OH₂)₆]³⁺` soluble rather than precipitating gelatinous `Al(OH)₃`). Tagging this step `[proton-transfer]` reinforces the common student misconception that the ketone oxygen is protonated on workup like a Grignard alkoxide. Under `vocabulary.yaml`, replacement of the ketone ligand on aluminum by water is `ligand-exchange` (`One group on a non-carbon atom (... or another metal) replaces another, by whatever path`).
   - **Corrected text:**
     ```yaml
     - primitives: [ligand-exchange]
       text: Water on workup displaces the ketone from aluminum and frees the aryl ketone (dilute HCl keeps the aluminum salts dissolved).
     ```
   - **Confidence:** `high`

2. **`summary`**
   - **What it says:** `An acid chloride (or anhydride) and AlCl₃ give an acylium ion, which an aromatic ring attacks, making an aryl ketone. ... The ketone binds AlCl₃ strongly, so slightly more than one equivalent is needed and an aqueous workup frees the product.`
   - **What is wrong:** Because the opening sentence explicitly includes `(or anhydride)`, stating without qualification that `"slightly more than one equivalent is needed"` gives the wrong stoichiometry for acid anhydrides. While an acid chloride requires >1 equivalent (~1.1 equiv) of `AlCl₃`, a carboxylic acid anhydride `(RCO)₂O` (including cyclic anhydrides such as succinic or phthalic anhydride) requires **>2 equivalents** (~2.1–2.2 equiv) of `AlCl₃`, because the carboxylate leaving group (`RCO₂AlCl₂` / `RCO₂AlCl₃⁻`) sequesters one equivalent of `AlCl₃` and the aryl ketone product sequesters a second equivalent.
   - **Corrected text:** Replace the final sentence with: `The ketone binds AlCl₃ strongly, so slightly more than one equivalent of AlCl₃ is needed for an acid chloride (and more than two equivalents for an anhydride), and an aqueous workup frees the product.`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit well overall with minor strain in four places:
- **Halometalate deprotonation (`steps[2]`):** `vocabulary.yaml` cleanly covers `Al` coordination (`nucleophilic-addition`), arenium formation (`electrophilic-addition`), and aqueous decomplexation at `Al` (`ligand-exchange`), but when `AlCl₄⁻` removes `H⁺` from the arenium ion to give `aryl ketone + HCl + AlCl₃`, an `Al–Cl` σ bond breaks (`heterolysis`) as the proton moves (`proton-transfer`). Writing `[proton-transfer]` alone (as across other EAS entries) drops the `Al–Cl` bond cleavage.
- **Single `via` per step (`steps[0]`):** Compressing `AlCl₃` coordination and `C–Cl` cleavage into `[nucleophilic-addition, heterolysis]` lets `via` name the `acylium ion (R–C≡O⁺)`, but omits the initial `RCOCl–AlCl₃` donor–acceptor intermediate (predominantly *O*-bound in rapid equilibrium with the *Cl*-bound complex).
- **Undifferentiated `steps` for workup and reagent variants:** Placing stoichiometric product trapping (`steps[3]`) and the separate aqueous quench (`steps[4]`) inline in `steps` works pedagogically here, though `steps` has no marker separating in-situ anhydrous steps from the post-reaction workup (`then ice and dilute HCl`), and a single linear `steps` array cannot represent the anhydride pathway (>2 equiv `AlCl₃`, carboxylate–`AlCl₃` byproduct) alongside the acid chloride pathway.
- **`outcome` lacks `chemoselectivity`:** Because `outcome` permits only `regiochemistry` and `stereochemistry` (`additionalProperties: false`), the hallmark **monoacylation** outcome (product deactivation preventing polyacylation, in contrast to `friedel-crafts-alkylation`) must live in `summary` and `examples[1].shows` rather than `outcome`.

## Suggestions

1. **`fails_when[0]`**
   - **Current state:** `The ring is deactivated (NO₂, C=O, CN, NR₃⁺), or carries an NH₂ or NR₂ group that binds AlCl₃.`
   - **Suggested change:** Qualify as *moderately or strongly* deactivated rings so weakly deactivated halobenzenes (`eas-halogen-director`, taught in the same week `S1-W14`) are not excluded, and note *N*-acylation of primary/secondary amines by the acid chloride: `The ring is moderately or strongly deactivated (meta directors such as NO₂, C=O, CN, SO₃H, CF₃, NR₃⁺; weakly deactivated halobenzenes still react), or carries an NH₂, NHR or NR₂ group that binds AlCl₃ (and NH₂/NHR acylate on nitrogen instead).`
   - **Confidence:** `high`

2. **`competes_with`**
   - **Current state:** `With anisole or phenol, the Lewis acid also binds the oxygen, and phenols can acylate on oxygen instead.`
   - **Suggested change:** Separate *O*/*N*-acylation and ether cleavage (anisole acylates smoothly *para* at `0–25 °C`, though excess `AlCl₃` or heating can cleave the `O–CH₃` bond), and add decarbonylation of tertiary acylium ions on unactivated rings (a classic MIT 5.12 limitation):
     ```yaml
     competes_with:
       - Phenols (and primary or secondary anilines) acylate on oxygen (or nitrogen) to give esters (or amides); on aryl methyl ethers such as anisole, excess AlCl₃ or heat can cleave the O–CH₃ bond.
       - Tertiary acid chlorides such as (CH₃)₃CCOCl lose CO from the acylium ion on unactivated rings like benzene, giving (CH₃)₃C⁺ and Friedel–Crafts alkylation instead (and HCOCl is unstable).
     ```
   - **Confidence:** `high`

3. **`examples[1].notes` and `steps[0].via.name`**
   - **Current state:** `examples[1].notes` says `The ortho isomer is minor because the acyl electrophile with its AlCl₃ is bulky.`, while `steps[0]` shows `AlCl₃` departing as `AlCl₄⁻` to leave a linear `acylium ion (R–C≡O⁺)`.
   - **Suggested change:** Align `examples[1].notes` with `steps[0]` (`The ortho isomer is minor because the solvated [RCO⁺][AlCl₄⁻] ion pair (or RCOCl–AlCl₃ complex) is sterically bulky, and the resonance-stabilized acylium ion is electronically selective for the para position.`), and consider `name: acylium ion (R–C⁺=O ↔ R–C≡O⁺)` in `steps[0].via` so students see both why carbon is attacked (`R–C⁺=O`) and why the octet-complete contributor (`R–C≡O⁺`) resists rearrangement.
   - **Confidence:** `high`

4. **`outcome.stereochemistry`**
   - **Current state:** `Not applicable. The product is an achiral aryl ketone.`
   - **Suggested change:** `Not applicable for the examples here: the reaction joins two sp² carbons and creates no new stereocenter.` (If the starting acid chloride or arene contains an existing stereocenter, the aryl ketone product is chiral.)
   - **Confidence:** `high`

5. **`related` and `weeks.revisited`**
   - **Current state:** Links only to `friedel-crafts-alkylation` (`contrast`) and `wolff-kishner-reduction` (`next-step`); `weeks` omits `revisited`.
   - **Suggested change:**
     - Add `acid-chloride-formation` (`relation: previous-step`, `note: converts a carboxylic acid into the acid chloride with SOCl₂`).
     - Add `anhydride-acyl-substitution` (`relation: contrast`, `note: anhydrides also acylate arenes via an acylium ion when >2 equivalents of AlCl₃ are used`) to reciprocate its incoming `contrast` link.
     - Optionally add `eas-meta-director` (`relation: next-step`, `note: the new ketone group deactivates the ring and directs a subsequent EAS meta`) and/or `baeyer-villiger-oxidation` (`relation: next-step`, `note: oxidizes the aryl ketone to an aryl ester en route to a phenol`).
     - Add `revisited: [S2-W9]` under `weeks` (when acid chlorides and anhydrides are covered).
     - *(Cross-file reciprocity note: `friedel-crafts-acylation`'s `next-step` link to `wolff-kishner-reduction` is right, whereas `wolff-kishner-reduction.yaml` currently links back with `contrast` instead of `previous-step`.)*
   - **Confidence:** `high`

6. **`safety[0]` and `examples[*].temperature`**
   - **Current state:** `safety[0]` covers `AlCl₃` + water, corrosive `CH₃COCl` fumes, and quenching onto ice; `examples[0]` and `examples[1]` omit `temperature`.
   - **Suggested change:** Note in `safety[0]` that the reaction itself evolves one equivalent of gaseous `HCl` (run in a vented apparatus in a fume hood, never sealed) and that `CH₃COCl` is volatile and flammable (bp 51 °C); optionally add `temperature: 0 °C to room temperature` on `examples[0]` and `examples[1]`.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
