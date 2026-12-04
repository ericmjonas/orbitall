# Sources for directed-aldol-lda

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/directed-aldol-lda.yaml`](../../reactions/v3/directed-aldol-lda.yaml). Not checked by a
person.*

## Example 1: butan-2-one + propanal → (±)-5-hydroxyheptan-3-one

- **Sources added:** Org. Synth. 1974, 54, 49 (10.15227/orgsyn.054.0049), "DIRECTED ALDOL CONDENSATIONS: threo-4-HYDROXY-3-PHENYL-2-HEPTANONE". Match `analogous` (a different β-hydroxy ketone), not read.
- **What the source says:** Not read. The title shows a directed aldol that gives a β-hydroxy ketone; it doesn't name the base or the way the enolate is made.
- **Considered and rejected:**
  - Org. Synth. 1987, 65, 6, "3-HYDROXY-3-METHYL-1-PHENYL-1-BUTANONE BY CROSSED ALDOL REACTION": a crossed aldol, but the title doesn't show a preformed lithium enolate.
  - Org. Synth. 1970, 50, 66, "DIRECTED ALDOL CONDENSATIONS: β-PHENYLCINNAMALDEHYDE": the product is an enal, not a β-hydroxy ketone.
  - LibreTexts (Smith map) 22.3, "Directed Aldol Reactions", and Wikipedia, "Aldol reaction": general statements only (LDA forms the less substituted enolate; −78 °C), with no specific substrates.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 1974, 54, 49 is worth reading to see how its enolate is made. If it doesn't use LDA, the note should say so.
- Nothing found runs butan-2-one with propanal, so the major and minor products in the example have no source.
- The web search budget for the session ran out partway through this batch, so the search for open primary papers (PMC, Beilstein) was short and found no experimental section that runs this example. Another pass could look again.
