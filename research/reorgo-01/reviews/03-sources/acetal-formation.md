# Sources for acetal-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/acetal-formation.yaml`](../../reactions/v3/acetal-formation.yaml). Not checked by a
person.*

## Example 1: benzaldehyde → benzaldehyde dimethyl acetal

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 19.10. Analogous (cyclohexanone, HCl). Read.
- **What the source says:**
  - Section 19.10, text: "Cyclohexanone, for instance, reacts with methanol in the presence of HCl to give the corresponding dimethyl acetal." And: "The forward reaction is favored by conditions that remove water from the medium and thus drive the equilibrium to the right."
- **Considered and rejected:**
  - Org. Synth. searches ("benzaldehyde dimethyl acetal", "dimethyl acetal orthoformate"): only other aldehydes' acetals (ACETAL, ACROLEIN ACETAL, 3-NITROPROPANAL DIMETHYL ACETAL), and no title shows the p-TsOH and orthoformate method.
  - Patents found by web search that use trimethyl orthoformate, methanol and p-TsOH on substituted benzaldehydes: the USPTO PDFs are scans, and couldn't be read.
  - Wikipedia, Trimethyl orthoformate: only a general statement that aldehydes give acetals.
- **Changes to the example:** None.

## Example 2: ethyl 4-oxocyclohexane-1-carboxylate → its ethylene acetal

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 19.10. Analogous (ethyl 4-oxopentanoate). Read.
  - Wikipedia, Dioxolane. Analogous (the methyl ester of the same keto acid). Read.
  - Org. Synth. 1967, 47, 37, 2-CYCLOHEXYLOXYETHANOL (10.15227/orgsyn.047.0037). Analogous (cyclohexanone). Not read.
- **What the source says:**
  - OpenStax, section 19.10, figure alt text: "Ethyl 4-oxopentanoate reacts with glycol and acid to form acetal and water." The text adds: "In practice, this is often done by distilling off water as it forms."
  - Wikipedia, Dioxolane, 'Protecting groups': "The ester functional group can be reduced without affecting the ketone by protecting the ketone as a ketal. The ketal is produced by acid catalysed reaction with ethylene glycol". Its reference 5 describes the Org. Synth. procedure as "2-Cyclohexyloxyethanol (involves acetalisation of cyclohexanone)".
- **Considered and rejected:**
  - US patents 11,834,414 and 8,247,569 run this exact reaction (p-TsOH, toluene, reflux, one with a Dean–Stark trap), according to web-search summaries. Neither could be read: the USPTO PDFs are scans, and the Google Patents pages were cut off before the examples. Not cited.
  - Org. Synth. 2007, 84, 233 (a 1,4-cyclohexanedione mono-ethylene ketal): the title's step is an α-oxidation, not the acetal formation.
- **Changes to the example:** None.

## Needs a person

- A person could read US 11,834,414 B2 or US 8,247,569 B2 for example 2: search summaries say they run this exact reaction in refluxing toluene with p-TsOH, which would be an exact source.
- Org. Synth. 47, 37 is worth reading for the acetal step's conditions.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
