# Sources for thioether-synthesis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/thioether-synthesis.yaml`](../../reactions/v3/thioether-synthesis.yaml). Not checked by a
person.*

## Example 1: PhSNa + bromoethane → ethyl phenyl sulfide

- **Sources added:** (a) Wikipedia, Thiophenol. Analogous (methyl iodide gives methyl phenyl sulfide), read (secondary). (b) Org. Synth. 1978, 58, 143 (doi 10.15227/orgsyn.058.0143), title "SULFIDE SYNTHESIS IN PREPARATION OF DIALKYL AND ALKYL ARYL SULFIDES: NEOPENTYL PHENYL SULFIDE". Analogous, not read.
- **What the source says:** Wikipedia, Alkylation section: "The thiophenolate is highly nucleophilic, which translates to a high rate of alkylation." "Thus, treatment of C6H5SH with methyl iodide in the presence of a base gives methyl phenyl sulfide". No solvent or temperature; nothing read confirms DMF.
- **Considered and rejected:** Org. Synth. 1978, 58, 138 ("SULFIDE SYNTHESIS: BENZYL SULFIDE"): a dialkyl sulfide, further from the example. Org. Synth. 1997, 74, 124 (phenyl vinyl sulfide): not a simple S-alkylation product. Patents with thiols, K₂CO₃ and alkyl bromides in DMF at room temperature: not on an allowed site.
- **Changes to the example:** None.

## Example 2: (R)-2-bromooctane + PhSNa → (S)-2-(phenylsulfanyl)octane

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** The search for this case couldn't be run: the search budget had run out. This is a made-up teaching example.
- **Changes to the example:** None.

## Needs a person

- **Possible contradiction with `fails_when`:** the file says a neopentyl halide reacts very slowly, yet Org. Synth. 1978, 58, 143 makes neopentyl phenyl sulfide by a "sulfide synthesis". The title doesn't show the leaving group, solvent or temperature. Someone should read it, and may want to qualify that line. Nothing outside `examples` was changed.
- Example 2 has no source for the inversion.
- The web search budget for the session ran out partway through, and Crossref was rate-limiting, so fewer searches were run than planned.
