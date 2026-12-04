# Gemini (gemini-4-carbon): review of diels-alder

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/diels-alder.yaml`](../../reactions/v1/diels-alder.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 34 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`examples[0].substrate` and `examples[0].reagents`**
   - **What it says:** `substrate: cyclopenta-1,3-diene and maleic anhydride` and `reagents: ["cyclopentadiene freshly cracked from its dimer"]`.
   - **What is wrong:** Cyclopentadiene is listed twice under two names (`cyclopenta-1,3-diene` in `substrate` alongside maleic anhydride, and again as `cyclopentadiene` in `reagents`), making the reaction entry read as if additional cyclopentadiene is added to both substrates.
   - **Corrected text:** Put one partner in `substrate` and the added partner in `reagents` matching lab addition order — `substrate: maleic anhydride`, `reagents: ["cyclopenta-1,3-diene (freshly cracked from dicyclopentadiene)"]`, and `temperature: 0 °C to room temperature` — or keep both partners in `substrate` (`cyclopenta-1,3-diene (freshly cracked from its dimer) and maleic anhydride`) and set `reagents: ["none (uncatalyzed)"]` with `temperature: 0 °C to room temperature`.
   - **Confidence:** high

2. **`fails_when[1]`**
   - **What it says:** `"The dienophile has no electron-withdrawing group and the diene is not electron-rich; such pairs react only slowly, at high temperature."`
   - **What is wrong:** Literally read, both clauses also hold for **inverse-electron-demand Diels–Alder** reactions — an electron-poor diene (not electron-rich) reacting with an electron-rich dienophile such as an enol ether or enamine (no electron-withdrawing group) — which can proceed rapidly under mild conditions (Clayden, 2nd ed., Ch. 34). The actual limitation is when *neither* HOMO–LUMO energy gap is narrowed (unactivated partners, or electronically mismatched similarly polarized partners).
   - **Corrected text:** `"Both partners are unactivated (for example, simple alkyl-substituted or unsubstituted dienes and alkenes lacking complementary electronic substituents for normal- or inverse-demand activation); such pairs react only slowly, requiring high temperature and often pressure."`
   - **Confidence:** high

3. **`evidence[0]`**
   - **What it says:** `"cis and trans dienophiles give cis and trans products respectively, with no crossover, so both bonds form in one step on one face."`
   - **What is wrong:** `"with no crossover"` misuses physical-organic terminology. A *crossover experiment* tests intermolecular exchange of fragments between two distinct or isotopically labeled reactants (`A–B + A'–B' → A–B' + A'–B`). Retention of *cis* and *trans* alkene configuration tests **stereospecificity (absence of cis/trans stereochemical scrambling)**, showing that any hypothetical intermediate cannot live long enough for C–C bond rotation before second bond formation.
   - **Corrected text:** `"cis and trans dienophiles give cis and trans products respectively, with no loss of alkene geometry (no cis/trans stereochemical scrambling), showing that both bonds form suprafacially without C–C bond rotation (in one concerted step)."`
   - **Confidence:** high

## Schema and vocabulary fit

`primitives: [cycloaddition]`, `via.kind: transition-state`, `area: pericyclic`, `weeks`, and the two-part `outcome` (`regiochemistry` and `stereochemistry`) fit the Diels–Alder reaction well. However, `reaction.schema.yaml` requiring `examples[*].reagents` (`minItems: 1`) alongside a singular `substrate` string visibly strains uncatalyzed thermal pericyclic reactions: in `examples[1]` and `examples[2]` `"heat"` is placed in `reagents` while the dedicated `temperature` field is left empty, and in `examples[0]` cyclopentadiene was duplicated across `substrate` and `reagents` just to populate `reagents`. Minor additional strain shows up in `steps[0].via` (a single `via` must stand in for competing `endo`/`exo` transition states as well as cases like `examples[1]` where `endo`/`exo` product isomerism does not exist), in optional Lewis acid catalysis (`examples[2].notes`, which adds pre-coordination/dissociation steps outside the uncatalyzed 1-step `steps` array), and in `relations` (`dipolar-3-2-cycloaddition` is linked as `variant` because there is no dedicated relation for an isoelectronic sister pericyclic reaction).

## Suggestions

1. **`examples[2].product`**
   - **Current state:** `methyl 4-methylcyclohex-3-ene-1-carboxylate (major) and methyl 3-methylcyclohex-3-ene-1-carboxylate (minor)`
   - **Suggested change:** Add `(±)-` to both products: `(±)-methyl 4-methylcyclohex-3-ene-1-carboxylate (major) and (±)-methyl 3-methylcyclohex-3-ene-1-carboxylate (minor)`. Both regioisomers have one stereocenter at C1 (desymmetrized by the C3=C4 alkene) and are formed as racemates from achiral starting materials; `examples[0]` (`meso`) and `examples[1]` (`(±)-`) explicitly mark product stereochemistry, and undergraduates often overlook chirality at C1 in cyclohex-3-ene-1-carboxylates.
   - **Confidence:** high

2. **`outcome.stereochemistry`**
   - **Current state:** `"Stereospecific: the dienophile's cis or trans geometry, and the diene's terminal substituents, keep their relationship in the product. Endo addition is usually the kinetic preference, giving the endo product (the dienophile's substituent under the diene); exo can be the more stable one."`
   - **Suggested change:** Define how diene terminal stereochemistry maps to the product via the **s-cis** conformation — two `"out"` (or two `"in"`) groups on C1 and C4 end up *cis* on the cyclohexene, whereas one `"out"` and one `"in"` group end up *trans* (otherwise students frequently misread `"keep their relationship"` on an `(E,E)` / *trans,trans* diene as giving a *trans* product) — and specify `(the dienophile's π-acceptor substituent under the diene)` (matching `steps[0].text`) so it is clear which group goes *endo* on a *trans*-disubstituted dienophile such as `(E)`-crotonaldehyde. Mentioning that `"out"` diene substituents and `"endo"` dienophile substituents end up *cis* to each other ("out–endo–cis") would also complete relative stereochemistry across C1/C4 and C5/C6.
   - **Confidence:** high

3. **`steps[0].text` and `steps[0].via.name`**
   - **Current state:** `steps[0].text` mentions formation of the two new σ bonds via HOMO–LUMO overlap without mentioning reorganization of the diene π bonds, and `steps[0].via.name` is `six-membered cyclic transition state (endo)`.
   - **Suggested change:** Mention in `steps[0].text` (or `summary`) that as the two new C–C σ bonds form at C1 and C4, the remaining π electrons form a **new C2=C3 π bond** — trading two weaker π bonds for two stronger σ bonds (`ΔH° < 0`), which provides the enthalpic driving force until high temperature makes the unfavorable `ΔS° < 0` favor retro-Diels–Alder. Consider generalizing `steps[0].via.name` to `six-membered cyclic transition state` since `(endo)` does not apply to `examples[1]` (`buta-1,3-diene` + `dimethyl fumarate`).
   - **Confidence:** high

4. **`summary`**
   - **Current state:** Mentions only `"an alkene (the dienophile) form a cyclohexene"`.
   - **Suggested change:** Briefly note that an **alkyne** dienophile (such as dimethyl acetylenedicarboxylate, DMAD, or strained benzyne) also undergoes `[4+2]` cycloaddition to give a **cyclohexa-1,4-diene**, a staple MIT 5.12/5.13 variant (parallel to `dipolar-3-2-cycloaddition`, which mentions `"an alkene or alkyne"`).
   - **Confidence:** high

5. **`evidence`**
   - **Current state:** Lists stereospecificity and second-order kinetics (`first order in each partner, and no intermediates have been trapped`).
   - **Suggested change:** Add the classic physical-organic evidence ruling out polar intermediates and supporting simultaneous two-bond formation: rate constants show very weak dependence on solvent polarity (inconsistent with a zwitterionic intermediate), and the reaction exhibits a large negative entropy of activation (`ΔS‡ ≈ −30 to −40 cal mol⁻¹ K⁻¹`) and negative volume of activation (`ΔV‡`), diagnostic of a tight, highly ordered cyclic transition state.
   - **Confidence:** high

6. **`related` and `weeks.revisited`**
   - **Current state:** Outgoing links cover `electrocyclic-6pi-thermal`, `photochemical-2-2-cycloaddition`, and `dipolar-3-2-cycloaddition`, while `robinson-annulation` and `benzyne-substitution` have incoming `contrast` links to `diels-alder` with no reciprocal links back.
   - **Suggested change:** Add reciprocal `contrast` links to `robinson-annulation` (`note: stepwise enolate Michael + aldol route to a six-membered ring`) and `benzyne-substitution` (`note: benzyne is a reactive dienophile that can be trapped by Diels–Alder`), and consider adding `revisited: [S2-W13, S2-W14]` where benzyne trapping and six-membered-ring retrosynthesis reappear.
   - **Confidence:** high

7. **`safety` and `examples[1..2]` conditions**
   - **Current state:** `safety` covers only `examples[0]` (maleic anhydride and cyclopentadiene), while `examples[1]` heats `buta-1,3-diene` in toluene and `examples[2]` heats neat `isoprene` and `methyl acrylate`.
   - **Suggested change:** Add key hazards for `examples[1]` and `examples[2]`: **buta-1,3-diene** is an extremely flammable gas (bp −4 °C) and a known human carcinogen; heating volatile dienes (`buta-1,3-diene` or `isoprene`, bp 34 °C) above their boiling points requires a pressure-rated sealed vessel (or in situ generation of buta-1,3-diene from 3-sulfolene); and **methyl acrylate** is a potent lachrymator/sensitizer prone to exothermic radical polymerization on neat heating unless inhibited. Where possible, specify `temperature` on `examples[1]` and `examples[2]` (noting a sealed vessel) rather than putting `"heat"` alone in `reagents`.
   - **Confidence:** high

## Claims I couldn't verify

None.
