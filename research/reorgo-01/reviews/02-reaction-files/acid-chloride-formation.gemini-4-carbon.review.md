# Gemini (gemini-4-carbon): review of acid-chloride-formation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/acid-chloride-formation.yaml`](../../reactions/v1/acid-chloride-formation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 48 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`steps[0]`, `steps[1]`, `steps[2]`, `steps[3]`**
   - **What it says:** `steps[0]` (`[ligand-exchange]`, no `via`) has the carbonyl oxygen attack sulfur of SOCl₂ with loss of Cl⁻; `steps[1]` (`[proton-transfer]`) says *"Loss of a proton gives the acyl chlorosulfite"* (`via: acyl chlorosulfite (RCO–O–S(O)Cl)`); `steps[2]` (`[nucleophilic-addition]`) says *"Chloride adds to the acyl carbon"* (`via: tetrahedral intermediate`); `steps[3]` (`[tetrahedral-collapse]`) reforms C=O and expels SO₂ and Cl⁻.
   - **What is wrong:** Under the base-free neat SOCl₂ conditions of `examples[0]` (which generate strong acid HCl, pKa ≈ −7, with no pyridine or tertiary amine present), deprotonating first (`steps[1]`) and having the weak nucleophile Cl⁻ attack the neutral acyl chlorosulfite (`steps[2]`) produces an anionic alkoxide tetrahedral intermediate, `RC(O⁻)(Cl)–O–S(O)Cl` (conjugate acid pKa ≈ 6–7), in strong acid, and leaves the proton acceptor in `steps[1]` unspecified. Although some introductory texts (e.g., McMurry) use that unprotonated shorthand, both Clayden (2nd ed., Ch. 10, p. 205) and Grossman (*The Art of Writing Reasonable Organic Reaction Mechanisms*, Ch. 2) — as well as the other acidic acyl-substitution entries in this repository (`fischer-esterification`, `anhydride-acyl-substitution`) — keep the carbonyl protonated during nucleophilic addition so that every tetrahedral species in HCl is neutral or cationic.
   - **Specific correction:**
     - `steps[0]`: Keep `primitives: [ligand-exchange]` and add `via: {kind: intermediate, name: protonated acyl chlorosulfite (RC(=OH⁺)–O–S(O)Cl)}` (paralleling `alcohol-to-chloride-socl2`).
     - `steps[1]`: Change to `primitives: [nucleophilic-addition]`, `text: Chloride adds to the protonated acyl carbon.`, `via: {kind: intermediate, name: neutral tetrahedral intermediate (RC(OH)(Cl)–O–S(O)Cl)}`.
     - `steps[2]`: Change to `primitives: [tetrahedral-collapse]`, `text: A lone pair on the OH oxygen reforms the C=O π bond and expels the chlorosulfite group, which fragments into SO₂ and Cl⁻.`, `via: {kind: intermediate, name: protonated acid chloride (RC(=OH⁺)Cl)}` (or combine collapse and deprotonation by Cl⁻ as `[tetrahedral-collapse, proton-transfer]`, as drawn in Clayden p. 205).
     - `steps[3]`: Change to `primitives: [proton-transfer]`, `text: Chloride removes the proton from the carbonyl oxygen, giving the acid chloride and HCl.`
   - **Confidence:** `high`

