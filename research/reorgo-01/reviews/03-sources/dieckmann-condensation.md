# Sources for dieckmann-condensation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/dieckmann-condensation.yaml`](../../reactions/v3/dieckmann-condensation.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: diethyl adipate → ethyl 2-oxocyclopentane-1-carboxylate

- **Sources added:**
  - Org. Synth. 1937, 17, 30, 2-CARBETHOXYCYCLOPENTANONE (10.15227/orgsyn.017.0030): exact by title (the title names the product); not read.
  - [LibreTexts, OpenStax 23.9](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/23%3A_Carbonyl_Condensation_Reactions/23.09%3A_Intramolecular_Claisen__Condensations_-_The_Dieckmann_Cyclization): secondary; close; read.
- **What the source says:**
  - Figure alt text, as returned by WebFetch: "The first reaction converts diethylhexanedioate (1,6-diester) to ethyl-2-oxocyclopentanecarboxylate" "(eighty-two percent)", and "The reagents are sodium hydroxide, ethanol and hydronium ion." The page's text never names the base. Other figures on the page use sodium ethoxide, so "sodium hydroxide" is probably an error in the alt text, but I could not see the figure itself.
- **Considered and rejected:**
  - Wikipedia, Dieckmann condensation: names no substrate, base or solvent.
  - A patent (US 7132564) saying Dieckmann reactions are usually run in toluene or xylene with the alcohol distilled off: seen only in a search summary; not read.
- **Changes to the example:** None.

## Example 2: diethyl pimelate → ethyl 2-oxocyclohexane-1-carboxylate

- **Sources added:**
  - [LibreTexts, OpenStax 23.9](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/23%3A_Carbonyl_Condensation_Reactions/23.09%3A_Intramolecular_Claisen__Condensations_-_The_Dieckmann_Cyclization): secondary; close; read.
- **What the source says:**
  - Figure alt text, as returned by WebFetch: "Second reaction converts diethylheptanedioate (1,7-diester) to ethyl-2-oxo-cyclohexanecarboxylate and ethanol." Same reagents line as example 1; no yield.
- **Considered and rejected:**
  - Org. Synth. searches ("ethyl 2-oxocyclohexanecarboxylate", "2-carbethoxycyclohexanone", "Dieckmann"): no procedure for this compound.
- **Changes to the example:** None.

## Needs a person

- Read Org. Synth. 1937, 17, 30 to confirm that it is the Dieckmann cyclization of diethyl adipate (the title names only the product), and to settle the base and solvent. The examples say "NaOEt (1 equiv)" in "EtOH or toluene" at reflux; no source I read confirms toluene, the equivalents or the temperature.
- Look at the first figure of the OpenStax page: its alt text says sodium hydroxide, which would hydrolyze the ester. I marked the source `close` for that reason.
