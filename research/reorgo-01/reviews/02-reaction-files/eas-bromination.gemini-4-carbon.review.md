# Gemini (gemini-4-carbon): review of eas-bromination

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/eas-bromination.yaml`](../../reactions/v1/eas-bromination.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 15 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit most of this file well, with **minor strain** around Lewis acid catalysis and chemoselectivity:

1. **Missing Lewis acid–base coordination/dissociation primitives (`vocabulary.yaml` -> `primitives`)**: Canonical EAS bromination has three mechanistic stages—Lewis acid activation ($\text{Br}_2 + \text{FeBr}_3 \rightleftharpoons \text{Br–Br}^+\text{–Fe}^-\text{Br}_3$), electrophilic addition to form the arenium ion, and rearomatizing deprotonation—as explicitly noted in `summary` and in `eas-nitration`'s reciprocal link note (*"a different electrophile, the same three stages"*). However, `vocabulary.yaml` has no `lewis-acid-coordination` (or adduct-formation) primitive: `nucleophilic-addition` is restricted to $\pi$ acceptors *"or to an empty orbital on B, Al, Si or P"* (excluding `Fe` in `FeBr₃`/`FeCl₃`, even though `summary` equates `FeCl₃` and `AlCl₃`), and `ligand-exchange` requires substituting one ligand for another rather than increasing coordination number. This forces `steps` to omit electrophile generation and start `steps[0].text` with preformed `"Br₂ bound to FeBr₃"`. Similarly, in `steps[1]`, `[proton-transfer]` captures C–H deprotonation of the arenium ion, while concurrent cleavage of an $\text{Fe–Br}$ bond in $\text{FeBr}_4^-$ to regenerate $\text{FeBr}_3$ (either concerted $\sigma$-bond protonolysis or `heterolysis` of $\text{FeBr}_4^- \rightleftharpoons \text{FeBr}_3 + \text{Br}^-$) has to be carried by prose.
2. **Linear `steps` array for catalysis and pre-catalyst activation**: Regeneration of catalytic `FeBr₃` (and optional in situ pre-catalyst formation from $2\,\text{Fe} + 3\,\text{Br}_2 \to 2\,\text{FeBr}_3$ in `examples[0].reagents`) cannot be structurally distinguished from stoichiometric steps except in prose.
3. **No `chemoselectivity` field in `outcome`**: Selecting aromatic C–H substitution (`Br₂`, `FeBr₃`) over alkene addition (`Br₂` alone) or benzylic/allylic radical bromination (`NBS`, $h\nu$) is central to teaching `eas-bromination`; because `outcome` only permits `regiochemistry` and `stereochemistry`, chemoselectivity must be split across `summary`, `fails_when`, `evidence`, and `related` `contrast` links.

## Suggestions

1. **Field:** `steps[0].text`
   - **Current state:** Starts directly with `"Br₂ bound to FeBr₃ is the electrophile; no free Br⁺ forms."` without stating how `Br₂` and `FeBr₃` form that adduct, creating a gap relative to `summary` and `eas-nitration`'s three-stage EAS model.
   - **Suggested change:** Until `vocabulary.yaml` supports a separate Lewis acid coordination step, explicitly state the adduct-forming arrow push in `steps[0].text`: a lone pair on `Br₂` coordinates to `FeBr₃` to form the polarized complex `Br–Br⁺–Fe⁻Br₃` (no free `Br⁺` forms), and the aromatic $\pi$ system then attacks the outer bromine while the Br–Br bond breaks to expel `FeBr₄⁻`.
   - **Confidence:** `high`

2. **Field:** `evidence`
   - **Current state:** Cites only the requirement for a Lewis acid / substitution over addition and the NMR observation / isolation of arenium ions, providing no kinetic evidence for the claim in `steps[0].text` that arenium ion formation is the rate-determining step.
   - **Suggested change:** Add a bullet on the absence of a primary H/D kinetic isotope effect ($k_{\text{H}}/k_{\text{D}} \approx 1$ comparing $\text{C}_6\text{H}_6$ and $\text{C}_6\text{D}_6$), which shows that C–H bond cleavage occurs after the rate-determining transition state (ruling out concerted substitution and rate-limiting deprotonation), together with the large negative Hammett–Brown slope against $\sigma^+$ showing substantial positive-charge delocalization into the ring during the slow step.
   - **Confidence:** `high`

3. **Field:** `fails_when`
   - **Current state:** Lists only omitting the Lewis acid for benzene or deactivated rings (contrasted with anisole and phenol).
   - **Suggested change:** Add standard MIT 5.12/5.13 scope limitations: (a) unprotected basic amines (anilines, pyridines) coordinate to `FeBr₃` and are protonated by evolved `HBr` to deactivate the ring, whereas unprotected aniline and phenol in polar solvents without catalyst undergo rapid 2,4,6-tribromination (requiring attenuation such as acetylating aniline to acetanilide for monobromination); (b) strongly deactivated rings require forcing temperatures (e.g., nitrobenzene) or fail altogether when multiply deactivated; and (c) substrates containing an alkene undergo rapid `Br₂` addition across `C=C` rather than ring substitution.
   - **Confidence:** `high`

4. **Field:** `related` (and optionally `weeks.revisited`)
   - **Current state:** Includes `eas-nitration`, `eas-ortho-para-activator`, `alkene-bromination`, and `allylic-bromination-nbs`, but omits the major synthetic uses of the aryl bromide product, the halogen directing-effect entry directly relevant to `outcome.regiochemistry` and `competes_with[0]`, and reciprocal `eas-sulfonation`.
   - **Suggested change:** Add `grignard-formation` (`next-step`, note: converts the aryl bromide into an aryl Grignard reagent), `suzuki-coupling` (`next-step`, note: Pd-catalyzed cross-coupling using the aryl bromide), and `eas-halogen-director` (`next-step`, note: bromobenzene is deactivated yet directs a second electrophile ortho/para), and consider adding `eas-meta-director` (`variant`, bromination of a deactivated ring) and `eas-sulfonation` (`variant`, reciprocating its incoming link), along with `weeks.revisited: [S2-W14]` where aryl bromides anchor cross-coupling and aromatic retrosynthesis.
   - **Confidence:** `high`

5. **Field:** `examples[0].reagents` and `safety`
   - **Current state:** `examples[0].reagents` writes `Br₂` without stoichiometry even when `CH₂Cl₂` is used as solvent instead of excess benzene, and `safety` notes only `Br₂` toxicity/corrosivity and `HBr` gas evolution.
   - **Suggested change:** Note `1 equiv` for `Br₂` when run in `CH₂Cl₂` (matching `competes_with[0]`), and expand `safety` to note that `Br₂` is volatile (severe inhalation hazard; use a fume hood and alkaline/thiosulfate scrubber for `HBr`/`Br₂` vapors) and that `benzene` is a known human carcinogen.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
