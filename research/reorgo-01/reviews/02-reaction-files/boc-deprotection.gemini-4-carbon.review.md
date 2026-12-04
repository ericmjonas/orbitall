# Gemini (gemini-4-carbon): review of boc-deprotection

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/boc-deprotection.yaml`](../../reactions/v1/boc-deprotection.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 1 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[3].primitives` and `steps[3].via`**
   - **What it says:** `primitives: [proton-transfer, heterolysis]`, `text: "The carbamic acid loses CO₂, giving the free amine, which TFA protonates at once."`, and `via: {kind: intermediate, name: carbamic acid (R–NH–CO₂H)}`.
   - **What is wrong:** Three mismatches occur in this step:
     1. *Missing/misordered `primitives`:* The final event in `text` is protonation of the free amine by TFA (`R–NH₂ + CF₃CO₂H -> R–NH₃⁺ CF₃CO₂⁻`), which is a `proton-transfer` *after* C–N cleavage, yet `primitives` ends with `heterolysis`. (Conversely, if `[proton-transfer, heterolysis]` was meant to pair amine protonation with decarboxylation in reverse order, neutral `R–NH–CO₂H` cannot undergo bare `C–N` heterolysis in TFA without prior protonation on nitrogen, as `R–NH⁻` cannot depart.)
     2. *Underspecified decarboxylation arrow-pushing:* Per `vocabulary.yaml` (where intermolecular proton shuttling is written out as individual elementary events), in TFA the carbamic acid nitrogen is protonated (`proton-transfer`) to `R–NH₂⁺–CO₂H`, and trifluoroacetate removes the `O–H` proton as the `C–N` bond breaks (`concerted-elimination`; or `proton-transfer` to the zwitterion `R–NH₂⁺–CO₂⁻` followed by `C–N` `heterolysis`) to release `CO₂` and `R–NH₂`.
     3. *Misplaced `via`:* `carbamic acid (R–NH–CO₂H)` was already formed in `steps[1]` and is the *reactant* consumed in `steps[3]`, not an intermediate formed in or traversed during `steps[3]`.
   - **Corrected text:** Split into explicit steps with matching `primitives` and `via`:
     ```yaml
     - primitives: [proton-transfer]
       text: TFA protonates the nitrogen of the carbamic acid.
       via: {kind: intermediate, name: N-protonated carbamic acid (R–NH₂⁺–CO₂H)}
     - primitives: [concerted-elimination]
       text: >
         Trifluoroacetate removes the O–H proton as the C–N bond breaks,
         releasing CO₂ and the free amine.
       via: {kind: intermediate, name: free amine (R–NH₂)}
     - primitives: [proton-transfer]
       text: TFA protonates the free amine at once to give the ammonium trifluoroacetate salt.
     ```
     *(Alternatively, if modeled via the zwitterion `R–NH₂⁺–CO₂⁻`, use two `proton-transfer` events to form the zwitterion followed by `[heterolysis]` to `CO₂` and `R–NH₂`, and then a final `[proton-transfer]` step.)*
   - **Confidence:** high

2. **`steps[2].primitives` and `steps[2].text`**
   - **What it says:** `primitives: [proton-transfer]` and `text: "The tert-butyl cation loses a proton to give isobutylene, or is captured by trifluoroacetate or by an added scavenger."`
   - **What is wrong:** `primitives` lists only `[proton-transfer]` (the E1 β-deprotonation giving isobutylene), whereas `text` folds in reversible attack by trifluoroacetate (`cation-capture`) and trapping by scavengers (hydride transfer or electrophilic aromatic substitution), which are different elementary primitives. In addition, the base that removes the proton (`trifluoroacetate`, regenerating `TFA`) is left unnamed. Scavenger trapping is already covered in `competes_with[0]`.
   - **Corrected text:**
     ```yaml
     - primitives: [proton-transfer]
       text: >
         Trifluoroacetate removes a β-proton from the tert-butyl cation to give
         isobutylene and regenerate TFA.
     ```
   - **Confidence:** high

3. **`competes_with[0]`**
   - **What it says:** `"Alkylation of electron-rich groups, such as indoles and thioethers, by the tert-butyl cation, unless a scavenger such as triethylsilane or anisole is added."`
   - **What is wrong:** Pairing `indoles` with `triethylsilane` (`Et₃SiH`) under `TFA` conditions is a classic reagent–substrate incompatibility: `TFA + Et₃SiH` at room temperature reduces indoles to indolines via ionic hydrogenation (C3 protonation of the indole followed by hydride delivery from `Et₃SiH` to C2). Sterically hindered `triisopropylsilane (i-Pr₃SiH)` or `anisole` (or `water` / `thioanisole`) scavenges `t-Bu⁺` without reducing indoles.
   - **Corrected text:** `"Alkylation of electron-rich groups, such as indoles, phenols and thioethers, by the tert-butyl cation, unless a scavenger such as triisopropylsilane (i-Pr₃SiH) or anisole is added (triethylsilane also scavenges t-Bu⁺, though TFA/Et₃SiH reduces indoles to indolines)."`
   - **Confidence:** high

