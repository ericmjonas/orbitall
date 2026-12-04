# Sources for grignard-ester-addition

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/grignard-ester-addition.yaml`](../../reactions/v3/grignard-ester-addition.yaml). Not checked by a
person.*

## Example 1: methyl benzoate → triphenylmethanol

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 21.7 on that site. Exact, but only a textbook scheme with no solvent. Read.
  - Org. Synth. 1943, 23, 98, TRIPHENYLCARBINOL (10.15227/orgsyn.023.0098). Marked analogous, since the title doesn't name the ester. Not read.
  - Org. Synth. 1999, 76, 12 (10.15227/orgsyn.076.0012). Analogous (a dimethyl tartrate acetonide and 2-naphthylmagnesium bromide). Not read.
- **What the source says:**
  - OpenStax, figure alt text: "Methyl benzoate reacts with two moles of phenyl magnesium bromide followed by acid hydrolysis" "forming a product with tetrahedral carbon single-bonded to three benzene rings and hydroxyl" "(triphenylmethanol (ninety-six percent))". Text: "Esters react with 2 equivalents of a Grignard reagent to yield a tertiary alcohol".
- **Considered and rejected:**
  - Wikipedia, Triphenylmethanol: says the preparation "from methyl benzoate or benzophenone and phenylmagnesium bromide is a common laboratory experiment", with no conditions. It adds nothing to OpenStax.
  - LibreTexts, 'The Grignard Reaction (Experiment)': uses benzophenone, not an ester.
  - Org. Synth. 1931, 11, 98, TRIETHYL CARBINOL: the title doesn't show the starting material.
- **Changes to the example:** None.

## Example 2: ethyl formate → pentan-3-ol

- **Sources added:** None.
- **What the source says:** None.
- **Considered and rejected:**
  - Org. Synth. 1935, 15, 11, DI-n-BUTYLCARBINOL: a symmetrical secondary alcohol, which could come from a formate ester, but the title doesn't show that. Not cited.
  - Org. Synth. searches "3-pentanol" and "ethyl formate magnesium bromide carbinol": nothing else.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 15, 11 (DI-n-BUTYLCARBINOL) is worth reading. If it is made from ethyl formate and butylmagnesium bromide, it is a good analogous source for example 2.
- Org. Synth. 23, 98 (TRIPHENYLCARBINOL) is worth reading for the solvent and temperature of example 1. If it starts from ethyl benzoate, not methyl benzoate, its match stays analogous.
- Example 1's solvent (dry Et₂O) and temperature (reflux) are not confirmed by the read source.
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
