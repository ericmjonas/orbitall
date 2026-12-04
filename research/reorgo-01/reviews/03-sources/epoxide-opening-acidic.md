# Sources for epoxide-opening-acidic

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/epoxide-opening-acidic.yaml`](../../reactions/v3/epoxide-opening-acidic.yaml). Not checked by a
person.*

## Example 1: 2,2-dimethyloxirane → 2-methoxy-2-methylpropan-1-ol

- **Sources added:** US patent 7,563,920 B2, Example 1, read at patents.google.com/patent/US7563920B2/en (its robots.txt allows `/patent/`): exact, read.
- **What the source says:** Example 1, "Synthesis of 2-Methoxyisobutanol (MIBOL)": "A solution of 2,2-dimethyloxirane (148.68 g, 2 mol) in methanol (700 mL) was added dropwise to a solution of concentrated sulfuric acid (46 mg) in methanol (10 ml) proceeding under air. The solution was heated under reflux for 4 hours and then cooled to room temperature." Yield: "(187.08 g, 90%, b.p.: 137.5-139.0° C.)". NMR: "3.37 (s, 2 H, CH2)" and "75.2 (C)", which fit the methoxy group on the tertiary carbon.
- **Considered and rejected:** LibreTexts pages on epoxide opening (Wade 15.8, McMurry 18.6) show only unnamed epoxides with methanol. An Org. Synth. search for "isobutylene oxide" didn't finish (Crossref rate limit).
- **Changes to the example:** Added `temperature: reflux`. The example had no temperature, and the source runs it at reflux.

## Example 2: (R)-styrene oxide → (S)-2-methoxy-2-phenylethan-1-ol

- **Sources added:** None.
- **What the source says:** No source was read.
- **Considered and rejected:** Sci. Rep. 2024 (doi 10.1038/s41598-024-68497-2) opens styrene oxide with methanol over a zirconium MOF at rt, but the text read doesn't name the product or its regiochemistry, the epoxide is racemic, and the catalyst isn't H₂SO₄. Org. Synth. 1928, 8, 102 makes styrene oxide. Org. Synth. 2012, 89, 9 opens it with fluoride.
- **Changes to the example:** None.

## Needs a person

- Example 2 has no source. Its inversion at the benzylic carbon needs a paper that opens enantiopure styrene oxide in acidic methanol and reports the product's configuration and ee. Some loss of ee is plausible there, and the file says the reaction inverts.
- The source for example 1 is a patent, read on Google Patents. The USPTO's own PDF is a scan and couldn't be read.
