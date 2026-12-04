# Gemini (gemini-4-carbon): review of acid-chloride-alcoholysis

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/acid-chloride-alcoholysis.yaml`](../../reactions/v1/acid-chloride-alcoholysis.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 45 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`summary`**
   - **What it says:** `"An amine base (Et₃N or pyridine) takes up the HCl. The alcohol is the nucleophile; the base is not."`
   - **What is wrong:** Grouping `pyridine` with `Et₃N` and stating `"the base is not"` a nucleophile is mechanistically false for pyridine and directly contradicts `evidence[1]` in the same file (`"With pyridine or DMAP, the N-acylpyridinium salt forms and can be observed, showing that these bases can also act as nucleophilic catalysts"`). Unlike sterically hindered `Et₃N`, unhindered `pyridine` attacks the acid chloride faster than a neutral alcohol does to generate a reactive *N*-acylpyridinium chloride intermediate (`[RCO–NC₅H₅]⁺ Cl⁻`), which the alcohol then attacks; pyridine serves *both* as a nucleophilic catalyst and as the stoichiometric Brønsted base that binds `HCl` at the end (Clayden, 2nd ed., Ch. 10, pp. 204–205). What is true of both `Et₃N` and `pyridine` is that neither has an N–H proton, so neither can form a stable neutral amide product.
   - **Specific correction:** Rewrite those two sentences to distinguish Brønsted-only vs nucleophilic amine bases—for example: `"A stoichiometric amine base (Et₃N or pyridine) takes up the HCl and, having no N–H proton, cannot form a stable amide. Hindered Et₃N acts only as a Brønsted base while the alcohol is the nucleophile, whereas pyridine (or catalytic DMAP) also acts as a nucleophilic catalyst via an N-acylpyridinium ion."`
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model the core transformation well overall, with **`minor-strain`** in four places:

1. **Single linear `steps` array vs conditioned pathways (`Et₃N` vs `pyridine`/`DMAP` vs ketene elimination):** Alcoholysis of acid chlorides proceeds by direct alcohol attack under `Et₃N` (for non-enolizable `PhCOCl`), by a two-stage nucleophilic-catalysis cycle through an *N*-acylpyridinium intermediate with `pyridine` or catalytic `DMAP`, and often by E2/E1cB elimination to a ketene (`R₂C=C=O`) when `Et₃N` reacts with α-CH alkanoyl chlorides. Because `steps` can represent only one linear pathway, `evidence[1]` ends up citing an observable intermediate (*N*-acylpyridinium salt) that never appears in `steps`, and `summary` conflated the `Et₃N` and `pyridine` regimes.
2. **Bimolecular coupling partners in `examples[*]` (`substrate` vs `reagents`):** Because `example.substrate` is a single string rather than a structured substrate list, the alcohol coupling partner is placed in `substrate` in `examples[0]` (`"benzoyl chloride and (R)-butan-2-ol"`, `reagents: [Et₃N]`) but in `reagents` in `examples[1]` (`substrate: "benzoyl chloride"`, `reagents: [MeOH, Et₃N]`).
3. **No `chemoselectivity` field under `outcome`:** `outcome` requires only `regiochemistry` (here `"Not applicable."`) and `stereochemistry`, leaving nowhere structured to record the key reactivity/chemoselectivity hierarchy (`NH₂ > primary OH > secondary OH ≫ tertiary OH`) taught alongside acyl substitution in `S2-W9` and `S2-W14`.
4. **Ambiguity of `via` ("goes through or ends at"):** `steps[0]` and `steps[1]` use `via` to name the product intermediate formed at the end of each step (`tetrahedral intermediate` and `protonated ester (oxonium ion)`), whereas sibling `acid-chloride-aminolysis` puts `via` on `steps[0]` and omits `via` on `steps[1]`—a minor inconsistency invited by `via` meaning either a transition state traversed or an intermediate reached. The elementary `primitives` (`nucleophilic-addition`, `tetrahedral-collapse`, `proton-transfer`) themselves fit cleanly.

## Suggestions

1. **`steps[1]` and `steps[2]`**
   - **Current state:** `steps[1]` collapses the zwitterionic tetrahedral intermediate `R–C(O⁻)(Cl)(O⁺HR')` by expelling `Cl⁻` first (`via: {kind: intermediate, name: protonated ester (oxonium ion)}`), and `steps[2]` then has `Et₃N` deprotonate that oxonium ion.
   - **Suggested change:** While Clayden (p. 200, without added base) and McMurry draw `[nucleophilic-addition -> tetrahedral-collapse -> proton-transfer]`, expelling `Cl⁻` before proton transfer directly produces the unstabilized *alkoxy*-protonated ester `R–C(=O)–O⁺(H)R'` ($\text{p}K_\text{a} < -10$, even more acidic than the carbonyl-protonated tautomer at $\text{p}K_\text{a} \approx -6.5$) in the presence of stoichiometric `Et₃N` ($\text{p}K_{\text{aH}} \approx 10.7$). Per Grossman's acid–base criteria in basic media, consider swapping `steps[1]` and `steps[2]` so `Et₃N` deprotonates the zwitterionic tetrahedral intermediate first (`[proton-transfer]` -> anionic tetrahedral intermediate `R–C(O⁻)(Cl)(OR')`), followed by `[tetrahedral-collapse]` expelling `Cl⁻` to give the neutral ester directly (or noting that `Et₃N` can provide general-base assistance during addition/before collapse).
   - **Confidence:** high

2. **`examples[0].reagents` and `examples[1].reagents`**
   - **Current state:** `reagents: [Et₃N]` in `examples[0]` and `reagents: [MeOH, Et₃N]` in `examples[1]`, while `examples[0].notes` states `"DMAP is often added as a catalyst."`
   - **Suggested change:** Specify `Et₃N (at least 1 equiv)` (or note in `summary`/`fails_when` that a full equivalent of `Et₃N` is consumed as `Et₃NH⁺Cl⁻`), so students clearly distinguish the stoichiometric HCl scavenger (`Et₃N`) from a catalytic nucleophilic acyl-transfer agent (`DMAP`).
   - **Confidence:** high

3. **`competes_with`**
   - **Current state:** Lists only `"Hydrolysis to the carboxylic acid by any water present."`
   - **Suggested change:** Add base-promoted α-dehydrochlorination to a **ketene** (`R₂C=C=O`) when an acid chloride bearing α-hydrogens reacts with `Et₃N` (which racemizes α-stereocenters on the acid chloride or gives ketene dimerization/by-products with slow alcohols; benzoyl chloride in the examples avoids this because it has no α-protons), and/or preferential *N*-acylation if an unprotected primary or secondary amine is present in the substrate.
   - **Confidence:** high

4. **`evidence[0]`**
   - **Current state:** `"An enantiopure secondary alcohol gives an ester of the same configuration, and saponification gives back the same alcohol, so the alcohol's C–O bond is never broken."`
   - **Suggested change:** Recovering the starting alcohol enantiomer after acylation + saponification on its own could in principle result from double inversion; briefly mention either `¹⁸O`-labeling (`R'¹⁸OH` retains `¹⁸O` in the ester) or correlation via Phillips–Kenyon stereochemical cycles (comparing direct *O*-acylation against tosylation + carboxylate SN2, which gives the opposite ester enantiomer) so students see how double inversion is rigorously excluded.
   - **Confidence:** high

