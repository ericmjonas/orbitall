# Gemini (gemini-4-carbon): review of beckmann-rearrangement

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/beckmann-rearrangement.yaml`](../../reactions/v1/beckmann-rearrangement.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 31 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`examples[0].reagents` and `examples[0].solvent` (missing aqueous workup and incompatible reagent/solvent pairing)**
   - **What it says:** `reagents: ["concentrated H₂SO₄, or PCl₅"]`, `solvent: none` (with no `temperature` and no workup).
   - **What is wrong:**
     1. **Violates oxygen atom balance for `PCl₅`:** Reacting `(E)`-acetophenone oxime (`C₈H₉NO`, where CIP priorities are `–Ph > –Me` on C and `–OH > lone pair` on N, so `(E)` indeed has `OH` *anti* to phenyl) with `PCl₅` under `solvent: none` and without water transfers the oxime's sole oxygen atom to phosphorus as `POCl₃`, yielding the nitrilium salt / *N*-phenylacetimidoyl chloride (`MeC(Cl)=NPh`), **not** `N-phenylacetamide` (`C₈H₉NO`). External water (`then H₂O`) is stoichiometrically required to supply the amide carbonyl oxygen.
     2. **Incompatible procedures combined in one entry:** `PCl₅` is a moisture-sensitive solid run in an aprotic solvent such as `Et₂O` (typically `0 °C to rt`) followed by aqueous hydrolysis (`then H₂O`), whereas neat `concentrated H₂SO₄` requires heating (around `80–100 °C`) followed by pouring onto ice/water (`then H₂O`), and promotes the acid-catalyzed *E*/*Z* oxime equilibration noted in `competes_with[0]`. Using `PCl₅` in `Et₂O` (or `TsCl, pyridine`) followed by `H₂O` cleanly demonstrates stereospecific *anti* migration (`shows: the anti group migrates`) while leaving strong-acid activation to `examples[1]`.
   - **Corrected text:**
     ```yaml
     reagents:
       - PCl₅
       - then H₂O
     solvent: Et₂O
     temperature: 0 °C to rt
     ```
     *(Alternatively, if keeping sulfuric acid: `reagents: ["concentrated H₂SO₄", "then H₂O (ice)"]`, `solvent: none`, `temperature: 80–100 °C`.)*
   - **Confidence:** `high`

2. **`examples[1].reagents` and `examples[1].temperature` (missing aqueous quench/neutralization workup and heating)**
   - **What it says:** `reagents: ["concentrated H₂SO₄ (industrially, oleum)"]`, `solvent: none` (no `temperature`, no workup).
   - **What is wrong:** In **oleum** (`H₂SO₄·SO₃`), there is no free water: `SO₃` converts the oxime `OH` into an *O*-sulfonate leaving group (`=N–OSO₃H`), forming a sulfated/protonated intermediate rather than neutral `azepan-2-one (caprolactam)` until quenched with water and neutralized with base (`NH₃ (aq)` industrially, giving `(NH₄)₂SO₄`, or `NaOH (aq)` in the lab). Even in concentrated `H₂SO₄`, caprolactam ($\text{p}K_{\text{aH}} \approx 0$) remains *O*-protonated as its hydrogen sulfate salt until aqueous neutralization, and initiating the rearrangement requires heating (`~90–130 °C`).
   - **Corrected text:**
     ```yaml
     reagents:
       - concentrated H₂SO₄ (industrially, oleum)
       - then H₂O, NaOH (aq) (industrially, NH₃ (aq))
     solvent: none
     temperature: 90–130 °C
     ```
   - **Confidence:** `high`

3. **`steps[4].primitives`**
   - **What it says:** `primitives: [proton-transfer]` with `text: Two proton transfers (on N, then off O) convert the imidic acid to the amide.`
   - **What is wrong:** `vocabulary.yaml` specifies that `primitives` lists ordered single elementary events and explicitly gives tautomerization as its benchmark example: *"These are single events, not multistep pathways: tautomerization, for example, is written as two proton transfers."* Tagging a step that explicitly describes two sequential proton transfers (protonation on N to give the *O*-protonated amide, then deprotonation at O) with a single `[proton-transfer]` violates this rule.
   - **Corrected text:** Either split `steps[4]` into two elementary steps (which also makes clear that in concentrated acid the reaction rests at the *O*-protonated amide until aqueous workup):
     ```yaml
     - primitives: [proton-transfer]
       text: Protonation on nitrogen gives the O-protonated amide.
       via: {kind: intermediate, name: O-protonated amide}
     - primitives: [proton-transfer]
       text: Deprotonation at oxygen gives the amide.
     ```
     or keep a single step with `primitives: [proton-transfer, proton-transfer]`.
   - **Confidence:** `high`

4. **`steps[0].text`**
   - **What it says:** `primitives: [proton-transfer]`, `text: The acid protonates the oxime OH (or TsCl turns it into a tosylate).`
   - **What is wrong:** Converting an oxime `OH` into a tosylate with `TsCl` (and base) is not a `[proton-transfer]` — it is substitution at sulfur (`[ligand-exchange]` plus `[proton-transfer]`), and in `steps[1]` its leaving group is `TsO⁻` rather than water (`"as water leaves"`). Because `summary` already notes sulfonyl chloride activation, `steps` should stay mechanistically consistent with the acid-catalyzed pathway.
   - **Corrected text:** `text: Acid protonates the oxime OH, turning it into a good leaving group.`
   - **Confidence:** `high`

5. **`related[2].relation` (`imine-formation`)**
   - **What it says:** `id: imine-formation`, `relation: contrast`, `note: oximes form from ketones and hydroxylamine the same way`.
   - **What is wrong:** Condensation of a ketone with hydroxylamine (explicitly covered in `imine-formation`'s summary) prepares the starting oxime for the Beckmann rearrangement. In `vocabulary.yaml`, that is `previous-step` (*"The linked reaction usually comes before, making this reaction's starting material"*), not `contrast`.
   - **Corrected text:**
     ```yaml
     - id: imine-formation
       relation: previous-step
       note: ketones and hydroxylamine form the starting oxime by the same mechanism
     ```
   - **Confidence:** `high`

6. **`related[3]` (`amide-hydrolysis`)**
   - **What it says:** `id: amide-hydrolysis`, `relation: contrast`, `note: what happens to the amide in hot acid if the reaction runs too long`.
   - **What is wrong:** In neat concentrated `H₂SO₄` or oleum (`solvent: none`, the acid conditions in both `examples`), water activity is near zero and the product sits safely as the *O*-protonated amide without hydrolyzing to a carboxylic acid; amide hydrolysis requires prolonged heating in **aqueous** acid (or base). Moreover, cleaving a Beckmann secondary amide (`R'CONHR → R'CO₂H + RNH₂`) is classically used after the Beckmann rearrangement in synthesis (e.g., aryl ketone → oxime → acetanilide → aniline), making `next-step` (with `"hot aqueous acid or base"` in the note) both relationally and chemically more accurate than `contrast`.
   - **Corrected text:**
     ```yaml
     - id: amide-hydrolysis
       relation: next-step
       note: cleaves the resulting amide to a carboxylic acid and an amine in hot aqueous acid or base
     ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain** in three places:
