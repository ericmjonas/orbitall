# ChatGPT (gpt-6.2-astra): review of oxymercuration-demercuration

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/oxymercuration-demercuration.yaml`](../../reactions/v1/oxymercuration-demercuration.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 52 s (2511 input and 1458 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “A new stereocenter forms as a racemate” confuses a stereocenter with a product mixture and is not a general rule. The racemates in the two examples arise from reaction at the two enantiotopic faces of the **alkene**, not from scrambling during demercuration: the carbon losing Hg becomes a methyl group in both examples. **Corrected text:** “Water normally opens the mercurinium ion anti to Hg. Radical demercuration need not retain configuration at the carbon that bore Hg, so the net hydration is not stereospecific. If an achiral substrate gives a product with one stereocenter under these achiral conditions, the product is racemic. A substrate with an existing stereocenter can instead give diastereomers in unequal amounts.” **Confidence: high.**

2. `related[3]` — `variant` identifies Hg²⁺-catalyzed alkyne hydration as the same reaction on another substrate class. It is a useful comparison, but it does not use the defining borohydride demercuration step: protonolysis regenerates the mercury catalyst, and the enol tautomerizes. **Correction:** `relation: contrast`; `note: Both use electrophilic Hg(II) in hydration, but alkyne hydration is catalytic in Hg(II) and gives a carbonyl compound via an enol, without NaBH₄.` The other four `contrast` links fit their notes. **Confidence: high.**

3. `summary`, `steps[1]`, `evidence[0]` — “Nothing rearranges,” “can't rearrange,” and “so no free carbocation forms” overstate both the prediction and the evidence. The important prediction is the absence of the **usual carbocation 1,2-shifts**, not a guarantee against every skeletal change at every stage. An unrearranged product supports the mechanism; it does not by itself prove the structure of the intermediate. **Corrected text:** “Water traps the bridged electrophilic intermediate without forming the freely rearranging carbocation invoked in acid hydration. The unrearranged alcohol from 3,3-dimethylbut-1-ene supports this distinction.” **Confidence: high.**

## Suggestions

1. `examples[0–1]` — Both substrate–product assignments and both `(±)` labels are correct. **Addition:** “In hexan-2-ol the C2 priorities are OH > *n*-butyl > methyl > H; in 3,3-dimethylbutan-2-ol they are OH > *tert*-butyl > methyl > H. Each product is a mixture of the (2R) and (2S) enantiomers.” Neither terminal alkene has an E/Z designation. The acid-hydration comparison is sound: a methyl shift gives a tertiary cation leading to 2,3-dimethylbutan-2-ol. **Confidence: high.**

2. `outcome.regiochemistry`, `steps[0–2]` — The sequence, intermediates, and tags are appropriate for the examples. `backside-substitution` describes opening opposite the bridge, not displacement at a free carbocation. **Addition:** “For ordinary unsymmetrical alkyl-substituted alkenes, water preferentially attacks the more substituted end of the polarized bridge. More generally, look for the end better able to stabilize positive charge; selectivity need not be complete.” Water or acetate can accept the oxonium proton. **Confidence: high.**

3. `steps[3]` — The tags fit a commonly drawn radical model, but “takes an H atom from mercury hydride, giving the alcohol and Hg metal” leaves the H donor and the fate of its radical fragment ambiguous. **Corrected text:** “In a radical-chain model, hydride transfer gives an organomercury hydride, RHgH. Once R• is generated, R• can abstract H from RHgH to form RH and RHg•; RHg• fragments to Hg(0) and R•.” This distinguishes H-atom transfer from the step releasing metal, without presenting the chain as the unique microscopic pathway. **Confidence: medium.**

4. `evidence[1–2]` — Trans hydroxymercurials from ordinary cycloalkenes are established evidence for anti opening. Loss of stereospecificity in reductive demercuration is also established, but the NaBD₄ line omits what makes the experiment diagnostic. **Corrected text:** “Start with a stereochemically defined hydroxymercurial for which the two faces at the Hg-bearing carbon are distinguishable in the labeled product. Finding D both cis and trans to OH shows that replacement of Hg is not stereospecific, consistent with a carbon radical.” This does not require equal amounts of the two products. **Confidence: high.**

5. `examples[*].reagents`, `fails_when`, `safety` — Aqueous THF followed by NaBH₄ in aqueous NaOH is a standard sequence; no special temperature or stereochemistry-determining workup is missing. **Addition:** “Use stoichiometric Hg(OAc)₂, not catalytic Hg²⁺, and complete oxymercuration before adding borohydride. An aldehyde or ketone may also be reduced: this is a failure of chemoselectivity, not necessarily of alkene hydration. Collect elemental mercury as well as mercury-contaminated liquids and solids as hazardous waste.” **Confidence: high.**

6. `competes_with[0]` — Alcohol capture is correct. **Clarification:** “In an alcohol solvent, ROH can open the bridge instead of water. Deprotonation gives an alkoxymercurial; subsequent demercuration gives the mercury-free ether.” **Confidence: high.**

## Claims I couldn't verify

`evidence[2]` gives no substrate or source. I recognize the stereochemical result it invokes, but cannot identify a specific experiment from the description or verify that its starting organomercurial was obtained stereochemically pure.
