# Sources for ozonolysis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/ozonolysis.yaml`](../../reactions/v3/ozonolysis.yaml). Not checked by a
person.*

## Example 1: 1-methylcyclohexene → 6-oxoheptanal

- **Sources added:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 8.8, "Oxidation of Alkenes: Cleavage to Carbonyl Compounds", exercise answer. Secondary. Match: close (Zn and acetic acid in place of Me₂S). Read.
  - J. Org. Chem. 2012, 78, 42, "Tandem Application of C–C Bond-Forming Reactions with Reductive Ozonolysis" (10.1021/jo3015775; read on PMC as PMC3537893). Primary. Match: analogous (other alkenes; pyridine in place of the Me₂S workup). Read.
- **What the source says:** 
  - LibreTexts, exercise answer: 1-methylcyclohexene with O₃, then Zn, CH₃CO₂H gives CH₃COCH₂CH₂CH₂CH₂CHO. The text says "the ozonide is immediately treated with a reducing agent, such as zinc metal in acetic acid", and gives no solvent or temperature for the ozone step.
  - J. Org. Chem., general procedure (as summarized by the fetch tool, with quoted fragments): the alkene and dry pyridine in dry CH₂Cl₂ under N₂, cooled to −78 °C, then "a stream of O3/O2" until "consumption of alkene was complete". The only alkene named in the text read is 3-butenylbenzene.
- **Considered and rejected:** 
  - Wikipedia, "Ozonolysis": general conditions only ("ozone is bubbled through a solution of the alkene in methanol at −78 °C"; "Dichloromethane is often used as a 1:1 cosolvent"; dimethyl sulfide among the reductants).
  - Org. Synth. title searches ("ozonolysis", "6-oxoheptanal", "ozone aldehyde", "ozonide") found only ozonolyses of benzalmalonates and nitronates.
- **Changes to the example:** None.

## Example 2: (E)-but-2-ene → ethanal

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** 
  - No source found; this is a teaching example.
- **Changes to the example:** None.

## Needs a person

- No read source runs example 1 with Me₂S in CH₂Cl₂ at −78 °C on this alkene. The substrate and product are supported by OpenStax, and the ozone step's solvent and temperature by the J. Org. Chem. general procedure for other alkenes.
- The J. Org. Chem. quote came through the fetch tool's summary, with only fragments verbatim. A person should check the wording.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
