# Sources for allylic-bromination-nbs

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/allylic-bromination-nbs.yaml`](../../reactions/v3/allylic-bromination-nbs.yaml). Not checked by a
person.*

## Example 1: cyclohexene → 3-bromocyclohex-1-ene

- **Sources added:** Org. Synth. 1958, 38, 8, "4-BROMO-2-HEPTENE" (doi 10.15227/orgsyn.038.0008): analogous, not read.
- **What the source says:** The Org. Synth. procedure wasn't read. Wikipedia's Wohl–Ziegler bromination article (read) cites it as its example, and gives the general conditions: "a stoichiometric amount of N-bromosuccinimide solution and a small quantity of initiator are added" to the substrate in CCl₄, and "the reaction mixture is stirred and heated to the boiling point". Wikipedia isn't cited as a source because it names no substrate.
- **Considered and rejected:** An Org. Synth. title search for "3-bromocyclohexene" gave no matches. LibreTexts (Morsch 10.4) shows cyclopentene, not cyclohexene, with NBS and light.
- **Changes to the example:** None.

## Example 2: oct-1-ene → 1-bromooct-2-ene and 3-bromooct-1-ene

- **Sources added:** LibreTexts, "Allylic Substitution" (url in the file): close, read. Org. Synth. 1958, 38, 8, "4-BROMO-2-HEPTENE": analogous, not read.
- **What the source says:** LibreTexts, in the text on NBS: "Thus, 1-octene on bromination with NBS yields a mixture of 3-bromo-1-octene (ca. 18%) and 1-bromo-2-octene (82%) - both cis and trans isomers." General conditions on the same page: "substitution in CCl4 solution at temperatures below its boiling point (77 ºC)". It names no initiator, so the match is close, not exact.
- **Considered and rejected:** Another LibreTexts page gives 17% and 83%; it wasn't fetched. LibreTexts (Morsch 10.4) names the two products but gives no conditions.
- **Changes to the example:** None.

## Needs a person

- Read Org. Synth. 1958, 38, 8 for its initiator, solvent and temperature.
- The LibreTexts page says NBS reactions run "below" the boiling point of CCl₄, and the examples say reflux. Wikipedia says the mixture is heated to boiling. I left the examples alone.
