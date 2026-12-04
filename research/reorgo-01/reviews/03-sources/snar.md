# Sources for snar

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/snar.yaml`](../../reactions/v3/snar.yaml). Not checked by a
person.*

## Example 1: 1-fluoro-4-nitrobenzene + NaOMe → 4-nitroanisole

- **Sources added:** Org. Synth. 1934, 14, 66, "p-NITRODIPHENYL ETHER" (doi 10.15227/orgsyn.014.0066): analogous, not read.
- **What the source says:** Not read. Wikipedia's "4-Fluoronitrobenzene" cites it for the sentence "Thus reaction with phenoxide gives the mononitrodiphenylether."
- **Considered and rejected:** Org. Synth. has no p-nitroanisole title. Wikipedia, "Nucleophilic aromatic substitution", and LibreTexts (OpenStax) 16.6: their examples are chloronitrobenzenes with hydroxide, not this one. Patents in search summaries run NaOMe in methanol on other fluoronitroarenes; not allowed sites, not read. PMC4495024: a kinetics paper on a different substrate.
- **Changes to the example:** None.

## Example 2: 1-fluoro-2,4-dinitrobenzene + piperidine → 1-(2,4-dinitrophenyl)piperidine

- **Sources added:** Org. Synth. 1933, 13, 36, "2,4-DINITROPHENYLHYDRAZINE" (doi 10.15227/orgsyn.013.0036): analogous, not read.
- **What the source says:** Not read. Wikipedia's "2,4-Dinitrophenylhydrazine" says it "can be prepared by the reaction of hydrazine sulfate with 2,4-dinitrochlorobenzene", citing this procedure.
- **Considered and rejected:** Wikipedia, "1-Fluoro-2,4-dinitrobenzene", and LibreTexts 16.6: describe Sanger labeling of N-terminal amines with no conditions, which supports the example's note but not its conditions. Org. Synth. searches for 2,4-dinitrophenyl and dinitrofluorobenzene: no matches.
- **Changes to the example:** None.

## Needs a person

Neither example has a read source, and both sources are analogous Org. Synth. titles. For 14, 66, which halide is used wasn't read: Wikipedia cites it under 4-fluoronitrobenzene, but an old procedure may well use the chloride, perhaps with copper, which would make it a weaker match. A kinetics paper (Bunnett's work on piperidine with 2,4-dinitrohalobenzenes) would be the natural source for example 2, and wasn't found on an open site. The session's web-search budget ran out partway through, and pmc.ncbi.nlm.nih.gov started answering with a browser check, so no primary paper could be searched for or read after that.
