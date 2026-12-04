# Gemini (gemini-4-carbon): review of baeyer-villiger-oxidation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/baeyer-villiger-oxidation.yaml`](../../reactions/v1/baeyer-villiger-oxidation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 32 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[0]` and `steps[1]`**
   - **What it says:**
     - `steps[0]`: `primitives: [proton-transfer, nucleophilic-addition]`, `text: "The carbonyl oxygen is activated by the peracid's proton (or an acid catalyst), and the peracid's OH oxygen adds to the carbonyl carbon."`
     - `steps[1]`: `primitives: [proton-transfer]`, `text: "Proton transfers give the neutral tetrahedral adduct."`, `via: {kind: intermediate, name: Criegee intermediate}`
   - **What is wrong:** The proton count and elementary-step breakdown are internally inconsistent because two different pathways (uncatalyzed vs. acid-catalyzed addition) have been merged into one hybrid sequence:
     1. A single peracid molecule (`R'CO₃H`) has only one acidic proton. If the carbonyl oxygen takes *that* peracid's proton in `steps[0]`, the peracid's terminal oxygen is no longer an `OH` oxygen, and its addition to the carbonyl carbon directly produces the neutral Criegee intermediate `R₂C(OH)–O–O–C(=O)R'` — leaving no proton to transfer in `steps[1]`.
     2. Under acid catalysis (by an added acid or by the carboxylic acid `R'CO₂H` present with/formed from `mCPBA`), protonation of the carbonyl oxygen (`[proton-transfer]`) and addition of neutral `R'CO₃H` via its `OH` oxygen (`[nucleophilic-addition]`) are two sequential elementary steps (matching how initial protonation is written as its own `[proton-transfer]` step in `pinacol-rearrangement` and `beckmann-rearrangement`), followed by a *single* deprotonation (`[proton-transfer]`), not plural `"Proton transfers"`.
     3. Conversely, if neutral `R'CO₃H` adds to unprotonated `C=O` first (`[nucleophilic-addition]` only, forming `R₂C(O⁻)(O⁺H–O–C(=O)R')`), `steps[0]` has no `proton-transfer` primitive, and `vocabulary.yaml` specifies that a two-step proton shuttle (`"Proton transfers"`) is written as two separate `[proton-transfer]` steps rather than one.
   - **Corrected text:** Write out the standard acid-catalyzed pathway (catalyzed by the carboxylic acid present in/generated from the peracid or an added acid catalyst) as discrete elementary steps:
     ```yaml
     - primitives: [proton-transfer]
       text: >
         An acid (such as the carboxylic acid present with or formed from the
         peracid, or an added acid catalyst) protonates the carbonyl oxygen.
     - primitives: [nucleophilic-addition]
       text: The peracid's OH oxygen adds to the activated carbonyl carbon.
     - primitives: [proton-transfer]
       text: Loss of a proton from the peroxy oxygen gives the neutral tetrahedral adduct.
       via: {kind: intermediate, name: Criegee intermediate}
     ```
     (Followed by the existing `1-2-shift` and final `proton-transfer` steps.)
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `baeyer-villiger-oxidation` with **minor strain** across four places:

1. **`primitives` for the Criegee rearrangement (`steps[2]`):** The key rearrangement step simultaneously involves `C=O` π-bond reformation from a `-C(OH)-` tetrahedral adduct (like `tetrahedral-collapse`), migration of a carbon group with its bonding pair to an adjacent oxygen (`1-2-shift`), and heterolytic departure of carboxylate from that oxygen. Tagging `steps[2]` with `[1-2-shift]` alone matches `beckmann-rearrangement` and captures the migration, but misses the `tetrahedral-collapse` push because `tetrahedral-collapse` is defined as expelling a leaving group directly from the tetrahedral carbon.
2. **Linear elementary `steps` vs. proton-shuttle catalysis in aprotic media:** In `CH₂Cl₂` (`examples[0]` and `examples[1]`), commercial `mCPBA` (which contains *m*-chlorobenzoic acid and generates more as the reaction proceeds) forms and cleaves the Criegee intermediate via hydrogen-bonded carboxylic-acid proton-shuttle complexes rather than free `R₂C=OH⁺` (`pKaH ≈ -7`) or unstabilized `R₂C(O⁻)(O⁺H–OOR')` zwitterions, whereas aqueous/strong-acid conditions go stepwise. Having to pick one linear sequence of strict single-event `proton-transfer` primitives is directly what pushed the current `steps[0]`–`steps[1]` text into a muddled hybrid.
3. **`outcome` lacks `chemoselectivity`:** Chemoselectivity of peracids (alkene epoxidation and sulfide/amine oxidation usually outrunning ketone Baeyer–Villiger; aldehydes reacting faster than unstrained ketones) is central in MIT 5.12/5.13, so without `outcome.chemoselectivity` it has to be split across `competes_with`, `fails_when`, `related`, and `outcome.regiochemistry`.
4. **Single `via` per step:** `steps[2]` both traverses a named stereoelectronically controlled transition state (`concerted migration transition state`) and produces an intermediate (`protonated ester` / oxocarbenium ion) consumed in `steps[3]`, but `via` can record only one of the two.

## Suggestions

1. **`outcome.regiochemistry`**
   - **Current state:** `"Hydrogen migrates readily, so aldehydes give carboxylic acids."`
   - **Suggested change:** Qualify to `"Hydrogen usually migrates readily, so most aldehydes give carboxylic acids (though electron-rich aryl and tertiary alkyl groups can migrate instead to give formates)."` Oxidation of electron-rich benzaldehydes (e.g., *p*-anisaldehyde or salicylaldehyde) with `mCPBA` to aryl formates — and after hydrolysis, phenols — is a classic synthetic exception taught in Clayden (2nd ed., Ch. 36) and MIT 5.13, and pivalaldehyde likewise gives *tert*-butyl formate predominantly.
   - **Confidence:** `high`

2. **`outcome.stereochemistry`**
   - **Current state:** `"The migrating group keeps its configuration."`
   - **Suggested change:** Expand slightly (parallel to `pinacol-rearrangement`) to connect stereospecificity and conformational control: `"The migrating group keeps its configuration (stereospecific retention). In the Criegee intermediate, the migrating C–C bond must align antiperiplanar to the breaking O–O bond, which can control regioselectivity in rigid bicyclic ketones."`
   - **Confidence:** `high`

3. **`related`**
   - **Current state:** Four `contrast` links (`epoxidation`, `sulfide-oxidation`, `pinacol-rearrangement`, `beckmann-rearrangement`), with no synthetic `next-step` links.
   - **Suggested change:** Add `ester-saponification` (and optionally `lialh4-ester-reduction`) with `relation: next-step` (e.g., `note: hydrolyzing the ester or lactone to liberate the alcohol with retained configuration`). The two-step Baeyer–Villiger + ester hydrolysis sequence (`R*–C(=O)CH₃ → R*–OAc → R*–OH`, directly continuing `examples[1]`) is the signature synthetic use of this reaction.
   - **Confidence:** `high`

4. **`safety`**
   - **Current state:** `["mCPBA is a peroxide; the pure solid is shock-sensitive."]`
   - **Suggested change:** Note both why commercial reagent is wet and the required reductive quench on workup: `"mCPBA is a peroxide (commercial reagent is ~70–77% solid stabilized with water and m-chlorobenzoic acid because pure dry mCPBA is shock- and heat-sensitive); quench excess peracid with aqueous Na₂SO₃ or Na₂S₂O₃ before concentrating."`
   - **Confidence:** `high`

## Claims I couldn't verify

None.
