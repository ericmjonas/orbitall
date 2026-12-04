# ChatGPT (gpt-6.2-astra): review of nabh4-reduction

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/nabh4-reduction.yaml`](../../reactions/v1/nabh4-reduction.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 42 s (2429 input and 1373 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `fails_when[0]` — Listing acids among the groups that “survive” conflates *not being reduced* with *being compatible with the reagent*. A free carboxylic acid consumes borohydride with H₂ evolution. The carboxyl group can be recovered on acidic workup, but its presence matters if the goal is to reduce a ketone elsewhere in the molecule. **Corrected text:** “Under ordinary cold alcoholic conditions, NaBH₄ reduces aldehydes and ketones while normally leaving esters, amides, nitriles and nitro groups unreduced. Free carboxylic acids react with the reagent by protonolysis rather than undergoing useful reduction to alcohols.” The recommendation to choose another reductant when one of the listed groups is the *target* is sound. **Confidence: high.**

2. `steps[1]` — The step says that protonating “the alkoxide” releases the alcohol, but `steps[0].via` specifies an **alkoxyborate**. Those are not the same intermediate: in the latter, the product oxygen is still bonded to boron. Proton transfer alone does not account for cleavage of that bond. **Corrected text:** “Alkoxyborohydride intermediates can transfer remaining B–H hydrides to further carbonyl molecules. Alcoholysis in methanol or hydrolysis on workup cleaves B–O bonds and releases the alcohol.” Use `[ligand-exchange, proton-transfer]` for release from the borate. The `[nucleophilic-addition]` tag in `steps[0]` and the theoretical maximum of four hydride transfers are correct. **Confidence: high.**

3. `outcome.regiochemistry` — “Mainly the 1,2-adduct but also some 1,4-reduction” predicts a particular ordering and a mixture for an unspecified enone. Neither is assured. **Corrected text:** “With α,β-unsaturated ketones, 1,2-reduction gives an allylic alcohol. Conjugate reduction can compete; its importance depends on substrate and conditions. The saturated ketone resulting from conjugate reduction can itself be reduced to a saturated alcohol.” **Confidence: high.**

4. `outcome.stereochemistry` — “In cyclohexanones” is too general, and an equatorial alcohol is not necessarily a distinct diastereomer. Unsubstituted cyclohexanone gives just cyclohexanol; its axial and equatorial OH conformers interconvert by ring inversion. **Corrected text:** “In a chair-biased substituted cyclohexanone such as 4-tert-butylcyclohexanone, a small hydride donor often favors axial approach, placing OH equatorial in the preferred product chair. Substituents that hinder that approach can change the preference.” **Confidence: high.**

## Suggestions

1. `examples[0]` — The substrate, product, conditions and `(±)` designation are correct. **Addition:** “The ketone is reduced while the methyl ester remains intact. At the new stereocenter the priorities are OH > aryl > methyl > H. Attack on the two enantiotopic faces under these achiral conditions gives equal amounts of the \(R\) and \(S\) alcohols.” No alkene geometry or meso assignment is involved. **Confidence: high.**

2. `examples[1]` — The major/minor assignments and the L-Selectride comparison are correct for this substrate. **Addition:** “With tert-butyl equatorial, axial delivery places the *new H* axial and OH equatorial. The resulting diequatorial 1,4-isomer is trans; the cis isomer has axial OH in its preferred chair. These are achiral diastereomers, not an enantiomeric pair.” **Confidence: high.**

3. `examples`, `competes_with[0]`, `safety[0]` — Methanol at 0 °C and ethanol are suitable for the respective NaBH₄ examples. Solvent protonolysis and H₂ evolution are real; a fixed excess is not a mechanistic requirement. **Addition:** “Allow for loss of reducing capacity in protic solvent. Use a controlled aqueous workup to destroy residual reagent and hydrolyze borates; allow for flammable H₂ evolution, especially on acidification.” **Confidence: high.**

4. `evidence[0]` — The isotope placements are the established diagnostic pattern for a simple carbonyl without competing isotope exchange, but the two labels are not equally persistent. **Addition:** “NaBD₄ supplies D to the former carbonyl carbon. In CH₃OD the alcohol can bear O–D before workup, but this D is exchangeable and can be lost on ordinary aqueous workup. O–D therefore reports the exchangeable proton source, not the detailed sequence of borate cleavage.” `evidence[1]` describes a real reagent-size effect, illustrated by `examples[1]`; it is consistent with facially selective delivery, not proof of a unique transition-state structure. **Confidence: high.**

5. `related[2].note`, `related[3].note` — All four `contrast` relations are appropriate. The last two notes could distinguish *preference* from *exclusivity* and make the enone comparison explicit. **Corrected text for the notes:** “Common reductive-amination reagents preferentially reduce the iminium species over the parent carbonyl under suitable conditions”; “Grignard reagents commonly deliver carbon to an enone by 1,2-addition; Luche conditions (NaBH₄/CeCl₃ in alcohol) favor 1,2-delivery of hydride to give an allylic alcohol.” “Cleanly” should not be taken as a substrate-independent guarantee. **Confidence: high.**

## Claims I couldn't verify

Neither evidence line identifies a particular experiment or publication. I recognize both chemical observations, but cannot verify a specific experimental source for the paired labeling runs or for an unspecified series of substituted cyclohexanones.
