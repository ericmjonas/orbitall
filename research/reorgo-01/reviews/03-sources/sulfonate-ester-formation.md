# Sources for sulfonate-ester-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/sulfonate-ester-formation.yaml`](../../reactions/v3/sulfonate-ester-formation.yaml). Not checked by a
person.*

## Example 1: (S)-octan-2-ol → (S)-2-octyl tosylate

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 17.6. Close: it is the (R) enantiomer, in pyridine, with no temperature. Read.
  - Org. Synth. 1940, 20, 50, n-DODECYL (LAURYL) p-TOLUENESULFONATE (10.15227/orgsyn.020.0050). Analogous (a primary alcohol). Not read.
- **What the source says:**
  - Section 17.6: "Alcohols react with p-toluenesulfonyl chloride (tosyl chloride, p-TosCl) in pyridine solution" "to yield alkyl tosylates". "Only the O–H bond of the alcohol is broken in this reaction; the C–O bond remains intact," "so no change of configuration occurs if the oxygen is attached to a chirality center." Figure alt text: "(R)-2-octanol reacts with para-tosylchloride to form (R)-1-methylheptyl tosylate that forms ethyl (S)-1-methylheptyl ether."
- **Considered and rejected:**
  - Org. Synth. 1929, 9, 28, n-BUTYL p-TOLUENESULFONATE: the same kind of match as the dodecyl one; one was enough.
  - PMC6408397 and PMC7692378, on tosylates turning into chlorides: found by search, but PMC couldn't be read, and they are about other substrates.
- **Changes to the example:** None.

## Example 2: (S)-octan-2-ol → (R)-2-azidooctane, through the mesylate

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 17.6. Analogous (the tosylate, displaced by ethoxide). Read.
  - Org. Synth. 2005, 82, 43 (10.15227/orgsyn.082.0043). Analogous ((R)-3-butyn-2-ol to its (R) mesylate; first step only). Not read.
- **What the source says:**
  - Section 17.6: "The SN2 reaction of an alcohol with a tosylate, however, proceeds with only one inversion" "and yields a product of opposite stereochemistry to the starting alcohol." The figure is the (R)-2-octanol one quoted under example 1.
- **Considered and rejected:**
  - OpenStax, section 24.6: "1-Bromo-2-phenylethane reacts with sodium azide and ethanol to form 2-phenylethyl azide." An azide SN2, but on a primary bromide, with no stereochemistry; not cited.
  - Org. Synth. 1996, 73, 110, a Mitsunobu inversion of menthol: a different reaction.
- **Changes to the example:** None.

## Needs a person

- OpenStax's (R)-2-octanol is marked close for example 1, although strictly it is the mirror image of the example's substrate. A person may prefer analogous.
- No source was found for the mesylate and sodium azide steps of example 2 on octan-2-ol, or for the note's warning about azide and CH₂Cl₂.
- Org. Synth. 20, 50 is worth reading to confirm TsCl and pyridine, and the temperature.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
