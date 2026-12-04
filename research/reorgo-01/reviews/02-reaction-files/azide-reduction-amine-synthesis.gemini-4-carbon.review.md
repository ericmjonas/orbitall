# Gemini (gemini-4-carbon): review of azide-reduction-amine-synthesis

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/azide-reduction-amine-synthesis.yaml`](../../reactions/v1/azide-reduction-amine-synthesis.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 44 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[2].primitives` (and alignment with `steps[2].text`)**
   - **What it says:** `primitives: [heterolysis]` with `text: "The phosphazide closes to a four-membered P–N–N–N ring, which breaks apart to lose N₂."` and `via: {kind: intermediate, name: iminophosphorane (R–N=PPh₃)}`.
   - **What is wrong:** `steps[2].text` describes two events: (i) intramolecular attack of the alkyl-bearing nitrogen of the phosphazide ($R-\ddot{\text{N}}{}^--\text{N}=\text{N}-\overset{+}{\text{P}}\text{Ph}_3$) onto phosphorus to close a four-membered $\text{P–N–N–N}$ ring, and (ii) concerted cleavage of the $\text{P–N}$ and $\text{N–N}$ $\sigma$ bonds of that four-membered ring (a retro-[2+2] cycloreversion) to expel $\text{N}_2$ and form $R\text{–N=PPh}_3$. Tagging this step solely as `[heterolysis]` omits the $\text{P–N}$ bond-forming event altogether, and `heterolysis` ("A bond breaks with both electrons going to one fragment, such as a leaving group departing to give a cation") misrepresents a concerted four-membered cyclic $\text{N}_2$ extrusion where two bonds break simultaneously without generating fragment ions. (Note also that DFT and physical-organic studies find *cis*-phosphazide extrudes $\text{N}_2$ via a concerted four-membered cyclic transition state rather than a discrete pentacoordinate phosphorane minimum, although undergraduate textbooks commonly draw the four-membered ring by analogy to the Wittig oxaphosphetane.)
   - **Corrected text:** Keep either the textbook ring-closure + cycloreversion picture with matching primitives:
     ```yaml
     - primitives: [nucleophilic-addition, cycloaddition]
       text: >
         The phosphazide closes at phosphorus to a four-membered P–N–N–N ring,
         which undergoes retro-[2+2] fragmentation to lose N₂.
       via: {kind: intermediate, name: iminophosphorane (R–N=PPh₃)}
     ```
     or the concerted four-membered transition-state description:
     ```yaml
     - primitives: [nucleophilic-addition, cycloaddition]
       text: >
         The internal nitrogen attacks phosphorus through a four-membered
         P–N–N–N cyclic transition state, expelling N₂ to give the
         iminophosphorane (R–N=PPh₃).
       via: {kind: transition-state, name: four-membered P–N–N–N cyclic transition state}
     ```
   - **Confidence:** high

