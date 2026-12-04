# ChatGPT (gpt-6.2-astra): review of friedel-crafts-acylation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/friedel-crafts-acylation.yaml`](../../reactions/v1/friedel-crafts-acylation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 47 s (2510 input and 1544 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.regiochemistry` — “Goes mainly para to an ortho/para director” turns a useful prediction for toluene into a general rule. **Correction:** “All positions of benzene are equivalent. On a substituted arene, first identify the positions favored by the directing groups. When both ortho and para substitution are possible, steric hindrance often favors para; a para major product is not guaranteed.” **Confidence: high.**

2. `outcome.stereochemistry` — “The product is an achiral aryl ketone” is true of the examples, not of the reaction class. **Correction:** “There is no intrinsic R/S or E/Z outcome at the substitution site: the attacked ring carbon becomes trigonal again on rearomatization. The ketones in both examples are achiral, but a substrate or acyl donor can already contain a stereogenic element.” **Confidence: high.**

3. `steps[4].primitives` — `proton-transfer` alone does not describe release of the ketone. The ketone is coordinated through oxygen, not held as a protonated ketone that merely needs deprotonation. **Correction:** Use `[ligand-exchange]`: “On aqueous workup, water coordinates to aluminum and displaces the ketone oxygen, releasing the neutral ketone.” Hydrolysis of aluminum species can also involve proton transfers. **Confidence: high.**

4. `examples[1].notes` — “The acyl electrophile with its AlCl₃ is bulky” is inconsistent with the mechanism just drawn: that electrophile is the acylium ion, with AlCl₄⁻ as counterion, not an acylium ion bearing AlCl₃. **Correction:** “Ortho attack places the incoming acetyl group next to the methyl group; the less crowded para product predominates.” The stated major product is correct. **Confidence: high.**

5. `fails_when[1]` — “Only a catalytic amount ... is used” implies no reaction. Product binding explains poor turnover, not inability to form the first ketone. **Correction:** “Under the stated acid chloride/AlCl₃ conditions, a catalytic loading generally gives poor conversion because the product sequesters AlCl₃. A little more than one equivalent relative to acetyl chloride is appropriate for these examples.” **Confidence: high.**

6. `summary`, `evidence[1]` — “The acyl group never rearranges” is an absolute, not an experimental result. Also, preservation of the acyl skeleton does not establish that a free acylium ion was the attacking species. **Correction:** “Ordinary Friedel–Crafts acylation gives Ar–C(O)–R with the skeleton of R intact, in contrast to the hydride and alkyl shifts common in carbocation alkylations. This is consistent with a resonance-stabilized acylium electrophile.” Distinguish a competing process: some acylium ions can **lose CO** and give alkylation rather than the expected ketone. **Confidence: high.**

7. `related[0].note`, `related[1].note` — The **relations** `contrast` and `next-step` are appropriate, but neither note is generally true as written. Alkylation *can* rearrange and polyalkylate; it need not do either. Wolff–Kishner reduction preserves the side-chain skeleton, and direct alkylation is not incapable of making all straight-chain products. Indeed, reducing the main example gives ethylbenzene, which direct alkylation can make. **Correction:** “Alkylation is susceptible to rearrangement and repeated substitution; ordinary acylation largely avoids both.” “Wolff–Kishner reduction converts Ar–C(O)–R into Ar–CH₂–R. This route is useful, for example, for making *n*-propylbenzene via propiophenone without the rearrangement associated with direct propylation.” **Confidence: high.**

## Suggestions

1. `summary`, `steps[0–2]` — The steps and their primitives are suitable for the **textbook acid chloride pathway**. The chlorine-to-Al donation followed by C–Cl heterolysis is a useful model, but the file presents a discrete acylium ion and a particular slow step as universal. **Addition:** “The acyl chloride–AlCl₃ complex and ion-paired acylium species can participate; a free acylium ion is not required under all conditions. In the usual teaching mechanism, ring attack forms the arenium ion and is normally the slow substitution step; deprotonation restores aromaticity.” **Confidence: high.**

2. `summary`, `steps[0]` — Anhydrides are valid acyl donors, but they have no chlorine to transfer. Nor should students carry the examples’ AlCl₃ loading over to every anhydride. **Addition:** “The steps and equivalents below refer to an acid chloride. With an anhydride, the departing fragment is carboxylate-derived, not chloride; its binding to aluminum can increase the Lewis acid requirement.” **Confidence: high.**

3. `examples`, `safety` — The substrates, product names, solvents, and acidic ice workup are appropriate. Neither acetophenone nor the ortho or para methylacetophenones require stereodescriptors. What is missing is the contrast between the reaction and the quench. **Addition:** “Use dry reagents and dry solvent before workup. Control the exotherm by cooling during addition; near-ambient reaction conditions are reasonable for these acetylations. In a hood, add the reaction mixture slowly to stirred ice/dilute acid, not water to bulk anhydrous AlCl₃.” **Confidence: high.**

4. `competes_with[0]`, `fails_when[0]` — The oxygen-binding and amine-binding warnings are sound. **Addition:** “Anisole can still undergo ring acylation despite binding AlCl₃. For a phenol, O-acylation gives an ester, which can undergo Fries rearrangement under Lewis-acid conditions. Strongly electron-withdrawing groups such as directly attached –C(O)R inhibit ring attack; free –NHR, like –NH₂ and –NR₂, binds the Lewis acid.” This distinguishes coordination, competing product formation, and electronic deactivation. **Confidence: high.**

5. `evidence[0]` — Isolation and characterization of acetyl hexafluoroantimonate, and the ability of preformed acylium salts to acylate suitable arenes, are established. **Addition:** Say “without **added** Lewis acid.” The experiment establishes that an acylium salt is a competent acylating reagent, not that the same ionic species predominates in acetyl chloride/AlCl₃ in CH₂Cl₂. **Confidence: high.**

## Claims I couldn't verify

None.
