# Sources for amine-alkylation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/amine-alkylation.yaml`](../../reactions/v3/amine-alkylation.yaml). Not checked by a
person.*

## Example 1: benzyl bromide and excess CH₃NH₂ → N-methylbenzylamine

- **Sources added:** (1) OpenStax Organic Chemistry on LibreTexts, section 24.6 (url). Analogous: 1-bromooctane with ammonia. Read. (2) Org. Synth. 1928, 8, 38, BENZYLANILINE (10.15227/orgsyn.008.0038). Analogous: aniline. Not read.
- **What the source says:** Section 24.6, 'SN2 Reactions of Alkyl Halides': "treatment of 1-bromooctane with a twofold excess of ammonia leads to a mixture containing only 45% octylamine. A nearly equal amount of dioctylamine is produced by double alkylation." Wikipedia's 'Amine alkylation' article lists the Org. Synth. benzylaniline procedure among its examples of amine alkylation, with no conditions.
- **Considered and rejected:** Org. Synth. search for 'N-methylbenzylamine': no matches.
- **Changes to the example:** None.

## Example 2: (±)-butan-2-amine and excess CH₃I → the trimethylammonium iodide

- **Sources added:** OpenStax Organic Chemistry on LibreTexts, section 24.7 (url). Analogous: 1-methylpentylamine (hexan-2-amine). Read.
- **What the source says:** Section 24.7, 'Hofmann Elimination': "an amine is completely methylated by reaction with an excess amount of iodomethane". Alt text of the scheme: "1-Methylpentylamine reacts with excess methyl iodide to form (1-methylpentyl)trimethyl-ammonium iodide". No base or solvent is named.
- **Considered and rejected:** A patent found by search (n-octylamine, CH₃I, aqueous NaOH): not from an allowed site, and a different base and solvent. Org. Synth. search for 'trimethylammonium iodide': nothing relevant.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. BENZYLANILINE (10.15227/orgsyn.008.0038) is worth reading, to see how much excess amine a checked procedure uses.
- No source found supports K₂CO₃ in MeOH for example 2, or EtOH at rt for example 1.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
