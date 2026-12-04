# Sources for nitrile-reduction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/nitrile-reduction.yaml`](../../reactions/v3/nitrile-reduction.yaml). Not checked by a
person.*

## Example 1: benzonitrile → benzylamine (LiAlH₄)

- **Sources added:** Molecules 2022, 28, 60 (doi 10.3390/molecules28010060), a primary paper read on PubMed Central. Close (same nitrile and amine, different reductant), read.
- **What the source says:** Section 3.2.1: "benzonitrile (1 mmol, 1 equiv.)", "TiCl4 (or other Lewis acids) (1 mmol, 1 equiv.)" and "ammonia borane (or other solid amine-borane) (2.0 mmol, 2.0 equiv.)" in dry diethyl ether from 0 °C; benzylamine in 94% yield. Introduction: "Among the hydride reducing agents, lithium aluminum hydride (LAH) can reduce nitriles to amines". It does not run the LiAlH₄ reduction, so it doesn't confirm the example's solvent or reflux.
- **Considered and rejected:** LibreTexts 20.7 and Wikipedia, Nitrile reduction: both say LiAlH₄ gives primary amines, with no substrate, solvent or temperature. Patents with LiAlH₄ in THF at reflux on substituted benzonitriles: not on an allowed site. Org. Synth. searches ("lithium aluminum hydride nitrile amine") found nothing that fits.
- **Changes to the example:** None.

## Example 2: hexanenitrile → hexanal (DIBAL-H)

- **Sources added:** (a) Beilstein J. Org. Chem. 2012, 8, 107 (doi 10.3762/bjoc.8.11), read on PubMed Central. Analogous (a silyl-ether-bearing aliphatic nitrile, 7b), read. (b) LibreTexts, Morsch et al. 20.7, Chemistry of Nitriles. Analogous (nitriles in general), read (secondary).
- **What the source says:** Beilstein, Scheme 2 caption: "DIBAL-H, CH2Cl2, −78 °C, 2 h then HCl(aq) (2 M)", 62%. Only the scheme and main text were read; the full procedure is in the supporting information. LibreTexts: "the addition of one equivalent to a nitrile at low temperature (-780C) allows for the conversion to an aldehyde" (the page's typo for −78 °C), and "the imine anion undergoes hydrolysis during acidic aqueous work-up".
- **Considered and rejected:** Wikipedia, Nitrile reduction: no solvent or temperature. A patent method at 0 °C in toluene: not on an allowed site. Org. Synth. search ("diisobutylaluminum hydride nitrile aldehyde") found nothing that fits.
- **Changes to the example:** None.

## Needs a person

- Example 1 has no source that runs LiAlH₄ on benzonitrile; the one source uses another reductant.
- The web search budget for the session ran out partway through, and Crossref was rate-limiting, so fewer searches were run than planned. The Crossref queries "benzylamine" and "nitrile reduction aldehyde" were not run.
