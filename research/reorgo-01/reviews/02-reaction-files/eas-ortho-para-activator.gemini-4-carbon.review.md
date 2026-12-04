# Gemini (gemini-4-carbon): review of eas-ortho-para-activator

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/eas-ortho-para-activator.yaml`](../../reactions/v1/eas-ortho-para-activator.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 23 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`fails_when[1]`**
   - **What it says:** `Friedel–Crafts conditions are used with an amine or, less severely, an ether. The Lewis acid binds the heteroatom.`
   - **What is wrong:** Aryl ethers such as anisole (`examples[0]`'s substrate) do **not** fail under Friedel–Crafts conditions — they are classic, high-yielding substrates for both Friedel–Crafts acylation and alkylation, reacting faster than benzene with stoichiometric `AlCl₃` (because an aryl ether oxygen is a weak Lewis base whose reversible coordination does not shut down reactivity; only heating with *excess* `AlCl₃` causes O-dealkylation, or using dialkyl ether *solvents* like `Et₂O`/THF attenuates `AlCl₃`). By contrast, unprotected amines (`NH₂`, `NHR`, `NR₂`) genuinely fail because strong Lewis acid–base complexation with `AlCl₃` places formal positive charge on nitrogen and turns the group into a strongly deactivating *meta* director. Putting ethers in `fails_when` misleads students into predicting "no reaction" for Friedel–Crafts reactions of anisole.
   - **Corrected text:** `Friedel–Crafts conditions are used with an unprotected amine (NH₂, NHR, NR₂). Strong complexation of the nitrogen lone pair with AlCl₃ turns the substituent into a deactivating, meta-directing group (converting the amine to an amide, NHCOR, restores reactivity; aryl ethers such as anisole react smoothly unless heated with excess AlCl₃, which cleaves the O–C bond).`
   - **Confidence:** `high`

2. **`competes_with[1]`**
   - **What it says:** `A second substitution, if more than one equivalent of electrophile is used.`
   - **What is wrong:** On very strongly activated rings covered by this entry — notably anilines (`NH₂`, `NR₂`) and phenol (`OH`) in water — di- and trisubstitution compete **even when only one equivalent of electrophile is used** (giving `2,4,6-tribromophenol` or `2,4,6-tribromoaniline` alongside unreacted starting material: bromination lowers the phenol `pKa` in water to generate a larger fraction of ultra-reactive phenoxide, and makes bromoanilines less basic so they remain unprotonated while parent aniline is tied up by byproduct `HBr`). Poly-substitution also competes with 1 equiv in Friedel–Crafts alkylation because the incoming alkyl group activates the ring further. Stating the condition `"if more than one equivalent of electrophile is used"` misleads students on why 1 equiv of `Br₂` cannot cleanly monobrominate aniline (requiring `NHCOR` protection) or aqueous phenol (requiring a cold nonpolar solvent such as `CH₂Cl₂` or `CS₂`).
   - **Corrected text:** `Di- and trisubstitution: with excess electrophile on moderately to strongly activated rings such as anisole, or even with one equivalent on very strongly activated rings (such as anilines, or phenol in water) and in Friedel–Crafts alkylation.`
   - **Confidence:** `high`

3. **`steps[0].text` (and `steps[0].via.name`)**
   - **What it says:** `In one resonance form of the arenium ion the positive charge sits on the carbon bearing OMe, and the oxygen lone pair forms C=O⁺Me, giving every atom an octet.` (with `via.name`: `arenium ion stabilized by the OMe lone pair (oxonium form)`)
   - **What is wrong:** This conflates **two distinct resonance contributors** of the ortho/para arenium ion into `"one resonance form"` and describes resonance delocalization as if it were a sequential bond-forming event (`"and the oxygen lone pair forms C=O⁺Me"`). In the cyclohexadienyl contributor where formal `+` sits on the ring carbon bearing `OMe`, that carbon has only a sextet (not an octet); in the fourth, all-octet oxonium contributor (`C=O⁺Me`), the formal `+` charge sits on **oxygen**, not on the carbon bearing `OMe`. Also, `via.name` should clearly label `(oxonium contributor)` as a stabilizing resonance contributor rather than equating the intermediate itself with one resonance form.
   - **Corrected text:** In `steps[0].text`: `The ring attacks Br₂, para (or ortho) to the OMe group, and bromide leaves. In one resonance contributor of the arenium ion the positive charge sits on the carbon bearing OMe, and a fourth contributor with C=O⁺Me places the positive charge on oxygen and gives every atom an octet. Meta attack has no such contributor, so it is much slower.` In `steps[0].via.name`: `arenium ion (stabilized by an all-octet C=O⁺Me oxonium resonance contributor)`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain**. Because `eas-ortho-para-activator` represents a broad substituent-effect class (`OH`, `OR`, `NR₂`, `NHCOR`, plus non-lone-pair `alkyl` groups across all EAS electrophiles), flattening the mechanism into a single concrete `steps` array forces it to specialize to uncatalyzed bromination of anisole (`examples[0]`): (1) `steps[0]` relies on the fourth all-octet oxonium resonance contributor, which does not exist for alkyl activators mentioned in `summary` (stabilized instead by hyperconjugation/induction at the C-ipso carbocation contributor); (2) electrophile-generation steps needed for nitration, sulfonation, or Friedel–Crafts (included in sibling entries `eas-meta-director` and `eas-halogen-director`) are absent; and (3) the linear 2-step `steps` array cannot directly trace the threefold substitution (largely via equilibrium phenoxide formation) in `examples[1]`. At the elementary-step level, `[electrophilic-addition]` and `[proton-transfer]` match `eas-bromination` cleanly, though `relations` in `vocabulary.yaml` lacks a clean link type for multi-step synthetic partnerships separated by an intervening reaction (forcing incoming `diazonium-deamination` to use `contrast`).

## Suggestions

1. **`summary`**
   - **Current state:** `A substituent with a lone pair on the atom next to the ring (OR, OH, NR₂) or an alkyl group makes the ring react faster than benzene and sends the electrophile ortho and para. Attack at those positions gives an arenium ion in which the substituent can share the positive charge; attack meta doesn't.`
   - **Suggested change:** Specify **oxygen or nitrogen** lone-pair donors — including `NH₂`, `NHR`, and synthetically crucial amides `NHCOR` (acetanilide) — so the general rule does not literally sweep in halogens (`F`, `Cl`, `Br`, `I`, which also have a lone pair on the atom next to the ring yet deactivate the ring), and say `"share or stabilize the positive charge"` so the explanation also applies accurately to alkyl groups (which have no lone pair to share via π bonding, stabilizing the C-ipso carbocation contributor by hyperconjugation and induction instead).
   - **Confidence:** `high`

