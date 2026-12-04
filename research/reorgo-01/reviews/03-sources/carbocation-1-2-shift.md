# Sources for carbocation-1-2-shift

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/carbocation-1-2-shift.yaml`](../../reactions/v3/carbocation-1-2-shift.yaml). Not checked by a
person.*

## Example 1: 3,3-dimethylbut-1-ene and HCl → 2-chloro-2,3-dimethylbutane and 3-chloro-2,2-dimethylbutane

- **Sources added:** OpenStax Organic Chemistry on LibreTexts, section 7.11 (url). Close: same alkene, reagent and products, but different proportions, and no solvent. Read.
- **What the source says:** Section 7.11, body text: "reaction of 3,3-dimethyl-1-butene with HCl leads to an equal mixture of unrearranged 3-chloro-2,2-dimethylbutane" and "rearranged 2-chloro-2,3-dimethylbutane" (two fragments, as WebFetch returned them). No solvent or temperature.
- **Considered and rejected:** The LibreTexts 'Carbocation Rearrangements' supplemental module: its examples are in images with no readable text.
- **Changes to the example:** None. The source's 'equal mixture' disagrees with the example's 'major' and 'minor', but it is a textbook statement with no conditions, and product ratios for this addition depend on the solvent. Left for a person.

## Example 2: 3-methylbut-1-ene and HCl → 2-chloro-2-methylbutane and 2-chloro-3-methylbutane

- **Sources added:** OpenStax Organic Chemistry on LibreTexts, section 7.11 (url). Exact, though it gives no solvent. Read.
- **What the source says:** Section 7.11, figure caption: "2-chloro-3-methylbutane (approximately 50 percent) and 2-chloro-2-methylbutane (approximately 50 percent)." The text says the reaction "yields a substantial amount of 2-chloro-2-methylbutane".
- **Considered and rejected:** A LibreTexts workbook page that, by a search summary, gives about 40% and 60%: not fetched.
- **Changes to the example:** None.

## Example 3: (±)-3,3-dimethylbutan-2-ol and HBr → 2-bromo-2,3-dimethylbutane

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Org. Synth. search for 'pinacolyl alcohol' failed (Crossref rate limit); the web search for this reaction was not run (budget used up).
- **Changes to the example:** None.

## Example 4: (±)-1-cyclobutylethan-1-ol → 1-methylcyclopentene

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Not searched: a made-up teaching example, and the search budget was gone.
- **Changes to the example:** None.

## Needs a person

- Example 1's proportions: OpenStax says the two chlorides form as 'an equal mixture'; the example (and v2's review) says the rearranged one is major. Someone should check a primary source, and note that the ratio depends on the solvent.
- Neither example 1 nor 2 has a source for CH₂Cl₂ as the solvent.
- Examples 3 and 4 have no source.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
