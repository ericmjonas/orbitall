# ChatGPT (gpt-6.2-astra): review of radical-hbr-addition

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/radical-hbr-addition.yaml`](../../reactions/v1/radical-hbr-addition.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 47 s (2336 input and 1512 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `steps[0]`, `steps[1]` — The file says that peroxide homolysis gives two **alkoxy** radicals and that an alkoxy radical takes H from HBr. That describes a dialkyl peroxide, not the **benzoyl peroxide** in both examples. Corrected text: “Initiation (`homolysis`): the O–O bond of benzoyl peroxide cleaves to give two benzoyloxy radicals, PhC(O)O•. Initiation (`atom-transfer`): a benzoyloxy radical can abstract H from HBr, giving benzoic acid and Br•. Benzoyloxy radicals can also decarboxylate; the resulting phenyl radical can abstract H from HBr to give benzene and Br•.” The original primitive tags are correct for O–O cleavage and H abstraction. **Confidence: high.**

2. `outcome.stereochemistry` — “Cyclic alkenes give cis and trans products” does not follow from the lack of stereospecificity. Cyclohexene, for example, gives bromocyclohexane, for which there is no cis/trans pair. Corrected text: “Addition is not stereospecific. H transfer can occur at either face of the nearly planar radical. When the product has substituents that can be cis or trans, as in the 1-methylcyclohexene example, both relative configurations can form; they need not form in equal amounts.” **Confidence: high.**

3. `summary`, `outcome.regiochemistry`, `steps[2]` — The file turns a useful rule for simple unsymmetrical alkenes into a general identification of “more stable” with “more substituted.” Also, the generic intermediate is named “secondary carbon radical.” It is secondary for hex-1-ene but **tertiary** for 1-methylcyclohexene. Corrected text: “Br• preferentially adds in the direction that leaves the more stabilized carbon radical. For simple alkyl-substituted alkenes this usually places Br on the less substituted carbon; resonance stabilization also matters for conjugated substrates.” Use `via: {kind: intermediate, name: carbon-centered radical}` for the generic `radical-addition` step. **Confidence: high.**

4. `related[2].note` — Radical halogenation is described as having “the same initiation and termination steps.” The usual textbook alkane halogenation starts by homolysis of the halogen–halogen bond, not by peroxide cleavage followed by H abstraction from HBr. Corrected text: “Another radical chain: both can terminate by radical coupling, but alkane halogenation typically starts by X–X homolysis and propagates by atom transfers rather than by addition to a π bond.” Keep `contrast`; the other three `contrast` relations are also appropriate. **Confidence: high.**

5. `evidence[1]` — “Stops with radical inhibitors” conflates suppression of the **radical chain** with cessation of HBr addition. An inhibitor can delay the chain until the inhibitor is consumed, and it need not stop the ionic reaction. Corrected text: “Radical initiation favors anti-Markovnikov addition, while radical inhibitors suppress that pathway. This sensitivity supports the chain mechanism.” The peroxide effect and its suppression by inhibitors in `evidence[0]` are established Kharasch–Mayo observations; they are not a guarantee of complete product reversal under every set of conditions. **Confidence: high.**

## Suggestions

1. `examples[1].product` — “1-Bromo-2-methylcyclohexane (cis and trans)” has the correct connectivity and relative configurations but omits the enantiomeric composition. Add: “With achiral reagents, **cis** is the racemic (1R,2S)/(1S,2R) pair and **trans** is the racemic (1R,2R)/(1S,2S) pair. Neither is meso.” At C1 the priority order is Br > ring path through C2 > ring path through C6 > H; at C2 it is ring path through C1 (bearing Br) > ring path through C3 > methyl > H. Br addition from either alkene face establishes C1; subsequent H transfer at C2 determines the cis/trans relationship. The ionic comparison product, 1-bromo-1-methylcyclohexane, is achiral because its two ring paths at C1 are equivalent. **Confidence: high.**

2. `examples[0].reagents`, `examples[1].reagents`, `solvent` — HBr and benzoyl peroxide in a nonpolar solvent are consistent with the intended chain, but the examples do not specify the form of HBr or how initiation is achieved. Add: “Use HBr under nonaqueous conditions in hexane, with an initiator amount of benzoyl peroxide and conditions that promote its homolysis, such as heating.” HBr, not the peroxide, is consumed stoichiometrically; no product-forming workup is required. The stated dry-benzoyl-peroxide hazard is correct. **Confidence: high.**

3. `examples[0].notes`, `competes_with` — The product assignments are correct: radical addition to hex-1-ene gives achiral 1-bromohexane, and ionic addition gives racemic 2-bromohexane. Qualify the competition: “Suppressing the chain favors the Markovnikov product **if ionic addition proceeds**; it does not itself accelerate ionic addition.” This matters in a nonpolar solvent, where inhibiting the chain can markedly slow overall conversion. **Confidence: high.**

4. `fails_when`, `summary` — “It works for HBr only” is correct **among the ordinary hydrogen halides** for this preparative radical addition. Make that scope explicit. The stated reasons for HCl and HI are correct: H abstraction from HCl by the carbon radical is unfavorable, whereas it is the **halogen-radical addition** propagation step that is unfavorable for HI. HF likewise does not sustain the analogous chain because of its strong H–F bond. **Confidence: high.**

## Claims I couldn't verify

I recognize both evidence lines as referring to established qualitative behavior, subject to the qualification above. I cannot confirm that the specific 1-methylcyclohexene/benzoyl peroxide/hexane example is a documented experiment identifying both diastereomers, rather than a chemically reasonable teaching example.
