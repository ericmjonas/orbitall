# ChatGPT (gpt-6.2-astra): review of epoxide-opening-basic

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/epoxide-opening-basic.yaml`](../../reactions/v1/epoxide-opening-basic.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 37 s (2128 input and 1379 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `outcome.stereochemistry`, `evidence[0]` — “The result is a trans or anti 1,2-difunctional product” and “Cyclic epoxides give only trans products” conflate the **course of attack** with a **product descriptor**. Backside opening is anti, but example 0 has no product cis/trans relationship; indeed, its attacked carbon is CH₂. Also, every epoxide is cyclic. **Corrected text:** “Opening is anti: the nucleophile attacks opposite the C–O bond that breaks. When the two epoxide carbons also belong to a carbocyclic ring, as in cyclohexene oxide, direct opening places the incoming group and the retained oxygen substituent trans on that ring.” The trans outcome for cyclohexene oxide is an established stereochemical observation consistent with backside attack. **Confidence: high.**

2. `outcome.regiochemistry`, `evidence[1]` — “The nucleophile attacks the less substituted, less hindered carbon” is a useful default, but “whatever the cation stability” makes it an absolute experimental claim. Substitution is a guide to steric accessibility, not a rule that excludes electronic effects, particularly with benzylic epoxides. **Corrected text:** “In ordinary unsymmetrical alkyl epoxides, anionic nucleophiles preferentially attack the more accessible carbon, usually the less substituted one. This is the steric preference expected for SN2 opening; it does not require a carbocation intermediate.” **Confidence: high.**

3. `fails_when[0]` — “The nucleophile is weak and neutral, such as water or methanol without acid or base” treats a rate limitation as failure. Neutral hydrolysis, for example, need not have zero practical conversion under all conditions. **Corrected text:** “With water or methanol alone, uncatalyzed opening is generally slow under mild conditions; acid activation or the corresponding anionic nucleophile accelerates it.” **Confidence: high.**

4. `competes_with[1]` — “With a very hindered epoxide, base-promoted rearrangement or elimination to an allylic alcohol” misleadingly suggests that hindrance alone makes this an expected competitor in NaOCH₃/CH₃OH. **Corrected text:** “Under different conditions, a sufficiently strong base, commonly a lithium amide, can isomerize a suitable epoxide to an allylic alcohol after workup. This elimination requires an appropriately situated hydrogen and is not a routine competitor in methoxide/methanol.” **Confidence: high.**

## Suggestions

1. `examples[0]`, `outcome.stereochemistry` — The stated **(R)-1-methoxypropan-2-ol is correct**. Make the distinction between retention of geometry and retention of a CIP label explicit. **Suggested addition:** “At the untouched center the priorities are O > epoxide CH₂ > CH₃ > H before opening, and OH > CH₂OCH₃ > CH₃ > H afterward. In both comparisons the CH₂ carbon outranks methyl because it is attached to O,H,H rather than H,H,H. Geometry is retained, and in this case the descriptor also remains R.” Enantiopure substrate gives a single enantiomer of the stated regioisomer. **Confidence: high.**

2. `examples[1]` — The racemic trans product is correct; anti attack explains **trans**, but symmetry explains **racemic**. **Suggested addition:** “Cyclohexene oxide is meso. Methoxide can attack either enantiotopic epoxide carbon equally in this achiral medium, giving (1R,2R)- and (1S,2S)-2-methoxycyclohexan-1-ol. At each product stereocenter, O ranks first, the ring path toward the other oxygen-bearing carbon ranks second, the other ring path third, and H fourth.” The listed NaOCH₃/CH₃OH conditions are appropriate for both examples; reflux is reasonable for the more hindered cyclohexene oxide. **Confidence: high.**

3. `steps[0]`, `steps[1]` — The sequence, SN2 transition state, and primitive tags are correct. “The oxygen leaves as an alkoxide” should not be read as loss of a separate oxygen-containing fragment, and catalytic loading applies specifically to alcoholysis in the matching alcohol. **Suggested text:** “C–O cleavage and C–OCH₃ formation occur in one backside-substitution step. The epoxide oxygen stays bonded to the *other* carbon, giving a ring-opened alkoxide. In methanol that alkoxide undergoes proton transfer, giving the alcohol and regenerating methoxide; no separate acidic workup is required for this example.” A nucleophile incorporated without regeneration is needed stoichiometrically, and an alkoxide formed in an aprotic medium generally needs a protonating workup to furnish the alcohol. **Confidence: high.**

4. `competes_with[0]`, `fails_when[1]` — Minor attack at the more substituted carbon is possible, not a fixed feature, and tertiary substitution blocks the ordinary SN2 pathway rather than every possible reaction of the epoxide. **Suggested text:** “For an unsymmetrical epoxide, attack at the other site may give a minor regioisomer; the extent depends on substrate and conditions. If both epoxide carbons are tertiary, ordinary backside substitution is strongly disfavored.” In example 1 the two sites do not give different regioisomers. **Confidence: high.**

5. `related` — All four relation types are appropriate on the supplied descriptions: acidic opening is a `contrast`, Grignard opening a `variant`, direct opening `uses` SN2, and alkene epoxidation is a plausible `previous-step`. The acid note expresses a tendency, not a universal reversal. **Suggested addition to the acid note:** “Protonation increases cationic character in the opening transition state, which can favor attack at the better charge-stabilizing carbon; steric effects still matter.” **Confidence: high.**

## Claims I couldn't verify

None.
