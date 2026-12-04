# Sources for benzylic-oxidation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/benzylic-oxidation.yaml`](../../reactions/v3/benzylic-oxidation.yaml). Not checked by a
person.*

## Example 1: 1-tert-butyl-4-methylbenzene → 4-tert-butylbenzoic acid

- **Sources added:**
  - LibreTexts (OpenStax) 16.8, "Oxidation of Aromatic Compounds", a secondary text. Match `exact`, read.
  - LibreTexts (Smith College) 16.10, "Oxidation of Aromatic Compounds", a secondary text. Match `close`, read.
- **What the source says:**
  - OpenStax 16.8, exercise 1: "What aromatic products would you obtain from the KMnO4 oxidation of the following substances?" The second substrate is a benzene ring with C(CH₃)₃ at C1 and methyl at C4, and its answer is "p-tert-Butylbenzoic acid". In the text: "tert-Butylbenzene has no benzylic hydrogens, however, and is therefore inert."
  - Smith College 16.10, in an equation: "p-(CH3)3C–C6H4–CH3 + KMnO4 + H3O6{+} + heat -> p-(CH3)3C–C6H4–CO2H" (the page's own typo), and in the text: "Such oxidations are normally effected by hot acidic permanganate solutions".
- **Considered and rejected:** Crossref searches for "p-tert-butylbenzoic acid" and "permanganate oxidation benzoic acid" gave no Organic Syntheses title that fits.
- **Changes to the example:** None.

## Example 2: propylbenzene → benzoic acid

- **Sources added:** LibreTexts (OpenStax) 16.8, a secondary text. Match `analogous` (butylbenzene, not propylbenzene), read.
- **What the source says:** "Butylbenzene is oxidized by aqueous KMnO4 to give benzoic acid, for instance." The figure gives an 85% yield, and no temperature.
- **Considered and rejected:** Org. Synth. 1946, 26, 95, "TEREPHTHALIC ACID" (10.15227/orgsyn.026.0095): the title doesn't show the method or the starting material.
- **Changes to the example:** None.

## Needs a person

- The Smith College page calls the permanganate "hot acidic", while the example's note and the file say the mixture is basic and is acidified only in the workup. Both pages are secondary and neither is an experimental procedure, so nothing was changed.
- The web search budget for the session ran out partway through this batch, so the search for open primary papers (PMC, Beilstein) was short and found no experimental section that runs this example. Another pass could look again.
