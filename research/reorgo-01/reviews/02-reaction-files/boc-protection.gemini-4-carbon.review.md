# Gemini (gemini-4-carbon): review of boc-protection

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/boc-protection.yaml`](../../reactions/v1/boc-protection.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 47 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`summary`, `steps[2]`, `steps[3]`, and `evidence[0]`**
   - **What it says:**
     - `summary`: `"An amine attacks di-tert-butyl dicarbonate (Boc₂O) at one C=O, and the tetrahedral intermediate expels tert-butyl carbonate, which falls apart to CO₂ and tert-butoxide."`
     - `steps[2]`: `primitives: [heterolysis]`, `text: "tert-Butyl carbonate falls apart into CO₂ and tert-butoxide."`
     - `steps[3]`: `primitives: [proton-transfer]`, `text: "tert-Butoxide or the added base removes the N–H proton, giving the neutral carbamate."`
     - `evidence[0]`: `"CO₂ is given off as the reaction runs, from the breakdown of tert-butyl carbonate."`
   - **What is wrong:** Although some introductory texts draw `t-BuOCO₂⁻ → CO₂ + t-BuO⁻` as a shorthand, this sequence has three mechanistic and stoichiometric problems in a rigorous MIT 5.12/5.13 + Grossman presentation:
     1. *Inverted pKa order (~23 pKa units):* After `steps[1]`, the N-protonated carbamate `RNH₂⁺–C(=O)Ot-Bu` (`pKa ≈ -3 to -5`) is a very strong acid — far more acidic than mono-*tert*-butyl carbonic acid `t-BuOCO₂H` (`pKa ≈ 5`) or `Et₃NH⁺`/`RNH₃⁺` (`pKa ≈ 10–11`). It transfers its proton immediately rather than coexisting with free *tert*-butoxide (`t-BuO⁻`, `pKaH ≈ 19`), especially in protic media such as `aqueous dioxane` (`examples[1]`).
     2. *Thermodynamics of decarboxylation:* Unprotonated *tert*-butyl carbonate (`t-BuOCO₂⁻`) does not spontaneously fragment into `CO₂ + t-BuO⁻` at room temperature (`KOt-Bu + CO₂ → t-BuOCO₂K` is strongly exergonic and yields an isolable carbonate salt). Decarboxylation proceeds after protonation from mono-*tert*-butyl carbonic acid (`t-BuOCO₂H → CO₂ + t-BuOH`), directly analogous to carbamic acid decarboxylation (`[proton-transfer, heterolysis]`) in `boc-deprotection.yaml`.
     3. *Unbalanced proton accounting in `steps[3]`:* Writing `"tert-Butoxide or the added base removes the N–H proton"` after `steps[2]` has already generated `t-BuO⁻` leaves `t-BuO⁻` (`pKaH ≈ 19`) unquenched alongside `BH⁺` (`pKaH ≈ 10–11`) whenever `"the added base"` acts, never mentions the actual stoichiometric byproduct *tert*-butanol (`t-BuOH`), and obscures why `Et₃N` is present in `examples[0]` (where `Et₃N` is consumed *before* `steps[0]` to freebase the starting `.HCl` salt).
   - **Corrected text:**
     - `summary`:
       ```yaml
       summary: >
         A primary or secondary amine attacks di-tert-butyl dicarbonate (Boc₂O) at
         one C=O, and the tetrahedral intermediate expels tert-butyl carbonate.
         Proton transfer gives the neutral carbamate and mono-tert-butyl carbonic
         acid, which irreversibly loses CO₂ to give tert-butanol. The nitrogen lone
         pair is now shared with the C=O, so the nitrogen is no longer basic or
         nucleophilic. The Boc group survives base, nucleophiles and hydrogenation,
         and comes off with acid.
       ```
     - `steps[2]` and `steps[3]`:
       ```yaml
         - primitives: [proton-transfer]
           text: tert-Butyl carbonate (or an added base, which then protonates tert-butyl carbonate) removes the N–H proton, giving the neutral carbamate and mono-tert-butyl carbonic acid.
           via: {kind: intermediate, name: mono-tert-butyl carbonic acid (t-BuOCO₂H)}
         - primitives: [proton-transfer, heterolysis]
           text: Mono-tert-butyl carbonic acid breaks down irreversibly into CO₂ and tert-butanol.
       ```
     - `evidence[0]`:
       ```yaml
         - CO₂ gas evolves and stoichiometric tert-butanol forms as the reaction runs, from decarboxylation of mono-tert-butyl carbonic acid.
       ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain** in two specific places:

