# Sources for simmons-smith-cyclopropanation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/simmons-smith-cyclopropanation.yaml`](../../reactions/v3/simmons-smith-cyclopropanation.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: cyclohexene → norcarane

- **Sources added:**
  - Org. Synth. 1961, 41, 72, NORCARANE (10.15227/orgsyn.041.0072): exact by title; not read.
  - [Wikipedia, Norcarane](https://en.wikipedia.org/wiki/Norcarane): secondary; exact; read.
- **What the source says:**
  - Wikipedia, as returned by WebFetch: norcarane is "prepared using the Simmons–Smith reaction, by the action of diiodomethane and a zinc-copper couple on cyclohexene" "in diethyl ether." It cites Smith and Simmons, "Norcarane", Organic Syntheses. No temperature.
  - Also read, not cited: [LibreTexts, OpenStax 8.9](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/08:_Alkenes_-_Reactions_and_Synthesis/8.09:_Addition_of_Carbenes_to_Alkenes_-_Cyclopropane_Synthesis), alt text "cyclohexene reacts with diiodomethane to form bicylo[4.1.0]heptane with 92 percent yield and zinc iodide." No solvent.
- **Considered and rejected:**
  - Wikipedia, Simmons–Smith reaction: the same statement without a solvent; the Norcarane page is more specific.
- **Changes to the example:** None.

## Example 2: (Z)-hex-3-ene → cis-1,2-diethylcyclopropane

- **Sources added:** None.
- **What the source says:** Nothing read for this substrate.
- **Considered and rejected:**
  - LibreTexts, OpenStax 8.9: "Starting from a cis alkene, for instance, only cis-disubstituted cyclopropane is produced." A general statement with no compound, so not cited.
  - Wikipedia, Simmons–Smith reaction: "the configuration of the double bond is preserved in the product and the reaction is stereospecific"; again no matching compound.
- **Changes to the example:** None.

## Example 3: cyclohex-2-en-1-ol → cis-bicyclo[4.1.0]heptan-2-ol

- **Sources added:**
  - Org. Synth. 1989, 67, 176, SELECTIVE CYCLOPROPANATION OF (S)-(−)-PERILLYL ALCOHOL (10.15227/orgsyn.067.0176): analogous; not read.
- **What the source says:** Nothing read for this substrate.
- **Considered and rejected:**
  - Wikipedia, Simmons–Smith reaction: "the zinc coordinates with the hydroxy substituent, directing cyclopropanation cis to the hydroxyl group". WebFetch reported the page doesn't mention cyclohexenol, and I couldn't tell which compound the sentence is about, so it isn't cited.
  - PMC2805046 (one-pot syntheses of cyclopropyl alcohols; says directed Simmons–Smith reactions of acyclic allylic alcohols are syn-selective): seen only in a search summary; not read.
- **Changes to the example:** None.

## Needs a person

- Read Org. Synth. 1961, 41, 72 (norcarane) to confirm reflux in ether for example 1.
- Read Org. Synth. 1989, 67, 176 (perillyl alcohol): the title doesn't say which reagents it uses or which alkene reacts. If it isn't a zinc carbenoid directed by OH, remove it from example 3.
- Examples 2 and 3 have no source for their own substrates. The classic papers on cyclohex-2-en-1-ol aren't on an allowed open site.
