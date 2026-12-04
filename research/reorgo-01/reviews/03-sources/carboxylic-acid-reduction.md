# Sources for carboxylic-acid-reduction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/carboxylic-acid-reduction.yaml`](../../reactions/v3/carboxylic-acid-reduction.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: benzoic acid → benzyl alcohol (LiAlH₄)

- **Sources added:**
  - [LibreTexts, OpenStax 17.4](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/17%3A_Alcohols_and_Phenols/17.04%3A_Alcohols_from_Carbonyl_Compounds_-_Reduction): secondary; analogous (9-octadecenoic acid); read.
- **What the source says:**
  - Figure alt text, as returned by WebFetch: 9-octadecenoic acid "reacts first with lithium aluminum hydride and ether, then hydronium" "to form 9-octadecen-1-ol." Text: "carboxylic acid and ester reductions are usually carried out with the more reactive reducing agent LiAlH4."
  - OpenStax 21.3 (cited for example 2) adds, as returned by WebFetch: "acid reductions require higher temperatures and extended reaction times." This fits the example's reflux, but names no temperature.
- **Considered and rejected:**
  - Org. Synth. searches ("benzyl alcohol lithium aluminum hydride", "lithium aluminum hydride reduction acid"): nothing that reduces an acid to an alcohol with LiAlH₄.
- **Changes to the example:** None.

## Example 2: 4-(methoxycarbonyl)benzoic acid → methyl 4-(hydroxymethyl)benzoate (BH₃·THF)

- **Sources added:**
  - [LibreTexts, OpenStax 21.3](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/21%3A_Carboxylic_Acid_Derivatives-_Nucleophilic_Acyl_Substitution_Reactions/21.03%3A_Reactions_of_Carboxylic_Acids): secondary; analogous (p-nitrophenylacetic acid); read.
- **What the source says:**
  - As returned by WebFetch: "Borane reacts with carboxylic acids faster than with any other functional group", "Reaction of an acid with BH3/THF occurs rapidly at room temperature", and (alt text) "The conversion of p-nitrophenylacetic acid with borane in T H F" gives "2-(p-nitrophenyl)ethanol (ninety-four percent)." The surviving group is nitro, not an ester.
- **Considered and rejected:**
  - Org. Synth. 2025, 102, 19 (borane–ammonia with TiCl₄ for reducing carboxylic acids): a different reagent system.
  - A PMC and Beilstein search for the borane reduction of monomethyl terephthalate found only patents and unrelated papers.
- **Changes to the example:** None.

## Needs a person

- Example 2's substrate, and borane's selectivity for an acid over an ester, have no source. The OpenStax example shows selectivity over a nitro group only.
- Example 1's THF at reflux is not confirmed for benzoic acid; the read analog uses ether.
