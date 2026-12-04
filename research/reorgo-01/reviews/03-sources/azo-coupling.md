# Sources for azo-coupling

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/azo-coupling.yaml`](../../reactions/v3/azo-coupling.yaml). Not checked by a
person.*

## Example 1: benzenediazonium chloride + phenol → (E)-4-(phenyldiazenyl)phenol

- **Sources added:**
  - Sci. Rep. 2023, 13, 13766 (10.1038/s41598-023-40905-z), read on PMC (PMC10447455). Primary paper; close; read.
  - Int. J. Mol. Sci. 2022, 23, 5352 (10.3390/ijms23105352), read on PMC (PMC9141926). Primary paper; close; read.
  - Both DOIs pass `orgsyn.py info`.
- **What the source says:**
  - Sci. Rep., synthesis of 4-hydroxyazobenzene (Azo-OH): "NaNO2 (3.7100 g, 54.00 mmol) in 25 mL of water was slowly added at 0 °C and stirred for 1 h." "NaOH (5.0018 g, 125.00 mmol) and phenol (7.8015 g, 82.90 mmol) were dissolved in water (50 mL)." The diazonium solution was "slowly dripped into it at 0 °C and stirred for 2 h." "The precipitate was filtered and washed with H2O (200 mL)". "Yield: 9.88 g, 92.3%."
  - Int. J. Mol. Sci., section 3.3.3, compound 5: "Aniline (4) (1.00 g, 10.74 mmol) was added to the aqueous solution of hydrochloric acid (18%, 8 mL) at 0–5 °C." "Phenol (1.40 g, 14.88 mmol) was dissolved in 3.5N NaOH (10 mL)". "The reaction mixture was stirred for 1 h at 0–5 °C." "The total yield was 71%."
- **Considered and rejected:**
  - Wikipedia "Azo coupling": "Illustrative is the reaction of phenol with benzenediazonium chloride to give a Solvent Yellow 7" and "The reaction is faster at high pH." Right example, but no conditions beyond that, and the two papers are better.
  - Org. Synth. search "p-hydroxyazobenzene": no matches.
- **Changes to the example:** None. Both procedures use NaOH (not Na₂CO₃), state no pH, and filter the product off without a separate HCl step. That differs from the example's reagent line, but doesn't show it to be wrong, so the sources are marked `close` and the example is left alone.

## Example 2: benzenediazonium chloride + N,N-dimethylaniline → 4-dimethylaminoazobenzene

- **Sources added:**
  - Org. Synth. 1922, 2, 47, "METHYL RED" (10.15227/orgsyn.002.0047). Analogous (same coupler, N,N-dimethylaniline; the diazonium ion is from anthranilic acid); not read.
- **What the source says:** Not read; title only.
- **Considered and rejected:**
  - Org. Synth. 1936, 16, 12, "COUPLING OF o-TOLIDINE AND CHICAGO ACID": an azo coupling, but to a naphthol-type coupler, so further from this example.
  - Wikipedia "Methyl yellow": gives no preparation ("Butter yellow was synthesized by Peter Griess in the 1860s"); it does say "It is a possible carcinogen."
  - Org. Synth. search "p-dimethylaminoazobenzene": no matches.
- **Changes to the example:** None.

## Needs a person

- Example 1's reagent line ("aqueous Na₂CO₃ or dilute NaOH to about pH 9–10, then dilute HCl on workup") isn't what either read procedure does: both dissolve the phenol in fairly strong NaOH (2.5 M and 3.5 N), add the acidic diazonium solution, and filter. By my arithmetic the HCl carried in with the diazonium solution is comparable to, or more than, the NaOH, which may be why the neutral phenol precipitates without an acid step; I'm not sure of this. A person may want to reword the reagents to "phenol in aqueous NaOH" and drop the HCl step.
- Org. Synth. 1922, 2, 47 (methyl red) is worth reading for the pH and buffer used with N,N-dimethylaniline (the example says acetic acid and sodium acetate).