1. **Alternative activation modes and workup boundaries in linear `steps`:** The Beckmann rearrangement has two common initiation branches — Brønsted acid protonation (`[proton-transfer]`) vs sulfonylation/chlorophosphorylation (`TsCl, pyridine` or `PCl₅`, `[ligand-exchange]` + `[proton-transfer]`) — that converge at the concerted `[1-2-shift]`, and under aprotic activation (`PCl₅`, `TsCl`, or oleum) steps 3–5 occur only during a separate aqueous workup. A single linear `steps` list without branch or workup markers tempted the author to tuck `TsCl` into a `[proton-transfer]` step.
2. **`cation-capture` vs `nucleophilic-addition` for nitrilium ions (`steps[2]`):** A nitrilium ion (`R'–C≡N⁺–R` ↔ `R'–C⁺=N–R`) is simultaneously a cationic intermediate (`cation-capture`) and a `C≡N⁺` π acceptor (`nucleophilic-addition`, breaking one C≡N π bond in octet-complete arrow pushing). `vocabulary.yaml` does not specify which primitive governs heteroatom-stabilized onium π acceptors (nitrilium, iminium, oxocarbenium, acylium).
3. **No dedicated `workup` field on `examples[*]`:** Requiring workups to be encoded as `"then ..."` strings inside `reagents` makes it easy to omit hydrolytic/neutralizing workups even when `H₂O` is stoichiometrically supplying an atom of the isolated product.