5. **`related[4]` and missing `related` links**
   - **Current state:** `related[4]` links to `sulfonate-ester-formation` as `variant` (`"the same idea at sulfur, also with retention at the alcohol carbon"`), with no reciprocal link in `sulfonate-ester-formation.yaml`; no links exist to `mitsunobu-reaction` or `ester-saponification`.
   - **Suggested change:**
     - Consider changing `related[4]` (`sulfonate-ester-formation`) from `variant` to `contrast` (and adding the reciprocal `contrast` link in `sulfonate-ester-formation.yaml`), since sulfonylation turns `OH` into an `SN2` leaving group for C–O cleavage whereas carboxylic esterification gives an acyl derivative that reacts at `C=O` rather than undergoing `SN2` at carbon.
     - Add `{id: mitsunobu-reaction, relation: contrast, note: converts an alcohol and carboxylic acid to the inverted ester by SN2}`, which directly connects to `examples[0].notes` (`"Contrast with SN2 at the same carbon, which would invert it"`), and consider `{id: ester-saponification, relation: next-step, note: cleaves the ester back to the alcohol with retention}`, which is invoked in `evidence[0]`.
   - **Confidence:** medium

6. **`safety`**
   - **Current state:** Omitted.
   - **Suggested change:** Add a concise teaching-lab hazard item noting that acid chlorides (including benzoyl chloride and volatile alkanoyl chlorides) are corrosive lachrymators that react exothermically with water and alcohols to evolve `HCl`, so reactions are mixed slowly at `0 °C` in a fume hood.
   - **Confidence:** medium

## Claims I couldn't verify

None.
