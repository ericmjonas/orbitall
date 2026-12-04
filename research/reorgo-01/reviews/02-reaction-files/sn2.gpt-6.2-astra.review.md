# ChatGPT (gpt-6.2-astra): review of sn2

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/sn2.yaml`](../../reactions/v1/sn2.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 49 s (2381 input and 1624 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `also_known_as` — It lists “Finkelstein reaction” as another name for SN2. Finkelstein halide exchange is an application of SN2, not a synonym: the azide substitution in example 0 is SN2 but is not a Finkelstein reaction. **Corrected text:** `also_known_as: [bimolecular nucleophilic substitution]`. Keep the Finkelstein name with example 1. **Confidence: high.**

2. `examples[0].notes` — “Free I⁻ displaces iodide from the product again” refers to a product named as 2-azidooctane, which contains no iodide. The rationale is sound for a *different choice of nucleophile*. **Corrected text:** “Azide is a good nucleophile and a weak base, so substitution is favored over E2. If NaI were used *instead*, the initially inverted product would be 2-iodooctane. Free iodide could then displace iodide repeatedly at C2, eroding the product’s enantiomeric purity.” **Confidence: high.**

3. `fails_when[3]` — “OH, OR or NH₂, unless it is first protonated or converted to a sulfonate” implies that conversion to a sulfonate is a general remedy for all three groups. It also leaves out the requirement that the nucleophile survive the activation conditions. **Corrected text:** “Unactivated –OH, –OR and –NH₂ are poor leaving groups. An alcohol can be converted to a sulfonate ester before substitution. Protonation can make water a leaving group from an alcohol, or an alcohol a leaving group from an ether, where the substrate and nucleophile are compatible with acidic conditions.” **Confidence: high.**

4. `fails_when[0]` and `evidence[2]` — “E2 or SN1 takes over” and “neopentyl and tertiary very slow” give the wrong picture at tertiary carbon. A neopentyl halide can undergo very slow SN2; an ordinary tertiary alkyl halide is effectively unreactive by this mechanism. Blocking SN2 does not guarantee another reaction. **Corrected text:** “For comparable simple alkyl substrates, SN2 rates generally decrease methyl > unbranched primary > secondary. Neopentyl substrates are exceptionally slow despite being primary; ordinary tertiary substrates do not undergo appreciable SN2. Depending on conditions, a tertiary substrate may undergo E2, SN1/E1, or no appreciable reaction.” **Confidence: high.**

5. `related[0].note` — “With racemization” can be read as predicting a racemate from SN1. A planar carbocation permits attack on either face, but ion pairing can make the two faces unequally accessible. **Corrected text:** “Stepwise through a carbocation; substitution at a stereocenter commonly gives partial or complete racemization rather than stereospecific inversion.” The `contrast` relation is correct. **Confidence: high.**

## Suggestions

1. `outcome.stereochemistry` and `examples[0].product` — The stated inversion and the product **(S)-2-azidooctane** are correct. **Add:** “At C2 the substrate priorities are Br > *n*-hexyl > methyl > H. In the product the directly attached azido N takes first priority, and the other priorities are unchanged. Backside displacement therefore takes the specified single (R) enantiomer to the single (S) substitution product. In general, geometric inversion need not change the R/S descriptor if the priority order changes.” **Confidence: high.**

2. `steps[0]` — The single `backside-substitution` primitive and the transition-state assignment are correct; there is no intermediate or subsequent inversion step. **Add:** “Nu and X are approximately collinear with carbon, with partial Nu–C and C–X bonds. ‘Trigonal bipyramidal’ describes the transition-state geometry, not an isolable species with five full bonds to carbon.” **Confidence: high.**

3. `evidence[1]` — The factor of two is meaningful, but “rate of racemization” needs a defined observable. **Corrected text:** “In iodide identity substitution, the observed first-order rate constant for loss of optical rotation is twice that for isotopic exchange under matched conditions. Each inversion removes one molecule from one enantiomer population and adds one to the other, changing the population difference by two.” This is an established experimental test of inversion, not a rule that racemization produces twice as many exchanged molecules. **Confidence: high.**

4. `examples[1]` — The substrate, product, precipitation argument and acetone reflux are appropriate; both alkyl halides are achiral. **Add:** “Use dry acetone so that water does not help keep the sodium bromide in solution. Heating speeds substitution; salt precipitation drives the equilibrium.” Neither example requires a separate workup to *form* the named product. For example 0, NaN₃ in DMF is appropriate; an acidic workup should not be prescribed in the presence of residual azide because it can release toxic hydrazoic acid. **Confidence: high.**

5. `outcome.regiochemistry` — The same-carbon rule is correct for direct SN2. **Add:** “With an allylic electrophile, distinguish direct SN2 from competing SN2′, in which attack occurs at the other end of the allylic system with displacement of the double bond. That is not rearrangement of an SN2 intermediate.” **Confidence: high.**

## Claims I couldn't verify

`evidence[1]` — I recognize the radioactive-iodide exchange versus loss-of-rotation experiment and its factor-of-two result. I cannot independently confirm the exact historical pairing of **2-iodooctane** with the **Hughes and Ingold** attribution. Check the primary citation before teaching that substrate and attribution as historical details.
