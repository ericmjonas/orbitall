# Gemini (gemini-4-carbon): review of haloform-reaction

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/haloform-reaction.yaml`](../../reactions/v1/haloform-reaction.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 53 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`examples[0].shows` and `outcome.regiochemistry`**
   - **What it says:**
     - `examples[0].shows`: `that only the methyl side reacts` (on `butan-2-one` with `I₂, NaOH (aq), then H₃O⁺ workup` → `propanoic acid + CHI₃ (iodoform)`).
     - `outcome.regiochemistry`: `Only the methyl group of the ketone is replaced. Each halogen makes the remaining α-H on that carbon more acidic, so halogenation stays on the same carbon until it is CX₃.`
   - **What is wrong:**
     1. In `butan-2-one` (`CH₃COCH₂CH₃`), it is not true that "only the methyl side reacts" in aqueous `NaOH`. Small, unhindered `OH⁻` in `H₂O` does not exclusively deprotonate the methyl carbon—it deprotonates both C1 (`-CH₃`) and C3 (`-CH₂-`) at comparable rates (teaching otherwise directly contradicts `S2-W11` kinetic vs. thermodynamic enolate regioselectivity). In methyl ketones bearing α-hydrogens on the other α-carbon (`RCH₂COCH₃`), α-halogenation on the `-CH₂-` side competes in base and lowers preparative yields of unhalogenated `RCH₂CO₂H`, which is why preparative haloform reactions (`examples[1]`, `acetophenone`) work cleanly on substrates lacking other α-hydrogens (`ArCOCH₃`, `t-BuCOCH₃`, `R₂C=CHCOCH₃`).
     2. `outcome.regiochemistry` explains why halogenation runs multiple times on one carbon, but omits the actual reason **only a methyl group is cleaved (replaced)**: tetrahedral collapse requires expelling `CX₃⁻`, which needs **three** halogens on the same carbon for inductive stabilization. Even when a `-CH₂R` carbon is deprotonated and halogenated twice (the first halogen acidifying its second α-H just as on `-CH₃`), it has only two α-hydrogens and stops at `-CX₂R`, and `⁻CX₂R` is too poorly stabilized to leave.
   - **Corrected text:**
     - `examples[0].shows`: `the iodoform test: only the methyl group can be cleaved off as CHI₃`
     - `outcome.regiochemistry`:
       ```yaml
       regiochemistry: >
         Only a methyl group next to the carbonyl can be cleaved off, because leaving
         as CX₃⁻ requires three halogens on the same α-carbon—a methylene (-CH₂R) or
         methine (-CHR₂) carbon has at most two α-H's and cannot form CX₃. On the
         methyl carbon, each halogen inductively makes the remaining α-H more acidic,
         so halogenation runs all the way to CX₃. If the other α-carbon also has
         α-H's (RCH₂COCH₃), competing α-halogenation can occur there in base, so
         preparative reactions work best when the other side has no α-H's.
       ```
   - **Confidence:** `high`

2. **`examples[1].reagents` (and stoichiometry in `examples[0].reagents`)**
   - **What it says:** `[NaOCl (aq), NaOH, then H₃O⁺ workup]`
   - **What is wrong:** Because `reagents` lists reagents in addition order and at least 3 equiv of `NaOCl` (used in excess) are required while generating 3 equiv of `Cl⁻`, adding `H₃O⁺` directly to the unquenched reaction mixture drives comproportionation (`OCl⁻ + Cl⁻ + 2 H⁺ → Cl₂ + H₂O`), evolving toxic `Cl₂` gas (and chlorinating aromatic rings)—directly violating `safety[0]` in the same file (*"add the acid for workup only after excess hypochlorite is destroyed"*). Standard preparative procedures quench excess `NaOCl` with aqueous `Na₂SO₃` or `NaHSO₃` (or acetone) before acidification, and use excess halogen/base (≥ 3 equiv halogen, ≥ 4 equiv hydroxide in `examples[0]`).
   - **Corrected text:**
     - `examples[1].reagents`: `[NaOCl (aq, excess), NaOH (aq), then Na₂SO₃ (aq), then H₃O⁺ workup]`
     - `examples[0].reagents`: `[I₂ (excess), NaOH (aq, excess), then Na₂S₂O₃ (aq), then H₃O⁺ workup]` (or note in `examples[0].notes` that for the qualitative iodoform test alone, `CHI₃` precipitates directly from the basic mixture without acid workup).
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain** in four places:

1. **Linear `steps` array without an iteration/repeat construct (`steps[0]`–`steps[1]`):** Converting `RCOCH₃` to `RCOCX₃` takes three consecutive `(proton-transfer → halogenation)` cycles (six elementary events and five intermediates before `RCOCX₃`). To avoid writing six repetitive entries, `steps[1]` declares `primitives: [electrophilic-addition]` (one elementary event) while its `text` (*"Steps 1 and 2 repeat twice more..."*) and `via` (`trihalomethyl ketone`) span five elementary events—skipping the `monohalomethyl ketone` intermediate that Step 2 actually forms as well as two subsequent `proton-transfer` events.
2. **`electrophilic-addition` definition in `vocabulary.yaml` (`steps[1]`):** `vocabulary.yaml` defines `electrophilic-addition` as *"A π system (alkene, alkyne, arene, enol) donates electrons to an electrophile, including arenium ion formation."* Using it for `enolate + X₂ → α-haloketone + X⁻` preserves symmetry with `alpha-halogenation`, but `enolate` (and `enamine`) is omitted from the parenthetical list, and concerted `X–X` cleavage (`S_N2` at halogen) simultaneously expels `X⁻` rather than forming a simple addition adduct.
3. **Appending optional workup to `steps` (`steps[5]`):** Including `Acid workup protonates the carboxylate` as `steps[5]` fits preparative carboxylic acid isolation (`examples[1]`), but creates minor tension with `summary` (which names the basic-medium product `carboxylate`) and with `also_known_as: [iodoform test]` (where `CHI₃` precipitates directly in base and no acid workup is run).
4. **No `chemoselectivity` / scope slot in `outcome`:** Distinguishing which carbonyl/alcohol classes give haloform (`CH₃COR`, `CH₃CHO`, `CH₃CH(OH)R`) vs. competing α-halogenation at `-CH₂R` has to be split across `outcome.regiochemistry`, `competes_with`, and `fails_when`.

## Suggestions

1. **`priority`**
   - **Current state:** `optional`
   - **Suggested change:** Change to `recommended`. In a two-semester chemistry-majors sequence modeled on MIT 5.12/5.13 (Clayden 2nd ed. Ch. 20; McMurry 9th ed. Ch. 22; Grossman), the haloform reaction is taught directly alongside `alpha-halogenation` as the canonical contrast showing why base-promoted α-halogenation accelerates with each halogen whereas acid-catalyzed α-halogenation slows down—and `alpha-halogenation.yaml` explicitly points to it in its `summary`.
   - **Confidence:** `high`

2. **`summary`**
   - **Current state:** States `"The products are a carboxylate with one carbon fewer and haloform, CHX₃."` while `steps[5]` and both `examples` isolate the carboxylic acid after `H₃O⁺` workup.
   - **Suggested change:** Clarify `"The products in base are a carboxylate with one carbon fewer (protonated to the carboxylic acid on acid workup) and haloform, CHX₃."`
   - **Confidence:** `high`

3. **`examples[1].notes` and `safety[0]` (active halogenating species in aqueous bleach & quench reagent)**
   - **Current state:** `steps[1]` writes the electrophile as `X₂`, `examples[1]` has no `notes` and uses `NaOCl (aq), NaOH`, and `safety[0]` says `"after excess hypochlorite is destroyed"` without naming a quench reagent.
   - **Suggested change:** Add `notes` on `examples[1]` noting that in basic aqueous bleach (`NaOCl`), `HOCl` (in equilibrium with `OCl⁻` in water) serves as the electrophilic chlorine source in place of `Cl₂` (preventing student confusion with `safety[0]` stating `Cl₂` forms only on acidification), and add `(e.g., with aqueous Na₂SO₃ or NaHSO₃)` to `safety[0]`.
   - **Confidence:** `high`

4. **`steps[3].via` and `steps[4].via`**
   - **Current state:** `steps[0]`–`steps[2]` record the intermediate formed by each step in `via`, whereas `steps[3]` and `steps[4]` omit `via` even though subsequent steps consume their products.
   - **Suggested change:** Add `via: {kind: intermediate, name: carboxylic acid and trihalomethylide ion (CX₃⁻)}` to `steps[3]` and `via: {kind: intermediate, name: carboxylate}` to `steps[4]`.
   - **Confidence:** `high`

5. **`competes_with` and `fails_when`**
   - **Current state:**
     - `competes_with[0]`: `Alcohols of the type CH₃CH(OH)R are oxidized to methyl ketones by the halogen in base, so they also give the haloform.`
     - `fails_when[0]`: `The ketone has no methyl group next to the carbonyl.`
   - **Suggested change:**
     - In `competes_with[0]`, explicitly include ethanol (`R = H`, `CH₃CH₂OH`), which is oxidized to acetaldehyde (`CH₃CHO`, the sole aldehyde that also undergoes the haloform reaction to give formate + `CHX₃`)—a classic iodoform-test false positive that precludes using ethanol as a cosolvent.
     - Add a second `competes_with` entry: `Unsymmetrical methyl ketones with α-hydrogens on the other carbon (R'CH₂COCH₃) can also undergo competing α-halogenation on the non-methyl side in base.`
     - In `fails_when[0]`, clarify: `The ketone has no methyl group next to the carbonyl (α-halogenation still occurs if α-H's are present, but C–C cleavage to CHX₃ does not; acetaldehyde is the one aldehyde that also reacts).`
   - **Confidence:** `high`

6. **`evidence`**
   - **Current state:** Single item noting that mono- and dihalo ketones don't accumulate in base and `CHX₃` is isolated.
   - **Suggested change:** Add the two foundational physical organic lines of evidence taught in MIT 5.12/5.13:
     - **Kinetics:** At normal halogen concentrations, initial base-promoted α-halogenation obeys `rate = k[ketone][OH⁻]` (zero-order in `[X₂]`), proceeds at the same rate for `Cl₂`, `Br₂`, and `I₂`, and matches the rate of base-catalyzed α-H/D exchange and α-racemization—demonstrating rate-determining enolate formation (`steps[0]`).
     - **Intermediate competence:** Independently prepared α-monohalo (`RCOCH₂X`) and α,α-dihalo (`RCOCHX₂`) ketones halogenate faster than `RCOCH₃` under the same basic conditions, and isolated trihalomethyl ketones (`RCOCX₃`, such as `PhCOCCl₃`) cleave rapidly in aqueous `OH⁻` without added halogen to give `RCO₂⁻` and `CHX₃`.
   - **Confidence:** `high`

7. **`related` links (`related[1]` qualification and high-value `contrast` links)**
   - **Current state:** `related[1]` links `keto-enol-tautomerization` (`uses`) with no `note` (and `keto-enol-tautomerization` has no reciprocal `step-of` back); no links connect the C–C cleavage half of the mechanism or synthetic ketone cleavage alternatives.
   - **Suggested change:**
     - Add `note: only base-promoted deprotonation to the enolate occurs before X₂ traps it; no enol is formed` to `related[1]` so students do not conflate the enolate pathway here with the enol pathway in `alpha-halogenation` (and verify whether `keto-enol-tautomerization` intentionally omits outgoing `step-of` links across `enols-enolates`).
     - Add `{id: ester-saponification, relation: contrast, note: steps 3–5 follow the same nucleophilic acyl substitution and irreversible carboxylic acid deprotonation, with CX₃⁻ leaving instead of RO⁻}`.
     - Add `{id: baeyer-villiger-oxidation, relation: contrast, note: mCPBA cleaves a methyl ketone RCOCH₃ on the substituted side to give the acetate ester CH₃CO₂R rather than RCO₂H}`.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