2. **`evidence[0]`**
   - **What it says:** `"SO₂ and HCl (or CO, CO₂ and HCl) are given off in amounts that match the equation."`
   - **What is wrong:** Measuring stoichiometric gas evolution confirms the overall balanced equation and product identity, not the addition–elimination mechanism in `steps` (any concerted, SNi, or acylium pathway from `RCO₂H + SOCl₂` would give off 1 equiv each of SO₂ and HCl). Because `syllabus.md` explicitly requires students to distinguish mechanistic evidence from reaction equations/schemes — and because `evidence[1]` pertains only to the `(COCl)₂`/DMF variant — the uncatalyzed SOCl₂ pathway shown in `steps` currently lacks mechanistic evidence.
   - **Specific correction:** Replace `evidence[0]` with mechanistic evidence supporting oxygen activation and nucleophilic acyl substitution — for example: `"One of the carboxylic acid's oxygens is transferred to sulfur to form SO₂, showing that a carboxyl C–O bond is broken through an acyl–O–S intermediate; nucleophilic catalysts such as DMF or pyridine greatly speed up the reaction at 0 °C to room temperature, consistent with acyl-transfer catalysis rather than unimolecular C–OH heterolysis."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain**:

- **Single linear `steps` array vs. two mechanistically distinct protocols and a catalytic cycle:** Grouping stoichiometric `SOCl₂` (`examples[0]`) and `(COCl)₂` with catalytic `DMF` (`examples[1]`) in one `S2-W9` entry makes good pedagogical sense, but a single linear `steps` list can only represent one mechanism. As a result, the `(COCl)₂`/DMF **catalytic cycle** (formation of the Vilsmeier chloroiminium ion `[Me₂N=CHCl]⁺` with extrusion of CO and CO₂, formation of the activated `O`-acyliminium intermediate `[RCO–O–CH=NMe₂]⁺`, and Cl⁻ attack regenerating DMF) is absent from `steps` and compressed into `examples[1].notes`, even though `evidence[1]` cites the chloroiminium intermediate from that omitted pathway.
- **`ligand-exchange` (`steps[0].primitives`) compresses addition–elimination at sulfur:** `vocabulary.yaml` explicitly prescribes `ligand-exchange` for substitution on S, so `steps[0]` conforms to the vocabulary as designed, but pedagogically it collapses nucleophilic addition to `S=O` and collapse with expulsion of `Cl⁻` — a two-step sequence Clayden explicitly draws out to highlight the analogy between `C=O` and `S=O` chemistry.
- **No primitive for heterolytic fragmentation / gas extrusion:** In `steps[3]` (`tetrahedral-collapse`), departure of `–O–S(O)Cl` involves C–O and S–Cl cleavage to extrude `SO₂` and `Cl⁻` (and in `(COCl)₂`/DMF, `–O–C(O)–C(O)Cl` fragments into `CO₂`, `CO`, and `Cl⁻`). Folding this fragmentation into `tetrahedral-collapse` works adequately, though none of the 24 primitives explicitly tags multi-bond heterolytic extrusion.
- **`outcome` lacks `chemoselectivity`:** Because both `regiochemistry` and `stereochemistry` are `"Not applicable"` at the acyl carbon, chemoselectivity issues (e.g., `SOCl₂` also chlorinating alcohols or reacting with amines) have to be placed in `fails_when`.

## Suggestions

1. **`outcome.stereochemistry`**
   - **Current state:** `"Not applicable at the acyl carbon, which is sp² before and after. A stereocenter elsewhere is not touched."`
   - **Suggested change:** Soften the blanket claim to `"Not applicable at the acyl carbon, which is sp² before and after. A stereocenter elsewhere is usually kept, though α-stereocenters on easily enolized acids (since acid chlorides enolize much more readily than acids) or N-acyl α-amino acids (via oxazolones) can racemize on heating; the room-temperature oxalyl chloride protocol minimizes this."` This matches the phrasing in `carbodiimide-amide-coupling` and `weinreb-ketone-synthesis` and explains *why* `examples[1]` matters for chiral substrates.
   - **Confidence:** `high`

2. **`examples[1].notes`**
   - **Current state:** `"DMF reacts with oxalyl chloride to give a chloroiminium ion (the Vilsmeier reagent), which is the species that activates the acid."`
   - **Suggested change:** Add how CO/CO₂ arise and why DMF is catalytic (a classic MIT 5.12/5.13 exam question): `"DMF reacts with oxalyl chloride, releasing CO and CO₂, to give a chloroiminium ion ([Me₂N=CHCl]⁺Cl⁻, the Vilsmeier reagent). Carboxylate oxygen attack gives [RCO–O–CH=NMe₂]⁺, and chloride addition–elimination at the acyl carbon gives the acid chloride and regenerates DMF."`
   - **Confidence:** `high`

3. **`fails_when` (and optional `competes_with`)**
   - **Current state:** `fails_when` lists only functional groups attacked by HCl or the reagent (`alcohols, amines or acid-sensitive protecting groups`), and `competes_with` is omitted.
   - **Suggested change:**
     - Add to `fails_when`: `"The substrate is formic acid: formyl chloride (HCOCl) is unstable above low temperature and decomposes into CO and HCl."`
     - Add `competes_with`: `["Cyclic anhydride formation for 1,4- and 1,5-dicarboxylic acids (such as succinic or phthalic acid), or symmetrical anhydride formation if less than one equivalent of reagent is used."]`
   - **Confidence:** `high`

4. **`safety[0]` and `safety[1]`**
   - **Current state:** `safety[0]` notes water reactivity and CO from oxalyl chloride; `safety[1]` warns that oxalyl chloride and DMF form trace carcinogenic dimethylcarbamoyl chloride.
   - **Suggested change:** Note in `safety[0]` that because stoichiometric toxic/corrosive gases (`SO₂`, `HCl`, `CO`) are evolved, reactions must be vented in a fume hood and never run in a closed vessel; in `safety[1]`, note that `SOCl₂` and DMF (especially on heating) *also* form trace dimethylcarbamoyl chloride, not just oxalyl chloride and DMF.
   - **Confidence:** `high`

5. **`related`**
   - **Current state:** Links to `alcohol-to-chloride-socl2` (`variant`), `acid-chloride-alcoholysis` (`next-step`), `acid-chloride-aminolysis` (`next-step`), and `fischer-esterification` (`contrast`).
   - **Suggested change:**
     - Add `friedel-crafts-acylation` (`next-step`, note: `"makes aryl ketones from the acid chloride"`), since `summary` explicitly highlights that *"esters, amides, anhydrides and ketones are all easy to make"* from acid chlorides, and esters and amides already have `next-step` links.
     - Add `carbodiimide-amide-coupling` (`contrast`, note: `"activates the acid in situ without HCl, when acid-sensitive groups rule out an acid chloride"`).
     - (Cross-file note: `curtius-rearrangement` currently links to `acid-chloride-formation` as `uses`, even though `curtius-rearrangement.steps` starts from `benzoyl chloride`; `previous-step` there — optionally paired with `next-step` here — would match `acid-chloride-alcoholysis` and `acid-chloride-aminolysis`.)
   - **Confidence:** `high`

## Claims I couldn't verify

None.
