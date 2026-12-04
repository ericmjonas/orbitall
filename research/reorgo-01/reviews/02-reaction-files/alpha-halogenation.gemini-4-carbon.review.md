# Gemini (gemini-4-carbon): review of alpha-halogenation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/alpha-halogenation.yaml`](../../reactions/v1/alpha-halogenation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 45 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`examples[1].notes`**
   - **What it says:** `Some 6-bromo-2-methylcyclohexan-1-one forms as a minor product.`
   - **What is wrong:** Wrong IUPAC numbering. Numbering from the ketone carbonyl (`C1`) in either direction around the ring gives the same substituent locant set `{2, 6}`. Under IUPAC tie-breaking rules (P-14.4), the lower locant (`2`) goes to the prefix cited first alphabetically (`bromo` before `methyl`), so the compound is `2-bromo-6-methylcyclohexan-1-one` (formed as racemic *cis* and *trans* diastereomers), not `6-bromo-2-methylcyclohexan-1-one`.
   - **Corrected text:** `Some 2-bromo-6-methylcyclohexan-1-one (as cis and trans diastereomers) forms as a minor product.`
   - **Confidence:** `high`

2. **`summary`**
   - **What it says:** `In acid, a ketone reacts with Br₂ (or Cl₂, I₂) through its enol, putting one halogen on the α carbon. The first halogen slows the next enolization, so monohalogenation is easy to stop at. In base the opposite is true, and the reaction runs on to the haloform reaction.`
   - **What is wrong:** Saying that for "a ketone" in base "the reaction runs on to the haloform reaction" is false for all non-methyl ketones (including both `cyclohexanone` and `2-methylcyclohexan-1-one` in `examples`). In base, non-methyl ketones undergo uncontrollable polyhalogenation (exhaustive α-halogenation, or Favorskii rearrangement), not C–C cleavage to haloform; only methyl ketones (`RCOCH₃`) go on to the haloform reaction because `CX₃⁻` must be able to depart. Conflating base-promoted α-halogenation in general with the haloform reaction is a classic student misconception.
   - **Corrected text:** `In acid, a ketone reacts with Br₂ (or Cl₂, I₂) through its enol, putting one halogen on the α carbon. The first halogen slows the next enolization, so monohalogenation is easy to stop at. In base the opposite is true: each halogen speeds up further deprotonation, causing polyhalogenation (and, for methyl ketones, C–C cleavage in the haloform reaction).`
   - **Confidence:** `high`

3. **`fails_when[1]`**
   - **What it says:** `The medium is basic; then every α-H on that carbon is replaced (see the haloform reaction).`
   - **What is wrong:** Two issues: (a) for ketones with α-protons on both sides of C=O (such as `cyclohexanone` in `examples[0]` or `pentan-3-one`), base-promoted halogenation does not stop after replacing only the α-Hs "on that carbon" (which would give `2,2-dibromocyclohexan-1-one` cleanly)—inductive withdrawal by C2 halogens also acidifies C6 protons relative to unhalogenated ketone, giving polyhalogenation across both α-carbons (e.g., `2,2,6,6-tetrabromocyclohexan-1-one`); and (b) as above, the haloform reaction applies only to methyl ketones.
   - **Corrected text:** `The medium is basic; each α-halogen makes remaining α-protons more acidic, leading to polyhalogenation (and, for methyl ketones, C–C cleavage via the haloform reaction).`
   - **Confidence:** `high`

## Schema and vocabulary fit

`vocabulary.yaml` models the elementary steps cleanly—`electrophilic-addition` explicitly includes `enol` π-donation, and the three cationic/neutral `via: {kind: intermediate}` entries capture the specific-acid pathway accurately. Two minor schema strains appear:
- **`outcome` lacks a chemoselectivity / degree-of-substitution field:** The defining synthetic feature of acid-catalyzed α-halogenation is stopping cleanly at **monohalogenation** rather than di-/polyhalogenation, which is not regiochemistry (especially on symmetrical `cyclohexanone` in `examples[0]`), forcing `"Only one halogen is added when one equivalent of halogen is used."` to be tucked into `outcome.regiochemistry`.
- **Linear `steps` cannot show autocatalysis or parallel general-acid catalysis:** In `AcOH` without added mineral acid (`examples[0]`–`[1]`), initial turnovers proceed via general acid catalysis by `AcOH`, after which `HBr` produced in `steps[3]` takes over as a stronger specific-acid catalyst for `steps[0]`; this autocatalytic feedback loop can only be noted in prose at the end of `steps[3].text`.

