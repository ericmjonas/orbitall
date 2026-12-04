# Sources for nitrile-hydrolysis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/nitrile-hydrolysis.yaml`](../../reactions/v3/nitrile-hydrolysis.yaml). Not checked by a
person.*

## Example 1: benzonitrile → benzoic acid

- **Sources added:** None.
- **What the source says:** Nothing.
- **Considered and rejected:** No Org. Synth. title fit "benzonitrile benzoic acid". The LibreTexts pages on nitriles (Morsch 20.7 and OpenStax 20.7) say only that the reaction "occurs in either basic or acidic aqueous solution", with no substrate or temperature. Patents with NaOH in ethanol/water at reflux on substituted benzonitriles were seen only as search summaries and not used.
- **Changes to the example:** None.

## Example 2: phenylacetonitrile → phenylacetic acid

- **Sources added:** Org. Synth. 1922, 2, 63, "PHENYLACETIC ACID [α-Toluic acid]" (10.15227/orgsyn.002.0063). Exact; not read (chosen from its title).
- **What the source says:** Nothing was read from the procedure. Wikipedia's "Phenylacetic acid" says "This compound may be prepared by the hydrolysis of benzyl cyanide:" and cites Adams and Thal, "Phenylacetic acid", Organic Syntheses 1922, 2 (it gives page 59; Crossref's record says 63). It names no acid or base.
- **Considered and rejected:** Org. Synth. 1945, 25, 65, "MESITYLACETIC ACID": the title doesn't name the route. Patents (H₂SO₄ in aqueous acetic acid; 65% H₂SO₄ at 130 °C) were seen only as search summaries.
- **Changes to the example:** None.

## Needs a person

Org. Synth. 1922, 2, 63 should be read to confirm that the hydrolysis uses aqueous H₂SO₄ at reflux; it is marked exact on the strength of the title and Wikipedia's citation. Note the page mismatch (59 in Wikipedia, 63 in Crossref). Example 1 has no source.

*Limits of this search: the session's web-search budget ran out partway, and pmc.ncbi.nlm.nih.gov began answering with a browser check, so several open-access papers found by search could not be read.*