2. **`competes_with`**
   - **Current state:** `competes_with[0]` says `The ortho isomer, as a minor product.` and oxidative side reactions are omitted.
   - **Suggested change:** Hedge `competes_with[0]` to `The ortho isomer (usually minor, though comparable or major for small substituents with reactive electrophiles, such as nitration of toluene).` to stay consistent with `outcome.regiochemistry` (`"para usually major"`), and consider adding a third bullet noting **ring oxidation** when strongly activated rings (`OH`, `NH₂`, `NR₂`) are exposed to oxidizing electrophiles such as concentrated `HNO₃`.
   - **Confidence:** `high`

3. **`fails_when[0]`**
   - **Current state:** `The activating group is an amine and the conditions are strongly acidic. The ammonium ion that forms is a meta director and deactivating.`
   - **Suggested change:** Briefly note the standard synthetic solution taught alongside this failure mode (and note that trace unprotonated amine can still compete to give messy *para*/*meta* mixtures, as in aniline nitration): acylating the amine to an amide (`NHCOR`, e.g., acetanilide) prevents protonation, moderates reactivity, gives clean *para*-selective substitution, and can be hydrolyzed afterward.
   - **Confidence:** `high`

4. **`related`**
   - **Current state:** `diazonium-deamination` has an incoming `contrast` link to `eas-ortho-para-activator` (`NH₂ is the activating director that is later removed`) with no reciprocal outgoing link here; `nitroarene-reduction` and `friedel-crafts-alkylation` are not linked.
   - **Suggested change:** Add a reciprocal link to `diazonium-deamination` (`contrast`, `note: removes an NH₂ group after it has served as an ortho/para director`), and consider linking `nitroarene-reduction` (`previous-step`, `note: converts a meta-directing NO₂ group into an ortho/para-activating NH₂ group`) and `friedel-crafts-alkylation` (`contrast` or `previous-step`, `note: introduces an activating alkyl group, causing overalkylation`).
   - **Confidence:** `medium`

5. **`safety`**
   - **Current state:** Only mentions `Br₂ is very toxic and corrosive.`
   - **Suggested change:** Mention `Br₂`'s high volatility / severe inhalation hazard (fume hood required) and add a bullet for **phenol** (`examples[1]`), which is toxic and rapidly absorbed through skin, causing severe burns that may initially go unnoticed due to its local anesthetic effect.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
