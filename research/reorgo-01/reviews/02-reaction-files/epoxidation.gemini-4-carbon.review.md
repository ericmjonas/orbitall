# Gemini (gemini-4-carbon): review of epoxidation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/epoxidation.yaml`](../../reactions/v1/epoxidation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 5 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

None.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit the core mechanism cleanly—peroxyacid epoxidation is a single-step reaction through one transition state (`via: {kind: transition-state, name: butterfly transition state}`), `concerted-addition` explicitly names peracid epoxidation in its definition, and `weeks.revisited: [S2-W4]` naturally bridges alkene oxidation (`S1-W10`) with epoxide chemistry (`S2-W4`). Two minor strains appear:

1. **No `chemoselectivity` / `site_selectivity` slot in `outcome`:** For a single C=C bond, constitutional `regiochemistry` is strictly not applicable because both alkene carbons bond to the same oxygen atom. Because `outcome` only allows `regiochemistry` and `stereochemistry`, polyalkene site-selectivity (`"In a molecule with two, the more electron-rich (more substituted) one reacts faster"`) has to be appended to `outcome.regiochemistry` right after `"Not applicable for one alkene."` (just as `sharpless-asymmetric-epoxidation` does), while functional-group chemoselectivity is split across `competes_with` (ketones) and `fails_when` (enones).
2. **Embedded intramolecular proton transfer in `primitives`:** In the Bartlett butterfly transition state, an internal proton shuttle (`O–H ··· O=C`) occurs synchronously with C–O bond formation. Tagging `[concerted-addition]` alone matches `vocabulary.yaml` (and `anti-dihydroxylation`), whereas `sulfide-oxidation`—which uses the analogous peroxyacid oxygen-transfer transition state—tags `[backside-substitution, proton-transfer]`; the vocabulary does not specify when synchronous internal proton transfers should be co-tagged alongside a composite primitive.

## Suggestions

1. **`steps[0].text`**
   - **Current state:** `"The alkene's π electrons attack the outer O of the peroxyacid as the weak O–O bond breaks. In the same step, the O–H proton moves to the carbonyl oxygen and the old C=O becomes the new O–H. Both C–O bonds form on one face."` — omits two of the four curved arrows needed to draw the mechanism (where the breaking O–O electrons go, and which electrons form the second C–O bond) and uses shorthand (`"the old C=O becomes the new O–H"` for the new `C–OH` group).
   - **Suggested change:** Explicitly state all four electron-pair movements of the cyclic butterfly transition state: `"The alkene's π electrons attack the outer O of the peroxyacid to form one C–O bond as the weak O–O bond breaks to form the carboxylic acid's new C=O π bond. In the same step, the old C=O π bond takes the O–H proton (becoming the new C–OH) and the O–H bonding pair (or an outer-O lone pair) attacks the other alkene carbon to form the second C–O bond on the same face."`
   - **Confidence:** high

2. **`related`**
   - **Current state:** Has five valid, reciprocal outgoing links (`anti-dihydroxylation`, `sharpless-asymmetric-epoxidation`, `syn-dihydroxylation`, `baeyer-villiger-oxidation`, `halohydrin-formation`), but omits `next-step` links to epoxide ring-opening reactions in `S2-W4`—even though `epoxide-opening-basic` already links here as `previous-step`—and leaves incoming `contrast` links from `simmons-smith-cyclopropanation`, `dichlorocarbene-cyclopropanation`, and `sulfide-oxidation` unreciprocated.
   - **Suggested change:** Add `{id: epoxide-opening-basic, relation: next-step, note: nucleophilic ring opening of the epoxide}` to reciprocate its incoming `previous-step` link, and also consider adding `epoxide-opening-acidic` and `epoxide-opening-grignard` as `next-step` (tying directly to `weeks.revisited: [S2-W4]`), plus reciprocal `contrast` links to `simmons-smith-cyclopropanation` (another concerted syn one-atom addition via a butterfly transition state), `dichlorocarbene-cyclopropanation`, and `sulfide-oxidation` (peroxyacid O-transfer to a sulfide).
   - **Confidence:** high

3. **`outcome.stereochemistry`**
   - **Current state:** `"Oxygen adds to the less hindered face, and a chiral epoxide from achiral materials forms as a racemate."`
   - **Suggested change:** Qualify steric control with `"Oxygen usually adds to the less hindered face (though a nearby hydrogen-bond donor such as an allylic OH can bind the peroxyacid and direct oxygen to the same face)..."` so the card stays consistent when students meet Henbest *syn*-epoxidation of cyclic allylic alcohols in Semester 2.
   - **Confidence:** high

4. **`examples`**
   - **Current state:** `examples[0]` (`cyclohexene` -> `cyclohexene oxide`) shows the basic transformation and `examples[1]` (`(Z)`-stilbene -> `meso` *cis*-2,3-diphenyloxirane) shows stereospecificity, but no example illustrates the polyalkene selectivity stated in `outcome.regiochemistry`, and `temperature` is omitted.
   - **Suggested change:** Consider adding an example showing selective epoxidation of the more substituted double bond in a diene with `1 equiv mCPBA` (such as `2-methylhexa-1,5-diene` or `limonene`, where the trisubstituted alkene reacts selectively over the less substituted alkene), and optionally include `temperature: 0 °C to rt` on the examples.
   - **Confidence:** high

5. **`evidence[0]`**
   - **Current state:** `"Cis and trans alkenes give cis and trans epoxides, so both C–O bonds form in one step."`
   - **Suggested change:** Clarify why stereospecificity supports concerted C–O bond formation—complete retention of alkene geometry (even in sterically congested `cis`-stilbene, and without carbocation rearrangements) rules out a stepwise pathway through a rotatable open carbocationic/zwitterionic or biradical intermediate—and consider adding that fast reaction in nonpolar solvents like `CH₂Cl₂` (which preserve the peroxyacid's intramolecular hydrogen bond, whereas H-bond-accepting solvents slow it down) supports a neutral cyclic transition state rather than ion pairs.
   - **Confidence:** high

6. **`safety`**
   - **Current state:** Notes that pure mCPBA is shock-sensitive and commercial material is diluted with water and 3-chlorobenzoic acid.
   - **Suggested change:** Consider adding that excess peroxyacid is quenched reductively (e.g., with aqueous `Na₂SO₃` or `Na₂S₂O₃`) during workup before concentrating the organic solution, to avoid concentrating active peroxides.
   - **Confidence:** high

## Claims I couldn't verify

None.
