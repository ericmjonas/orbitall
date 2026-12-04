# Sources for diazonium-to-phenol

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/diazonium-to-phenol.yaml`](../../reactions/v3/diazonium-to-phenol.yaml). Not checked by a
person.*

## Example 1: 4-methylaniline → 4-methylphenol

- **Sources added:** OpenStax Organic Chemistry, section 24.8, on LibreTexts (secondary). Close, read: same substrate and product, but a copper-mediated second stage.
- **What the source says:** Body text: "A phenol is prepared by reaction of the arenediazonium salt with copper(I) oxide" "in an aqueous solution of copper(II) nitrate". Figure description: "p-Methylaniline reacts with nitrous acid and sulfuric acid to form an intermediate." "This reacts with copper oxide, copper nitrate, and water to form p-cresol with a 93 percent yield."
- **Considered and rejected:** Org. Synth. 1923, 3, 37 (doi 10.15227/orgsyn.003.0037), "p-CRESOL", and Org. Synth. 1928, 8, 80 (doi 10.15227/orgsyn.008.0080), "m-NITROPHENOL": each title names only a product, so it does not show that the route is diazonium hydrolysis. Not cited. A search for "diazonium phenol" titles found nothing.
- **Changes to the example:** None. The source uses a different method (copper salts at room temperature), not a correction of the heating method, so the example was left alone.

## Needs a person

- The only read source makes p-cresol from p-toluidine with Cu₂O and Cu(NO₃)₂, not by heating. That copper method is generally described as a radical route, which is not this file's aryl-cation mechanism. The file may deserve a note or a contrast entry; I changed nothing outside `examples`.
- Someone should read Org. Synth. "m-NITROPHENOL" (doi 10.15227/orgsyn.008.0080) and "p-CRESOL" (doi 10.15227/orgsyn.003.0037). If either is a diazotization followed by heating in aqueous sulfuric acid, it is a better source than the one added, and the first could replace or join the example.
- The session's web search budget ran out partway through this batch, and Crossref rate-limited the Org. Synth. title searches heavily, so fewer searches were made than planned.
