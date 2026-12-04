# Sources for eas-halogen-director

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/eas-halogen-director.yaml`](../../reactions/v3/eas-halogen-director.yaml). Not checked by a
person.*

## Example 1: chlorobenzene → 1-chloro-4-nitrobenzene (major)

- **Sources added:** LibreTexts (OpenStax Organic Chemistry), section 16.4, "Substituent Effects in Electrophilic Substitutions". Exact; read. A textbook, so secondary.
- **What the source says:** Table 16.1, "Orientation of Nitration in Substituted Benzenes", has the row "–Cl 35 1 64" (ortho, meta, para, in percent). A figure description on the page gives the conditions as "reacts with nitric acid in the presence of sulfuric acid at 25 degrees Celsius"; "The halogens are unique in being ortho- and para-directing but weakly deactivating." Wikipedia's "4-Nitrochlorobenzene" agrees: "This reaction affords both the 2- and the 4-nitro derivatives, in about a 1:2 ratio."
- **Considered and rejected:** Org. Synth. 1923, 3, 79, "m-CHLORONITROBENZENE": the meta isomer, so not this reaction. PMC12053944 (isomer tables) could not be read: PMC returned a browser check.
- **Changes to the example:** None.

## Needs a person

It isn't certain that the 25 °C in the figure description belongs to the same experiments as Table 16.1. The example could quote the 35:1:64 distribution, but that wasn't added.

*Limits of this search: the session's web-search budget ran out partway, and pmc.ncbi.nlm.nih.gov began answering with a browser check, so several open-access papers found by search could not be read.*
