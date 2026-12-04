# ChatGPT (gpt-6.2-astra): review of sulfide-oxidation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/sulfide-oxidation.yaml`](../../reactions/v1/sulfide-oxidation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 44 s (2256 input and 1309 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “It forms as a racemate with an achiral oxidant” is correct for thioanisole, but not for every sulfide with two different groups. If the substrate already has a stereocenter of fixed configuration, the two configurations introduced at sulfur give **diastereomers**, not enantiomers, and need not form in equal amounts. **Corrected text:** “Oxidation of an achiral sulfide R–S–R′ with different groups at sulfur gives a racemic sulfoxide under achiral conditions. A pre-existing stereocenter can make the oxidation diastereoselective. Ordinary sulfoxides are configurationally stable at room temperature; a sulfone is not stereogenic at sulfur.” **Confidence: high.**

2. `summary` and `evidence[1]` — “One equivalent of a mild oxidant stops at the sulfoxide” makes stoichiometry sound like a guarantee, and “sulfoxides can be isolated … so the second oxidation is slower” overstates the evidence. One equivalent can give some sulfone at the expense of leaving some sulfide unreacted. Isolation alone is not a rate comparison. **Corrected text:** “For common electrophilic oxygen donors such as peracids, sulfide oxidation is generally faster than oxidation of the resulting sulfoxide. Using about one equivalent of a suitable oxidant under controlled conditions favors the sulfoxide; sufficient additional oxidant and reaction time favor the sulfone. Selective accumulation of sulfoxide is consistent with the rate difference.” **Confidence: high.**

3. `outcome.regiochemistry` and `competes_with[1]` — “Only sulfur is oxidized” is true of the transformations shown, not a general chemoselectivity rule. “With excess peracid” also suggests that excess is required for competing epoxidation. **Corrected text:** “There is no regioisomer choice for oxidation of the single sulfur in thioanisole. In a substrate containing both a sulfide and an alkene, peracid often oxidizes the sulfide preferentially, but an electron-rich alkene can compete even with limiting reagent. Excess peracid can also oxidize a site left intact initially.” **Confidence: high.**

4. `fails_when[0]` — “That takes a chiral oxidant or catalyst” confuses a requirement for *asymmetric induction in the direct oxidation of an achiral substrate* with a requirement for obtaining a single enantiomer. The file itself mentions resolution. **Corrected text:** “Direct oxidation of an achiral sulfide under achiral conditions does not selectively produce one sulfoxide enantiomer. Use an asymmetric oxidation, or resolve the racemic product.” **Confidence: high.**

## Suggestions

1. `steps[0–1]` and `examples[0].reagents` — The mechanism explicitly describes a **peracid**, whereas the main example uses **periodate**. Both are valid oxidants, but the peracid proton transfer and carboxylic acid coproduct do not describe the periodate example. **Suggested addition:** “These steps illustrate the peracid route. In the NaIO₄ example the net oxygen transfer gives sulfoxide and reduces periodate to iodate.” For the peracid diagram, show the terminal, H-bearing oxygen ending up on sulfur and the acid fragment leaving as RCO₂H. `backside-substitution` is a reasonable primitive for displacement **at peroxide oxygen**, paired with `proton-transfer` for the concerted representation shown; the comparison to epoxidation is about oxygen transfer, not addition across a π bond. **Confidence: high.**

2. `examples[0].product` and `examples[1].product` — Both product assignments are correct. **Suggested addition:** “In methyl phenyl sulfoxide the priority order at sulfur is O > phenyl > methyl > lone pair. The two carbon ligands tie at the directly attached atom; the phenyl ipso carbon has carbon neighbors, whereas the methyl carbon has only hydrogens. The product is an equal mixture of the sulfur-\(R\) and sulfur-\(S\) enantiomers. Methyl phenyl sulfone has two equivalent oxygen ligands and is achiral.” No E/Z or meso designation applies to either example. **Confidence: high.**

3. `examples[0–1].reagents`, `examples[1].temperature`, and `safety[0]` — NaIO₄ in aqueous methanol at 0 °C is a reasonable selective sulfoxidation condition; mCPBA in CH₂Cl₂ is appropriate for the sulfone. The second example omits temperature, and the mCPBA assay matters when counting two equivalents. **Suggested addition:** “For the sulfone, use at least two equivalents of **active** mCPBA, calculated from the stated assay; addition with cooling followed by stirring at room temperature is suitable. Check completion and quench residual peroxide before concentrating.” Commercial mCPBA is supplied in stabilized, water-containing formulations of variable assay; do not dry it to correct for the water. **Confidence: high.**

4. `evidence[0]` and `evidence[2]` — Both refer to established observations. **Suggested clarification:** “Faster peracid oxidation of electron-rich sulfides supports nucleophilic participation by sulfur in electrophilic oxygen transfer. Resolution of suitably substituted sulfoxides shows that the pyramidal sulfur configurations persist on the timescale of separation.” The electronic trend is evidence for the polar character of the reaction, not by itself proof of the precise proton-transfer geometry. **Confidence: high.**

## Claims I couldn't verify

None.