4. **`related[2]`**
   - **What it says:** `{id: sn1, relation: variant, note: the same ionization to a tertiary cation}`.
   - **What is wrong:** In `vocabulary.yaml`, `variant` means `"The same reaction with a different substrate class or reagent."` Boc deprotection is not an SN1 reaction (nor does `sn1` link back): its net transformation is carbamate deprotection + decarboxylation, and in the primary pathway (`steps[2]`, `evidence[0]`) the *tert*-butyl cation loses a β-proton to form isobutylene (an E1 elimination, analogous to `e1-alcohol-dehydration`) rather than undergoing nucleophilic substitution. The shared unimolecular heterolysis to a tertiary carbocation makes this a `contrast`, not a `variant`.
   - **Corrected text:**
     ```yaml
     - id: sn1
       relation: contrast
       note: shares unimolecular heterolysis to a tertiary carbocation, though here the cation mainly loses a proton to give isobutylene
     ```
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction with **minor strain**:
- **Fragmentation into two parallel intermediates (`steps` linearity and single `via`):** In `steps[1]`, heterolysis of the `O–C(CH₃)₃` bond splits one molecule into *two* reactive intermediates (`tert-butyl cation` and `carbamic acid`) that react independently along parallel branches. Because `via` accepts only a single `{kind, name}` object rather than a list and `steps` is strictly linear, `steps[1]` only tagged `tert-butyl cation` (which led the author to misplace `via: carbamic acid` onto `steps[3]`), and `steps` must serialize the `t-Bu⁺` fate before jumping back to the carbamic acid formed in `steps[1]`.
- **Alternative fates of an intermediate (`steps[2].primitives`):** The *tert*-butyl cation can undergo E1 deprotonation (`proton-transfer`), reversible ion recombination with trifluoroacetate (`cation-capture`), or trapping by scavengers, which cannot all be represented cleanly in one step's `primitives`.
- **No `chemoselectivity` field in `outcome`:** `outcome` requires `regiochemistry` and `stereochemistry` only, leaving no structured home in `outcome` for Boc deprotection's signature synthetic feature—orthogonal chemoselectivity over methyl/ethyl/benzyl esters (`examples[0].shows`), ordinary amides, and Cbz/Fmoc groups.
- **`reverse` conflating synthetic vs. mechanistic reversal:** `vocabulary.yaml` defines `reverse` simply as `"The reverse reaction"`, using the same relation for net protection/deprotection pairs (`boc-protection` ↔ `boc-deprotection`, which use completely different reagents and mechanisms) as for true microscopic reverses (`fischer-esterification` ↔ `acid-catalyzed-ester-hydrolysis`).

## Suggestions

1. **`outcome.regiochemistry`**
   - **Current state:** `"Not applicable."`
   - **Suggested change:** Append a brief explanation per `reaction.schema.yaml` guidance (`"Not applicable."` + short reason), highlighting the alkyl–oxygen vs. acyl–oxygen distinction: `"Not applicable — the alkyl–oxygen (O–C(CH₃)₃) bond cleaves exclusively rather than the acyl–oxygen or acyl–nitrogen bond because heterolysis gives a stabilized tert-butyl cation."`
   - **Confidence:** high

2. **`examples[0].notes` (and/or `summary`)**
   - **Current state:** `reagents: [CF₃CO₂H (TFA)]` and `notes: "HCl in 1,4-dioxane does the same and gives the hydrochloride salt."` Neither `summary` nor `notes` states that acid must be used in at least stoichiometric (typically large excess) quantity, or how to obtain the neutral amine when needed.
   - **Suggested change:** Note that at least 1 equiv (in practice a large excess, such as 1:4 to 1:1 TFA:CH₂Cl₂) of acid is required because the much more basic amine product consumes 1 equiv of acid to form the ammonium salt, and that a separate basic aqueous workup (e.g., `sat. aq. NaHCO₃`) is used afterward when the neutral free amine is desired instead of the salt.
   - **Confidence:** high

3. **`steps[0].via` and `steps[1].via`**
   - **Current state:** `steps[0]` omits `via`, and `steps[1].via` names only `tert-butyl cation`.
   - **Suggested change:** Add `via: {kind: intermediate, name: O-protonated carbamate}` to `steps[0]`, and update `steps[1].via` to `{kind: intermediate, name: tert-butyl cation and carbamic acid}` so both intermediates generated in the fragmentation step are explicitly named before their parallel downstream steps.
   - **Confidence:** high

4. **`related` (missing reciprocal and pedagogical links; `related[1].note` clarity)**
   - **Current state:** `tbs-deprotection` (`S2-W10`) already links to `boc-deprotection` as `contrast` (`removes an amine protecting group with acid`), with no reciprocal link here. Also, `related[1]` (`acid-catalyzed-ester-hydrolysis`, `contrast`) has `note: "tert-butyl esters are cleaved the same way, through the tert-butyl cation"`, which obscures *why* the relation is `contrast`.
   - **Suggested change:**
     - Add the reciprocal `contrast` link to `tbs-deprotection` (`note: removes an alcohol silyl protecting group orthogonally with fluoride`).
     - Add `contrast` links to `amide-hydrolysis` (`ordinary amides cleave at the acyl–N bond only under harsh heating in aqueous acid, whereas Boc carbamates cleave rapidly at rt in anhydrous TFA via alkyl–O heterolysis`) and/or `e1-alcohol-dehydration` (`same acid-promoted heterolysis to a tertiary carbocation followed by β-deprotonation to an alkene`).
     - Clarify `related[1].note` to: `"ordinary esters (such as methyl esters) cleave at the acyl–oxygen bond with water and survive anhydrous TFA, whereas tert-butyl esters cleave through the tert-butyl cation like Boc"`.
   - **Confidence:** high

5. **`safety[0]`**
   - **Current state:** `"TFA is very corrosive. The reaction gives off gas, so don't seal the flask."`
   - **Suggested change:** Mention that TFA is also volatile (bp 72 °C) with corrosive, toxic vapors and should always be handled in a fume hood (`"TFA is volatile and very corrosive (handle in a fume hood). The reaction gives off gas (CO₂ and flammable isobutylene), so don't seal the flask."`).
   - **Confidence:** medium

## Claims I couldn't verify

None.
