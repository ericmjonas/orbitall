# Gemini (gemini-4-carbon): review of diazotization

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/diazotization.yaml`](../../reactions/v1/diazotization.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 44 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`steps[0]` (`primitives` and `text`)**
   - **What it says:** `primitives: [proton-transfer]` and `text: Nitrite is protonated twice by the strong acid, giving H₂O–N=O⁺.`
   - **What is wrong:** Two separate acid–base steps occur (`NO₂⁻` → `HO–N=O` → `H₂O⁺–N=O`), so tagging only a single `proton-transfer` violates `vocabulary.yaml` ("These are single events, not multistep pathways: tautomerization, for example, is written as two proton transfers"). In addition, `H₂O–N=O⁺` places the `+` formal charge at the terminal `=O` oxygen rather than on the trivalent `H₂O` oxygen (`H₂O⁺–N=O`); protonating the `=O` oxygen of nitrous acid gives `HO–N=OH⁺`, whereas protonating the `–OH` oxygen gives `H₂O⁺–N=O` so that water can leave in step 2.
   - **Corrected text:** Either split into two `[proton-transfer]` steps — (1) `Strong acid protonates nitrite to give nitrous acid.` with `via: {kind: intermediate, name: nitrous acid (HO–N=O)}`, and (2) `Strong acid protonates the OH oxygen of nitrous acid, giving H₂O⁺–N=O.` with `via: {kind: intermediate, name: nitrous acidium ion (H₂O⁺–N=O)}` — or keep one step with `primitives: [proton-transfer, proton-transfer]` and `text: Strong acid protonates nitrite to nitrous acid (HO–N=O) and then protonates the OH oxygen to give H₂O⁺–N=O.`
   - **Confidence:** high

2. **`steps[4]` (`primitives` and `text`)**
   - **What it says:** `primitives: [proton-transfer]` and `text: Two proton transfers move the remaining N–H proton to oxygen, giving the diazohydroxide.`
   - **What is wrong:** `vocabulary.yaml` explicitly cites tautomerization as requiring two `proton-transfer` primitives, yet `primitives` lists only one `[proton-transfer]`. Phrasing this as "move the remaining N–H proton to oxygen" also leaves the pH-consistent order ambiguous: in strong aqueous acid, acid must protonate the nitroso oxygen first (giving resonance-stabilized `[Ar–NH=N–OH]⁺`) before water removes the `N–H` proton, avoiding either a forbidden intramolecular 1,3-proton shift or deprotonation to an anion in strong acid.
   - **Corrected text:** Either split into two `[proton-transfer]` steps — (1) `Acid protonates the nitroso oxygen, giving [Ar–NH=N–OH]⁺.` with `via: {kind: intermediate, name: O-protonated nitrosamine ([Ar–NH=N–OH]⁺)}`, and (2) `Water removes the N–H proton, giving the diazohydroxide.` with `via: {kind: intermediate, name: diazohydroxide (Ar–N=N–OH)}` — or keep one step with `primitives: [proton-transfer, proton-transfer]` and `text: Acid protonates the nitroso oxygen, and water removes the N–H proton, giving the diazohydroxide.`
   - **Confidence:** high

3. **`examples[0].reagents`**
   - **What it says:** `[NaNO₂, HCl (about 2.5 equiv)]`
   - **What is wrong:** `reaction.schema.yaml` defines `reagents` as being `in addition order`. Mixing aniline with `NaNO₂` in water first and adding `HCl` second leaves excess unprotonated aniline present as `HNO₂` and `PhN₂⁺` form, triggering immediate N-coupling to 1,3-diphenyltriazene (diazoaminobenzene) and decomposition of `HNO₂`. Standard diazotization of aniline dissolves/suspends the amine in cold aqueous `HCl` first at 0–5 °C and then adds cold aqueous `NaNO₂` slowly.
   - **Corrected text:** `[HCl (about 2.5 equiv), NaNO₂ (1 equiv, cold aq., slow addition)]`
   - **Confidence:** high

4. **`competes_with[0]`**
   - **What it says:** `Azo coupling of the diazonium ion with unreacted, unprotonated amine, if too little acid is used.`
   - **What is wrong:** For primary arylamines such as aniline (`examples[0].substrate`), unreacted free `ArNH₂` attacks `ArN₂⁺` kinetically at the **amine nitrogen** (N-coupling) to form a **1,3-diaryltriazene** (`Ar–N=N–NH–Ar`, diazoaminobenzene), rather than direct C-azo coupling (`Ar–N=N–Ar′`, which `azo-coupling` properly restricts to strongly activated arenes like phenoxides and *N,N*-dialkylanilines; C-azo coupling with primary arylamines occurs directly only on strongly activated rings such as *m*-phenylenediamine or after acid-catalyzed rearrangement of the triazene).
   - **Corrected text:** `Attack of unreacted, unprotonated amine on the diazonium ion if too little acid is used, giving a 1,3-diaryltriazene (Ar–N=N–NH–Ar) by N-coupling (or an aminoazo compound if the ring is strongly activated or the triazene rearranges).`
   - **Confidence:** high

5. **`related[2]` (and reciprocity across `related[0..2]`)**
   - **What it says:** `related[2]` links to `diazonium-to-phenol` with `relation: contrast` (`note: what happens if the solution is warmed`), while `related[0]` (`sandmeyer-reaction`) and `related[1]` (`azo-coupling`) use `relation: next-step`.
   - **What is wrong:** `diazonium-to-phenol` is not a contrasting reaction to `diazotization`; it consumes the aqueous arenediazonium salt made by `diazotization` (warming the diazonium solution is the standard synthetic step from an arylamine to a phenol, as `summary` notes: "used at once for Sandmeyer, substitution and azo coupling reactions"). Moreover, `diazonium-to-phenol`, `sandmeyer-reaction`, and `azo-coupling` all link back to `diazotization` with `uses` (whose reciprocal in `vocabulary.yaml` is `step-of`, whereas `next-step`'s reciprocal is `previous-step`).
   - **Corrected text:** Change `related[2]` to `relation: next-step` (`note: warming the aqueous diazonium solution gives the phenol`), and harmonize the reciprocal relation pair between `diazotization` and its downstream diazonium transformations (`next-step`/`previous-step` or `step-of`/`uses`).
   - **Confidence:** high

6. **`summary`, `outcome.stereochemistry`, and `steps[6]` (formal charge on `Ar–N≡N⁺` and `steps[6].via`)**
   - **What it says:** Writes `Ar–N≡N⁺` in `summary`, `outcome.stereochemistry`, and `steps[6].via`, and sets `steps[6].via` to `{kind: intermediate, name: arenediazonium ion (Ar–N≡N⁺)}`.
   - **What is wrong:** In the octet structure of an arenediazonium ion, the `+1` formal charge is on the internal four-bonded nitrogen (`Ar–N⁺≡N`), while the terminal nitrogen has three bonds and a lone pair (formal charge 0). Writing `Ar–N≡N⁺` right alongside `N≡O⁺` in `steps[1]` (where the `+1` formal charge genuinely resides on the terminal oxygen, `:N≡O:⁺`) misleads students into placing a `+1` formal charge on the terminal nitrogen. Furthermore, within `diazotization`, the arenediazonium ion is the **product** of the reaction (`examples[0].product`), not a pathway intermediate; none of the linked reactions in Reference 5 tag their final product-forming step with `via: {kind: intermediate, ...}`.
   - **Corrected text:** Write `Ar–N⁺≡N` (or `[Ar–N≡N]⁺`) in `summary`, `outcome.stereochemistry`, and `steps[6].text`, and omit `via` on `steps[6]`.
   - **Confidence:** high

## Schema and vocabulary fit

The schema models this reaction with **minor strain** in four places:
- **`relations` (`step-of`/`uses` vs `next-step`/`previous-step` for in-situ intermediates):** Because arenediazonium salts are prepared in situ and used without isolation (`1. NaNO₂, HX, 0–5 °C; 2. ...`), all six downstream diazonium reactions link to `diazotization` via `uses` even though their `steps` arrays start from preformed `ArN₂⁺`, whereas `diazotization` links out via `next-step` (or `contrast`). Clarifying whether telescoped two-stage reactions whose `steps` omit intermediate generation take `step-of`/`uses` or `next-step`/`previous-step` would prevent these reciprocity mismatches.
- **`primitives` for heteroatom π acceptors and lone-pair-assisted expulsion:** Attack of `ArNH₂` on `:N≡O:⁺` breaks an N–O π bond onto oxygen (analogous to addition to `R–C≡O⁺`), but `nucleophilic-addition` in `vocabulary.yaml` restricts π acceptors to carbon π systems (`C=O, C=N, C≡N, C=C–C=O`) or empty orbitals on `B, Al, Si, P`, leaving `cation-capture` as the only fit (which would not cover nitrosation by neutral `NOCl` or `N₂O₃` in aqueous HCl). Likewise, lone-pair-assisted expulsion of `H₂O` across an N–O or N–N bond (`steps[1]`, `steps[6]`) has to use `heterolysis` because `tetrahedral-collapse` implies an sp³ tetrahedral center.
- **Single `via` per step:** Compressing two proton transfers into one step (`steps[0]`, `steps[4]`) leaves no `via` slot for the intervening intermediate (`HO–N=O` or `[Ar–NH=N–OH]⁺`), reinforcing that multi-proton-transfer steps are cleaner when written one `proton-transfer` per step.
- **`outcome` without `chemoselectivity`:** Both `regiochemistry` and `stereochemistry` are `"Not applicable."`, while the reaction's defining selectivity (primary arylamines vs primary alkylamines, secondary amines, and tertiary amines) has to live in `fails_when`.

## Suggestions

1. **`related` (missing outgoing links to S2-W8 diazonium reactions)**
   - **Current state:** Outgoing links cover `sandmeyer-reaction`, `azo-coupling`, `diazonium-to-phenol`, and `nitroarene-reduction`, but omit `balz-schiemann-reaction`, `diazonium-deamination`, and `diazonium-to-iodide` — all three of which are taught in `S2-W8`, already link incoming to `diazotization` (`uses`), and correspond to "substitution" in `summary`.
   - **Suggested change:** Add outgoing `related` entries to `diazonium-to-iodide`, `diazonium-deamination`, and `balz-schiemann-reaction` using the same reciprocal relation chosen for `sandmeyer-reaction` and `diazonium-to-phenol`.
   - **Confidence:** high

2. **`steps[2]`, `steps[3]`, and `steps[5]` (explicit Lewis base and cationic intermediates)**
   - **Current state:** `steps[2]` omits `via` for the `N`-nitrosoammonium ion, `steps[3]` writes `"Loss of an N–H proton gives the N-nitrosamine"` without naming the base that accepts the proton, and `steps[5]` (`"Acid protonates the OH"`) omits `via` for `Ar–N=N–OH₂⁺`.
   - **Suggested change:** Add `via: {kind: intermediate, name: N-nitrosoammonium ion (Ar–NH₂⁺–N=O)}` to `steps[2]`, state in `steps[3]` that water removes an `N–H` proton (`Water removes an N–H proton, giving the N-nitrosamine.`), and add `via: {kind: intermediate, name: O-protonated diazohydroxide (Ar–N=N–OH₂⁺)}` to `steps[5]`.
   - **Confidence:** high

3. **`fails_when` (tertiary amines)**
   - **Current state:** Explains what happens with primary alkylamines and secondary amines, leaving out tertiary amines.
   - **Suggested change:** Add a third entry completing the textbook amine-class comparison: `The amine is tertiary. With no N–H proton on nitrogen it cannot form a diazonium ion; tertiary arylamines (ArNR₂) undergo electrophilic nitrosation at the para ring carbon instead.`
   - **Confidence:** high

## Claims I couldn't verify

None.
