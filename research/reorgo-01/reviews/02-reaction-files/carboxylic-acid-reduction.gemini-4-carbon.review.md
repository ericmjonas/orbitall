# Gemini (gemini-4-carbon): review of carboxylic-acid-reduction

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/carboxylic-acid-reduction.yaml`](../../reactions/v1/carboxylic-acid-reduction.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 14 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[0]` (`primitives`, `text`, and `via`)**
   - **What it says:** `primitives: [proton-transfer]`, `text: Hydride from LiAlH₄ removes the acidic O–H proton, giving H₂ and an aluminum carboxylate.` (with no `via`), followed in `steps[1].text` by `Hydride adds to the carboxylate carbon, whose oxygen is bound to aluminum.`
   - **What is wrong:** Deprotonating $\text{RCO}_2\text{H}$ with a hydride from $\text{AlH}_4^-$ breaks the $\text{O–H}$ and $\text{Al–H}$ bonds to give $\text{H}_2$, neutral trivalent $\text{AlH}_3$, and $\text{RCO}_2^-$; `proton-transfer` alone does not form the covalent $\text{O–Al}$ bond assumed in `steps[0].text` ("aluminum carboxylate") and `steps[1].text` ("whose oxygen is bound to aluminum"). Under `vocabulary.yaml`, donation of the carboxylate oxygen lone pair into the empty $p$ orbital of $\text{AlH}_3$ to form the acyloxyaluminate $[\text{RCO}_2\text{AlH}_3]^-$ is `nucleophilic-addition` ("adds ... to an empty orbital on B, Al, Si or P"). In addition, `steps[0]` omits `via` for the intermediate it produces, unlike `steps[1]`–`steps[3]` (and `grignard-carboxylation` step 1).
   - **Corrected text:**
     ```yaml
     - primitives: [proton-transfer, nucleophilic-addition]
       text: Hydride from LiAlH₄ removes the acidic O–H proton to give H₂, AlH₃, and a carboxylate, whose oxygen coordinates to aluminum.
       via: {kind: intermediate, name: aluminum carboxylate}
     ```
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit with **minor strain** in four places:
1. **Single linear `steps` array for two mechanistically distinct reagents:** This entry combines $\text{LiAlH}_4$ (`examples[0]`) and $\text{BH}_3\cdot\text{THF}$ (`examples[1]`), even though `summary` explicitly notes that borane operates by a different mechanism (forming a neutral, anhydride-like acyloxyborane $\text{RCO}_2\text{BH}_2$ via Lewis-acid activation rather than reducing an aluminate-bound carboxylate, ending in a trialkyl borate $(\text{RCH}_2\text{O})_3\text{B}$ hydrolyzed by neutral water). Because `steps` allows only one linear pathway per reaction, the $\text{BH}_3\cdot\text{THF}$ mechanism cannot be represented in `steps` and has to be summarized in `examples[1].notes`.
2. **No `chemoselectivity` subfield in `outcome`:** `outcome` requires `regiochemistry` and `stereochemistry` (both trivial/non-applicable at the carboxyl carbon here), while lacking `chemoselectivity`—the central teaching point of `S2-W10` carboxylic acid reductions ($\text{LiAlH}_4$ unselective vs $\text{BH}_3\cdot\text{THF}$ selective for acids over esters vs $\text{NaBH}_4$ unreactive), which is instead dispersed across `summary`, `examples[1]`, `competes_with`, and `fails_when`.
3. **Hydride-as-base deprotonation in `primitives`:** Deprotonation of $\text{RCO}_2\text{H}$ by an $\text{Al–H}$ $\sigma$ bond (hydride + proton $\to \text{H}_2$) has to use `proton-transfer` ("A proton moves from one atom to another"), since no separate primitive exists for acid–base deprotonation by a hydride donor.
4. **In-situ steps vs separate workup:** `steps[4]` (`Aqueous acid workup protonates the alkoxide...`) is a separate post-reaction quench (`then aqueous acid workup` in `examples[0].reagents`) appended seamlessly to the in-situ steps, and cleavage of the $\text{Al–O}$ bond of an aluminum alkoxide sits between `proton-transfer` and `ligand-exchange`.

## Suggestions

1. **`related`**
   - **Current state:** Links `lialh4-ester-reduction` (`variant`), `nabh4-reduction` (`contrast`), `hydroboration-oxidation` (`contrast`), and `grignard-carboxylation` (`previous-step`), with no `reverse` or `next-step` links.
   - **Suggested change:** Add high-value links to existing catalog entries:
     - `jones-oxidation` (`relation: reverse`, `note: oxidizes a primary alcohol back to the carboxylic acid`).
     - `pcc-oxidation` (`relation: next-step`, `note: oxidizes the primary alcohol to the aldehyde, since acid reduction cannot stop at the aldehyde`).
     - `lialh4-amide-reduction` (`relation: variant`, `note: LiAlH₄ also expels an O–Al group from amides, giving an amine instead of an alcohol`).
   - **Confidence:** high

2. **`examples[1].reagents`**
   - **Current state:** `[BH₃·THF, then aqueous workup]`
   - **Suggested change:** Specify controlled stoichiometry, e.g. `[BH₃·THF (1–1.5 equiv), then aqueous workup]`, to contrast with `LiAlH₄ (excess)` in `examples[0]`; controlled equivalents and mild temperature are important to avoid slow competing reduction of the methyl ester.
   - **Confidence:** high

3. **`competes_with` and `fails_when`**
   - **Current state:** `competes_with` lists only `Reduction of other carbonyl groups by LiAlH₄.`, and `fails_when` mentions only alkenes with $\text{BH}_3$.
   - **Suggested change:** Note in `competes_with` that $\text{LiAlH}_4$ also reduces nitriles, nitro groups, azides, epoxides, and reactive alkyl halides, while $\text{BH}_3\cdot\text{THF}$ also hydroborates alkynes and reduces aldehydes, ketones, and amides faster than esters (so students do not overgeneralize borane's ester tolerance to ketones or aldehydes).
   - **Confidence:** high

4. **`safety`**
   - **Current state:** `LiAlH₄ and BH₃·THF react violently with water and give H₂.`
   - **Suggested change:** Add that exothermic $\text{LiAlH}_4$ quenches readily ignite the evolved $\text{H}_2$ (requiring ice-bath cooling and slow quench) and that $\text{BH}_3\cdot\text{THF}$ is flammable and can evolve toxic diborane ($\text{B}_2\text{H}_6$) gas.
   - **Confidence:** high

## Claims I couldn't verify

None.
