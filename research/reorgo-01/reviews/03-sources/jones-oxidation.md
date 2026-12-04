# Sources for jones-oxidation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/jones-oxidation.yaml`](../../reactions/v3/jones-oxidation.yaml). Not checked by a
person.*

## Example 1: butan-1-ol → butanoic acid

- **Sources added:**
  - LibreTexts (OpenStax Organic Chemistry) 17.7, "Oxidation of Alcohols". Secondary; analogous (1-decanol); read.
- **What the source says:**
  - Text description of the scheme: "1-decanol reacts with chromium trioxide, hydronium ion and acetone to form decanoic acid with 93 percent yield."
- **Considered and rejected:**
  - Wikipedia "Jones oxidation": general only. The reagent is "prepared by dissolving chromium trioxide in aqueous sulfuric acid", and "this acidic mixture is then added to an acetone solution of the substrate"; "The oxidation is very rapid and quite exothermic." No named substrate with conditions.
  - Org. Synth. 1972, 52, 5, "ALDEHYDES FROM PRIMARY ALCOHOLS BY OXIDATION WITH CHROMIUM TRIOXIDE: HEPTANAL": stops at the aldehyde, so it is the contrast (dry Cr(VI)), not this reaction.
  - Org. Synth. searches "Jones reagent oxidation", "chromic acid oxidation acetone ketone", "chromium trioxide oxidation alcohol acetone" and "butyric acid from butyl alcohol oxidation": nothing that is plainly a Jones oxidation.
- **Changes to the example:** None.

## Example 2: 4-tert-butylcyclohexan-1-ol → 4-tert-butylcyclohexan-1-one

- **Sources added:**
  - LibreTexts (OpenStax Organic Chemistry) 17.7. Secondary; close (same substrate and product, but sodium dichromate in aqueous acetic acid); read.
- **What the source says:**
  - Text description of the scheme: "4-tert-butylcyclohexanol reacts with sodium dichromate, water, acetic acid, and water to form 4-tert-butylcyclohexanone", "91 percent yield".
- **Considered and rejected:**
  - Org. Synth. 1977, 56, 99, "POLYMERIC CARBODIIMIDE. MOFFAT OXIDATION: 4-tert-BUTYLCYCLOHEXANONE" and Org. Synth. 1978, 58, 122, "OXIDATION OF ALCOHOLS BY METHYL SULFIDE – N-CHLOROSUCCINIMIDE – TRIETHYLAMINE: 4-tert-BUTYLCYCLOHEXANONE": this example's product, but by sulfur-based oxidations, not chromium.
  - Org. Synth. 1965, 45, 77, "NORTRICYCLANONE": Wikipedia's Jones oxidation page cites it, but the title doesn't say how the ketone is made.
- **Changes to the example:** None. The read source oxidizes this alcohol with dichromate in acetic acid. That is a different chromium(VI) method, and doesn't show that the Jones reagent is wrong here.

## Needs a person

- Example 2 is the one to look at. The only read source for this substrate uses Na₂Cr₂O₇ in aqueous acetic acid, not CrO₃ and H₂SO₄ in acetone. Either find a real Jones oxidation of this alcohol, or swap the example for a secondary alcohol with a published Jones procedure.
- Org. Synth. 1965, 45, 77 (nortricyclanone), and the cyclooctanone procedure that Wikipedia's Jones oxidation page cites (not found by title search), are worth reading as possible real Jones examples for a secondary alcohol.
- Nothing read gives the temperatures in either example, or the propan-2-ol quench in example 1's note.
