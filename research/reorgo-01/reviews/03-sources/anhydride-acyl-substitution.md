# Sources for anhydride-acyl-substitution

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/anhydride-acyl-substitution.yaml`](../../reactions/v3/anhydride-acyl-substitution.yaml). Not checked by a
person.*

## Example 1: salicylic acid → aspirin

- **Sources added:** LibreTexts, "1: Synthesis of Aspirin (Experiment)", a teaching-lab procedure. Exact; read.
- **What the source says:** "Place 2.0 g (0.015 mole) of salicylic acid in a 125-mL Erlenmeyer flask." "Add 5 mL (0.05 mole) of acetic anhydride, followed by 5 drops of conc. H2SO4". "Heat the flask gently on the steam bath for at least 10 minutes." "Add 50 mL of water and cool the mixture in an ice bath." (Procedure section.) Wikipedia's "Aspirin" agrees on the catalyst: "Small amounts of sulfuric acid (and occasionally phosphoric acid) are almost always used as a catalyst."
- **Considered and rejected:** Crossref has no Org. Synth. title with "aspirin" or "acetylsalicylic acid".
- **Changes to the example:** None. The source says steam bath, which is consistent with "about 80 °C" but doesn't give that number.

## Example 2: aniline → acetanilide

- **Sources added:** LibreTexts, "1: Acetylation of Aniline (Experiment)", a teaching-lab procedure. Exact (after the change below); read.
- **What the source says:** "Dissolve 500 mg of aniline in 14 mL of water." "Add 0.45 mL of concentrated hydrochloric acid." "Add the acetic anhydride to the solution of aniline hydrochloride in water, mix by swirling, and immediately add the sodium acetate solution." (Part 1.) A second LibreTexts procedure ("2.8: The preparation of Acetanilide from Aniline"), seen only as a search summary, also dissolves the aniline with HCl first.
- **Considered and rejected:** Wikipedia's "Acetanilide" gives only the equation, with no conditions. Crossref has no Org. Synth. title with "acetanilide".
- **Changes to the example:** Added aqueous HCl (1 equiv; 0.45 mL of concentrated acid for 500 mg of aniline is about 1 equiv) as the first reagent, wrote the sodium acetate as an aqueous solution added last, and added a sentence to the note: the HCl dissolves the aniline as its salt, and the acetate frees it. The example had left the HCl out.

## Needs a person

The `shows` line of example 2 still says "with no catalyst", which is true. The summary or steps elsewhere in the file were not checked against the HCl/acetate procedure.

*Limits of this search: the session's web-search budget ran out partway, and pmc.ncbi.nlm.nih.gov began answering with a browser check, so several open-access papers found by search could not be read.*
