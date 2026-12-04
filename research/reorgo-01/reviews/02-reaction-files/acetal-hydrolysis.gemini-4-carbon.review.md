# Gemini (gemini-4-carbon): review of acetal-hydrolysis

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/acetal-hydrolysis.yaml`](../../reactions/v1/acetal-hydrolysis.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 15 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `acetal-hydrolysis` with minor strain in three places:

1. **Overlapping primitive boundaries around oxocarbenium and protonated-carbonyl intermediates (`steps[1].primitives`, `steps[2].primitives`, `steps[4].primitives`).** `vocabulary.yaml` defines `heterolysis` (*"a leaving group departing to give a cation"*) alongside `tetrahedral-collapse` (*"a tetrahedral intermediate reforms the π bond and expels a leaving group"*), and `cation-capture` (*"a nucleophile bonds to a carbocation or other cationic intermediate"*) alongside `nucleophilic-addition` (*"a nucleophile ... adds to a π acceptor (C=O, C=N...)"*). Because `R₂C=O⁺R'` and `R₂C=O⁺H` are simultaneously cations and `C=O⁺` π acceptors, identical arrow-pushing events get tagged differently across the corpus: `steps[4]` here tags expulsion of `ROH` from a protonated hemiacetal to give `R₂C=O⁺H` as `heterolysis`, whereas `acid-catalyzed-ester-hydrolysis` (`steps[3]`), `fischer-esterification` (`steps[3]`), and `dibal-ester-reduction` (`steps[3]`, also on a hemiacetal) tag the analogous expulsion to `C=O⁺H`/`C=O` as `tetrahedral-collapse`. Likewise, `steps[2]` here (and `acetal-formation` `steps[5]`) tags addition to `R₂C=O⁺R'` as `cation-capture`, whereas `acetal-formation` (`steps[1]`) tags addition to `R₂C=O⁺H` — which `acetal-formation` (`steps[0]`) itself names `protonated carbonyl (oxocarbenium ion)` — as `nucleophilic-addition`. Clarifying in `vocabulary.yaml` which primitive governs additions to and expulsions toward protonated `C=O⁺H`/`C=O⁺R`/`C=N⁺R₂` species would eliminate this ambiguity.
2. **Multi-primitive step bundling and one `via` per step (`steps[4]`).** Although `vocabulary.yaml` describes primitives as single elementary events rather than multistep pathways, `step.primitives` permits bundling sequential steps into one entry with only one `via` slot. Bundling `primitives: [proton-transfer, heterolysis]` in `steps[4]` hides the protonated-hemiacetal/protonated-carbonyl `via` and makes the 6-step mechanism asymmetric with 7-step `acetal-formation`, despite `summary` stating *"It is the reverse of acetal formation, step by step"*.
3. **Unidirectional `steps`, `outcome` fields, and `related` relations for deprotections (`steps`, `outcome`, `related[2]`).** Every step is a mobile equilibrium (`⇌`) shifted by excess water, which `steps` can express only in prose. `outcome` requires `regiochemistry` and `stereochemistry` (both `"Not applicable"` at the acetal carbon) but has no `chemoselectivity` field for the acid-labile / base-and-hydride-stable orthogonality that makes acetals core protecting groups. Finally, `related[2]` (`lialh4-ester-reduction`, *"the reaction the acetal was put on to survive in the example"*) has to stretch `contrast` because `previous-step` means *"usually comes before, making this reaction's starting material"* and `vocabulary.yaml` lacks a relation for an orthogonal reaction survived by a protecting group.

## Suggestions

1. **`steps[4]`**
   - **Current state:** Bundles protonation and C–O cleavage into one step (`primitives: [proton-transfer, heterolysis]`, *"The remaining OR oxygen is protonated and leaves as an alcohol, pushed out by the OH lone pair. This gives the protonated carbonyl."*) with no `via`.
   - **Suggested change:** Split `steps[4]` into two elementary steps — (a) `primitives: [proton-transfer]`, *"The acid protonates the remaining OR oxygen of the hemiacetal."* and (b) `primitives: [heterolysis]` (or `[tetrahedral-collapse]`, if standardized across carbonyl files), *"The protonated alkoxy group leaves as an alcohol, pushed out by the OH lone pair."*, with `via: {kind: intermediate, name: protonated carbonyl (oxocarbenium ion)}`. This matches `steps[0]`–`steps[1]` in the first half of the mechanism and makes the 7-step sequence the exact step-by-step reverse of 7-step `acetal-formation`.
   - **Confidence:** `high`

2. **`examples[0].product` and `summary`**
   - **Current state:** `examples[0].product` gives only `4-(hydroxymethyl)cyclohexan-1-one`, omitting the cleaved ethylene glycol co-product, and `summary` says *"into the aldehyde or ketone and the alcohol"*.
   - **Suggested change:** Change `examples[0].product` to `4-(hydroxymethyl)cyclohexan-1-one and ethane-1,2-diol (ethylene glycol)` (paralleling `acid-catalyzed-ester-hydrolysis`, `benzoic acid and ethanol`) and clarify *"two equivalents of the alcohol (or a diol)"* in `summary` so students track mass balance on S1-W12 mechanism and product-prediction problems.
   - **Confidence:** `high`

3. **`examples` (add a chiral diol acetonide example)**
   - **Current state:** The single worked example (`examples[0]`) is achiral in both fragments, so `examples` neither illustrates `outcome.stereochemistry` (*"any stereocenter in the released alcohol keeps its configuration"*) nor shows the other major synthetic application of acetal hydrolysis: deprotecting an acetonide-protected 1,2-diol.
   - **Suggested change:** Add `examples[1]` with `shows: removing an acetonide protecting group from a chiral 1,2-diol with retention of configuration`, `substrate: (4R,5R)-2,2,4,5-tetramethyl-1,3-dioxolane`, `product: (2R,3R)-butane-2,3-diol and propan-2-one (acetone)`, `reagents: [dilute aqueous HCl or aqueous AcOH]`, `solvent: THF and water`, noting that cleavage of only the `C(acetal)–O` bonds leaves both `(R)` stereocenters untouched.
   - **Confidence:** `high`

4. **`related` (add `acid-catalyzed-ester-hydrolysis` and `ether-cleavage-hx`)**
   - **Current state:** `acid-catalyzed-ester-hydrolysis` links here as `contrast` without a reciprocal link back, and `ether-cleavage-hx` is not linked.
   - **Suggested change:** Add two `contrast` links:
     - `id: acid-catalyzed-ester-hydrolysis`, `relation: contrast`, `note: also driven by aqueous acid and excess water, but water adds before the leaving group departs, and esters also hydrolyze in base` (restoring reciprocity).
     - `id: ether-cleavage-hx`, `relation: contrast`, `note: ordinary ethers lack a second geminal oxygen to stabilize an oxocarbenium ion, so dilute HCl leaves them untouched and concentrated HBr or HI with heat is needed`.
   - **Confidence:** `high`

5. **`competes_with` and `evidence`**
   - **Current state:** `competes_with` mentions only cleavage of other acid-sensitive groups; `evidence` cites first-order acid dependence, the large negative Hammett `ρ`, and retention of configuration in an optically active alcohol.
   - **Suggested change:** Add a bullet to `competes_with` noting that strong or prolonged aqueous acid can enolize the deprotected aldehyde or ketone (epimerizing α-stereocenters or causing aldol side reactions), which is why mild conditions such as catalytic `PPTS` or `p-TsOH` in wet acetone or aqueous `AcOH` are often used. Optionally mention `H₂¹⁸O` labeling in `evidence` (`¹⁸O` enters only the regenerated carbonyl oxygen and not the released alcohol, independently proving `C(acetal)–O` cleavage).
   - **Confidence:** `high`

## Claims I couldn't verify

None.
