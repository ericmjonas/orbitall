# Sources for imine-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/imine-formation.yaml`](../../reactions/v3/imine-formation.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: benzaldehyde + aniline → (E)-N-benzylideneaniline

- **Sources added:**
  - Sci. Rep. 2024, 14, 29772 (10.1038/s41598-024-76775-2), read on [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11608231/): primary; exact; read. DOI checked with `orgsyn.py info`.
  - Org. Synth. 1928, 8, 22, BENZALANILINE (10.15227/orgsyn.008.0022): exact by title; not read.
- **What the source says:**
  - Experimental section, preparation of the imine (product 1), as quoted in the search result and confirmed by WebFetch: "A mixture of aniline (10 mmol, 0.93 mL), benzaldehyde (10 mmol, 0.1 mL), and two drops of glacial acetic acid as the catalyst was stirred in EtOH at room temperature for 8 h." Then an ice bath, filtration and a cold ethanol wash. (0.1 mL of benzaldehyde is not 10 mmol; this looks like a typo in the paper for about 1.0 mL.) The reagents, catalyst and solvent match the example.
- **Considered and rejected:**
  - PMC9187627 (N-benzylideneaniline with Kinnow peel powder as catalyst): PMC returned a browser check on three tries, so it was not read; an unusual catalyst anyway.
  - Wikipedia, Schiff base: has no benzylideneaniline example. Wikipedia has no N-benzylideneaniline article at that title (404).
- **Changes to the example:** None.

## Example 2: cyclohexanone + benzylamine → N-benzylcyclohexanimine

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:**
  - Org. Synth. 1964, 44, 51, DIPHENYL KETIMINE: an N–H ketimine, not made by this condensation.
  - A patent (US 7517940) condensing cyclohexanone with 4,4′-methylenedianiline over 4 Å sieves in toluene at 100 °C: seen only in a search summary; not read, and patents aren't on the allowed list.
  - PMC6268485 (benzylamine with a 1,3-dione in refluxing toluene, water removed azeotropically): gives an enaminone, not an imine; not read.
  - [LibreTexts, OpenStax 19.8](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/19%3A_Aldehydes_and_Ketones-_Nucleophilic_Addition_Reactions/19.08%3A_Nucleophilic_Addition_of_Amines-_Imine_and_Enamine_Formation): read; its examples are an oxime and a 2,4-dinitrophenylhydrazone, not an N-alkyl ketimine.
- **Changes to the example:** None.

## Needs a person

- Example 2 has no source. It needs a primary procedure for a cyclohexanone N-benzyl imine with sieves or a Dean–Stark trap.
- Read Org. Synth. 1928, 8, 22 (benzalaniline): if it runs without acid or solvent, that is worth a note next to the acetic acid and ethanol conditions, which the Sci. Rep. paper supports.
- The example names the product (E); the paper doesn't assign the geometry.
