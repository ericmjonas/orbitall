# Gemini (gemini-4-carbon): review of catalytic-hydrogenation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/catalytic-hydrogenation.yaml`](../../reactions/v1/catalytic-hydrogenation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 4 min 48 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** `minor`

## Errors

1. **`evidence[0]`**
   - **What it says:** `Cyclic alkenes give cis products, and D₂ adds both D atoms to the same face, so the addition is syn.`
   - **What is wrong:** Unqualified `"Cyclic alkenes give cis products"` is stereochemically false and teaches a classic undergraduate misconception. Unsubstituted and monosubstituted cycloalkenes (e.g., cyclohexene, 1-methylcyclohexene) have no *cis*/*trans* product isomers; 1,4-disubstituted cycloalkenes (e.g., 1,4-dimethylcyclohexene) give roughly equimolar mixtures of *cis* and *trans* cycloalkanes even via 100% stereospecific *syn* addition (because *syn* addition to the two diastereotopic faces places the C1 and C4 methyls *cis* from one face and *trans* from the other); and even 1,2-dimethylcyclohexene gives predominantly *trans* product over Pd catalysts, as `examples[0].notes` notes. Only **1,2-disubstituted** cyclic alkenes (over low-isomerization catalysts such as Pt) diagnose *syn* vs. *anti* addition via *cis* vs. *trans* ring products.
   - **Corrected text:** `1,2-Disubstituted cyclic alkenes give predominantly cis products (over low-isomerization catalysts such as Pt), and D₂ adds both D atoms to the same face of an alkene, so the addition is syn.`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` accommodate this reaction with **minor strain** in three places:

1. **Coarse `surface-catalysis` primitive (`steps[*].primitives`):** While `surface-catalysis` rightly avoids misapplying single-metal molecular oxidation-state primitives (`oxidative-addition`, `reductive-elimination`) to a metallic surface band structure, tagging all four steps as `[surface-catalysis]` collapses four mechanistically distinct elementary events — dissociative H₂ chemisorption, alkene π-adsorption, reversible migratory H-insertion (surface hydrometallation), and C–H reductive desorption — into identical opaque tags.
2. **Linear `steps` array without co-adsorption or reversibility metadata:** In Langmuir–Hinshelwood catalysis, H₂ dissociative adsorption (`steps[0]`) and alkene adsorption (`steps[1]`) occur independently on surface sites with no strict sequence, yet `steps` imposes a linear order. Likewise, the reversibility of `steps[2]` — the defining feature of the Horiuti–Polanyi mechanism responsible for H/D exchange and alkene isomerization — has no schema field and must be expressed in prose (`"This step is reversible."`).
3. **No `chemoselectivity` (or site-selectivity) field in `outcome`:** Because `outcome` has `additionalProperties: false` and permits only `regiochemistry` and `stereochemistry`, `regiochemistry` is `"Not applicable."` while hydrogenation's central synthetic selectivity — reducing alkenes and alkynes at 1 atm while sparing carboxylic acids, esters, amides, arenes, and usually ketones/aldehydes, and reducing less hindered alkenes faster than more hindered ones — has no dedicated field.

## Suggestions

1. **`examples[0].reagents` and `examples[0].notes`**
   - **Current state:** `reagents: [H₂, PtO₂]`; `notes: Pd catalysts give more of the trans isomer, because Pd also moves the double bond before adding H₂.`
   - **Suggested change:** Use `reagents: [H₂, PtO₂ (cat.)]` and clarify in `notes` that `PtO₂` (Adams' catalyst) is reduced *in situ* by H₂ to finely divided Pt metal (`"PtO₂ (Adams' catalyst) is reduced in situ by H₂ to Pt metal. Pd catalysts give more of the trans isomer, because Pd moves the double bond through the reversible half-hydrogenated state before completing H₂ addition."`). This bridges `PtO₂` to `summary`'s `"on the surface of a metal catalyst (Pt, Pd or Ni)"`, marks the catalyst stoichiometry explicitly, and aligns the isomerization wording with `steps[2]` and `competes_with[0]`.
   - **Confidence:** `high`

2. **`competes_with`**
   - **Current state:** Lists only double-bond migration (isomerization).
   - **Suggested change:** Add a second bullet covering chemoselective competing reductions in polyfunctional substrates: `"Reduction of other unsaturated or hydrogenolyzable groups in the molecule (alkynes, nitro groups, azides, imines; and on Pd, hydrogenolysis of benzylic C–O/C–N bonds and aryl/benzylic halides), though carboxylic acids, esters, amides, and benzene rings are left untouched under mild conditions."` Because `outcome` lacks a `chemoselectivity` field, putting this here gives synthesis students essential 5.12/5.13 functional-group compatibility context.
   - **Confidence:** `high`

3. **`related`**
   - **Current state:** Links out to `lindlar-hydrogenation` (`variant`) and `dissolving-metal-alkyne-reduction` (`contrast`), but does not reciprocate incoming links from `birch-reduction` (`contrast`) or `nitroarene-reduction` (`variant`), nor contrast with carbonyl hydride reduction.
   - **Suggested change:** Add reciprocal links to `birch-reduction` (`relation: contrast`, `note: reduces an arene partially to a 1,4-diene by electrons and protons; surface hydrogenation of arenes requires high pressure and goes all the way to the cyclohexane`) and `nitroarene-reduction` (`relation: variant`, `note: H₂ on Pd/C also reduces nitro groups to amines`), plus a high-value chemoselectivity link to `nabh4-reduction` (`relation: contrast`, `note: NaBH₄ reduces aldehydes and ketones while leaving isolated alkenes untouched, the chemoselective complement to H₂/metal`). (Note also that `dissolving-metal-alkyne-reduction` currently lacks a reciprocal link back here.)
   - **Confidence:** `high`

4. **`weeks.revisited`**
   - **Current state:** Omitted (`taught: S1-W9`, `order: 4`).
   - **Suggested change:** Add `revisited: [S1-W11, S2-W5, S2-W14]` — revisited in `S1-W11` for complete hydrogenation of alkynes to alkanes (which has no separate entry in `alkynes`), in `S2-W5` for heats of hydrogenation of conjugated dienes, and in `S2-W14` for chemoselective reductions in synthesis.
   - **Confidence:** `medium`

## Claims I couldn't verify

None.
