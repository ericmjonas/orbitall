# ChatGPT (gpt-6.2-astra): review of sharpless-asymmetric-epoxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/sharpless-asymmetric-epoxidation.yaml`](../../reactions/v1/sharpless-asymmetric-epoxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 2 min 18 s (2144 input and 4486 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `examples[0].product`, `examples[0].notes` — The enantiomers assigned to the two tartrates are interchanged. **Corrected:** “(+)-DET gives **((2R,3R)-3-propyloxiran-2-yl)methanol** as the major enantiomer; (−)-DET gives the **(2S,3S)** enantiomer as major.” To check, draw C3=C2 horizontally, with CH₂OH at the lower right. The substrate is *E*, so propyl is at the upper left. Deliver O from below for (+)-DET. At C2 the priorities are **O > C3 > CH₂OH > H**: the two carbon ligands compare as [O,C,H] versus [O,H,H]. At C3 they are **O > C2 > propyl > H**. This gives *R* at both centers. The CH₂OH and propyl groups remain **trans**; the product is enantioenriched, not racemic or meso. **Confidence: high.**

2. `summary`, `outcome.stereochemistry`, `evidence[0]` — “Which face depends only on which tartrate is used” and “One enantiomer ... is major” overgeneralize a result for achiral substrates. **Corrected:** “For a given achiral, prochiral allylic alcohol, exchanging tartrate enantiomers reverses the preferred face and gives the opposite major enantiomer. For an already chiral substrate, the faces can be diastereotopic, and substrate and catalyst preferences can reinforce or oppose each other.” Reversal with the ligand is an established observation supporting a tartrate-containing oxygen-transfer species; it is not, by itself, proof of a particular Ti coordination structure. **Confidence: high.**

3. `outcome.regiochemistry` — “Only the alkene next to the OH ... reacts” turns directed **chemoselectivity** into a guarantee. **Corrected:** “A free allylic OH directs preferential epoxidation of its adjacent C=C. An isolated, nondirected C=C can often be retained; another allylic alcohol site can compete.” **Confidence: high.**

4. `steps[0]` — “Each lose a proton to an isopropoxide ... and bind to Ti in its place” gives the tartrate the same one-for-one exchange as a monohydric alcohol and conflates catalyst assembly with substrate loading. **Corrected:** “First, tartrate exchanges into the titanium alkoxide through its two alcoholic OH groups, releasing isopropanol and forming a chiral Ti–tartrate assembly, commonly modeled as dimeric. Reversible exchanges with allylic alcohol and TBHP furnish the coordinated allylic alkoxide and tert-butylperoxo group for oxygen transfer.” `ligand-exchange` and `proton-transfer` are appropriate; there is no need to specify a unique order for the two loading exchanges. **Confidence: high.**

5. `steps[2]` — The text says an alcohol “swaps in,” but the sole tag is `proton-transfer`, and exchange of product alone does not reload the oxidant. **Corrected:** “Alcoholysis of the Ti-bound product alkoxide releases the neutral epoxy alcohol. Ligand exchanges with fresh allylic alcohol and TBHP regenerate the loaded catalyst; the net reduced coproduct of TBHP is tert-butanol.” Tag `[ligand-exchange, proton-transfer]`. **Confidence: high.**

6. `fails_when[1]` — “Water is present. It destroys the catalyst” implies that any trace of water prevents reaction. **Corrected:** “Moisture hydrolyzes titanium alkoxide species and impairs activity, particularly at catalytic Ti loading. Use dry conditions and activated molecular sieves to control adventitious water.” **Confidence: high.**

7. `related[0].note` — “The racemic peroxyacid epoxidation” confuses an **achiral reagent** with a necessarily racemic outcome. **Corrected:** “Achiral peroxyacid epoxidation gives racemic product from this achiral *E* substrate, rather than favoring one enantiomer.” The `variant` relation is defensible for the same net alkene-to-epoxide transformation with a different reagent system; `contrast` would also make sense if the link is meant specifically to compare stereocontrol. **Confidence: high.**

## Suggestions

1. `outcome.stereochemistry` — The above/below signs are right, but “in a horizontal plane” does not by itself fix the orientation of the double bond **within** the drawing. **Add:** “Draw the C=C left to right on the page, with the OH-bearing carbon substituent at lower right. Above means toward the viewer, below means away. Stereospecificity preserves the alkene’s substituent relationship; enantioselectivity describes the preference between its faces.” These are separate predictions. **Confidence: high.**

2. `steps[1]` — `concerted-addition` is appropriate, but “attacks the Ti-bound peroxide oxygen” does not fully identify the bond changes. **Add:** “In the organized oxygen-transfer transition state it is the O directly bound to Ti in Ti–O–O–tBu that becomes the epoxide O. Both epoxide C–O bonds form as the O–O bond breaks; there is no freely rotating carbocation intermediate.” The epoxy alcohol is still attached through its original alcohol-derived ligand before product exchange. **Confidence: high.**

3. `examples[0].reagents`, `examples[0].solvent`, `examples[0].temperature`, `safety` — Catalytic Ti(OiPr)₄, (+)-diethyl **L**-tartrate, TBHP, 4 Å sieves, CH₂Cl₂ and −20 °C are a suitable combination. “Used as a solution” does not distinguish an organic TBHP solution from an aqueous one. **Add:** “Use activated sieves, dry solvent, catalytic tartrate in slight molar excess over Ti, and a stoichiometric amount or excess of TBHP supplied in a compatible organic solvent. After reaction, use a peroxide-safe workup that decomposes residual oxidant and removes titanium species before concentration, while avoiding conditions that open the epoxide.” **Confidence: high.**

4. `evidence[1]`, `fails_when[0]` — The importance of the free OH is an established substrate-scope observation. **Clarify:** “Loss or protection of the allylic OH generally removes the strong rate and facial-selectivity advantages of the directed reaction. This is evidence **for** coordination of an allylic alkoxide, not independent proof of the precise structure of the loaded catalyst.” It does not mean the protected alkene is intrinsically resistant to epoxidation by other methods. **Confidence: high.**

5. `competes_with` (absent), `outcome.stereochemistry` — A useful additional case is a racemic secondary allylic alcohol, not another competing mechanism for the primary alcohol shown. **Add:** “The two enantiomers of a racemic secondary allylic alcohol can react at different rates with one tartrate enantiomer. Partial conversion can therefore kinetically resolve the starting alcohol.” **Confidence: high.**

## Claims I couldn't verify

None.