1. **No `chemoselectivity` field in `outcome`:** `outcome` allows only `regiochemistry` and `stereochemistry` (`additionalProperties: false`). Because `Boc₂O` is symmetrical, there is no regioselectivity question at the reagent, whereas N-selective protection of an amino alcohol (`examples[1]`) is textbook chemoselectivity — forcing `outcome.regiochemistry` to begin `"Chemoselective for nitrogen."`
2. **No `sp²`-collapse / decarboxylation primitive in `vocabulary.yaml`:** `tetrahedral-collapse` is restricted to `sp³` tetrahedral intermediates (`sp³ → sp²`), `heterolysis` describes single-bond cleavage without π-bond formation, and `ene` covers only six-membered cyclic β-keto/malonic acid decarboxylations. Fragmentation of trigonal-planar `t-BuOCO₂H` (or `t-BuOCO₂⁻`, as well as `RNHCO₂H` in `boc-deprotection`) into linear `O=C=O` (`sp² → sp` π-bond formation coupled with C–O cleavage) has to fall back on `heterolysis` / `[proton-transfer, heterolysis]`.
3. **Pre-equilibrium freebasing vs linear `steps`:** `steps` cleanly models a neutral amine (`examples[1]`), while ammonium salt substrates (`examples[0]`, `L-Phe-OMe·HCl` + `Et₃N`) require an initial acid–base step before `steps[0]`; this is minor and easily handled in `examples[0].notes`. Decoupling `area: amines` from `weeks.taught: S2-W10` works well alongside `boc-deprotection` and `tbs-protection`.

## Suggestions

1. **`examples[0].notes`**
   - **Current state:** Absent (`substrate: L-phenylalanine methyl ester hydrochloride ((S))`, `reagents: [Boc₂O, Et₃N]`).
   - **Suggested change:** Add `notes: Et₃N deprotonates the starting hydrochloride salt in situ to liberate the nucleophilic free amine; amino acid esters are stored as salts so they do not self-condense.` Otherwise a student reading `steps[0]` (`"The amine nitrogen adds to one C=O of Boc₂O"`) may wonder how `-NH₃⁺` attacks `Boc₂O` or why `examples[0]` uses `Et₃N` while `examples[1]` needs no base.
   - **Confidence:** `high`

2. **`fails_when`**
   - **Current state:** Lists only `- The amine is very weakly nucleophilic, such as an electron-poor aniline; DMAP or heating may be needed.`
   - **Suggested change:** Add `- Tertiary amines have no N–H proton to lose and cannot form neutral Boc carbamates (which is why Et₃N can be used as a spectator base).` Optionally also note that with DMAP and excess `Boc₂O`, primary amines can be acylated twice on nitrogen to give di-Boc imides (`RN(Boc)₂`).
   - **Confidence:** `high`

3. **`safety`**
   - **Current state:** Absent.
   - **Suggested change:** Add teaching-relevant laboratory hazards for `Boc₂O`:
     ```yaml
     safety:
       - Boc₂O is acutely toxic by inhalation and causes skin and eye irritation and skin sensitization; handle it in a fume hood.
       - Stoichiometric CO₂ gas is evolved during the reaction (and upon acid- or DMAP-catalyzed decomposition of excess Boc₂O), so reaction vessels must be vented rather than sealed.
     ```
   - **Confidence:** `high`

4. **`evidence`**
   - **Current state:** Only mentions `CO₂` gas evolution.
   - **Suggested change:** Add stereochemical retention at chiral amines such as `(S)` α-amino acid esters (confirming reaction occurs solely at nitrogen without C–N cleavage or α-deprotonation) and the strong nucleophilicity dependence (`1°/2° amine >> alcohol` in the absence of DMAP) supporting nucleophilic acyl substitution at `C=O`.
   - **Confidence:** `high`

5. **`related`**
   - **Current state:** Links out to `boc-deprotection` (`reverse`), `acid-chloride-aminolysis` (`variant`, non-reciprocal), and `tbs-protection` (`contrast`). Does not reciprocate the incoming `contrast` link from `carbodiimide-amide-coupling` (`note: protects the amino acid's nitrogen`).
   - **Suggested change:** Add an outgoing link to `carbodiimide-amide-coupling` (`contrast` to reciprocate its incoming link, or `next-step` for Boc-protected amino acids entering peptide coupling), consider linking `anhydride-acyl-substitution` (`variant`, since `Boc₂O` is a dicarbonate anhydride), and add a reciprocal link back to `boc-protection` in `reactions/acid-chloride-aminolysis.yaml`.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
