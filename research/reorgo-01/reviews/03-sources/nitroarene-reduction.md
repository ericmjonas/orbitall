# Sources for nitroarene-reduction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/nitroarene-reduction.yaml`](../../reactions/v3/nitroarene-reduction.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: 4-nitrotoluene → 4-methylaniline (Fe, HCl)

- **Sources added:**
  - [Wikipedia, Béchamp reduction](https://en.wikipedia.org/wiki/B%C3%A9champ_reduction): secondary; analogous (nitrobenzene, 2-nitronaphthalene); read.
  - Org. Synth. 1931, 11, 32, 2,4-DIAMINOTOLUENE (10.15227/orgsyn.011.0032): analogous; not read. Wikipedia's Béchamp article cites it.
- **What the source says:**
  - Wikipedia, as returned by WebFetch: the reaction uses "[iron] as the reductant"; "to reduce 2-nitronaphthalene and nitrobenzene to 2-naphthylamine and aniline, respectively"; "The process requires both electrons from the iron and protons from the solvent." WebFetch reported that the page doesn't mention hydrochloric acid, a solvent or a temperature.
- **Considered and rejected:**
  - Wikipedia, Toluidine: says only "p-Toluidine can be obtained from reduction of p-nitrotoluene", with no reagents.
  - Org. Synth. search for "p-toluidine": no matches.
  - Popat and Padhiyar, Int. J. Chem. Eng. Appl. 2013, 4, 401 (kinetics of the Béchamp reduction of p-nitrotoluene): named in a search summary; not found on an allowed site, so not read or cited.
- **Changes to the example:** None.

## Example 2: methyl 3-nitrobenzoate → methyl 3-aminobenzoate (H₂, Pd/C)

- **Sources added:**
  - [LibreTexts, OpenStax 24.6](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/24%3A_Amines_and_Heterocycles/24.06%3A_Synthesis_of_Amines): secondary; analogous (p-tert-butylnitrobenzene, with Pt); read.
  - Org. Synth. 2005, 81, 188, INDIUM/AMMONIUM CHLORIDE-MEDIATED SELECTIVE REDUCTION OF AROMATIC NITRO COMPOUNDS: ETHYL 4-AMINOBENZOATE (10.15227/orgsyn.081.0188): analogous; not read. A different reductant, but a nitro group reduced with an ester kept.
- **What the source says:**
  - OpenStax figure alt text, as returned by WebFetch: "p-tert-Butylnitrobenzene reacts with hydrogen, platinum catalyst, and ethanol to form p-tert-butylaniline (100%)." Text: "Tin(II) chloride is particularly mild and is often used when other reducible functional groups are present."
- **Considered and rejected:**
  - Org. Synth. 1928, 8, 66, ETHYL p-AMINOBENZOATE: the title doesn't show the method.
  - Patents reducing methyl 4-ethyl-3-nitrobenzoate with H₂ and Pd/C in methanol at room temperature (94%): seen only in a search summary; not read, and patents aren't on the allowed list.
- **Changes to the example:** None.

## Needs a person

- No read source uses HCl, H₂O/EtOH or reflux for example 1; these are unconfirmed. Org. Synth. 1931, 11, 32 (2,4-diaminotoluene) is worth reading for real Fe/acid conditions.
- Read Org. Synth. 1928, 8, 66 (ethyl p-aminobenzoate): if it is a catalytic hydrogenation of the nitro ester, it would be a close analog for example 2.
- No source for H₂ with Pd/C on methyl 3-nitrobenzoate itself.
