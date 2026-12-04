# Sources for grignard-addition

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/grignard-addition.yaml`](../../reactions/v3/grignard-addition.yaml). Not checked by a
person.*

## Example 1: benzaldehyde + CH₃MgBr → (±)-1-phenylethan-1-ol

- **Sources added:** Wikipedia, "1-Phenylethanol": close, read.
- **What the source says:** Synthesis section: "benzaldehyde can be reacted with methylmagnesium chloride or similar organometallic compounds" to give the racemic alcohol. No solvent or workup, and the sentence has no citation.
- **Considered and rejected:** Org. Synth. 1989, 67, 180, "3'-NITRO-1-PHENYLETHANOL BY ADDITION OF METHYLTRIISOPROPOXYTITANIUM TO m-NITROBENZALDEHYDE": a titanium reagent, not a Grignard. Wikipedia, "Grignard reaction", and LibreTexts (Morsch et al.) 19.7: only general statements, with examples in images. PMC4120972 and patents from a search summary add MeMgBr to other aldehydes in THF at 0 °C; not read.
- **Changes to the example:** None.

## Example 2: cyclohexanone + CH₃CH₂MgBr → 1-ethylcyclohexan-1-ol

- **Sources added:** None.
- **What the source says:** Nothing was read that runs this.
- **Considered and rejected:** Org. Synth. has no 1-ethylcyclohexanol title. Org. Synth. 1973, 53, 94, "OXYMERCURATION-REDUCTION: ALCOHOLS FROM OLEFINS: 1-METHYLCYCLOHEXANOL": a different reaction. Org. Synth. 1931, 11, 98, "TRIETHYL CARBINOL", and 1932, 12, 48, "METHYL ISOPROPYL CARBINOL": probably Grignard preparations, but the titles don't say so or name the carbonyl partner. LibreTexts (OpenStax) 19.11 mentions adding CH₃MgBr to cyclohexanone before a dehydration, without isolating the alcohol: too weak to cite.
- **Changes to the example:** None.

## Needs a person

Org. Synth. 11, 98 (triethyl carbinol) and 12, 48 (methyl isopropyl carbinol) are worth a look as checked Grignard procedures, if they add to a ketone or aldehyde. Example 2 has no source. The session's web-search budget ran out partway through, and pmc.ncbi.nlm.nih.gov started answering with a browser check, so no primary paper could be searched for or read after that.