2. **`steps[3]` (`primitives`, `text`) and `steps[4]` (`primitives`, `text`)**
   - **What it says:**
     - `steps[3]`: `primitives: [nucleophilic-addition, proton-transfer]`, `text: "Water adds to phosphorus and protons move to nitrogen."`
     - `steps[4]`: `primitives: [heterolysis, proton-transfer]`, `text: "The P–N bond breaks, releasing the primary amine and triphenylphosphine oxide, whose strong P=O bond drives the step."`
   - **What is wrong:** Two coupled proton-bookkeeping and arrow-pushing ordering errors:
     1. *Proton count contradiction:* Hydrolysis of $R\text{–N=PPh}_3$ with one $\text{H}_2\text{O}$ to $R\text{–NH}_2 + \text{O=PPh}_3$ transfers **two** protons in total from oxygen to nitrogen. `steps[3]` has only one `proton-transfer` tag yet says `"protons move to nitrogen"` (plural), while `steps[4]` includes a second `proton-transfer` tag with no corresponding proton transfer in `steps[4].text`.
     2. *Wrong elementary step order ($pK_a$ violation):* Because `primitives` is an ordered sequence of elementary events, `steps[4].primitives: [heterolysis, proton-transfer]` instructs breaking the $\text{P–N}$ bond of the hydroxyaminophosphorane ($R\text{–NH–P(OH)Ph}_3$) *before* transferring the second proton to nitrogen — which would expel an unprotonated **alkylamide anion ($R\text{–}\ddot{\text{N}}\text{H}^-$, $pK_{a\text{H}} \approx 35\text{–}38$)** in neutral aqueous solution. In water/THF, proton transfer to nitrogen must precede $\text{P–N}$ cleavage (`[proton-transfer, heterolysis]`) so that neutral $R\text{–NH}_2$ departs as $\text{O}^-$ forms the $\text{P=O}$ bond (from zwitterion $R\text{–}\overset{+}{\text{N}}\text{H}_2\text{–P(O}^-\text{)Ph}_3$). Likewise, in `steps[3]`, alkyl iminophosphoranes ($R\text{–}\bar{\text{N}}\text{–}\overset{+}{\text{P}}\text{Ph}_3$, $pK_{a\text{H}} \approx 11\text{–}13$) are strongly basic at nitrogen, so water protonates nitrogen first to form $[R\text{–NH–}\overset{+}{\text{P}}\text{Ph}_3]\,\text{OH}^-$ before hydroxide attacks phosphorus (`[proton-transfer, nucleophilic-addition]`), avoiding a high-energy $R\text{–}\bar{\text{N}}\text{–P(}\overset{+}{\text{O}}\text{H}_2\text{)Ph}_3$ zwitterion containing $-\overset{+}{\text{O}}\text{H}_2$ adjacent to basic $R\text{–}\bar{\text{N}}{}^-$.
   - **Corrected text:**
     ```yaml
     - primitives: [proton-transfer, nucleophilic-addition]
       text: >
         Water protonates the basic nitrogen of the iminophosphorane, and
         hydroxide adds to phosphorus.
       via: {kind: intermediate, name: hydroxyaminophosphorane}
     - primitives: [proton-transfer, heterolysis]
       text: >
         A second proton moves from oxygen to nitrogen, and the P–N bond breaks
         to release the primary amine and triphenylphosphine oxide, whose
         strong P=O bond drives the step.
     ```
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model this reaction with **minor strain** in four specific places:

1. **Two-stage sequence with interchangeable reduction mechanisms in a single `steps` array:** The "azide route to amines" combines an $\text{S}_\text{N}2$ substitution with an azide reduction that MIT 5.12/5.13 teaches using three mechanistically distinct reagents ($\text{PPh}_3/\text{H}_2\text{O}$, $\text{LiAlH}_4$, or $\text{H}_2/\text{Pd-C}$). A single linear `steps` array forces the entry to show only the Staudinger mechanism (`steps[1..4]`), leaving `examples[1]` ($\text{LiAlH}_4$, which also starts mid-sequence from the alkyl azide rather than an alkyl halide) without corresponding steps. In `examples[0]`, squeezing a two-pot sequence with a solvent switch into flat `reagents` and a single `solvent` string also leads to awkward duplication (`reagents: [NaN₃ in DMF, then PPh₃ in THF, then H₂O]` plus `solvent: DMF, then THF`).
2. **Main-group / P(V) collapse primitives in `vocabulary.yaml`:** Collapse of pentacoordinate $R\text{–}\overset{+}{\text{N}}\text{H}_2\text{–P(O}^-\text{)Ph}_3$ to $\text{O=PPh}_3 + R\text{–NH}_2$ in `steps[4]` is the trigonal-bipyramidal phosphorus analog of `tetrahedral-collapse` ($\pi$-bond formation expelling a neutral leaving group), but `tetrahedral-collapse` specifies a tetrahedral intermediate, pushing the author toward `heterolysis`. Similarly, polar four-membered ring fragmentation in `steps[2]` (as in Wittig oxaphosphetane cleavage) sits awkwardly between `cycloaddition` ("or its reverse", usually associated with pericyclic reactions) and polar bond cleavage, which likely prompted the inaccurate `[heterolysis]` fallback.
3. **Dual role of single `via` objects:** `via` is used both for a species traversed *within* an elementary step (`steps[0]`: `SN2 transition state`) and for the intermediate *produced* by a step (`steps[1]`: `phosphazide`; `steps[2]`: `iminophosphorane`), so `steps[2]` cannot record both the four-membered $\text{P–N–N–N}$ cyclic structure mentioned in `text` and the resulting iminophosphorane intermediate.
4. **No `chemoselectivity` field in `outcome`:** The primary synthetic advantage of the Staudinger reduction over $\text{LiAlH}_4$ or $\text{H}_2/\text{Pd-C}$ is chemoselectivity in the presence of alkenes, esters, ketones, and nitro groups; because `outcome` only has `regiochemistry` and `stereochemistry`, this key feature has to live in `fails_when[1]`.

