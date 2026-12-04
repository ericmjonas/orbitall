# Gemini (gemini-4-carbon): review of anhydride-acyl-substitution

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/anhydride-acyl-substitution.yaml`](../../reactions/v1/anhydride-acyl-substitution.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 32 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[2]` (`primitives` and `text`)**
   - **What it says:** `primitives: [proton-transfer]` and `text: Proton transfers move the proton from the added oxygen.`
   - **What is wrong:** Two issues: (a) Shifting a proton in solution from the newly attached oxonium oxygen (`–O⁺(H)R`) to the leaving acyloxy group requires **two** elementary acid–base steps (deprotonation of the added oxygen and protonation of the leaving acyloxy oxygen), as the plural `"Proton transfers"` in `text` already acknowledges; `vocabulary.yaml` explicitly states that multistep proton shuttles are written with repeated primitives (`[proton-transfer, proton-transfer]`, as in tautomerization). (b) `text` omits *where* the proton moves. Simply deprotonating the added oxygen gives a neutral tetrahedral intermediate that cannot expel neutral acetic acid in a single `tetrahedral-collapse` step (`steps[3]`) while conserving protons and charge.
   - **Corrected text:**
     ```yaml
     - primitives: [proton-transfer, proton-transfer]
       text: Proton transfers remove the proton from the added oxygen and protonate the leaving acyloxy group.
     ```
   - **Confidence:** `high`

