# Sources for baeyer-villiger-oxidation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/baeyer-villiger-oxidation.yaml`](../../reactions/v3/baeyer-villiger-oxidation.yaml). Not checked by a
person.*

## Example 1: (±)-2-methylcyclohexanone → (±)-7-methyloxepan-2-one

- **Sources added:** None.
- **What the source says:** Nothing was read that runs this example.
- **Considered and rejected:** 
  - PMC1449013 (a paper on a Pseudomonas cyclopentadecanone monooxygenase): a web-search summary said it mentions making the racemic lactone from 2-methylcyclohexanone with m-chloroperbenzoic acid in dichloromethane. Three attempts to read it returned PMC's browser-check page, so it is not cited.
  - RSC Adv., 10.1039/d0ra03335a (read on PMC as PMC9054370): oxidizes 2-methylcyclohexanone, but with 60% H₂O₂ and Ga(OTf)₃ or Er(OTf)₃ in toluene at 70 °C, and the page read doesn't say which lactone forms. It doesn't support the point of the example.
  - A US patent with an mCPBA/CH₂Cl₂ procedure at 20 °C turned up in a search summary. Not read, and not on an allowed site.
  - Wikipedia, "Baeyer–Villiger oxidation": gives the migratory order and names mCPBA, but has nothing specific to this ketone.
  - Org. Synth. title searches ("Baeyer-Villiger", "caprolactone", "perbenzoic acid ketone", "peroxytrifluoroacetic acid", "lactone peracetic acid") found no fitting procedure.
- **Changes to the example:** None.

## Example 2: (S)-3-phenylbutan-2-one → (S)-1-phenylethyl acetate

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** 
  - One web search found only an enzyme (PAMO) entry listing 3-phenylbutan-2-one as a substrate. No source for the mCPBA reaction or its retention of configuration.
- **Changes to the example:** None.

## Needs a person

- No example has a source. PMC1449013 is worth opening in a browser for example 1: if it does describe mCPBA in CH₂Cl₂, it is a close or exact source.
- Example 2 looks like a teaching example built on the classic retention experiments; a person may know the original paper.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
