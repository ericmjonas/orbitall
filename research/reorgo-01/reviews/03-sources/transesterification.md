# Sources for transesterification

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/transesterification.yaml`](../../reactions/v3/transesterification.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: methyl benzoate → ethyl benzoate

- **Sources added:**
  - [LibreTexts, Wade 22.6](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Map:_Organic_Chemistry_(Wade)_Complete_and_Semesters_I_and_II/Map:_Organic_Chemistry_(Wade)/22:_Carboxylic_Acid_Derivatives_and_Nitriles/22.06:_Ester_Chemistry): secondary; close (it names the substrate and product, but not NaOEt or a temperature); read.
  - Org. Synth. 1990, 68, 155, TRANSESTERIFICATION OF METHYL ESTERS OF AROMATIC AND α,β-UNSATURATED ACIDS WITH BULKY ALCOHOLS: (−)-MENTHYL CINNAMATE AND (−)-MENTHYL NICOTINATE (10.15227/orgsyn.068.0155): analogous; not read.
- **What the source says:**
  - Transesterification section, as returned by WebFetch: "The trans-esterification of ethyl acetate to methyl acetate and methyl benzoate to ethyl benzoate are shown below as examples."; "When an ester is placed in a large excess of an alcohol along with presence of either an acid or a base"; "The large excess of alcohol is used to drive the reaction forward." WebFetch reported that the scheme's reagents aren't in the page text.
- **Considered and rejected:**
  - Wikipedia, Transesterification: its examples are polyesters, biodiesel and vinyl acetate; no methyl benzoate.
  - LibreTexts, OpenStax 21.6: mentions transesterification only for lipases.
  - Org. Synth. searches for "ethyl benzoate" and "ester interchange": nothing relevant.
- **Changes to the example:** None.

## Needs a person

- No source confirms catalytic NaOEt at reflux for this pair. The LibreTexts scheme probably shows the reagents in an image; a person could look.
- Org. Synth. 1990, 68, 155 was chosen from its title; its catalyst isn't known to me from the title and may not be an alkoxide of the incoming alcohol.
