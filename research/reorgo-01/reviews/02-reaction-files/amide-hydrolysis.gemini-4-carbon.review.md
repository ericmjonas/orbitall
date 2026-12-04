# Gemini (gemini-4-carbon): review of amide-hydrolysis

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/amide-hydrolysis.yaml`](../../reactions/v1/amide-hydrolysis.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 29 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`examples[1].reagents` / `examples[1].product` / `examples[1].shows`**
   - **What it says:** `shows: basic hydrolysis, giving the carboxylate`, `product: sodium benzoate and NH₃ (benzoic acid after acid workup)`, and `reagents: [aqueous NaOH, then H₃O⁺]`.
   - **What is wrong:** `reagents` already includes `then H₃O⁺` (the acid workup), which protonates sodium benzoate to benzoic acid (and protonates any remaining dissolved NH₃ to NH₄⁺, though most NH₃ gas escapes during reflux). Listing `sodium benzoate and NH₃ (benzoic acid after acid workup)` as the product of `[aqueous NaOH, then H₃O⁺]` directly contradicts the workup reagent and misleads students on the protonation state isolated before vs after acid workup.
   - **Corrected text:** Either omit the workup from `reagents` to parallel `examples[0]` — `reagents: [aqueous NaOH]`, keeping `shows: basic hydrolysis, giving the carboxylate` and `product: sodium benzoate and NH₃ (benzoic acid after acid workup)` — or keep `reagents: [aqueous NaOH, then H₃O⁺]` and update `shows: basic hydrolysis followed by acid workup, giving the carboxylic acid` and `product: benzoic acid (sodium benzoate and NH₃ before acid workup; NH₃ largely escapes at reflux or is protonated to NH₄⁺)`.
   - **Confidence:** high

2. **`steps[2].primitives` (and `steps[2].text`)**
   - **What it says:** `primitives: [proton-transfer]` with `text: Proton transfers move a proton from the added water oxygen to nitrogen, making the amine a leaving group.`
   - **What is wrong:** Converting the cationic tetrahedral intermediate `R–C(OH)(OH₂⁺)–NHR′` to `R–C(OH)₂–NH₂⁺R′` in aqueous acid is not a single elementary proton transfer (a concerted intramolecular 4-membered-ring 1,3-proton shift is stereoelectronically disfavored and taught as an arrow-pushing error in MIT 5.12/5.13, Clayden, and Grossman); it proceeds via **two** solvent-mediated intermolecular proton transfers (deprotonation of `–OH₂⁺` by water to give the neutral tetrahedral intermediate, and protonation of `–NHR′` by `H₃O⁺`). `vocabulary.yaml` explicitly specifies: *"These are single events, not multistep pathways: tautomerization, for example, is written as two proton transfers."* Even `steps[2].text` says *"Proton transfers"* (plural), so tagging a single `[proton-transfer]` violates the vocabulary rule and invites students to draw a direct intramolecular O-to-N proton shift.
   - **Corrected text:** Set `primitives: [proton-transfer, proton-transfer]` (or split into two `[proton-transfer]` steps with `via: {kind: intermediate, name: neutral tetrahedral intermediate}` after the first) and clarify solvent mediation in `text`: `Water removes a proton from the added oxygen and acid protonates the nitrogen, making the amine a leaving group.`
   - **Confidence:** high

3. **`steps[4].primitives`**
   - **What it says:** `primitives: [proton-transfer]` with `text: The amine is protonated by the acid, and the protonated carboxylic acid loses a proton. Protonating the amine makes the reaction irreversible.`
   - **What is wrong:** `steps[4].text` explicitly describes **two** distinct acid–base steps in aqueous acid — deprotonation of the protonated carboxylic acid `[RC(OH)₂]⁺` by water and irreversible protonation of the neutral amine `R′NH₂` by `H₃O⁺` — while `primitives` lists only one `[proton-transfer]`. Per `vocabulary.yaml`, two elementary proton-transfer events require two `proton-transfer` primitives.
   - **Corrected text:** Set `primitives: [proton-transfer, proton-transfer]` (or split into two `[proton-transfer]` steps: water deprotonates the protonated carboxylic acid, and `H₃O⁺` protonates the amine to the ammonium ion, consuming a full equivalent of acid and making the reaction irreversible).
   - **Confidence:** high

4. **`evidence[1]`**
   - **What it says:** `Amide labeled with ¹⁸O at the carbonyl oxygen exchanges label with water during hydrolysis, so a tetrahedral intermediate forms.`
   - **What is wrong:** Extensive carbonyl `¹⁸O` exchange with solvent water is a classic result of **basic** amide hydrolysis (e.g., Bender's studies of `¹⁸O`-benzamide in aqueous NaOH, where `HO⁻` leaves the anionic tetrahedral intermediate faster than the amino group), whereas in **acidic** hydrolysis of ordinary primary amides such as benzamide essentially **no** `¹⁸O` exchange is observed because nitrogen is many orders of magnitude more basic than oxygen in the tetrahedral intermediate, so `NH₃` expulsion outruns `H₂O` expulsion (`H₂O` attack is effectively irreversible). Placed immediately below `steps` and `evidence[0]` (both describing the acidic pathway), unqualified *"during hydrolysis"* misleads students into thinking `¹⁸O` exchange occurs generally during acidic amide hydrolysis.
   - **Corrected text:** `In basic hydrolysis, an amide labeled with ¹⁸O at the carbonyl oxygen exchanges ¹⁸O with water faster than it hydrolyzes, showing that a reversible tetrahedral intermediate forms (in acidic hydrolysis of primary amides such as benzamide, little or no ¹⁸O exchange occurs because amine departure from the tetrahedral intermediate is much faster than water loss).`
   - **Confidence:** high

5. **`related[3].note`**
   - **What it says:** `id: acid-catalyzed-ester-hydrolysis`, `relation: variant`, `note: the same steps with an alcohol leaving`.
   - **What is wrong:** Acidic amide hydrolysis does **not** follow the exact same step sequence as `acid-catalyzed-ester-hydrolysis`: ester hydrolysis leaves the departing alcohol unprotonated, regenerates `H₃O⁺`, is **catalytic** in acid, and is an **equilibrium**, whereas acidic amide hydrolysis has an extra irreversible protonation of the departing amine to `R′NH₃⁺` (`steps[4]`), consuming a **stoichiometric** equivalent of acid. Calling it *"the same steps with an alcohol leaving"* obscures this central mechanistic distinction.
   - **Corrected text:** `note: similar acidic addition–elimination pathway with an alcohol leaving, except ester hydrolysis is reversible and catalytic in acid` (and consider `relation: contrast` to match `related[0]` `ester-saponification`).
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `amide-hydrolysis` with **minor strain**:
- **Single linear `steps` array vs dual acidic/basic mechanisms:** Unlike ester hydrolysis (split into `acid-catalyzed-ester-hydrolysis` and `ester-saponification`) and epoxide opening (`epoxide-opening-acidic` vs `epoxide-opening-basic`), `amide-hydrolysis` bundles both acid-promoted and base-promoted hydrolysis into one entry. Because `steps` allows only one linear sequence, the file gives only the acidic mechanism in `steps` and relegates the basic mechanism to `examples[1].notes`. Worse, `nitrile-hydrolysis` makes the opposite choice (putting only the *basic* mechanism in `steps`) while linking to `amide-hydrolysis` via `uses`, creating a pH mismatch between the two linked `steps` arrays.
- **Multi-proton-transfer steps and single `via` per step:** The 24 `primitives` (`proton-transfer`, `nucleophilic-addition`, `tetrahedral-collapse`) cover all elementary events cleanly, including water-assisted C–N cleavage in base (`[tetrahedral-collapse, proton-transfer]`). However, solvent-mediated prototropic relays (`steps[2]` and `steps[4]`) require either `[proton-transfer, proton-transfer]` on one step (which prevents naming the intervening neutral intermediate in `via` because `via` is single-valued per step) or expanding a 5-step textbook summary into a 7-step array; the same tension appears to have caused single `[proton-transfer]` tags in `acid-catalyzed-ester-hydrolysis` and `anhydride-acyl-substitution`.
- **Missing `chemoselectivity` in `outcome` and stoichiometric reagent semantics:** For amides, the key outcome principle is chemoselectivity down the acyl reactivity ladder (other acyl derivatives hydrolyze while amides survive, or vice versa), which has to go into `competes_with` while `outcome.regiochemistry` says `"Not applicable."` Similarly, there is no structured field to flag that *both* acidic and basic conditions require `≥ 1 equiv` of acid or base rather than catalytic amounts.

## Suggestions

1. **`summary` and `steps[0].text` (stoichiometry and pathway scope)**
   - **Current state:** `summary` explains why acidic and basic hydrolysis are irreversible, without explicitly stating that both pathways require at least a full stoichiometric equivalent of acid or base (unlike acid-catalyzed ester hydrolysis). `steps[0].text` starts with `"Acid protonates the amide..."` without signaling that `steps` shows only the acidic pathway.
   - **Suggested change:** Explicitly note in `summary` that neither acidic nor basic amide hydrolysis is catalytic — each consumes at least one full equivalent of acid (to form `R′NH₃⁺`) or base (to form `RCO₂⁻`) — and clarify in `steps[0].text` (`"In acid, the amide is protonated on oxygen..."`) that `steps` traces the acid-promoted mechanism.
   - **Confidence:** high

2. **`weeks`**
   - **Current state:** `taught: S2-W9`, `order: 10`, with no `revisited`.
   - **Suggested change:** In the syllabus outline, `S2-W9` covers *"reactivity ladder, acid chlorides, anhydrides, esters"* while `S2-W10` covers *"amides, nitriles, reductions, protecting groups"* (where `nitrile-hydrolysis` is placed). If `amide-hydrolysis` is intentionally taught at the end of `S2-W9` to anchor the bottom of the reactivity ladder, add `revisited: [S2-W10]` (when amides, nitriles, and protecting groups are treated in detail); otherwise move `taught` to `S2-W10`.
   - **Confidence:** medium

3. **`evidence` (specificity on NMR and basic-pathway kinetics)**
   - **Current state:** `evidence[0]` says `"In the protonated amide, NMR shows the proton on oxygen, not on nitrogen."`
   - **Suggested change:** Briefly state *how* NMR establishes O-protonation — e.g., in protonated *N,N*-dimethylamides (DMF, DMA), the two *N*-methyl groups remain nonequivalent in `¹H` NMR because `C=N⁺` double-bond character (restricted rotation) is preserved rather than lost by N-protonation, alongside low-temperature `¹H`/`¹⁵N` NMR in strong acid/superacid. Optionally add kinetic evidence for basic hydrolysis: a second-order `[OH⁻]²` term at high `[OH⁻]`, supporting deprotonation of the anionic tetrahedral intermediate to a dianion (`RC(O⁻)₂NH₂`) that assists expulsion of the poor nitrogen leaving group.
   - **Confidence:** high

4. **`related` (reciprocity and high-value missing links)**
   - **Current state:** `related[3]` (`acid-catalyzed-ester-hydrolysis`) has no reciprocal link back to `amide-hydrolysis`; incoming `gabriel-synthesis` (`contrast`) is also unreciprocated; no links connect to amide synthesis, amide reduction, milder amine protecting groups, or EAS acetanilide chemistry.
   - **Suggested change:** Add the missing reciprocal link on `acid-catalyzed-ester-hydrolysis`, and consider adding outgoing links to:
     - `eas-ortho-para-activator` (`previous-step` or `contrast` — directly backs up `examples[0].notes` on removing the acetyl group after EAS on acetanilide),
     - `carbodiimide-amide-coupling` (`contrast` — mild coupling of carboxylic acids and amines to form the amide bond cleaved here),
     - `lialh4-amide-reduction` (`contrast` — reduces amides to amines by C=O deoxygenation while keeping the C–N bond intact),
     - `boc-deprotection` (`contrast` — Boc carbamates cleave under much milder room-temperature acid, explaining why Boc is preferred over simple amides for general amine protection).
   - **Confidence:** high

5. **`competes_with`, `fails_when`, and `safety`**
   - **Current state:** `competes_with` says `"Hydrolysis of other acyl derivatives or esters in the molecule, which react faster"` (esters are redundant with acyl derivatives); `fails_when` is generic (`"The molecule can't survive strong acid or base at reflux"`); `safety` is omitted.
   - **Suggested change:** Trim `"or esters"` (or replace with `"such as esters, anhydrides, or nitriles"`) in `competes_with`; make `fails_when` concrete by naming typical incompatible groups (e.g., acetals, silyl ethers, Boc groups, or *tert*-butyl esters in refluxing acid; esters, epoxides, alkyl halides, or easily epimerized α-stereocenters in refluxing base); and add a brief `safety` note that refluxing 6 M HCl and concentrated aqueous NaOH are severely corrosive (hot NaOH causes serious eye/skin burns and can seize glass joints) and basic hydrolysis of primary amides evolves `NH₃` gas (use a fume hood).
   - **Confidence:** medium

## Claims I couldn't verify

None.
