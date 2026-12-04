# Sources for weinreb-ketone-synthesis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/weinreb-ketone-synthesis.yaml`](../../reactions/v3/weinreb-ketone-synthesis.yaml). Not checked by a
person.*

## Example 1: N-methoxy-N-methylbenzamide + CH₃MgBr → acetophenone

- **Sources added:**
  - Eur. J. Org. Chem. 2010, 2709 (10.1002/ejoc.200901420), read as the author manuscript on PMC (PMC3818920). Primary paper; analogous (the 3,4-dimethoxy analog of this amide); read. The DOI passes `orgsyn.py info`.
- **What the source says:**
  - Main text: "Addition of MeMgBr to 2 then yielded 3′,4′-dimethoxyacetophenone (3, 97% yield)." And: "Thus, N-methoxy-N-methylbenzamide could be converted to benzophenone and n-butylphenyl ketone", with no procedure and yields "not optimized".
  - For the procedure, see example 2.
- **Considered and rejected:**
  - Wikipedia "Weinreb ketone synthesis": general only, with no solvent or temperature. It does say the intermediate "is stable only at low temperatures, requiring a low-temperature quench."
  - Org. Synth. searches "N-methoxy-N-methylamide ketone", "Weinreb amide Grignard", "N-methoxy-N-methyl amide organolithium", "N-methoxy-N-methylbenzamide" and "acetophenone from amide methylmagnesium": no title that is plainly a Weinreb ketone synthesis. Org. Synth. 2017, 94, 184, "N-Methoxy-N-methylcyanoformamide", is a reagent for making Weinreb amides, not this reaction.
  - Other PMC hits from the search (PMC7337984, PMC9594154) run Weinreb amides with Grignard reagents at 0 °C, but on other substrates; not read in full and not cited.
- **Changes to the example:** None.

## Example 2 (new): N-methoxy-3,4-dimethoxy-N-methylbenzamide + CH₃MgBr → 3′,4′-dimethoxyacetophenone

- **Sources added:**
  - Eur. J. Org. Chem. 2010, 2709 (10.1002/ejoc.200901420), PMC3818920. Primary paper; exact; read.
- **What the source says:**
  - Experimental section, compound 3, step 2. As returned by the fetch (it quotes in short pieces, so this is close to verbatim but not checked word for word): Weinreb amide 2 (125.0 mg, 0.554 mmol) in dry THF (5.0 mL) under nitrogen was cooled to −10 °C; MeMgBr (554 μL, 1.66 mmol) was added dropwise at −10 °C; the mixture was warmed to 0 °C and stirred for 1 h, quenched with saturated aqueous NH₄Cl (5 mL) and extracted with EtOAc; chromatography gave 96.2 mg of 3, 97%.
  - Step 1 is headed "Step1: preparation of Weinreb amide 2", and begins "In a clean, dry 10 mL round bottom flask equipped with a stirring bar, were placed PPh3 (526.0 mg, 2.0 mmol)".
- **Considered and rejected:** None.
- **Changes to the example:** Added as a new example. It is a real, read case of what example 1 illustrates: three equivalents of Grignard reagent, and a 97% yield of the ketone.

## Needs a person

- The paper doesn't name amide 2. I named it from its stated starting materials (3,4-dimethoxybenzoic acid and N,O-dimethylhydroxylamine hydrochloride); a person should check the name and the product name against the paper's scheme.
- The new example's note says the amide was made "with PPh₃ and I₂". That comes from the paper's title and the first line of step 1; I didn't read the rest of step 1 (the base, for instance).
- Example 1 itself (the parent benzamide to acetophenone, with an HCl quench) still has no source that runs it. The original Nahm and Weinreb paper would be the place to look; it wasn't found on an allowed open site.
- The file's `competes_with` says warming can cause over-addition. The read procedure warms from −10 °C to 0 °C for an hour with three equivalents and reports 97% ketone. That doesn't contradict the file, but it shows the intermediate survives at 0 °C.
