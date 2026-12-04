# Sources for acid-catalyzed-ester-hydrolysis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/acid-catalyzed-ester-hydrolysis.yaml`](../../reactions/v3/acid-catalyzed-ester-hydrolysis.yaml). Not checked by a
person.*

## Example 1: ethyl benzoate → benzoic acid and ethanol

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** Org. Synth. searches for "ester hydrolysis acid" and "benzoic acid hydrolysis" gave no procedure whose title shows an acid-catalyzed ester hydrolysis. Wikipedia's "Ester" page describes the equilibrium in general, but names no ester or acid, so it was not cited.
- **Changes to the example:** None.

## Example 2: tert-butyl benzoate → benzoic acid and isobutylene (TFA)

- **Sources added:** Tetrahedron Lett. 2018, 59, 1763, "dM-Dim for carboxylic acid protection" (doi 10.1016/j.tetlet.2018.03.076), read as the open author manuscript PMC6161831. Match: close. Read: yes.
- **What the source says:** From the main text: "We treated 7a (1 equivalent) and tertiary butyl benzoate (1 equivalent) with TFA at room temperature in the same pot." and "After 30 minutes, tertiary butyl benzoate was completely consumed while 7a remained intact." The main text gives no solvent or amount of TFA, and the benzoic acid was not isolated; the details would be in the supporting information, which was not read.
- **Considered and rejected:** Wikipedia's "Ester" page says that tert-butyl esters "undergo elimination to give the carboxylic acid and isobutylene" under strongly acidic conditions, but names no substrate or acid. A patent general method (TFA, 20 equiv, in CH₂Cl₂ at rt for 1 to 8 h) turned up in a search summary only and was not read. Org. Synth. search "trifluoroacetic acid tert-butyl ester cleavage": no fitting title.
- **Changes to the example:** None.

## Needs a person

- Example 1 has no source. A lab-manual or kinetics paper on the acid hydrolysis of ethyl benzoate would do.
- Example 2: the source supports TFA at room temperature, but not CH₂Cl₂ as the solvent or isobutylene as the byproduct. The paper's supporting information may give the solvent.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
