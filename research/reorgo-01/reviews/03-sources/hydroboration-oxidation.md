# Sources for hydroboration-oxidation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/hydroboration-oxidation.yaml`](../../reactions/v3/hydroboration-oxidation.yaml). Not checked by a
person.*

## Example 1: 1-methylcyclohexene → (±)-trans-2-methylcyclohexan-1-ol

- **Sources added:** Wikipedia, Hydroboration–oxidation reaction. Analogous (1-methylcyclopentene), read (secondary).
- **What the source says:** Mechanism and scope: "Thus 1-methylcyclopentene reacts with diborane predominantly to give trans-1-hydroxy-2-methylcyclopentane." Also "The resulting trialkylborane is treated with hydrogen peroxide in the second step" and "Tetrahydrofuran (THF) is the archetypal solvent used for hydroboration." It doesn't mention 1-methylcyclohexene, NaOH or a temperature.
- **Considered and rejected:** Org. Synth. search for trans-2-methylcyclohexanol: only "OXYMERCURATION-REDUCTION ... 1-METHYLCYCLOHEXANOL" (Org. Synth. 1973, 53, 94), the Markovnikov reaction, not this one. A LibreTexts page (Athabasca 8.5) uses other alkenes and gives no conditions.
- **Changes to the example:** None.

## Example 2: hex-1-ene → hexan-1-ol (9-BBN)

- **Sources added:** (a) Wikipedia, Hydroboration–oxidation reaction. Close (same alkene and product, but not with 9-BBN), read (secondary). (b) Org. Synth. 1986, 64, 164 (doi 10.15227/orgsyn.064.0164), title "SELECTIVE HYDROBORATION OF A 1,3,7-TRIENE: HOMOGERANIOL". Analogous, not read.
- **What the source says:** Wikipedia: "The reaction was originally described by H.C. Brown in 1957 for the conversion of 1-hexene into 1-hexanol." It lists 9-BBN only among "modified hydroboration reagents", and gives no regioselectivity figures.
- **Considered and rejected:** Chem. Eur. J. 2020 flow paper (doi 10.1002/chem.202001650, read on PubMed Central): 9-BBN in THF at 40 °C, then NaOH and H₂O₂, but on limonene, 5-bromopent-1-ene and styrene, not hex-1-ene; left out as too far from the example. Org. Synth. 1992, 70, 169 (9-BBN dimer) makes the reagent and doesn't use it on an alkene.
- **Changes to the example:** None.

## Needs a person

- Nothing read supports the note's "a few percent of hexan-2-ol" with BH₃, or 9-BBN's better selectivity.
- The homogeraniol procedure is worth reading to see which borane it uses.
- The web search budget for the session ran out partway through, and Crossref was rate-limiting, so fewer searches were run than planned.
