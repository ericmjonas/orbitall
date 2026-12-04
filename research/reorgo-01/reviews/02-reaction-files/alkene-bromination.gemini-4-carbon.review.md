# Gemini (gemini-4-carbon): review of alkene-bromination

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/alkene-bromination.yaml`](../../reactions/v1/alkene-bromination.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 47 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`related[4]`**
   - **What it says:** `id: alkyne-double-elimination`, `relation: contrast`, `note: double elimination from the dibromide gives an alkyne`.
   - **What is wrong:** `alkyne-double-elimination` is not a contrasting reaction; it uses the vicinal dibromide product of `alkene-bromination` as its starting material in the standard two-step alkene-to-alkyne sequence, as its own `note` states and as `alkyne-double-elimination.yaml` already records with `relation: previous-step`.
   - **Correction:** Change `relation: contrast` to `relation: next-step` (keeping the note, or `note: double elimination of the vicinal dibromide gives an alkyne`).
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `alkene-bromination` cleanly: it is a stoichiometric, linear two-step ionic addition with a single discrete cationic intermediate (`via: {kind: intermediate, name: bromonium ion}`), well-matched elementary primitives (`[electrophilic-addition]` followed by `[backside-substitution]`), no separate workup or chain/catalytic turnover, and exact `variant` / `contrast` / `next-step` relations in `vocabulary.yaml`. Two minor nuances worth noting without requiring schema changes are: (1) `electrophilic-addition` covers both open-carbocation formation (`alkene-hydrohalogenation`) and concerted three-membered `-onium` ring formation with simultaneous lone-pair back-donation and Br–Br heterolysis (`alkene-bromination`, `oxymercuration-demercuration`), so mentioning bridged halonium/mercurinium formation alongside arenium ions in `vocabulary.yaml`'s description of `electrophilic-addition` would clarify its scope; and (2) `outcome` has only `regiochemistry` and `stereochemistry` (no `chemoselectivity` slot for selectivity toward more electron-rich C=C bonds or alkenes over unactivated arenes).

## Suggestions

1. **`steps[0].text`**
   - **Current state:** `"The π bond attacks one Br of Br₂, and bromide leaves. The Br bonds to both carbons at once, giving a three-membered bromonium ion."`
   - **Suggested change:** Explicitly state that a lone pair on that Br atom simultaneously donates back to the alkene carbon as `Br⁻` departs (`"The π bond attacks one Br of Br₂ while a lone pair on that Br attacks the other alkene carbon and bromide leaves, giving a three-membered bromonium ion."`), so students know all three curved arrows required to draw concerted bromonium formation without invoking a free carbocation.
   - **Confidence:** `high`

2. **`evidence`**
   - **Current state:** Lists stereospecificity with `(E)`- and `(Z)`-but-2-ene (which rules out a freely rotating open carbocation) and direct observation of bromonium ions by superacid NMR and as the adamantylideneadamantane salt.
   - **Suggested change:** Add a bullet on nucleophilic trapping in the presence of external nucleophiles (e.g., running `Br₂` addition in aqueous `NaCl`, `NaNO₃`, or `MeOH` gives mixed *anti* `Br`/`Cl`, `Br`/`ONO₂`, or `Br`/`OMe` products — Francis's classic experiment), which is the standard textbook proof that the reaction is stepwise through an interceptable cationic intermediate rather than a concerted one-step *anti* addition.
   - **Confidence:** `high`

3. **`fails_when` and `summary`**
   - **Current state:** `fails_when` is omitted, while `also_known_as` includes `"Halogenation of alkenes"` and `summary` ends with `"Cl₂ reacts the same way."`
   - **Suggested change:** Add `fails_when` covering: (a) strongly electron-deficient alkenes (react very slowly because the alkene π bond is the nucleophile in step 1) and unactivated aromatic rings such as benzene (do not add `Br₂`); and (b) `I₂` (addition to alkenes is reversible / thermodynamically unfavorable because C–I bonds are weak, so vicinal diiodides eliminate `I₂`) and `F₂` (reacts violently and unselectively). Also consider qualifying `"Cl₂ reacts the same way"` (in `summary` or `competes_with`) by noting that Cl bridges less strongly than Br, so `Cl₂` loses *anti* stereospecificity more readily on aryl-substituted or branched alkenes.
   - **Confidence:** `high`

4. **`related[3].note`**
   - **Current state:** `"at very low Br₂ concentration, allylic substitution wins over addition"`
   - **Suggested change:** Clarify that radical initiation (light, heat, or a peroxide initiator) is also required, not merely low `[Br₂]` alone — e.g., `"with NBS and light or an initiator (keeping Br₂ concentration very low), radical allylic substitution wins over ionic addition"`. Diluting `Br₂` in the dark merely slows ionic addition rather than turning on allylic bromination.
   - **Confidence:** `high`

5. **`related` (missing links)**
   - **Current state:** Does not link to `alkene-hydrohalogenation` or `eas-bromination` (even though `eas-bromination` already links to `alkene-bromination` as `contrast`).
   - **Suggested change:** Add `{id: alkene-hydrohalogenation, relation: contrast, note: goes through an open carbocation instead of a bridged bromonium ion, so it is not stereospecific and can rearrange}` (the core S1-W9/W10 mechanistic contrast) and `{id: eas-bromination, relation: contrast, note: unactivated arenes need a Lewis acid to react with Br₂, and substitute rather than add}` (making `eas-bromination`'s link reciprocal).
   - **Confidence:** `high`

## Claims I couldn't verify

None.
