# Sources for alcohol-to-bromide-pbr3

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/alcohol-to-bromide-pbr3.yaml`](../../reactions/v3/alcohol-to-bromide-pbr3.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: (S)-octan-2-ol → (R)-2-bromooctane

- **Sources added:**
  - [LibreTexts, OpenStax 10.5](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/10%3A_Organohalides/10.05%3A_Preparing_Alkyl_Halides_from_Alcohols): secondary; analogous (butan-2-ol); read.
- **What the source says:**
  - Figure alt text, as returned by WebFetch: "2-butanol reacts with P Br 3 and ether at 35 degrees Celcius to form 2-bromobutane (86%) and H 3 P O 3." So ether is supported, but at 35 °C, not 0 °C.
- **Considered and rejected:**
  - Org. Synth. search for "2-bromooctane": no matches.
  - Wikipedia, Phosphorus tribromide: says "the reaction usually occurs with inversion of configuration", but names no compound, so it isn't cited for this example.
- **Changes to the example:** None.

## Example 2: 2-methylpropan-1-ol → 1-bromo-2-methylpropane

- **Sources added:**
  - Org. Synth. 1933, 13, 20, ISOBUTYL BROMIDE (10.15227/orgsyn.013.0020): exact by title; not read.
  - [Wikipedia, Phosphorus tribromide](https://en.wikipedia.org/wiki/Phosphorus_tribromide): secondary; exact for substrate, reagent and product; read.
- **What the source says:**
  - Wikipedia, in its section on reactions with alcohols, gives the equation PBr₃ + 3 (CH₃)₂CHCH₂OH → 3 (CH₃)₂CHCH₂Br + HP(O)(OH)₂ and cites the Org. Synth. isobutyl bromide procedure (Noller and Dinsmore) for it. Quote as returned by WebFetch: "All three bromides can be transferred." It gives no solvent or temperature.
- **Considered and rejected:**
  - Org. Synth. 1921, 1, 3, ALKYL AND ALKYLENE BROMIDES: the title doesn't show the reagent.
  - Org. Synth. 1943, 23, 88, TETRAHYDROFURFURYL BROMIDE and 1943, 23, 32, β-ETHOXYETHYL BROMIDE (both cited on Wikipedia's PBr₃ page): other alcohols; not needed.
- **Changes to the example:** None.

## Needs a person

- Read Org. Synth. 1933, 13, 20 (isobutyl bromide) to confirm example 2's solvent (Et₂O) and temperature (0 °C). No source I read confirms either.
- Contradiction with `fails_when`: the file says PBr₃ fails when the carbinol carbon is too hindered, "such as neopentyl". Wikipedia's phosphorus tribromide article says neopentyl bromide "can be made from the alcohol in 60% yield" with PBr₃ (citing Wade, Organic Chemistry, 6th ed., p. 477, which I did not read). Not changed.
- The only read example of a secondary alcohol (OpenStax, butan-2-ol) runs at 35 °C in ether, not 0 °C. It is a different substrate, so example 1 was not changed.
