# Sources for suzuki-coupling

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/suzuki-coupling.yaml`](../../reactions/v3/suzuki-coupling.yaml). Not checked by a
person.*

## Example 1: 4-bromoanisole + phenylboronic acid → 4-methoxybiphenyl

- **Sources added:** (1) Org. Synth. 1998, 75, 61, "ACCELERATED SUZUKI COUPLING VIA A LIGANDLESS PALLADIUM CATALYST: 4-METHOXY-2'-METHYLBIPHENYL" (10.15227/orgsyn.075.0061): analogous, not read. (2) Org. Synth. 1998, 75, 53, "SYNTHESIS OF UNSYMMETRICAL BIARYLS USING A MODIFIED SUZUKI CROSS-COUPLING: 4-BIPHENYLCARBOXALDEHYDE" (10.15227/orgsyn.075.0053): analogous, not read.
- **What the source says:** Nothing read.
- **Considered and rejected:** Several PMC papers (PMC10343485, PMC8746394, PMC6264329) couple exactly these two compounds, but with supported palladium catalysts or other ligands in ethanol and water, and PMC returned a browser-check page instead of the articles, so none could be read. Org. Synth. search for "4-methoxybiphenyl" found nothing. Org. Synth. 1993, 71, 97, "4-METHOXY-4'-NITROBIPHENYL": the title does not say it is a Suzuki coupling. Wikipedia, Suzuki reaction: no example with these compounds.
- **Changes to the example:** None.

## Example 2: iodobenzene + (E)-hex-1-en-1-ylboronic acid → (E)-hex-1-en-1-ylbenzene

- **Sources added:** None.
- **What the source says:** Nothing used.
- **Considered and rejected:** Wikipedia, Suzuki reaction: says the coupling "occurs with retention of configuration on the double bonds for both the organoboron reagent or the halide", which supports the point of the example but names no compounds. Org. Synth. 2005, 81, 42 and 81, 54: (Z)- and (E)-1-heptenyl-4-methoxybenzene, but from a silanol and by hydrosilylation, not from a boronic acid. Org. Synth. 2012, 89, 183: a Suzuki–Miyaura reaction giving a (Z)-alkene in a lipid; too far from the example. One search for the original 1979 alkenylborane work found nothing open.
- **Changes to the example:** None.

## Needs a person

- No source was read for this reaction. Web search ran out partway through this batch (the session's shared limit), and pmc.ncbi.nlm.nih.gov began answering WebFetch with a browser-check page, so fewer primary papers were read than planned. The PMC papers listed under example 1 use the same two compounds and would give a close match once they can be opened.
- Org. Synth. 75, 53 and 75, 61 should be read to compare their base and solvent with the example's.
- Example 2 has no source. The original papers by Miyaura and Suzuki on alkenylboranes with aryl halides are the place to look.
