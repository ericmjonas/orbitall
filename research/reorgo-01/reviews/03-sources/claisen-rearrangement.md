# Sources for claisen-rearrangement

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/claisen-rearrangement.yaml`](../../reactions/v3/claisen-rearrangement.yaml). Not checked by a
person.*

## Example 1: allyl phenyl ether → 2-allylphenol

- **Sources added:** LibreTexts (Morsch et al.) 18.4, "Reactions of Ethers - Claisen Rearrangement": close, read.
- **What the source says:** "Heating an allyl aryl ether to 250 oC causes an intramolecular rearrangement to produce an o-allylphenol." (first paragraph of the section).
- **Considered and rejected:** Wikipedia, "Claisen rearrangement": no conditions for this substrate in the part read. Wikipedia, "Allyl phenyl ether": says it converts "in the presence of acid catalysts", which isn't the thermal example. US patent 4060563 (200 °C, 90–95%) came up in a search but is not on an allowed site and wasn't read. Org. Synth. 1945, 25, 49, "o-EUGENOL": probably a Claisen product, but the title doesn't say so. No Org. Synth. title names 2-allylphenol.
- **Changes to the example:** None. LibreTexts says 250 °C for allyl aryl ethers in general, and the example says about 200 °C. A general textbook statement isn't enough to change it.

## Example 2: (E)-but-2-en-1-yl phenyl ether → 2-(but-3-en-2-yl)phenol

- **Sources added:** LibreTexts (Morsch et al.) 18.4: analogous (14C-labeled allyl phenyl ether), read.
- **What the source says:** "Evidence for this mechanism was provided by performing the rearrangement with allyl group with a 14C label at C3. The product of this reaction was shown to have the 14C labeled carbon exclusively bonded to the ring."
- **Considered and rejected:** Org. Synth. searches for crotyl compounds gave only "CROTYL DIAZOACETATE". No source that runs the but-2-enyl ether was found.
- **Changes to the example:** None.

## Example 3: allyl vinyl ether → pent-4-enal

- **Sources added:** Org. Synth. 1988, 66, 29, "α-UNSUBSTITUTED γ,δ-UNSATURATED ALDEHYDES BY CLAISEN REARRANGEMENT: 3-PHENYL-4-PENTENAL" (doi 10.15227/orgsyn.066.0029; Crossref prints the Greek letters as a, Y, d): analogous (3-phenyl-4-pentenal), not read.
- **What the source says:** Not read.
- **Considered and rejected:** LibreTexts 18.4 says only that allyl vinyl ethers rearrange "when heated" to γ,δ-unsaturated ketones or aldehydes: no conditions, so not cited. Org. Synth. 1987, 65, 119 (2-methyl-2-phenyl-4-pentenal): made by alkylation, not a Claisen.
- **Changes to the example:** None.

## Needs a person

Example 1's temperature: LibreTexts says 250 °C, a patent seen only in a search summary says 200 °C, and the example says about 200 °C. Org. Synth. 66, 29 is worth reading for real conditions for an aliphatic Claisen, and Org. Synth. 25, 49 (o-eugenol) to see whether it is an aromatic Claisen that could back example 1. The session's web-search budget ran out partway through, and pmc.ncbi.nlm.nih.gov started answering with a browser check, so no primary paper could be searched for or read after that.
