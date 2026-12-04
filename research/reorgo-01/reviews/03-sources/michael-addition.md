# Sources for michael-addition

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/michael-addition.yaml`](../../reactions/v3/michael-addition.yaml). Not checked by a
person.*

## Example 1: diethyl malonate + methyl vinyl ketone

- **Sources added:** Org. Synth. 2020, 97, 327, "Asymmetric Michael Addition of Dimethyl Malonate to 2 Cyclopenten-1-one Catalyzed by a Heterobimetallic Complex" (doi 10.15227/orgsyn.097.0327): analogous, not read.
- **What the source says:** No source was read.
- **Considered and rejected:** No open source was found that runs this pair with NaOEt. Wikipedia's Michael reaction article lists diethyl malonate with diethyl fumarate, mesityl oxide and methyl crotonate, each with an Org. Synth. reference but no conditions. An Org. Synth. title search for "diethyl malonate methyl vinyl ketone" found nothing that fit.
- **Changes to the example:** None.

## Example 2: diethyl malonate + chalcone

- **Sources added:** RSC Adv. 2018 (doi 10.1039/c8ra07809b), read in its open copy at pmc.ncbi.nlm.nih.gov/articles/PMC9091971: close, read.
- **What the source says:** Table 4, footnote: "Unless otherwise noted, the reaction was performed with 0.2 mmol of 4, 4 mmol of malonate 2a, 20 mol% (R,R)-DPEN, 40 mol% salicylic acid in 1 mL of ether at rt for 168 h." Adduct 5a, from chalcone, has 92% ee and is assigned (S).
- **Considered and rejected:** A review (PMC12242412) mentions K₂CO₃ in a ball mill for this pair; it wasn't read. Org. Synth. 1922, 2, 1 makes chalcone.
- **Changes to the example:** None.

## Needs a person

- The read source for example 2 has the same donor and acceptor, but a chiral amine catalyst, and its product is one enantiomer. It supports the connectivity of the product, not NaOEt in EtOH or a racemate. I marked it close; analogous would also be defensible.
- Wikipedia cites Org. Synth. Coll. Vol. 1, 272 (diethyl malonate with diethyl fumarate). It wasn't added, because I didn't find its DOI through Crossref.
