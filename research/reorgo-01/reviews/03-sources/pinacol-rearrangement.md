# Sources for pinacol-rearrangement

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/pinacol-rearrangement.yaml`](../../reactions/v3/pinacol-rearrangement.yaml). Not checked by a
person.*

## Example 1: pinacol → pinacolone

- **Sources added:** Org. Synth. 1925, 5, 91 (10.15227/orgsyn.005.0091), "PINACOLONE". Match `exact`, not read.
- **What the source says:** Not read. The title names the product. Wikipedia's "Pinacolone" page says pinacolone "arises by the pinacol rearrangement, which occurs by protonation of pinacol", and cites this procedure (Hill and Flosdorf, Coll. Vol. 1, p. 462) for it. That page doesn't name the acid.
- **Considered and rejected:**
  - Org. Synth. 1925, 5, 87, "PINACOL HYDRATE": makes the starting material.
  - Wikipedia, "Pinacol rearrangement": mentions sulfuric acid only in the history of the reaction.
  - LibreTexts (Reusch) 30.2: gives no acid for pinacol itself.
- **Changes to the example:** None.

## Example 2: 2-methyl-1,1-diphenylpropane-1,2-diol → 3,3-diphenylbutan-2-one

- **Sources added:** LibreTexts (Reusch) 30.2, "Pinacol Rearrangement", a secondary text. Match `exact`, read.
- **What the source says:** in the paragraph on reaction 5: "Treatment with cold sulfuric acid should produce the more stable diphenyl 3º-carbocation", after which a methyl shift gives the observed product; and "The action of a Lewis acid in acetic anhydride, on the other hand, may selectively acetylate the less hindered dimethyl carbinol.", after which the acetate leaves and a phenyl group shifts.
- **Considered and rejected:** Wikipedia, "Pinacol rearrangement": its unsymmetrical example is an image, and the text doesn't name it.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 1925, 5, 91 is worth reading to confirm example 1's acid, solvent and temperature (H₂SO₄ in water at reflux).
- The Reusch page draws reaction 5 in a figure that couldn't be seen. The diol was identified from the text alone (a diphenyl carbinol carbon next to a dimethyl carbinol carbon), and the product names weren't read. A person should look at the figure.
- The example's note says "an acid catalyst in acetic acid or acetic anhydride"; the page's text says "a Lewis acid in acetic anhydride" and doesn't mention acetic acid.
- The web search budget for the session ran out partway through this batch, so the search for open primary papers (PMC, Beilstein) was short and found no experimental section that runs this example. Another pass could look again.
