# ChatGPT (gpt-6.2-astra): review of halohydrin-formation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/halohydrin-formation.yaml`](../../reactions/v1/halohydrin-formation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 34 s (2117 input and 1209 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` and `evidence[0]` — “Cyclic alkenes give the racemic trans halohydrin” and “give only the trans bromohydrin” conflate two conclusions. Backside opening accounts for the **relative** stereochemistry; it does not require a racemate. For example, the two faces of a cyclic alkene with a pre-existing stereocenter can be diastereotopic. **Correction:** “Backside opening gives anti addition. Cyclohexene gives trans-2-bromocyclohexan-1-ol; its two enantiotopic faces react equally under achiral conditions, giving a racemate.” The trans product is an established observation supporting the bridged-ion mechanism, not by itself proof of the intermediate. **Confidence: high.**

2. `steps[1–2]` as applied to `examples[1]` — NBS in aqueous DMSO is a valid bromohydrin reagent, and the styrene product is correct, but this is not a clean example of the stated water-attack/deprotonation mechanism. DMSO can open the bromonium ion through **oxygen**, giving an alkoxydimethylsulfonium intermediate. Hydrolysis at sulfur then gives the alcohol; its oxygen need not come from water. **Correction:** Either specify the DMSO capture and hydrolysis pathway in the example, or use `reagents: [Br₂, H₂O]` in aqueous THF for styrene to illustrate the listed water-opening steps. **Confidence: high.**

3. `summary`, `outcome.regiochemistry`, `steps[1]`, and `evidence[1]` — “Water attacks the more substituted carbon” states a useful preference as a rule without exceptions. The observed orientation is well established for ordinary unsymmetrical alkenes, but substitution count is a proxy for electronic asymmetry, not its cause in every substrate. **Correction:** “Water preferentially attacks the bromonium carbon better able to stabilize partial positive charge, usually the more substituted carbon. In styrene this is the benzylic carbon, so OH is benzylic and Br is terminal.” **Confidence: high.**

## Suggestions

1. `steps[0]` — “The π bond attacks Br₂ or NBS” omits what happens to the donor bond and how the bridge forms. **Addition:** “With Br₂, the alkene attacks electrophilic Br as the Br–Br bond breaks heterolytically and the transferred Br forms a bridge to both carbons; Br⁻ is released. NBS supplies electrophilic bromine under the aqueous reaction conditions.” `electrophilic-addition` is the appropriate overall tag; there is no need for a separate free-carbocation step. `backside-substitution` and `proton-transfer` are appropriate for the subsequent water pathway. **Confidence: high.**

2. `examples[0].product` and `examples[1].product` — Both names and both racemate labels are correct. **Addition:** “The trans cyclohexene adduct is the `(1R,2R)/(1S,2S)` pair, not meso: at each center the ring path toward the other substituted carbon has priority over the other ring path. The styrene adduct is the `(1R)/(1S)` pair; at C1 the order is OH > CH₂Br > phenyl > H.” The styrene product demonstrates regiochemistry but, having only one stereocenter, does not independently demonstrate anti addition. **Confidence: high.**

3. `summary`, `competes_with[0]`, and missing `fails_when` — Bromide capture is a real competitor, and the low-bromide rationale in `examples[1].notes` is reasonable. “Instead of by bromide” need not mean exclusively. **Addition:** “In water-rich media solvent capture is favored. With Br₂ in a dry, nonnucleophilic solvent, bromide capture instead favors vicinal dibromide; in an alcohol solvent, solvent capture can give a bromoether.” No special temperature or separate acid–base workup is required to explain the aqueous Br₂ example. **Confidence: high.**

4. `related` — `alkene-bromination: variant` is appropriate, as is `oxymercuration-demercuration: contrast`. **Addition to the latter note:** “The comparable step is anti opening of the mercurinium ion by water, not the subsequent replacement of Hg by H; the overall hydration is not stereospecifically anti.” For `epoxidation: contrast`, the note is correct **if the link denotes direct alkene epoxidation**: direct epoxidation and halohydrin formation followed by base-induced intramolecular SN2 closure are alternative routes to an epoxide. If the link instead denotes closure of a halohydrin itself, use `next-step`. **Confidence: high.**

## Claims I couldn't verify

The scope of the unseen `epoxidation` file, which determines the relation as noted above.
