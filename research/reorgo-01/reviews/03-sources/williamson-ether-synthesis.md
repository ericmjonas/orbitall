# Sources for williamson-ether-synthesis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/williamson-ether-synthesis.yaml`](../../reactions/v3/williamson-ether-synthesis.yaml). Not checked by a
person.*

## Example 1: phenol → ethoxybenzene

- **Sources added:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 18.2, "Preparing Ethers", worked example. Secondary. Match: close (NaOH in place of K₂CO₃; no solvent). Read.
  - PLoS ONE 2014, 9, e115457 (10.1371/journal.pone.0115457; read on PMC as PMC4278708). Primary. Match: analogous (substituted phenols with propargyl bromide). Read.
- **What the source says:** 
  - LibreTexts, worked example: phenol, "First with sodium hydroxide, then ethyl bromide", gives ethyl phenyl ether.
  - PLoS ONE, Method A: "To 1 eq (0.1 g) phenol added (1.2–2.7 eq.) propargyl bromide and (2–4 eq.) K2CO3 in acetone (3 ml)." "The reaction mixture was refluxed at 80°C till reaction completion based on TLC monitoring." The phenols are all substituted, such as 4-nitrophenol and 2-bromo-4-methylphenol.
- **Considered and rejected:** 
  - Wikipedia, "Williamson ether synthesis": general only; it names acetonitrile and DMF as common solvents.
  - Org. Synth. 1929, 9, 12, "ANISOLE": an aryl methyl ether, but the title doesn't show that it is made from an alkyl halide, so it isn't cited.
  - Org. Synth. title searches for "phenetole" and "phenyl ether potassium carbonate" found nothing that fits.
- **Changes to the example:** None.

## Example 2: (R)-butan-2-ol → (R)-2-methoxybutane

- **Sources added:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 18.2. Secondary. Match: analogous (cyclopentanol). Read.
- **What the source says:** 
  - Figure text: "Cyclopentanol reacts with sodium hydride in T H F to form cyclopentanoxide. This attacks methyl iodide to form cyclopentyl methyl ether product (74%)."
- **Considered and rejected:** 
  - A US patent that makes sec-butyl methyl ether from 2-butanol with KOH and iodomethane at 50 °C (72%) appeared in a search summary. Not read, and not on an allowed site.
  - Org. Synth. 1961, 41, 9, "CHOLESTANYL METHYL ETHER": the title doesn't show the method, so it isn't cited.
- **Changes to the example:** None.

## Needs a person

- Example 1: the PLoS ONE paper says "refluxed at 80°C" in acetone, which boils at 56 °C; the 80 °C is probably the bath. Bromoethane boils at 38 °C, so a real procedure in refluxing acetone would need a good condenser or excess halide. Not changed, since no read source runs this exact reaction.
- Example 2: no source for the retention of configuration with this alcohol.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
