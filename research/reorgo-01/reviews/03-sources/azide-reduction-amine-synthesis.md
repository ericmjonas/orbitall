# Sources for azide-reduction-amine-synthesis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/azide-reduction-amine-synthesis.yaml`](../../reactions/v3/azide-reduction-amine-synthesis.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: (S)-2-bromooctane → (R)-octan-2-amine

- **Sources added:**
  - [Wikipedia, Staudinger reaction](https://en.wikipedia.org/wiki/Staudinger_reaction): secondary; analogous (1,3,5-tris(aminomethyl)-2,4,6-triethylbenzene), for the reduction step only; read.
- **What the source says:**
  - Section on the Staudinger reduction, as returned by WebFetch: "Triphenylphosphine or tributylphosphine are most commonly used." and the intermediate "is then subjected to hydrolysis to produce a phosphine oxide and an amine." No solvent is given, and nothing on the SN2 step.
- **Considered and rejected:**
  - Org. Synth. searches ("2-octylamine", "alkyl azide", "amine from azide", "azide amine reduction triphenylphosphine"): no procedure that makes an amine from an alkyl azide.
  - PMC7037692 (vic-diamines from amino alcohols; azide by SN2, then PPh₃ and water in CH₂Cl₂): seen only in a search summary, not read, so not cited.
  - PMC9458194 (phosphinoarenesulfonamide Staudinger reduction): a different phosphine; not read.
- **Changes to the example:** None.

## Example 2: 1-azido-2-phenylethane → 2-phenylethan-1-amine

- **Sources added:**
  - [LibreTexts, OpenStax 24.6](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/24%3A_Amines_and_Heterocycles/24.06%3A_Synthesis_of_Amines): secondary; exact; read.
- **What the source says:**
  - Figure alt text in the azide synthesis part, as returned by WebFetch: "1-Bromo-2-phenylethane reacts with sodium azide and ethanol to form 2-phenylethyl azide." and "This reacts with lithium aluminum hydride in ether, then water to form 2-phenylethylamine with 89 percent yield." This matches the example's LiAlH₄, Et₂O and aqueous workup.
- **Considered and rejected:**
  - Org. Synth. search for "phenethylamine": only α,β-dimethyl-β-phenethylamine, unrelated.
- **Changes to the example:** None.

## Needs a person

- Example 1 has no source for its own substrate, for DMF in the azide step, or for the inversion. A primary paper with a stereodefined secondary azide would be better than the Wikipedia page.
- OpenStax makes the azide in ethanol; example 1 uses DMF. Different substrate, so nothing was changed.
