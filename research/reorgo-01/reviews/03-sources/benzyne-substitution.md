# Sources for benzyne-substitution

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/benzyne-substitution.yaml`](../../reactions/v3/benzyne-substitution.yaml). Not checked by a
person.*

## Example 1: 4-chlorotoluene → 4- and 3-methylaniline

- **Sources added:**
  - LibreTexts, Nucleophilic Reactions of Benzene Derivatives. Analogous (same substrate with hydroxide; amide conditions on chlorobenzene). Read.
- **What the source says:**
  - "treatment of para-chlorotoluene with sodium hydroxide solution at temperatures above 350 ºC" gave "an equimolar mixture of meta- and para-cresols (hydroxytoluenes)". And: "Chloro and bromobenzene reacted with the very strong base sodium amide" "at low temperature (-33 ºC in liquid ammonia)" "to give good yields of aniline (aminobenzene)." (Quoted in fragments, as the fetch tool returned them.)
- **Considered and rejected:**
  - LibreTexts, Wade map, section 18.11: has the same hydroxide example ("gives both 3- and 4-methylbenzenols"), and adds nothing.
  - Org. Synth. searches ("benzyne sodium amide ammonia", "m-anisidine", "aniline benzyne amination aryl halide amide"): only modern aryne procedures from silyl triflates and iodonium salts, and SODIUM AMIDE itself.
- **Changes to the example:** None.

## Example 2: 2-bromoanisole → 3-methoxyaniline

- **Sources added:**
  - LibreTexts, Nucleophilic Reactions of Benzene Derivatives. Analogous (2-chloroanisole). Read.
- **What the source says:**
  - "However, ortho-chloroanisole gave exclusively meta-methoxyaniline under the same conditions." The conditions are the NaNH₂ in liquid ammonia at −33 °C of the sentence before. It explains: "The steric bulk of the methoxy group and the ability of its ether oxygen to stabilize an adjacent anion" "result in a substantial bias in the addition of amide anion or ammonia."
- **Considered and rejected:**
  - LibreTexts, Wade map, section 18.11: "the exclusive formation of 3-methoxybenzenamine in the amination of 2-chloromethoxybenzene". The same case; one source was enough.
- **Changes to the example:** None. The source uses the chloride, but the bromide gives the same benzyne, so the substrate was kept.

## Needs a person

- No source was found for the amination of 4-chlorotoluene itself (NaNH₂ or KNH₂ in NH₃), or for its product ratio. The primary literature (Roberts and co-workers, 1950s) is not open, and was not read.
- The LibreTexts page gives the methoxy group's steric bulk as a second reason for the regiochemistry. The example's note gives only the inductive reason. Not a contradiction, but a person may want to check it against `outcome`.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
