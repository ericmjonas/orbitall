# Gemini (gemini-4-carbon): review of allylic-bromination-nbs

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/allylic-bromination-nbs.yaml`](../../reactions/v1/allylic-bromination-nbs.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 11 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[0]` (`steps[0].primitives` and `steps[0].text`)**
   - **What it says:** `primitives: [homolysis]` with `text: "Initiation. Light or a radical initiator (AIBN, benzoyl peroxide) produces radicals, which give Br• from traces of Br₂ or HBr."`
   - **What is wrong:** When a chemical initiator (AIBN or benzoyl peroxide, used in both `examples[0]` and `examples[1]`) initiates the chain, thermal bond cleavage (`homolysis`) forms carbon- or oxygen-centered radicals that must then abstract Br or H from $\text{Br}_2$, NBS, or $\text{HBr}$ in a second elementary event (`atom-transfer`, matching how `radical-hbr-addition` tags initiator-driven $\text{Br}^\bullet$ generation). Listing only `[homolysis]` omits the `atom-transfer` event narrated in `steps[0].text` ("which give Br• from traces of Br₂ or HBr"). Conversely, light ($h\nu$) without an added initiator does not form separate radicals that then react with $\text{Br}_2$ or $\text{HBr}$; it directly homolyzes traces of $\text{Br}_2$ (or the weak N–Br bond of NBS) to give $\text{Br}^\bullet$.
   - **Corrected text:** Use `primitives: [homolysis, atom-transfer]` and `text: "Initiation. A radical initiator (AIBN, benzoyl peroxide) undergoes homolysis to give radicals, which abstract Br or H from traces of Br₂, NBS, or HBr to form Br• (or light directly homolyzes traces of Br₂ to Br•)."`
   - **Confidence:** high

2. **`outcome.stereochemistry`**
   - **What it says:** `"A new stereocenter forms as a racemate. A transposed product forms as a mixture of (E) and (Z) alkenes."`
   - **What is wrong:** Generalizing from terminal alkenes like `oct-1-ene`, the second sentence states unconditionally that a transposed product forms as a mixture of $(E)$ and $(Z)$ alkenes. For internal alkenes such as `(E)`- or `(Z)-but-2-ene` (a classic exam substrate), the *transposed* product is `(±)-3-bromobut-1-ene`, a monosubstituted terminal alkene that cannot have $(E)$ or $(Z)$ isomers at all (whereas the *untransposed* product `1-bromobut-2-ene` has $(E)$/$(Z)$ isomers); cyclic or gem-disubstituted transposed alkenes can likewise lack $(E)$/$(Z)$ isomerism. In addition, racemate formation applies specifically to achiral substrates (and also racemizes a pre-existing stereocenter at the abstracted allylic carbon).
   - **Corrected text:** `"Because the allyl radical is planar, a new (or pre-existing) stereocenter at the brominated allylic carbon forms as a racemate in an achiral substrate. Whenever a product's C=C bond can have (E) and (Z) isomers (for example, when a terminal alkene gives a transposed internal alkene), a mixture of (E) and (Z) alkenes forms, usually favoring (E)."`
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction with **minor strain** in four places:

1. **Coupled radical chain + off-cycle ionic regeneration in a flat `steps` list:** `steps` has no structural grouping for chain phases (`initiation`, `propagation`, `termination`), so labels must be embedded in `steps[*].text`. More subtly, Wohl–Ziegler bromination couples a radical propagation cycle (`steps[1]` and `steps[3]`) with a concurrent off-cycle *ionic* reaction (`steps[2]`: $\text{HBr} + \text{NBS} \to \text{Br}_2 + \text{succinimide}$). Placing `steps[2]` between `steps[1]` and `steps[3]` neatly shows the 1:1 turnover stoichiometry, but in a linear sequence it makes `steps[2]` look like an intermediate step along the allyl radical's reaction coordinate rather than a parallel steady-state buffer.
2. **Alternative initiation mechanisms vs. a single `primitives` tuple (`steps[0]`):** Direct photolysis of $\text{Br}_2$/NBS is `[homolysis]`, whereas thermal initiation by AIBN or benzoyl peroxide is `[homolysis, atom-transfer]` (plus $\text{N}_2$ extrusion during AIBN fragmentation, which has no dedicated primitive). Requiring one ordered `primitives` array per step forces an awkward choice when both light and chemical initiators are taught together.
3. **Halophilic substitution ($\text{S}_\text{N}2$ at Br) in `vocabulary.yaml` (`steps[2].primitives`):** Attack of $\text{Br}^-$ on the bromine atom of protonated NBS is tagged `backside-substitution`. Physically, attack into $\sigma^*_{\text{N–Br}}$ *is* collinear opposite the nitrogen leaving group, so `backside-substitution` is defensible; however, students equate `backside-substitution` with $\text{S}_\text{N}2$ at carbon (with inversion), while `ligand-exchange` explicitly covers substitution at non-carbon atoms including `I` (iodine) yet omits `Br` and `Cl`. Clarifying in `vocabulary.yaml` where X-philic ($\text{S}_\text{N}2@\text{X}$) displacements belong would keep tagging consistent across `allylic-bromination-nbs`, `alpha-halogenation`, and `haloform-reaction`.
4. **Missing `chemoselectivity` in `outcome` and single-home `area`:** The hallmark of NBS allylic bromination is chemoselectivity for the weak allylic C–H bond over addition to the C=C $\pi$ bond, which `outcome` (`{regiochemistry, stereochemistry}`) cannot hold directly and must push into `summary`, `examples[0].shows`, and `competes_with`. Also, `area: radicals` (`[S2-W13]`) paired with `weeks.taught: S2-W5` (`conjugated-systems`) means the reaction is taught in the allylic/conjugated week (`revisited: [S2-W13]` handles the syllabus bridge well) but does not appear under `conjugated-systems` or `alkenes` on `by-area.md`.

