# Sources for halohydrin-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/halohydrin-formation.yaml`](../../reactions/v3/halohydrin-formation.yaml). Not checked by a
person.*

## Example 1: cyclohexene → trans-2-bromocyclohexan-1-ol

- **Sources added:** LibreTexts, "8.3: Halohydrins from Alkenes": close, read.
- **What the source says:** Figure caption: "cyclohexene reacts with NBS in H2O and DMSO to give an enantiomeric mixture of trans-2-bromocyclohexan-1-ol." The product matches. The bromine source is NBS in aqueous DMSO, not Br₂ in water and THF.
- **Considered and rejected:** An Org. Synth. title search for "bromocyclohexanol" gave no matches.
- **Changes to the example:** None.

## Example 2: styrene → 2-bromo-1-phenylethan-1-ol

- **Sources added:** LibreTexts, "8.3: Halohydrins from Alkenes": exact, read. Org. Synth. 1979, 59, 16, "BROMOHYDRINS FROM ALKENES AND N-BROMOSUCCINIMIDE IN DIMETHYL SULFOXIDE: erythro-2-BROMO-1,2-DIPHENYLETHANOL" (doi 10.15227/orgsyn.059.0016): analogous, not read.
- **What the source says:** LibreTexts, figure caption: "styrene reacts with N-bromosuccinimide in the presence of water and D M S O to form 2-bromo-1-phenylethanol with 70 percent yield."
- **Considered and rejected:** Org. Synth. 1928, 8, 102 (styrene oxide) came up for "styrene bromohydrin", but its title doesn't show a bromohydrin step.
- **Changes to the example:** None.

## Needs a person

- Read Org. Synth. 1979, 59, 16 for the NBS and DMSO conditions (amounts of water, temperature).
- Example 1 could be changed to NBS in aqueous DMSO to match its source, or kept with Br₂ and water as the classic case. I didn't change it, because the source doesn't show Br₂ and water to be wrong.
