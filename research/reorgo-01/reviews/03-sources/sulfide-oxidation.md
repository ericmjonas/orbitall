# Sources for sulfide-oxidation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/sulfide-oxidation.yaml`](../../reactions/v3/sulfide-oxidation.yaml). Not checked by a
person.*

## Example 1: thioanisole → (±)-methyl phenyl sulfoxide

- **Sources added:**
  - Org. Synth. 1966, 46, 78 (10.15227/orgsyn.046.0078), "METHYL PHENYL SULFOXIDE". Match `exact`, not read.
  - Org. Synth. 2003, 80, 184 (10.15227/orgsyn.080.0184), "MILD AND SELECTIVE OXIDATION OF SULFUR COMPOUNDS IN TRIFLUOROETHANOL: DIPHENYL DISULFIDE AND METHYL PHENYL SULFOXIDE". Match `analogous` (the same product by another method), not read.
  - LibreTexts (OpenStax) 18.7, "Thiols and Sulfides", a secondary text. Match `close`, read.
- **What the source says:**
  - Org. Synth. 46, 78: not read. Wikipedia's "Thioanisole" page cites it for "Oxidation of sulfur via addition of a single oxygen atom gives methyl phenyl sulfoxide". Neither the title nor Wikipedia names the oxidant.
  - OpenStax 18.7: "Treatment of a sulfide with hydrogen peroxide, H2O2, at room temperature yields the corresponding sulfoxide (R2SO)," and the figure: "Methyl phenyl sulfide undergoes a reaction with hydrogen peroxide to form methyl phenyl sulfoxide."
- **Considered and rejected:**
  - Org. Synth. 1990, 68, 49 and 2009, 86, 121: enantioselective oxidations of other aryl methyl sulfides, which make one enantiomer, not the racemate.
  - PMC papers on catalyzed H₂O₂ oxidation of thioanisole (PMC11133824, PMC12314863): catalysis studies, not this example's periodate method.
  - Patents that use NaIO₄ in methanol and water on other sulfides: not on an allowed site.
- **Changes to the example:** None.

## Example 2: thioanisole → methyl phenyl sulfone

- **Sources added:** LibreTexts (OpenStax) 18.7, a secondary text. Match `close`, read.
- **What the source says:** "and further oxidation of the sulfoxide with a peroxyacid yields a sulfone (R2SO2)." and the figure: "It further reacts with peracetic acid to form methyl phenyl sulfone." So it uses peroxyacetic acid on the sulfoxide, not mCPBA on the sulfide.
- **Considered and rejected:** Org. Synth. 1958, 38, 62, "METHYL p-TOLYL SULFONE": the title doesn't show that it is made by oxidation. Org. Synth. 2025, 102, 185 uses methyl phenyl sulfone as a starting material.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 1966, 46, 78 is marked `exact` because its title names the product and Wikipedia ties it to the oxidation of thioanisole, but its oxidant wasn't confirmed. A person should read it to check that it uses NaIO₄ in methanol and water at 0 °C. If it doesn't, change the match to `close`.
- The web search budget for the session ran out partway through this batch, so the search for open primary papers (PMC, Beilstein) was short and found no experimental section that runs this example. Another pass could look again.
