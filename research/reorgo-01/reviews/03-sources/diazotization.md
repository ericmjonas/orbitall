# Sources for diazotization

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/diazotization.yaml`](../../reactions/v3/diazotization.yaml). Not checked by a
person.*

## Example 1: aniline → benzenediazonium chloride

- **Sources added:** (1) Wikipedia, 'Benzenediazonium chloride' (url). Exact. Read. (2) Wikipedia, 'Diazonium compound' (url). Analogous: a general statement about arenediazonium chlorides. Read.
- **What the source says:** (1) Synthesis section: "Diazotization of aniline with nitrous acid in the presence of hydrochloric acid gives phenyldiazonium chloride" and "The required nitrous acid can be generated in situ by combining sodium nitrite and hydrochloric acid." (2) Preparation section: chloride salts "are unstable at room temperature and are classically prepared at 0–5 °C"; "Due to these hazards, diazonium compounds are often not isolated. Instead they are used in situ."
- **Considered and rejected:** OpenStax Organic Chemistry on LibreTexts, section 24.8: its scheme diazotizes aniline with HNO₂ and H₂SO₄, giving the hydrogen sulfate, so it doesn't match the chloride. Org. Synth. DIAZOAMINOBENZENE (10.15227/orgsyn.014.0024), cited on the Wikipedia page: the title names the triazene, not the diazonium salt. Org. Synth. searches for 'benzenediazonium' and 'diazotization aniline': no fitting title.
- **Changes to the example:** None.

## Needs a person

- Neither source gives the 2.5 equivalents of HCl or the order of addition.
- Org. Synth. DIAZOAMINOBENZENE (10.15227/orgsyn.014.0024) may be worth reading for a checked diazotization of aniline; it would also bear on the file's triazene side reaction.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
