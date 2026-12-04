# Sources for acid-chloride-alcoholysis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/acid-chloride-alcoholysis.yaml`](../../reactions/v3/acid-chloride-alcoholysis.yaml). Not checked by a
person.*

## Example 1: benzoyl chloride and (R)-butan-2-ol → (R)-butan-2-yl benzoate

- **Sources added:** OpenStax Organic Chemistry on LibreTexts, section 21.4 (url). Analogous: its alcohol is cyclohexanol. Read.
- **What the source says:** In the alt text of the scheme under 'Conversion of Acid Halides into Esters: Alcoholysis': "The reaction of benzoyl chloride with cyclohexanol in pyridine forms cyclohexyl benzoate (ninety-seven percent)." The text adds that these reactions "are usually carried out in the presence of pyridine or NaOH". Et₃N, CH₂Cl₂ and a temperature are not mentioned.
- **Considered and rejected:** PMC5504491 (a search summary said it adds benzoyl chloride at 0 °C to a secondary alcohol, DMAP and Et₃N in CH₂Cl₂, giving 4-methoxypentyl benzoate): the closest match to the example's conditions, but the page could not be fetched, so it is not cited. Org. Synth. titles BENZYL BENZOATE and 4-CHLOROBUTYL BENZOATE: the titles don't show an acid chloride with an alcohol.
- **Changes to the example:** None.

## Example 2: benzoyl chloride and MeOH → methyl benzoate

- **Sources added:** None.
- **What the source says:** Nothing read. The LibreTexts page above lists benzoyl chloride with ethanol (ethyl benzoate) only as an exercise answer, with no conditions.
- **Considered and rejected:** Org. Synth. search for 'methyl benzoate': no title names it.
- **Changes to the example:** None.

## Needs a person

- PMC5504491, 'Oxidation of Secondary Methyl Ethers to Ketones', is worth reading: it may give a real benzoylation of a secondary alcohol with Et₃N in CH₂Cl₂ at 0 °C, which is what example 1 claims.
- No source found supports Et₃N in CH₂Cl₂ at 0 °C to rt for either example; the one read source uses pyridine.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
