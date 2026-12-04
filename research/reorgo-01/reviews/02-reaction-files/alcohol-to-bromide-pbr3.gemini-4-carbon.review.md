# Gemini (gemini-4-carbon): review of alcohol-to-bromide-pbr3

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/alcohol-to-bromide-pbr3.yaml`](../../reactions/v1/alcohol-to-bromide-pbr3.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 34 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** `major`

## Errors

1. **`steps[1]` and `steps[2]`**
   - **What it says:** `steps[1]` (`primitives: [proton-transfer]`, `via: {kind: intermediate, name: alkyl dibromophosphite (ROPBr₂)}`): `"Bromide or another base removes the proton from oxygen."` followed by `steps[2]` (`primitives: [backside-substitution]`): `"Bromide attacks carbon from the back side and displaces ⁻OPBr₂. The remaining P–Br bonds can react with two more alcohol molecules."`
   - **What is wrong:** This copies the 3-step template of `alcohol-to-chloride-socl2` + pyridine (`ROH -> RO⁺(H)S(O)Cl -> ROS(O)Cl -> RCl + SO₂ + Cl⁻`), which is mechanistically wrong for $\text{PBr}_3$. First, under the standard base-free conditions in both `examples[0]` and `examples[1]` (`reagents: [PBr₃]`, `solvent: Et₂O`), $\text{Br}^-$ ($\text{p}K_\text{a}(\text{HBr}) \approx -9$) does not deprotonate $\text{R}\overset{+}{\text{O}}(\text{H})\text{PBr}_2$ to drive substitution, and no exogenous base is present. Second, and more fundamentally, neutral $\text{ROPBr}_2$ does **not** undergo $\text{S}_\text{N}2$ attack by $\text{Br}^-$ to expel an unprotonated $^{-}\text{OPBr}_2$ anion (unlike $\text{ROS(O)Cl}$, where leaving-group departure fragments into stable neutral $\text{SO}_2 + \text{Cl}^-$). Deprotonating oxygen *deactivates* the leaving group—indeed, adding stoichiometric amine base ($3\text{ equiv}$) to $3\text{ ROH} + \text{PX}_3$ stops $\text{C}-\text{O}$ cleavage and yields trialkyl phosphites $\text{P(OR)}_3$. In both standard undergraduate treatments (Clayden 2nd ed., Ch. 15; McMurry 9th ed., Sec. 10.5; Grossman) and mechanistic studies of $\text{ROH} + \text{PBr}_3$, $\text{Br}^-$ attacks carbon directly on the **protonated** oxonium intermediate $\text{R}\overset{+}{\text{O}}(\text{H})\text{PBr}_2$, displacing **neutral $\text{HOPBr}_2$** (dibromophosphinous acid), whose remaining two $\text{P}-\text{Br}$ bonds react sequentially with two more equivalents of alcohol via protonated intermediates to give phosphorous acid ($\text{H}_3\text{PO}_3$, i.e. $\text{HP(=O)(OH)}_2$) overall: $3\text{ ROH} + \text{PBr}_3 \to 3\text{ RBr} + \text{H}_3\text{PO}_3$. (Also note that `steps[0].via.name` calls the neutral P(III) ester `alkoxydibromophosphine` whereas `steps[1].via.name` switches nomenclature to `alkyl dibromophosphite`.)
   - **Corrected text:** Remove `steps[1]`, include the formula in `steps[0].via.name`, and have the second step displace neutral $\text{HOPBr}_2$ directly from the protonated intermediate:
     ```yaml
     steps:
       - primitives: [ligand-exchange]
         text: The alcohol oxygen attacks phosphorus and displaces a bromide ion.
         via: {kind: intermediate, name: protonated alkoxydibromophosphine (RO⁺(H)PBr₂)}
       - primitives: [backside-substitution]
         text: >
           Bromide attacks carbon from the back side of the protonated intermediate
           and displaces neutral HOPBr₂. The remaining two P–Br bonds can react
           with two more alcohol molecules in the same way, giving H₃PO₃ overall.
     ```
   - **Confidence:** `high`

## Schema and vocabulary fit

`vocabulary.yaml` handles the elementary bond changes well: `ligand-exchange` explicitly covers substitution at phosphorus without forcing an artificial addition–elimination split at P(III), `backside-substitution` captures the Walden-inverting $\text{S}_\text{N}2$ step, and `area: alcohols`, `weeks: S1-W11`, `outcome`, and the `related` relations (`variant`, `uses`, `contrast`) all map cleanly. Two points of minor strain appear:
1. **3:1 sequential stoichiometry and pathway branching in linear `steps`:** One equivalent of $\text{PBr}_3$ converts three equivalents of $\text{ROH}$ into $3\text{ RBr} + \text{HP(=O)(OH)}_2$ through three successive phosphorus intermediates ($\text{PBr}_3 \to \text{HOPBr}_2 \to \text{P(OH)}_2\text{Br} \to \text{P(OH)}_3 \to \text{HP(=O)(OH)}_2$), while competing fast alcoholysis also generates $(\text{RO})_2\text{PBr}$ / $(\text{RO})_3\text{P}$ intermediates whose slower protonated cleavage accounts for the phosphite ester side products in `competes_with[1]`. Because `steps` is a single linear list, only the first equivalent can be modeled step-by-step, relegating the remaining two equivalents and final tautomerization to prose in the last step's `text`.
2. **No stoichiometry field on `examples[*].reagents`:** Because `reagents` is a plain string array, the characteristic $3:1$ $\text{ROH}:\text{PBr}_3$ stoichiometry (`0.33–0.5 equiv PBr₃`) is hidden unless embedded in the reagent string or `notes`.

## Suggestions

1. **`fails_when`**
   - **Current state:** Lists `- The alcohol is tertiary.` and `- The carbinol carbon is too hindered for backside attack, such as neopentyl.`, omitting $\text{C(sp}^2\text{)}-\text{OH}$ substrates.
   - **Suggested change:** Add `- Phenols and vinylic (enol) alcohols, because sp² carbons do not undergo backside SN2 attack.` Attempting $\text{ArOH} \to \text{ArBr}$ with $\text{PBr}_3$ is a classic undergraduate synthesis error. Optionally clarify the first item as `- The alcohol is tertiary (backside SN2 attack is blocked, so elimination and SN1 ionization take over; HBr is used instead).`
   - **Confidence:** `high`

2. **`examples[1].temperature`**
   - **Current state:** `temperature` is omitted for `2-methylpropan-1-ol` + `PBr₃` in `Et₂O`, unlike `examples[0]` (`0 °C`).
   - **Suggested change:** Add `temperature: 0 °C to rt` (or `0 °C`). Addition of $\text{PBr}_3$ to an alcohol is exothermic, and heating `2-methylpropan-1-ol` with $\text{PBr}_3$ without temperature control produces minor amounts of rearranged *tert*-butyl bromide (Noller & Dinsmore, *Org. Synth.* Coll. Vol. 2, 358), whereas cooling in $\text{Et}_2\text{O}$ gives the clean unrearranged bromide stated in `shows` and `notes`.
   - **Confidence:** `high`

3. **`summary`**
   - **Current state:** `"There is no carbocation, so there is inversion and no rearrangement, unlike HBr."`
   - **Suggested change:** Qualify slightly so students do not infer that unbranched primary alcohols form primary carbocations with $\text{HBr}$: `"There is no carbocation, so secondary alcohols react with inversion and branched alcohols do not rearrange, unlike with HBr."`
   - **Confidence:** `high`

4. **`evidence`**
   - **Current state:** Both bullets (`Optically active secondary alcohols give bromides of inverted configuration.` and `Alcohols prone to carbocation rearrangement, such as 2-methylpropan-1-ol, give unrearranged bromides.`) support the $\text{S}_\text{N}2$ C–O cleavage step, with no experimental item directly supporting initial O–P bond formation (`steps[0]`).
   - **Suggested change:** Add `- Alkoxybromophosphine and phosphite intermediates can be observed at low temperature (³¹P NMR) or trapped as trialkyl phosphites with excess amine base, confirming O–P bond formation before C–O cleavage.` Also consider adding `under mild conditions (0 °C)` to the second bullet.
   - **Confidence:** `high`

5. **`related`**
   - **Current state:** Links `alcohol-to-chloride-socl2` (`variant`), `sn2` (`uses`), `sulfonate-ester-formation` (`contrast`), and `mitsunobu-reaction` (`contrast`).
   - **Suggested change:** Add `{id: grignard-formation, relation: next-step, note: turns the alkyl bromide into a Grignard nucleophile, where a tosylate won't work}`. In multistep synthesis ($\text{ROH} \to \text{RBr} \to \text{RMgBr}$), making a Grignard reagent is a primary reason to convert an alcohol into a bromide with $\text{PBr}_3$ rather than a sulfonate ester.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
