# Sources for hell-volhard-zelinsky

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/hell-volhard-zelinsky.yaml`](../../reactions/v3/hell-volhard-zelinsky.yaml). Not checked by a
person.*

## Example 1: butanoic acid → (±)-2-bromobutanoic acid

- **Sources added:** (1) OpenStax Organic Chemistry, section 22.4, on LibreTexts. Match: analogous (heptanoic acid). Read: yes. (2) Wikipedia, "2-Bromobutyric acid". Match: close (same acid and product; no phosphorus reagent or conditions named). Read: yes. (3) Org. Synth. 1931, 11, 20, "a-BROMOISOVALERIC ACID" (doi 10.15227/orgsyn.011.0020). Match: analogous. Read: no, title only. (4) Org. Synth. 1925, 4, 9, "a-BROMO-n-CAPROIC ACID" (doi 10.15227/orgsyn.004.0009). Match: analogous. Read: no, title only.
- **What the source says:** OpenStax 22.4, figure description: "Heptanoic acid reacts with bromine, phosphorus tribromide, to form 2-bromoheptanoic acid in 90 percent yield". Wikipedia, Production section: "(±)-2-Bromobuyric acid may be prepared by the acid-catalyzed Hell–Volhard–Zelinsky reaction, where butyric acid is treated with elemental bromine." (The misspelling is Wikipedia's, and the sentence has no citation.)
- **Considered and rejected:** Wikipedia's "Hell–Volhard–Zelinsky halogenation" page: its example is propionic acid to alanine, and it gives no temperature. It does say that "The reaction is initiated by addition of a catalytic amount of PBr3, after which one molar equivalent of Br2 is added", which agrees with the example's amounts. Org. Synth. "dl-Alanine" and "2-Methylenedodecanoic Acid", cited there, were not added because their titles don't name an α-bromo acid.
- **Changes to the example:** None.

## Needs a person

- "Neat" and "heated" have no read source. The two Org. Synth. procedures would confirm them, and whether they use PBr₃, PCl₃ or red phosphorus.
- Wikipedia's HVZ page says: "In practice a molar equivalent of PBr3 is often used anyway to overcome the slow reaction kinetics." The example says catalytic PBr₃. I didn't change it.
- The Wikipedia source for this exact acid is weak (one uncited sentence). Drop it if a better one is found.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