Placement in `area: rearrangements` (`S2-W13`), `outcome`, and `relations` (`contrast`, `previous-step`, `next-step`) otherwise fit cleanly.

## Suggestions

1. **`steps[2].primitives`**
   - **Current state:** `primitives: [cation-capture]`, `text: Water adds to the nitrilium carbon.`
   - **Suggested change:** Consider `primitives: [nucleophilic-addition]` if aligning with standard arrow-pushing on the major octet-complete nitrilium contributor (`R'–C≡N⁺–R`), where water adds to the `C≡N⁺` π bond as a π pair shifts onto nitrogen (`vocabulary.yaml`: *"adds to a π acceptor (C=O, C=N, C≡N, C=C–C=O)"*).
   - **Confidence:** `medium`

2. **`summary` and `fails_when` (ketoxime vs aldoxime scope and Beckmann fragmentation)**
   - **Current state:** `summary` refers generally to *"an oxime's OH"*, and `fails_when` lists only acid-catalyzed *E*/*Z* oxime isomerization.
   - **Suggested change:** Clarify in `summary` that **ketoximes** give amides, and add two important scope limits to `fails_when`:
     - `Aldoximes (RCH=NOH) usually dehydrate/eliminate to nitriles (R–C≡N) instead of rearranging via hydride shift to primary amides (unlike the Baeyer–Villiger oxidation, where H migrates readily).`
     - `Ketoximes whose anti group forms a stabilized carbocation (such as a tertiary alkyl or α-heteroatom-substituted group) undergo Beckmann fragmentation to a nitrile rather than forming an amide.`
   - **Confidence:** `high`

3. **`outcome.regiochemistry`**
   - **Current state:** `The group anti to the oxime OH migrates to nitrogen and ends up on the amide nitrogen. So the oxime's geometry, not the groups' migratory aptitudes, decides the product.`
   - **Suggested change:** Qualify the second sentence to reconcile it with `competes_with[0]` / `fails_when[0]` — e.g., *"Provided the oxime does not isomerize before rearranging, the oxime's geometry — not intrinsic migratory aptitudes — decides the product (though forming the oxime from an unsymmetrical ketone usually places OH anti to the sterically larger group)."*
   - **Confidence:** `high`

4. **`evidence`**
   - **Current state:** Lists *anti* migration from geometric oxime isomers and retention of configuration at a migrating stereocenter.
   - **Suggested change:** Add two classic mechanistic proofs for the nitrilium-ion / intermolecular-hydration pathway:
     - `¹⁸O-labeling (e.g., rearrangement followed by hydrolysis in H₂¹⁸O) incorporates ¹⁸O from water into the amide carbonyl oxygen, showing that the oxime oxygen leaves completely rather than shifting intramolecularly.`
     - `Nitrilium ion intermediates have been observed spectroscopically in non-nucleophilic media and trapped by other nucleophiles (such as Cl⁻ to give imidoyl chlorides or alcohols to give imidates).`
   - **Confidence:** `high`

5. **`safety` (currently omitted)**
   - **Current state:** No `safety` field.
   - **Suggested change:** Add `safety` covering the well-known thermal-runaway hazard of Beckmann rearrangements and reagent corrosivity:
     ```yaml
     safety:
       - The Beckmann rearrangement is strongly exothermic; heating ketoximes in concentrated H₂SO₄/oleum or warming isolated oxime sulfonates can cause violent thermal runaway.
       - Concentrated H₂SO₄, oleum, and PCl₅ are severely corrosive; oleum and PCl₅ react violently with water (PCl₅ releases HCl and toxic POCl₃).
     ```
   - **Confidence:** `high`

6. **`related` (missing links to `curtius-rearrangement` and `lialh4-amide-reduction`)**
   - **Current state:** Links to `hofmann-rearrangement`, `baeyer-villiger-oxidation`, `imine-formation`, and `amide-hydrolysis`.
   - **Suggested change:** Add:
     - `id: curtius-rearrangement`, `relation: contrast`, `note: another concerted 1,2-shift to nitrogen with retention, from an acyl azide to an isocyanate`
     - `id: lialh4-amide-reduction`, `relation: next-step`, `note: reduces the resulting amide or lactam to a secondary or ring-expanded cyclic amine`
   - **Confidence:** `high`

## Claims I couldn't verify

None.
