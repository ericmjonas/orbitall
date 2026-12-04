# Sources for aldol-condensation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/aldol-condensation.yaml`](../../reactions/v3/aldol-condensation.yaml). Not checked by a
person.*

## Example 1: benzaldehyde + acetone → (E)-4-phenylbut-3-en-2-one

- **Sources added:** Org. Synth. 1923, 3, 17, "BENZALACETONE" (doi 10.15227/orgsyn.003.0017): exact, not read. Wikipedia, "Benzylideneacetone": exact, read.
- **What the source says:** Wikipedia, Preparation section: it "can be efficiently prepared by the base-induced condensation of acetone and benzaldehyde", cited to the Org. Synth. procedure. The lead says "only the trans isomer is observed". On NaOH, it says the product "can undergo another Claisen-Schmidt condensation" to give dibenzylideneacetone. It gives no solvent, temperature or amounts.
- **Considered and rejected:** Org. Synth. 1932, 12, 22, "DIBENZALACETONE": the double condensation, which the example's note mentions but doesn't run. Org. Synth. 1947, 27, 5, "BENZALACETONE DIBROMIDE": a later step.
- **Changes to the example:** None.

## Example 2: hexane-2,5-dione → 3-methylcyclopent-2-en-1-one

- **Sources added:** LibreTexts (OpenStax) 23.6, "Intramolecular Aldol Reactions": exact, read. Org. Synth. 1987, 65, 26, "THE STETTER REACTION: 2,5-UNDECANEDIONE AND 3-METHYL-2-PENTYL-2-CYCLOPENTEN-1-ONE (DIHYDROJASMONE)" (doi 10.15227/orgsyn.065.0026): analogous (2,5-undecanedione), not read.
- **What the source says:** LibreTexts, body text: "base treatment of a 1,4-diketone such as 2,5-hexanedione yields a cyclopentenone product", and "In practice, though, only the cyclopentenone is formed." A figure description gives "2,5-hexanedione with sodium hydroxide in ethanol, forming 3-methyl-2-cyclopentenone and water"; another figure gives sodium hydroxide and water. No temperature.
- **Considered and rejected:** A PMC review of aldol catalysts (PMC10034479) and a patent: both run this cyclization over solid catalysts, not NaOH. Other Org. Synth. cyclopentenone titles (4,4-dimethyl-2-cyclopenten-1-one, 2-cyclopentenone) don't show an aldol route.
- **Changes to the example:** None. The source doesn't give a temperature, so reflux is unconfirmed, not contradicted.

## Needs a person

The two Org. Synth. procedures are worth reading: 3, 17 to confirm the base, solvent, temperature and the excess of acetone in example 1, and 65, 26 to confirm that its second step is a base-promoted aldol cyclization and what temperature it uses. The session's web-search budget ran out partway through, and pmc.ncbi.nlm.nih.gov started answering with a browser check, so no primary paper could be searched for or read after that.
