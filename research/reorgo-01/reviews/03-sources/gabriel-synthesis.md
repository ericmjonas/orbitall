# Sources for gabriel-synthesis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/gabriel-synthesis.yaml`](../../reactions/v3/gabriel-synthesis.yaml). Not checked by a
person.*

## Example 1: 1-bromobutane → butan-1-amine

- **Sources added:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 24.6, "Synthesis of Amines". Secondary. Match: analogous (a general alkyl halide, and basic hydrolysis in place of hydrazine). Read.
  - Org. Synth. 1932, 12, 10, "BENZYL PHTHALIMIDE" (10.15227/orgsyn.012.0010). Match: analogous (the alkylation step with a benzyl group). Not read; chosen from the title.
- **What the source says:** 
  - LibreTexts figure text: "Phthalimide reacts with potassium hydroxide and ethanol, then alkyl halide and N,N-dimethylformamide, then sodium hydroxide and water to form a primary amine." The text: "Basic hydrolysis of the N-alkylated imide then yields a primary amine product."
- **Considered and rejected:** 
  - Wikipedia, "Gabriel synthesis": describes the Ing–Manske hydrazine method and the phthalhydrazide precipitate, but gives no solvent, temperature or named substrate.
  - LibreTexts supplemental module "Gabriel Synthesis": says the method makes n-butylamine and that hydrazine is usually used, but gives no conditions.
  - Org. Synth. title searches ("Gabriel synthesis amine", "potassium phthalimide", "phthalimide hydrazine") found no butylamine procedure.
- **Changes to the example:** None.

## Needs a person

- No source was found for the hydrazine step's conditions (N₂H₄ in EtOH at reflux) or for 1-bromobutane itself.
- Org. Synth. 12, 10 (benzyl phthalimide) is worth reading for the alkylation conditions.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
