# ChatGPT (gpt-6.2-astra): review of epoxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/epoxidation.yaml`](../../reactions/v1/epoxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 40 s (2291 input and 1406 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `evidence[0]` — “Cis and trans alkenes give cis and trans epoxides, **so** both C–O bonds form in one step.” The stereochemical observation is established, and the concerted mechanism is accepted, but the observation alone does not prove concertedness. It argues against an intermediate that can rotate about the former double bond before ring closure. **Correction:** “Retention of alkene geometry supports concerted oxygen transfer: cis substituents remain cis, and trans substituents remain trans.” **Confidence: high.**

2. `outcome.regiochemistry` — “The more electron-rich (more substituted) one reacts faster” equates electron richness with substitution and makes a general trend into a rule. **Correction:** “There is no regiochemical choice across a single C=C bond: the same O bonds to both carbons. Among different C=C bonds, an electrophilic peroxyacid generally favors the more electron-rich one. Greater alkyl substitution is a useful predictor for otherwise similar alkenes; other electronic effects, steric accessibility and directing groups can change the preference.” **Confidence: high.**

3. `outcome.stereochemistry` — “Oxygen adds to the less hindered face” conflates **syn addition**, which is stereospecific, with **facial preference**, which is substrate-dependent. For instance, hydrogen bonding to an allylic OH can direct a peroxyacid to the OH-bearing face. **Correction:** “Both C–O bonds form on the same face. When the faces are diastereotopic, the less hindered face is often favored unless a directing interaction favors the other. Enantiotopic faces react equally under achiral conditions.” **Confidence: high.**

4. `competes_with[0]` — “A buffer such as NaHCO₃ prevents it” promises complete protection. **Correction:** “The carboxylic acid by-product can promote nucleophilic opening of acid-sensitive epoxides. NaHCO₃ neutralizes acid and helps suppress opening.” **Confidence: high.**

5. `competes_with[1]` — “Though more slowly” gives an unconditional rate ordering for Baeyer–Villiger oxidation versus epoxidation. **Correction:** “A ketone can also undergo Baeyer–Villiger oxidation. Epoxidation of an electron-rich alkene is often favored, but selectivity depends on both the alkene and the ketone.” **Confidence: high.**

## Suggestions

1. `steps[0]` — The terminal oxygen, proton acceptor, butterfly transition state and `concerted-addition` tag are correct. “The old C=O becomes the new O–H” conveys the fate of the carbonyl π pair but does not account for the **new carbonyl**. **Add:** “In the cyclic electron flow, the alkene π pair forms one C–O bond to the terminal O, the terminal O–H pair forms the other C–O bond, the old carbonyl π pair forms a bond to H, and the O–O pair forms the new carbonyl π bond. Thus the former carbonyl O becomes the acid’s hydroxyl O.” These are simultaneous changes, not a sequence of intermediates or a separate `proton-transfer` step. **Confidence: high.**

2. `examples[0].product`, `examples[1].product`, `examples[1].notes` — The compounds, names and stereochemical assignments are correct. **Add:** “Cyclohexene oxide is an achiral, meso epoxide with opposite configurations at its two bridgeheads. In stilbene, phenyl outranks H at each alkene carbon, so cis is \(Z\) and trans is \(E\). At each product stereocenter the priorities are ring O > adjacent oxirane carbon > phenyl > H: the adjacent carbon presents (O,C,H), versus (C,C,C) for the phenyl ipso carbon. The cis product is therefore meso \((2R,3S)\), identical to \((2S,3R)\) by symmetry; the trans product is a racemate of \((2R,3R)\) and \((2S,3S)\).” **Confidence: high.**

3. `examples[*].reagents`, `examples[*].solvent` — mCPBA in CH₂Cl₂ is standard for both examples; no catalyst or special temperature is missing. **Add if experimental conditions are taught:** “One active equivalent of peroxyacid is consumed per C=C epoxidized; account for the assay of commercial mCPBA. Mild conditions such as room temperature are usual. Before concentrating the product, destroy residual oxidant with an appropriate reducing workup, such as aqueous sulfite, and remove carboxylic acid with a mild basic wash.” The bicarbonate wash serves a different purpose from the peroxide quench. **Confidence: high.**

4. `fails_when[0]` — The text correctly identifies a poor substrate class rather than an absolute failure. **Add:** “For an enone, alkaline hydrogen peroxide is a common alternative: nucleophilic hydroperoxide adds conjugatively, and the resulting enolate closes to the α,β-epoxy ketone. This is not the peroxyacid butterfly mechanism.” **Confidence: high.**

5. `evidence[1]` — The stated bimolecular rate law and acceleration by alkyl substitution are established trends for ordinary uncatalyzed peroxyacid epoxidation. **Qualify:** “For comparable substrates under fixed conditions, increasing alkyl substitution generally accelerates oxygen transfer.” The rate law is consistent with an alkene and a peroxyacid participating in the rate-determining event; it does not independently establish the transition-state geometry. **Confidence: high.**

6. `related` — All five relation types are appropriate as described. **Clarify `halohydrin-formation.note`:** “Halohydrin formation followed by base-promoted intramolecular SN2 closure is an alternative route to an epoxide.” Halohydrin formation *alone* does not make the epoxide, and the halohydrin is not an intermediate in peroxyacid epoxidation. **Confidence: high.**

## Claims I couldn't verify

None.