## Suggestions

1. **`summary`, `competes_with`, and `fails_when` (reversible $\text{Br}^\bullet$ addition and polar/wet solvent competition)**
   - **Current state:** `summary` and `competes_with[0]` explain low $[\text{Br}_2]$ solely as preventing *ionic* $\text{Br}_2$ addition, and `fails_when` does not mention water or polar nucleophilic solvents.
   - **Suggested change:** Note (as emphasized in Clayden Ch. 39 and Grossman) that under radical conditions $\text{Br}^\bullet$ addition to $\text{C=C}$ is fast but **reversible**: keeping both $[\text{Br}_2]$ and $[\text{HBr}]$ very low lets the $\beta$-bromoalkyl radical fragment back to alkene + $\text{Br}^\bullet$ before it can be trapped as 1,2-dibromide or bromoalkane, so irreversible allylic H-abstraction wins. Also note in `competes_with` or `fails_when` that water or nucleophilic polar solvents divert NBS to ionic electrophilic addition (such as bromohydrin formation).
   - **Confidence:** high

2. **`outcome.regiochemistry` (major-product selectivity in unsymmetrical systems)**
   - **Current state:** States that an unsymmetrical alkene gives a mixture including the transposed allylic bromide, without giving predictive selectivity rules.
   - **Suggested change:** Add the two standard MIT 5.12/5.13 guidelines: (a) when nonequivalent allylic C–H bonds would give *different* allyl radicals, $\text{Br}^\bullet$ abstracts preferentially from the weaker allylic C–H (typically $3^\circ > 2^\circ > 1^\circ$ allylic, unless sterically blocked); and (b) when an unsymmetrical allyl radical reacts with $\text{Br}_2$ (as in `oct-1-ene`), C–Br bond formation usually favors the less hindered end, which also yields the more substituted, more stable alkene (`1-bromooct-2-ene` over `3-bromooct-1-ene`).
   - **Confidence:** high

3. **`related` (missing high-value `contrast` and `next-step` links, plus unreciprocated incoming link)**
   - **Current state:** Links to `radical-halogenation`, `alkene-bromination`, `radical-hbr-addition`, and `diene-hbr-1-2-addition`; `eas-bromination` and `benzylic-oxidation` link here incoming-only, while `halohydrin-formation` and `e2` are unlinked.
   - **Suggested change:**
     - Add `{id: halohydrin-formation, relation: contrast, note: in wet polar solvent (H₂O/DMSO) without an initiator, NBS acts as an ionic Br⁺ source across the C=C bond}` — distinguishing `NBS, AIBN/hν, CCl₄` from `NBS, H₂O/DMSO` is one of the most frequently tested comparisons in undergraduate organic chemistry.
     - Add `{id: eas-bromination, relation: contrast, note: with FeBr₃ in the dark, Br₂ substitutes on an arene ring; with NBS and light/initiator, alkylbenzenes brominate at the benzylic C–H instead}` — reciprocates `eas-bromination`'s incoming link and helps students see that this entry also represents Wohl–Ziegler benzylic bromination (which has no separate reaction ID in the catalog).
     - Add `{id: e2, relation: next-step, note: base-promoted E2 elimination of the allylic bromide converts an alkene into a conjugated diene}` — the principal synthetic sequence for which allylic bromination is taught in `S2-W5`.
   - **Confidence:** high

4. **`evidence[2]` (identifying $\text{Br}^\bullet$ vs. succinimidyl radical as H-abstractor)**
   - **Current state:** `"Br₂ kept at a very low concentration gives the same allylic products as NBS, so Br₂ is the bromine donor."`
   - **Suggested change:** Add that NBS and molecular $\text{Br}_2$ also give identical competitive C–H abstraction selectivities across substrates (the Goldfinger/Walling/Pearson–Martin experiments), establishing that $\text{Br}^\bullet$ — rather than the succinimidyl radical — is the H-abstracting chain carrier as well as $\text{Br}_2$ being the Br donor.
   - **Confidence:** high

5. **`safety` (allylic bromide product hazards and AIBN)**
   - **Current state:** `"CCl₄ is toxic and ozone-depleting, and is now restricted. Dry benzoyl peroxide can explode."`
   - **Suggested change:** Add that allylic bromides (such as 3-bromocyclohex-1-ene) are strong lachrymators and reactive alkylating agents, and note that AIBN is also heat-/shock-sensitive and decomposes to toxic tetramethylsuccinonitrile.
   - **Confidence:** high

## Claims I couldn't verify

- **`examples[0].notes` ("Trifluoromethylbenzene and acetonitrile are used instead of CCl₄ today, with their own conditions."):** While trifluoromethylbenzene ($\text{PhCF}_3$) is well established as a nonpolar replacement for $\text{CCl}_4$ in Wohl–Ziegler allylic and benzylic brominations, I could not verify with confidence whether **acetonitrile** ($\text{MeCN}$) works cleanly for radical *allylic* bromination of unactivated/electron-rich alkenes such as cyclohexene (where high solvent polarity and higher NBS solubility promote competing ionic electrophilic bromination/Ritter-type addition), as opposed to benzylic bromination of alkylbenzenes or allylic bromination of electron-poor alkenes (such as $\alpha,\beta$-unsaturated esters) where refluxing $\text{MeCN}$ is standard.
