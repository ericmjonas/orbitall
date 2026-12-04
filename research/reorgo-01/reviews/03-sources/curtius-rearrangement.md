# Sources for curtius-rearrangement

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/curtius-rearrangement.yaml`](../../reactions/v3/curtius-rearrangement.yaml). Not checked by a
person.*

## Example 1: benzoyl chloride → ethyl N-phenylcarbamate

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 24.6. Analogous (trans-2-phenylcyclopropanecarbonyl chloride, to the amine). Read.
  - Wikipedia, Curtius rearrangement. Analogous (a different acyl azide, heated in ethanol). Read.
  - Org. Synth. 1979, 59, 1 (10.15227/orgsyn.059.0001). Analogous (a pentadienoic acid, to its benzyl carbamate). Not read.
- **What the source says:**
  - OpenStax, section 24.6: the reaction "takes place on heating an acyl azide" "that is itself prepared by nucleophilic acyl substitution of an acid chloride." Figure alt text: "trans-2-Phenylcyclopropanecarbonyl chloride reacts with sodium azide, then heat".
  - Wikipedia, 'Darapsky degradation': "Heating the azide in ethanol yields the ethyl carbamate via the Curtius rearrangement."
- **Considered and rejected:**
  - Org. Synth. 1944, 24, 94, UNDECYL ISOCYANATE: the title doesn't show that it is a Curtius rearrangement.
  - Org. Synth. search "ethyl N-phenylcarbamate": nothing relevant.
- **Changes to the example:** None.

## Example 2: (S)-2-phenylpropanoic acid → (S)-1-phenylethan-1-amine

- **Sources added:**
  - Org. Synth. 2009, 86, 113 (10.15227/orgsyn.086.0113). Analogous (adamantane-1-carboxylic acid's carbamate, one pot). Not read.
- **What the source says:** None.
- **Considered and rejected:**
  - Wikipedia, Diphenylphosphoryl azide: supports the note's mechanism ("It is now suggested that this reaction proceeds through the intermediate mixed anhydride"), but gives no conditions and no compound, so it isn't cited.
  - Wikipedia, Curtius rearrangement: "The migration occurs with full retention of configuration at the R-group." A general statement, with no compound; not cited.
  - Org. Synth. 1984, 62, 187, DIPHENYL PHOSPHORAZIDATE: this makes the reagent, not a rearrangement product.
  - PMC6604631, a review of the Curtius rearrangement in drug discovery: found by search, but PMC returned a browser-check page, so it wasn't read or cited.
- **Changes to the example:** None.

## Needs a person

- Example 2 has no read source. Nothing found runs DPPA and Et₃N on 2-phenylpropanoic acid. A person with access could look in the review at PMC6604631, or in the papers of Shioiri, Ninomiya and Yamada on DPPA.
- Org. Synth. 86, 113 was chosen for "one-pot Curtius rearrangement" in its title; whether it uses DPPA wasn't read. If it uses another azide source, it is a weaker match for example 2.
- Org. Synth. 24, 94 (UNDECYL ISOCYANATE) may be an acid chloride and sodium azide procedure, like example 1. Worth reading.
- Example 1's solvents and temperatures (acetone and water at 0 °C) are not confirmed by any source.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
