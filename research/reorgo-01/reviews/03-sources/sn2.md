# Sources for sn2

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/sn2.yaml`](../../reactions/v3/sn2.yaml). Not checked by a
person.*

## Example 1: (R)-2-bromooctane → (S)-2-azidooctane

- **Sources added:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 11.2, "The SN2 Reaction". Secondary. Match: analogous ((S)-2-bromobutane with hydroxide). Read.
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 24.6, "Synthesis of Amines". Secondary. Match: analogous (1-bromo-2-phenylethane with sodium azide in ethanol). Read.
- **What the source says:** 
  - Section 11.2: "The process is shown in Figure 1 for the reaction of (S)-2-bromobutane with HO– to give (R)-2-butanol." No solvent.
  - Section 24.6, figure text: "1-Bromo-2-phenylethane reacts with sodium azide and ethanol to form 2-phenylethyl azide." The text says azide can be used "for SN2 reaction with a primary or secondary alkyl halide".
- **Considered and rejected:** 
  - A PMC and Beilstein search for 2-azidooctane from 2-bromooctane found nothing on this substrate; a patent with iodocyclopentane and NaN₃ in DMF at 80 °C appeared only in a search summary.
  - Org. Synth. title searches ("sodium azide alkyl azide", "alkyl azide", "2-octanol") found nothing that fits.
- **Changes to the example:** None.

## Example 2: 1-bromobutane → 1-iodobutane

- **Sources added:** 
  - Wikipedia, "Finkelstein reaction". Secondary. Match: analogous (alkyl bromides in general; its worked case is ethyl 5-bromopentanoate). Read.
- **What the source says:** 
  - "by treatment with a solution of sodium iodide in acetone"; "Sodium iodide is soluble in acetone while sodium chloride and sodium bromide are not." Its example is "the conversion of the ethyl ester" of 5-bromovaleric acid to the iodide. Relative rates are given for NaI in acetone at 60 °C; no temperature for the preparative reaction.
- **Considered and rejected:** 
  - LibreTexts lab-technique page on the sodium iodide test: a qualitative test, not a preparation (search summary only).
  - Org. Synth. title searches ("sodium iodide acetone iodide", "iodide from bromide") found nothing that fits by title.
- **Changes to the example:** None.

## Needs a person

- Example 1 has only analogous sources: nothing found runs azide on 2-bromooctane, or supports DMF. The two sources together support inversion at a secondary bromide and azide as the nucleophile.
- Example 2's reflux temperature has no source.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