## Suggestions

1. **`related` (missing high-value synthetic comparisons and precursor link)**
   - **Current state:** Links to `sn2`, `gabriel-synthesis`, `amine-alkylation`, `curtius-rearrangement`, and `mitsunobu-reaction`, but omits `nitrile-reduction`, `reductive-amination`, and `sulfonate-ester-formation`.
   - **Suggested change:**
     - Add `{id: nitrile-reduction, relation: contrast, note: cyanide SN2 plus reduction also makes primary amines from alkyl halides, but adds one carbon}` — contrasting carbon-retaining azide reduction against one-carbon-homologating cyanide substitution/reduction is a signature retrosynthesis comparison.
     - Add `{id: reductive-amination, relation: contrast, note: avoids overalkylation starting from aldehydes or ketones, and also makes secondary and tertiary amines}` to complete the `S2-W8` triad alongside `gabriel-synthesis` and `amine-alkylation`.
     - Optionally add `{id: sulfonate-ester-formation, relation: previous-step, note: converts an alcohol with retention into a sulfonate for SN2 displacement by azide}` since `summary` explicitly mentions sulfonates.
   - **Confidence:** high

2. **`examples[0].reagents` and `examples[0].solvent`**
   - **Current state:** `reagents: [NaN₃ in DMF, then PPh₃ in THF, then H₂O]` and `solvent: DMF, then THF`.
   - **Suggested change:** Because high-boiling $\text{DMF}$ cannot be replaced by $\text{THF}$ merely by sequential addition without an aqueous workup/extraction of `(R)-2-azidooctane` after the $\text{NaN}_3$ step (and `"in DMF"` / `"in THF"` inside `reagents` repeats `solvent`), either make the intermediate workup explicit (`reagents: [NaN₃, then aqueous workup, then PPh₃, then H₂O]` with `solvent: DMF, then THF`) or run the sequence in one solvent system (`reagents: [NaN₃, then PPh₃, H₂O]` with `solvent: DMF` or `DMF, H₂O`).
   - **Confidence:** high

3. **`examples[1].reagents`**
   - **Current state:** `[LiAlH₄, then aqueous workup]`.
   - **Suggested change:** Clarify as `[LiAlH₄, then H₂O / aq. NaOH workup]` (basic aqueous / Fieser workup) so students do not carry over $\text{H}_3\text{O}^+$ workup from $\text{LiAlH}_4$ carbonyl reductions, which would protonate `2-phenylethan-1-amine` into the aqueous layer (and form $\text{HN}_3$ if any inorganic azide were present).
   - **Confidence:** high

4. **`evidence`**
   - **Current state:** Lists net inversion at an enantioenriched secondary carbon and $\text{N}_2$ gas evolution / isolation of the iminophosphorane prior to hydrolysis.
   - **Suggested change:** Add $\text{H}_2{}^{18}\text{O}$ labeling (hydrolysis incorporates ${}^{18}\text{O}$ into $\text{Ph}_3\text{P=}{}^{18}\text{O}$, confirming water attacks phosphorus) and/or ${}^{31}\text{P}$ NMR / X-ray observation of phosphazide intermediates ($R\text{–N}_3\text{PPh}_3$) before $\text{N}_2$ loss, which directly substantiate `steps[1]` and `steps[3]–[4]`.
   - **Confidence:** high

## Claims I couldn't verify

None.
