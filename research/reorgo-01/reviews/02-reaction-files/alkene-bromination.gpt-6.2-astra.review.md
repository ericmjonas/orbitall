# ChatGPT (gpt-6.2-astra): review of alkene-bromination

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/alkene-bromination.yaml`](../../reactions/v1/alkene-bromination.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 40 s (2232 input and 1451 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “Cyclic alkenes give the racemic trans dibromide.” Anti addition specifies how the two bromines enter; it does not establish that the product is racemic. In particular, the two faces of an alkene in an enantiopure chiral ring need not be equivalent. **Corrected text:** “Anti addition to cyclohexene gives racemic trans-1,2-dibromocyclohexane. More generally, anti addition to an endocyclic double bond in an ordinary cis-cycloalkene places the bromines trans; assess whether the product is racemic from the symmetry and stereochemistry of the substrate.” **Confidence: high.**

2. `competes_with[1]` — “With alkenes that give a stabilized cation, such as styrenes, an open cation forms in part and some syn product appears.” This makes both a discrete open intermediate and a detectable syn product sound inevitable. In styrene itself, the terminal carbon becomes CH₂Br, so syn and anti addition do not even give distinguishable stereoisomers. **Corrected text:** “Substrates that stabilize positive charge at one carbon can show weaker bromonium bridging and, depending on substrate and solvent, reduced anti stereospecificity. A suitably substituted alkene, such as a β-substituted styrene of defined geometry, is needed to distinguish syn from anti addition by product analysis.” **Confidence: high.**

3. `related[3].note` — “At very low Br₂ concentration, allylic substitution wins over addition.” Low Br₂ concentration alone does not establish an allylic radical chain. **Corrected text:** “Under radical allylic bromination conditions, NBS maintains a low Br₂ concentration, favoring allylic substitution over addition for substrates with an abstractable allylic H.” Keep `contrast`. **Confidence: high.**

4. `related[4].relation` — `contrast`. The note describes a synthetic sequence, not a comparison: the vicinal dibromide is the substrate for double dehydrohalogenation. **Corrected text:** `relation: next-step`; “A suitable vicinal dibromide can undergo two eliminations with strong base to give an alkyne.” **Confidence: high.**

## Suggestions

1. `examples[0].product`, `examples[1].product`, `examples[1].notes` — All the stated product assignments are correct. **Suggested addition:** “Cyclohexene gives equal amounts of the trans-(1R,2R) and trans-(1S,2S) products. (E)-But-2-ene gives the single, achiral meso-(2R,3S) product; (2S,3R) is the same molecule numbered from the other end. (Z)-But-2-ene gives equal amounts of (2R,3R) and (2S,3S).” The CIP check is the same at each new center in both examples: Br ranks first, the path through the adjacent Br-bearing carbon second, the other carbon path third, and H last. **Confidence: high.**

2. `summary`, `examples[*].reagents`, `examples[*].solvent` — Br₂ in CH₂Cl₂ is appropriate for both examples. The summary omits the solvent condition that makes bromide the expected trapping nucleophile, and “Cl₂ reacts the same way” is best restricted to the usual pathway rather than read as a guarantee of identical stereospecificity. **Suggested text:** “In a non-nucleophilic solvent such as CH₂Cl₂, Br₂ normally adds anti to give a vicinal dibromide. Cl₂ can analogously give a vicinal dichloride.” The net addition consumes one equivalent of Br₂ per double bond; neither example requires a catalyst or a product-forming workup. **Confidence: high.**

3. `steps[0]`, `steps[1]` — The order, intermediate, and primitive tags are correct. **Suggested addition:** “As the alkene π electrons form a C–Br bond, the Br–Br bonding pair goes to the departing bromide and a lone pair on the attacked Br forms the bridge to the other alkene carbon. In the second step, bromide attack breaks the bridge C–Br bond at the attacked carbon.” This makes clear that bromide loss is part of the first electrophilic addition, not prior dissociation of Br₂ into free Br⁺ and Br⁻. **Confidence: high.**

4. `competes_with[0]` — Solvent capture is correct but stops short of explaining how the neutral product forms. **Suggested addition:** “Attack by H₂O or ROH opens the bromonium ion from the back; deprotonation of the resulting oxonium ion gives a bromohydrin or β-bromo ether. In an unsymmetrical bromonium ion, solvent generally attacks the carbon with greater positive character, often the more substituted carbon.” This regiochemical distinction matters for solvent capture even though it does not distinguish products when both groups added are Br. A separate `fails_when` field is not necessary to make this point. **Confidence: high.**

5. `evidence[0]`, `evidence[1]` — Both lines describe established results: the but-2-ene stereochemical comparison, and direct characterization of bromonium ions by NMR in strongly acidic media and as an isolable salt in the hindered adamantylideneadamantane system. **Suggested addition:** “The butene products argue against a freely rotating open carbocation. The spectroscopic and salt studies independently establish that bridged bromonium ions exist; they are not direct observations of the transient intermediate in the butene experiment.” **Confidence: high.**

## Claims I couldn't verify

None.