## Suggestions

1. **`summary` or `steps[0].text` (why α-halogenation slows subsequent acid-catalyzed enolization)**
   - **Current state:** `summary` states `"The first halogen slows the next enolization"`, and `steps[1].text` notes that α-deprotonation `"is the slow step"`, without explaining why an inductive electron-withdrawing halogen slows enolization when α C–H cleavage is rate-determining.
   - **Suggested change:** Briefly note (e.g., in `steps[0].text` or `summary`) that an α-halogen makes the carbonyl oxygen much less basic, disfavoring pre-equilibrium protonation (`steps[0]`) more than it speeds deprotonation of the protonated ketone (`steps[1]`), raising the overall barrier from neutral ketone to the cationic transition state.
   - **Confidence:** `high`

2. **`summary` / `fails_when` (reversibility of preparative α-iodination with `I₂`)**
   - **Current state:** `summary` groups `I₂` directly with `Br₂` and `Cl₂` (`reacts with Br₂ (or Cl₂, I₂) through its enol`).
   - **Suggested change:** While dilute initial kinetics with `I₂` match `Br₂` (as accurately stated in `evidence[0]`), preparative α-iodination with `I₂` alone is reversible because the `HI` byproduct reduces α-iodo ketones back to the parent ketone unless an oxidant/scavenger (e.g., `HIO₃` or `CuO`) removes `HI`. Mentioning `Br₂ (or Cl₂; preparative iodination with I₂ requires an oxidant to consume HI)` prevents students from assuming `I₂ / AcOH` works synthetically like `Br₂ / AcOH`.
   - **Confidence:** `high`

3. **`outcome.stereochemistry` (substrates with existing stereocenters or ring substituents)**
   - **Current state:** `A new α stereocenter forms as a racemate, because the enol is attacked from either face.`
   - **Suggested change:** Parallel the nuance in `keto-enol-tautomerization` by noting what happens when the enol faces are diastereotopic (and when an existing α-stereocenter is planarized, as in `examples[1]`): `An α stereocenter forms (or re-forms) as a racemate when the enol is achiral, because its two faces are enantiotopic; if another stereocenter or ring substituent makes the enol faces diastereotopic, diastereomers form in unequal amounts.`
   - **Confidence:** `high`

4. **`safety` (lachrymatory α-halo ketone products and `HBr` evolution)**
   - **Current state:** Mentions only `Br₂` toxicity, corrosivity, and volatility.
   - **Suggested change:** Add an entry noting that **α-bromo (and α-chloro) ketones are potent lachrymators** and alkylating skin/eye irritants, and that **corrosive `HBr`** is generated stoichiometrically—keep reaction mixtures and products in the fume hood.
   - **Confidence:** `high`

5. **`related` (reciprocity and key synthetic `next-step` links)**
   - **Current state:** Links to `keto-enol-tautomerization` (`uses`), `haloform-reaction` (`contrast`), `hell-volhard-zelinsky` (`variant`), and `eas-bromination` (`contrast`). Meanwhile, `thermodynamic-enolate-formation` links incoming as `contrast` without a reciprocal outgoing link here, and `eas-bromination` lacks a reciprocal link back.
   - **Suggested change:**
     - Add `{id: thermodynamic-enolate-formation, relation: contrast, note: base equilibration gives the more substituted enolate; acid bromination goes through the more substituted enol}` for reciprocity (and add the reciprocal `contrast` link on `eas-bromination` when editing that file).
     - Add `{id: e2, relation: next-step, note: base elimination of HBr from the α-bromo ketone gives an α,β-unsaturated ketone}` (the premier synthetic application of α-bromo ketones in MIT 5.12/5.13) and `{id: sn2, relation: next-step, note: α-halo ketones are strongly activated SN2 electrophiles}`.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
