# Sources for alkyne-double-elimination

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/alkyne-double-elimination.yaml`](../../reactions/v3/alkyne-double-elimination.yaml). Not checked by a
person.*

## Example 1: (±)-1,2-dibromohexane → hex-1-yne

- **Sources added:**
  - LibreTexts, Preparation of Alkynes by Double Elimination. Analogous (1,2-dibromopentane). Read.
- **What the source says:**
  - Practice problem 2a and its answer: "1,2-Dibromopentane with sodium amide in liquid ammonia" gives "1-Pentyne". Text: "With a terminal haloalkane the equation above is modified in that 3 equivalents of base will be used instead of 2." And: "Liquid ammonia is used as a solvent and needs to be followed by an aqueous work-up."
- **Considered and rejected:**
  - Org. Synth. search "1-hexyne": only 3-ETHYL-1-HEXYNE and a siloxyhexyne.
  - Org. Synth. 1922, 2, 67 and 1950, 30, 72, PHENYLACETYLENE: the titles don't show the method.
- **Changes to the example:** None.

## Example 2: meso-1,2-dibromo-1,2-diphenylethane → diphenylacetylene

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 9.2. Close (KOH in ethanol, not ethylene glycol). Read.
  - Org. Synth. 1942, 22, 50, DIPHENYLACETYLENE (10.15227/orgsyn.022.0050). Exact by title and by Wikipedia's description. Not read.
- **What the source says:**
  - OpenStax, section 9.2, figure alt text: "Trans-1,2-diphenylethylene reacts with bromine in chloromethane to give 1,2-dibromo-1,2-diphenylethane. It reacts with KOH in ethanol to give diphenylacetylene (85%), water, and KBr."
  - Wikipedia, Diphenylacetylene, cites Org. Synth. 22, 50 for: "Alternatively stilbene is brominated, and the resulting dibromodiphenylethane is subjected to dehydrohalogenation."
- **Considered and rejected:**
  - Org. Synth. 1954, 34, 42, DIPHENYLACETYLENE: Wikipedia says this one goes from benzil through the bis(hydrazone), a different reaction.
- **Changes to the example:** None. The read source uses ethanol, but it doesn't show that ethylene glycol is wrong, so the solvent was kept.

## Needs a person

- Example 2's solvent: the one read source (OpenStax) has KOH in ethanol, not ethylene glycol at reflux. Org. Synth. 22, 50 should be read to see which solvent and temperature it uses. If it also uses ethanol, the example's note that the second step "needs KOH at about 200 °C" should be looked at again.
- The Org. Synth. source is marked exact from its title and Wikipedia's one-line description; its base and solvent were not read.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
