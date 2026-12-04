# Sources for lindlar-hydrogenation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/lindlar-hydrogenation.yaml`](../../reactions/v3/lindlar-hydrogenation.yaml). Not checked by a
person.*

## Example 1: hex-3-yne → (Z)-hex-3-ene

- **Sources added:**
  - LibreTexts, CHEM 231 textbook, section 9.7. Exact, but only a textbook scheme. Read.
  - OpenStax Organic Chemistry on LibreTexts, section 9.5. Analogous (4-octyne). Read.
  - Org. Synth. 1966, 46, 89, PALLADIUM CATALYST FOR PARTIAL REDUCTION OF ACETYLENES (10.15227/orgsyn.046.0089). Analogous (the catalyst's preparation). Not read.
  - Org. Synth. 1990, 68, 182, (Z)-4-(TRIMETHYLSILYL)-3-BUTEN-1-OL (10.15227/orgsyn.068.0182). Analogous. Not read.
- **What the source says:**
  - CHEM 231, section 9.7, figure alt text: "hex-3-yne reacts with H2:Lindlars to give (Z)-hex-3-ene".
  - OpenStax, section 9.5: "The Lindlar catalyst is a finely divided palladium metal that has been precipitated onto a calcium carbonate support" and "deactivated by treatment with lead acetate and quinoline, an aromatic amine." Figure alt text: "The reaction shows 4-octyne reacting with hydrogen and Lindlar's catalyst to give cis-4-octene."
  - Wikipedia, Lindlar catalyst, cites both Org. Synth. procedures, and says: "further deactivation of the catalyst with quinoline or 3,6-dithia-1,8-octanediol enhances its selectivity".
- **Considered and rejected:**
  - Org. Synth. 1953, 33, 88, cis-STILBENE and 1969, 49, 30, cis-CYCLODODECENE: the titles don't show a Lindlar reduction.
  - Org. Synth. search "Lindlar": no matches by that word.
- **Changes to the example:** None.

## Needs a person

- The example's solvent (ethanol) and temperature (rt) are not confirmed by any read source.
- Org. Synth. 68, 182 was chosen because Wikipedia's Lindlar article cites it; which step uses the catalyst, and on what alkyne, wasn't read.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
