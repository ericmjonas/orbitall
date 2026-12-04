# Sources for claisen-condensation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/claisen-condensation.yaml`](../../reactions/v3/claisen-condensation.yaml). Not checked by a
person.*

## Example 1: ethyl acetate → ethyl 3-oxobutanoate

- **Sources added:** 
  - Org. Synth. 1926, 6, 36, "ETHYL ACETOACETATE" (10.15227/orgsyn.006.0036). Match: exact, from the title, which names the product. Not read.
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 23.7, "The Claisen Condensation Reaction". Secondary. Match: exact. Read.
- **What the source says:** 
  - LibreTexts figure text: "Two ethyl acetate molecules react with sodium ethoxide in ethanol followed by hydronium to produce ethyl acetoacetate, a beta-keto ester (seventy-five percent), and ethanol." The text says "1 equivalent of a base such as sodium ethoxide". No temperature.
- **Considered and rejected:** 
  - Wikipedia, "Claisen condensation": its ethyl acetate case is only an image, with no conditions in the text.
- **Changes to the example:** None.

## Example 2: ethyl propanoate → (±)-ethyl 2-methyl-3-oxopentanoate

- **Sources added:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 23.7, worked example. Secondary. Match: exact. Read.
- **What the source says:** 
  - Worked example: "The Claisen condensation of two equivalents of ethyl propanoate with sodium ethoxide followed by hydronium yields ethyl-2-methyl-3-oxopentanoate (a beta-keto ester), and ethanol." No solvent, temperature or stereochemistry.
- **Considered and rejected:** 
  - None.
- **Changes to the example:** None.

## Example 3: cyclohexanone + diethyl carbonate → (±)-ethyl 2-oxocyclohexane-1-carboxylate

- **Sources added:** 
  - Org. Synth. 1967, 47, 20, "2-CARBETHOXYCYCLOOCTANONE" (10.15227/orgsyn.047.0020). Match: analogous (the cyclooctanone analog of the product). Not read; chosen from the title.
- **What the source says:** Nothing was read.
- **Considered and rejected:** 
  - Org. Synth. title searches for "2-carbethoxycyclohexanone" and "ethyl 2-oxocyclohexanecarboxylate" found no procedure that makes this compound; the only hit uses a derivative of it as a starting material.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 6, 36 should be read: the title fits example 1, but the base and the temperature were not checked, and the example's "reflux" has no read source.
- Org. Synth. 47, 20 should be read to see whether it uses NaH and diethyl carbonate, as example 3 does.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
