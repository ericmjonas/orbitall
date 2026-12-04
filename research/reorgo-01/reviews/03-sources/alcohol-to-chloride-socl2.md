# Sources for alcohol-to-chloride-socl2

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/alcohol-to-chloride-socl2.yaml`](../../reactions/v3/alcohol-to-chloride-socl2.yaml). Not checked by a
person.*

## Example 1: (S)-octan-2-ol → (R)-2-chlorooctane

- **Sources added:**
  - LibreTexts (Morsch et al.) 10.5, "Preparing Alkyl Halides from Alcohols". Secondary; analogous ((S)-2-pentanol); read.
  - LibreTexts (McMurry) 17.6, "Reactions of Alcohols". Secondary; analogous (butan-2-ol, with pyridine); read.
- **What the source says:**
  - Morsch 10.5, example caption under "Stereochemical Considerations": "(S)-2-pentanol reacts with thionyl chloride to give (R)-2-chloropentane". The page says the reaction "causes an inversion of configuration at the carbon atom". It names no pyridine, solvent or temperature.
  - McMurry 17.6, reaction caption: "butan-2-ol and thionyl chloride reacts with pyridine to produce 2-chlorobutane, sulfur dioxide and pyridine ion."
- **Considered and rejected:**
  - Org. Synth. search "2-chlorooctane": no matches.
  - Org. Synth. 1974, 54, 68, "ALLYLIC CHLORIDES FROM ALLYLIC ALCOHOLS: GERANYL CHLORIDE" (10.15227/orgsyn.054.0068): the title doesn't say the reagent is SOCl₂.
  - LibreTexts "Thionyl Chloride" (Supplemental Modules): general only, with no named substrate; it says inversion "is very solvent dependent".
  - Wikipedia "Thionyl chloride": general only. It says a chiral alcohol "generally proceeds via an SNi mechanism with retention of stereochemistry", with inversion "depending on the exact conditions".
- **Changes to the example:** None.

## Example 2: butan-1-ol → 1-chlorobutane

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:**
  - Org. Synth. 1925, 5, 27, "n-BUTYL CHLORIDE" (10.15227/orgsyn.005.0027): the title names this example's product, but not the reagent, so it isn't plainly this reaction. Not cited.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 1925, 5, 27 (n-butyl chloride) is worth opening: if it uses SOCl₂ it is an exact source for example 2, and if it uses another reagent it should stay out.
- No source read here gives the solvent (CH₂Cl₂) or temperature (0 °C to rt) of either example, or runs (S)-octan-2-ol itself.
- Wikipedia's "Thionyl chloride" page says retention (SNi) is the general outcome for a chiral alcohol, while the LibreTexts pages say inversion. The file already describes both paths, so this isn't a contradiction, but the emphasis differs.