2. **`steps[0..4]` and `summary` (scope and generality mismatch)**
   - **What it says:** `summary` says `"An alcohol or amine adds to one C=O of an anhydride, and the tetrahedral intermediate expels a carboxylate"`, whereas `steps` gives only a 5-step acid-catalyzed sequence hardcoded to `examples[0]` (`"The acid catalyst protonates a C=O oxygen..."`, `"The phenol oxygen adds to that acyl carbon."`, `"The C=O reforms and acetic acid leaves."`, `"Loss of a proton gives the neutral ester."`).
   - **What is wrong:** Hardcoding `"phenol"`, `"acetic acid"`, and `"ester"` makes `steps` specific to aspirin synthesis rather than acyl substitution of anhydrides generally, and omitting any scope cue creates two student-misleading contradictions on the compiled page: (a) `summary` says a carboxylate leaves while `steps[3]` says neutral acetic acid leaves; (b) a student applying `steps[0]` to `examples[1]` (`aniline` + `acetic anhydride` + `sodium acetate` in `H₂O`, `shows: acylation of an amine, with no catalyst`) will draw C=O protonation of the anhydride in buffered/weakly basic medium — a classic exam error, since amines attack the unprotonated anhydride directly and expel a carboxylate (`RCO₂⁻`).
   - **Corrected text:** Keep `steps` for the acid-catalyzed alcohol/phenol pathway (since `reaction.schema.yaml` allows one linear `steps` array) using general terms and explicit scoping, and align `summary`:
     - In `summary`, change `"expels a carboxylate"` to `"expels a carboxylate (or a carboxylic acid under acid catalysis)"`.
     - Generalize `steps`:
       ```yaml
       steps:
         - primitives: [proton-transfer]
           text: In acid-catalyzed alcoholysis, the acid protonates a C=O oxygen of the anhydride, making it more electrophilic (nucleophilic amines add directly without this step).
         - primitives: [nucleophilic-addition]
           text: The alcohol or phenol oxygen adds to that acyl carbon.
           via: {kind: intermediate, name: tetrahedral intermediate}
         - primitives: [proton-transfer, proton-transfer]
           text: Proton transfers remove the proton from the added oxygen and protonate the leaving acyloxy group.
         - primitives: [tetrahedral-collapse]
           text: The C=O reforms and a carboxylic acid leaves.
         - primitives: [proton-transfer]
           text: Loss of a proton gives the neutral ester and regenerates the acid catalyst.
       ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain** in two places:
1. **Single linear `steps` array vs. three distinct mechanistic regimes:** Unlike acid chlorides (split into `acid-chloride-alcoholysis` and `acid-chloride-aminolysis`), `anhydride-acyl-substitution` covers uncatalyzed aminolysis (3 steps, expelling `RCO₂⁻`), acid-catalyzed alcoholysis/phenolysis (5 steps, expelling `RCO₂H`), and DMAP-catalyzed alcoholysis (two sequential addition–elimination cycles via an *N*-acylpyridinium intermediate, highlighted in `summary` and `evidence[0]`). A single linear `steps` list forces one pathway to stand in for all three.
2. **No `chemoselectivity` field in `outcome`:** Because `outcome` only allows `regiochemistry` and `stereochemistry` (`additionalProperties: false`), the reaction's key synthetic selectivity (`NH₂` acylated over `OH`; `OH` over `CO₂H` in `examples[0]`) has to be packed into `outcome.regiochemistry` alongside true regiochemistry at unsymmetrical anhydrides.

All elementary steps across all three pathways map cleanly onto existing `vocabulary.yaml` primitives (`proton-transfer`, `nucleophilic-addition`, `tetrahedral-collapse`).

## Suggestions

1. **`summary` (stoichiometric base with DMAP catalysis; cyclic vs. acyclic anhydrides)**
   - **Current state:** `"they acylate amines readily and alcohols with an acid or DMAP catalyst, and they are easier to handle. Only one of the two acyl groups is transferred."`
   - **Suggested change:** Clarify that DMAP catalysis normally uses a stoichiometric amine base (`Et₃N` or `pyridine`) to scavenge the carboxylic acid byproduct so catalytic DMAP (p*K*ₐH ≈ 9.2) is not protonated and deactivated, and qualify `"In an acyclic anhydride, only one of the two acyl groups is transferred"` (cyclic anhydrides such as succinic or phthalic anhydride transfer one acyl carbon while keeping the carboxylate tethered in the ring-opened product).
   - **Confidence:** `high`

2. **`examples[0]` (aqueous quench / workup)**
   - **Current state:** `reagents: [acetic anhydride, H₃PO₄ or H₂SO₄ (catalytic)]`, `solvent: none (excess acetic anhydride)`, `temperature: about 80 °C`, no `notes` or workup.
   - **Suggested change:** Add `"then H₂O"` to `reagents` or add `notes` explaining that water is added at the end to hydrolyze excess acetic anhydride (and any transient mixed anhydride formed at `–CO₂H`) and crystallize the aspirin.
   - **Confidence:** `high`

3. **`examples[1]` (`temperature` and role of `sodium acetate` vs. `shows`)**
   - **Current state:** `shows: acylation of an amine, with no catalyst`, `reagents: [acetic anhydride, sodium acetate]`, `solvent: H₂O`, no `temperature`, and `notes` does not mention `sodium acetate`.
   - **Suggested change:** Add `temperature: room temperature` and note in `notes` that `sodium acetate` serves as a buffer/base to neutralize the acetic acid byproduct and keep aniline (p*K*ₐH 4.6) unprotonated (or, in the classic Lumière–Barbier procedure, to liberate free aniline from aqueous anilinium chloride) — preventing students from mistaking `sodium acetate` for a catalyst directly under `shows: acylation of an amine, with no catalyst`.
   - **Confidence:** `high`

4. **`fails_when` (amine protonation and tertiary alcohol dehydration)**
   - **Current state:** Only lists `The alcohol is hindered and no catalyst is used.`
   - **Suggested change:** Add two common MIT 5.12/5.13 failure modes: (a) `"Aminolysis is run in strong acid, which protonates the amine to an unreactive ammonium ion."` and (b) `"A tertiary alcohol is heated with a strong mineral acid catalyst, where E1 dehydration competes (Et₃N or pyridine with catalytic DMAP avoids this)."`
   - **Confidence:** `high`

5. **`safety` (missing optional field)**
   - **Current state:** Omitted.
   - **Suggested change:** Add `safety` noting that volatile anhydrides such as acetic anhydride are corrosive lachrymators (use in a fume hood), and that hydrolyzing excess acetic anhydride with water — especially when warm or acid-catalyzed as in `examples[0]` — can be strongly exothermic after a brief induction period.
   - **Confidence:** `high`

6. **`evidence` (acyl–oxygen bond cleavage)**
   - **Current state:** Covers DMAP/*N*-acylpyridinium observation and reactivity-ladder rates vs. leaving-group basicity.
   - **Suggested change:** Consider adding one line on acyl–oxygen cleavage evidence: enantiopure secondary alcohols react with complete retention of configuration (and `¹⁸O`-labeled alcohols `R¹⁸OH` place `¹⁸O` exclusively in the ester's alkoxy oxygen), confirming nucleophilic attack at the acyl carbon rather than `C–O` substitution at the alcohol carbon.
   - **Confidence:** `high`

7. **`related` (missing high-value links and missing reciprocals)**
   - **Current state:** Links to `acid-chloride-alcoholysis` (`variant`), `acid-chloride-aminolysis` (`variant`), `amide-hydrolysis` (`contrast`), and `friedel-crafts-acylation` (`contrast`). Neither `acid-chloride-aminolysis` nor `friedel-crafts-acylation` links back.
   - **Suggested change:**
     - Add `boc-protection` (`relation: variant`, `note: di-tert-butyl dicarbonate (Boc₂O) acylates amines as a dicarbonic anhydride, losing CO₂ and t-BuOH`).
     - Add `fischer-esterification` (`relation: contrast`, `note: reversible acid-catalyzed esterification of carboxylic acids, which fails for phenols such as salicylic acid`).
     - Add `eas-ortho-para-activator` (`relation: next-step`, `note: acetanilide from aniline acetylation directs ortho/para in EAS without over-activation`).
     - Add reciprocal links back to `anhydride-acyl-substitution` in `acid-chloride-aminolysis` (`variant`) and `friedel-crafts-acylation` (`contrast`).
   - **Confidence:** `high`

## Claims I couldn't verify

None.
