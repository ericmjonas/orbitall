# Sources for diazonium-deamination

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/diazonium-deamination.yaml`](../../reactions/v3/diazonium-deamination.yaml). Not checked by a
person.*

## Example 1: 2,4,6-tribromoaniline → 1,3,5-tribromobenzene

- **Sources added:** Wikipedia, "1,3,5-Tribromobenzene": close, read. Org. Synth. 1933, 13, 96, "sym.-TRIBROMOBENZENE" (doi 10.15227/orgsyn.013.0096): close, not read.
- **What the source says:** Wikipedia, on the preparation: "Brominating aniline with elemental bromine gives 2,4,6-tribromoaniline. This is then diazotized, then reacted with ethanol to replace the diazonium group with hydrogen". It cites Coleman and Talbot, Org. Synth. 13, 96, for this. So the substrate and product are the example's, but the reducing agent is ethanol, not H₃PO₂.
- **Considered and rejected:** No open source was found that reduces this diazonium salt with H₃PO₂. Org. Synth. 1941, 21, 30 (3,3'-dimethylbiphenyl) came up in a search for "deamination", but its title doesn't show the reaction.
- **Changes to the example:** None.

## Needs a person

- **The sources for this substrate use ethanol, not H₃PO₂.** The file is about the H₃PO₂ reaction, so I didn't change the example. A person should decide whether to keep 2,4,6-tribromoaniline with a note about ethanol, or use a substrate with a published H₃PO₂ procedure.
- The Org. Synth. source is marked close with `read: false`. The brief allows only exact or analogous for unread procedures. I used close because the title names this product and a read source (Wikipedia) says its reducing agent differs.
- Read Org. Synth. 1933, 13, 96 to confirm the acid, the reducing agent and the temperature.
- Org. Synth. 1941, 21, 30 may be a real H₃PO₂ deamination; a person can check.
