# Sources for tbs-protection

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/tbs-protection.yaml`](../../reactions/v3/tbs-protection.yaml). Not checked by a
person.*

## Example 1: (±)-butane-1,3-diol → (±)-4-[(tert-butyldimethylsilyl)oxy]butan-2-ol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Two web searches for this mono-silylation in PMC and Beilstein found no procedure. A search summary of a nucleoside paper said TBSCl and imidazole in DMF protect the primary OH selectively, but the paper wasn't fetched and the substrate differs.
- **Changes to the example:** None.

## Example 2: benzyl alcohol → benzyl tert-butyldimethylsilyl ether

- **Sources added:** (1) Wikipedia, 'Silyl ether' (url). Analogous: a general statement. Read. (2) Corey and Venkateswarlu, J. Am. Chem. Soc. 1972, 94, 6190 (10.1021/ja00772a043). Analogous. Not read.
- **What the source says:** (1) Formation section: "the Corey protocol in which the alcohol is reacted with a silyl chloride and imidazole at high concentration in DMF". WebFetch paraphrased the rest: primary alcohols can be protected in under an hour. No amounts or temperature.
- **Considered and rejected:** PMC10719903 (by a search summary, a dibromobenzyl alcohol with TBSCl and imidazole in DMF at 23 °C for 16 h): the best candidate, but the page could not be fetched. Patents with nitrobenzyl and methoxybenzyl alcohols: not from allowed sites. Org. Synth. searches for 'tert-butyldimethylsilyl' and 'silyl ether protection alcohol': no title shows a TBS protection of a simple alcohol.
- **Changes to the example:** None.

## Needs a person

- PMC10719903 is worth reading: it may give a real TBS protection of a benzylic alcohol in DMF, with amounts.
- Corey's paper (10.1021/ja00772a043) should be read, since the file's evidence section also relies on it.
- Example 1 (selectivity in butane-1,3-diol) has no source.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
