# Sources for proton-transfer-equilibrium

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/proton-transfer-equilibrium.yaml`](../../reactions/v3/proton-transfer-equilibrium.yaml). Not checked by a
person.*

## Example 1: hex-1-yne and NaNH₂ → sodium hex-1-yn-1-ide and NH₃

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 9.7. Analogous (acetylene and terminal alkynes in general). Read.
- **What the source says:**
  - "Amide ion (NH2−), for example, the conjugate base of ammonia (pKa = 35), is often used to deprotonate terminal alkynes." And: "Acetylene, however, has pKa = 25 and can be deprotonated by the conjugate base of any acid whose pKa is greater than 25." An exercise there gives "KOH (pKa of H2O = 15.7)" and "NaHCO3 (pKa of H2CO3 = 6.4)".
- **Considered and rejected:**
  - Organic Syntheses: not searched for this example, which is an equilibrium, not a preparation. The earlier search "acetylide sodium amide liquid ammonia alkylation" found nothing for hex-1-yne.
- **Changes to the example:** None.

## Example 2: 4-hydroxybenzoic acid and NaHCO₃ → sodium 4-hydroxybenzoate

- **Sources added:**
  - LibreTexts, Nichols, Organic Chemistry Lab Techniques, section 4.8. Analogous (benzoic acid and phenol, as separate compounds). Read.
- **What the source says:**
  - "However, phenols are considerably less acidic than carboxylic acids" and "are not acidic enough to react completely with NaHCO3, a weaker base." And: "One difference in using the base NaHCO3 instead of NaOH is that the byproduct carbonic acid (H2CO3) can decompose to water and carbon dioxide gas."
- **Considered and rejected:**
  - No source was found for 4-hydroxybenzoic acid itself. The web-search budget had run out by then.
- **Changes to the example:** None.

## Needs a person

- OpenStax gives ammonia's pKa as 35; example 1 says "about 38". Both values appear in textbooks, and the direction of the equilibrium is the same, so nothing was changed. A person should pick one value and use it across the files.
- The pKa values in example 2 (about 4.5 and 9–10 for 4-hydroxybenzoic acid) are not confirmed by a source.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
