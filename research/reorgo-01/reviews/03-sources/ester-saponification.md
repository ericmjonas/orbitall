# Sources for ester-saponification

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/ester-saponification.yaml`](../../reactions/v3/ester-saponification.yaml). Not checked by a
person.*

## Example 1: ethyl benzoate → benzoic acid and ethanol

- **Sources added:** OpenStax Organic Chemistry on LibreTexts, section 21.6 (url). Analogous: ethyl propanoate. Read.
- **What the source says:** Section 21.6, under 'Conversion of Esters into Carboxylic Acids: Hydrolysis': the scheme shows ethyl propanoate "reacting with aqueous sodium hydroxide followed by treatment with acid" (alt text, as WebFetch returned it), and the text says "When ethyl propanoate labeled with 18O in the ether-like oxygen is hydrolyzed in aqueous NaOH, the 18O label shows up exclusively in the ethanol product." No cosolvent or temperature.
- **Considered and rejected:** Org. Synth. search for 'saponification': only enzymatic procedures. Search for 'benzoic acid saponification' failed (Crossref rate limit).
- **Changes to the example:** None.

## Example 2: (R)-butan-2-yl acetate → (R)-butan-2-ol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Not searched separately: the search budget was gone.
- **Changes to the example:** None.

## Needs a person

- The labeling experiment in the read source places ¹⁸O in the ether-like oxygen, which ends up in the ethanol. The file's v2 notes speak of a carbonyl ¹⁸O label. These are two different experiments and don't conflict, but someone may want to check the file's wording against the source.
- No source supports H₂O/EtOH at reflux, or example 2.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
