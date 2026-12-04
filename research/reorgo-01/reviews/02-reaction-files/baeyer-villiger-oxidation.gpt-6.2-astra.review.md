# ChatGPT (gpt-6.2-astra): review of baeyer-villiger-oxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/baeyer-villiger-oxidation.yaml`](../../reactions/v1/baeyer-villiger-oxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 41 s (2309 input and 1248 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `outcome.regiochemistry` — “The group that migrates is the one best able to carry positive charge” makes an electronic preference into a selection rule. The listed aptitude order is a useful guide for simple ketones, but aryl aptitude depends strongly on substitution, and in a rigid substrate the electronically preferred bond may not be aligned for migration. **Corrected text:** “Oxygen is inserted between the carbonyl carbon and the migrating group. Of the groups able to achieve the required antiperiplanar alignment, the better able to stabilize developing positive charge generally migrates preferentially. For simple alkyl groups the usual order is tertiary > secondary > primary > methyl; electron-donating substituents favor aryl migration.” **Confidence: high.**

2. `outcome.regiochemistry` — “Hydrogen migrates readily, so aldehydes give carboxylic acids” omits a regioselectivity alternative. Hydride migration is usual, not obligatory; sufficiently electron-rich aryl groups can migrate instead. **Corrected text:** “Aldehydes usually undergo hydride migration to give carboxylic acids. Competing migration of the carbon substituent gives a formate ester, an important possibility for electron-rich aromatic aldehydes.” **Confidence: high.**

3. `fails_when[0]` — A more reactive site can consume the peracid, but that does not mean the Baeyer–Villiger oxidation cannot take place. What may fail is *selective* ketone oxidation with the other site intact. **Corrected text:** “Selective Baeyer–Villiger oxidation can fail when another site, such as an electron-rich alkene, sulfide, or oxidizable amine, reacts preferentially with the peracid.” The existing `competes_with` entries correctly describe competing pathways. **Confidence: high.**

## Suggestions

1. `steps[0–3]` — The steps and primitives describe a valid acid-assisted pathway. The first two entries leave the proton bookkeeping implicit, which can suggest that the peracid must first protonate the ketone in a separate equilibrium. **Suggested addition:** “The terminal peroxide oxygen attacks the carbonyl carbon. Proton transfer can accompany addition; the neutral Criegee intermediate has the connectivity R¹R²C(OH)–O–O–C(=O)R³. It is the **migrating C–C bond** that aligns antiperiplanar to the breaking O–O bond. Migration, O–O cleavage, and carbonyl re-formation are concerted, not successive steps through a carbocation.” The final deprotonation is consistent with the carboxylate-leaving pathway drawn. **Confidence: high.**

2. `examples[0].product` — The named racemic lactone is correct for preferential migration of the methyl-bearing ring carbon. A single product entry could imply exclusive regioselectivity. **Suggested text:** “Favored regioisomer: (±)-7-methyloxepan-2-one. Migration of the other adjacent ring carbon would give (±)-3-methyloxepan-2-one.” These are constitutional isomers; the two enantiomers of the favored product are not the two migration alternatives. **Confidence: high.**

3. `outcome.stereochemistry`, `examples[1].notes` — Retention is correct, and the specified \(S\) substrate does give the \(S\) acetate by retention; the unchanged descriptor should not itself be taught as the rule. **Suggested addition:** “Retention describes geometry at the migrating carbon, not necessarily retention of its CIP descriptor. Here the ketone priorities are C(=O)CH₃ > phenyl > methyl > H: the carbonyl carbon compares as [O,O,C], versus [C,C,C] for the phenyl ipso carbon. In the acetate the order is OAc > phenyl > methyl > H. Thus retention gives (S)-1-phenylethyl acetate.” **Confidence: high.**

4. `examples[0–1].reagents`, `safety` — mCPBA in CH₂Cl₂ is a standard choice; no separate acid catalyst or special temperature is intrinsically required. The safety line correctly warns about pure mCPBA but omits the practical consequence. **Suggested addition:** “Allow one equivalent of active peracid per ketone oxidation, accounting for the assay of commercial, typically water-wetted mCPBA. Room temperature is a common starting condition. Do not dry the reagent; quench residual peroxide, for example with aqueous sulfite, before concentrating the product solution.” **Confidence: high.**

5. `evidence[0–2]` — All three are recognizable experimental observations. The isotope result concerns oxygen provenance, the retention result concerns stereochemical integrity, and the aryl trend concerns *migration*, not necessarily the overall oxidation rate. **Suggested clarification:** “In labeling experiments without appreciable oxygen exchange, the ketone oxygen is retained as the ester carbonyl oxygen, inconsistent with a symmetric intermediate that makes the two oxygens equivalent. Stereospecific retention argues against a freely equilibrating carbocation. Preferential migration of electron-rich aryl groups supports **partial positive-charge development in the migration transition state**, not formation of an aryl cation.” **Confidence: high.**

## Claims I couldn't verify

None.
