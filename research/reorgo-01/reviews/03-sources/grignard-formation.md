# Sources for grignard-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/grignard-formation.yaml`](../../reactions/v3/grignard-formation.yaml). Not checked by a
person.*

## Example 1: bromobenzene → phenylmagnesium bromide

- **Sources added:** (1) Wikipedia, Phenylmagnesium bromide (url). Exact, read. (2) LibreTexts lab procedure, The Grignard Reaction (Experiment) (url). Close, read.
- **What the source says:** Wikipedia, Preparation: "Laboratory preparation involves treating bromobenzene with magnesium metal, usually in the form of turnings. A small amount of iodine may be used to activate the magnesium to initiate the reaction. Coordinating solvents such as ether or THF, are required to solvate (complex) the magnesium(II) center." LibreTexts: "add bromobenzene (330 mg, 2.1 mmol) and 0.7 mL of anhydrous diethyl ether"; "Weigh magnesium powder (50 mg, 2 mmol) and add it to your reaction vessel." It uses magnesium powder, and iodine only in an alternate procedure.
- **Considered and rejected:** Org. Synth. 1943, 23, 98, TRIPHENYLCARBINOL: probably uses phenylmagnesium bromide, but the title doesn't show it, so I left it out. An Org. Synth. search for "phenylmagnesium bromide" matched only unrelated bromides.
- **Changes to the example:** None.

## Example 2: bromobenzene → benzene-d (Mg, then D₂O)

- **Sources added:** Wikipedia, Phenylmagnesium bromide (url). Close, read.
- **What the source says:** "The solvent must be aprotic since alcohols and water contain an acidic proton and thus react with phenylmagnesium bromide to give benzene." This supports the proton transfer with water, which the example's notes mention. It says nothing about D₂O or benzene-d.
- **Considered and rejected:** No source for the D₂O quench itself was found.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 1943, 23, 98 (triphenylcarbinol) is worth reading as a checked procedure for making phenylmagnesium bromide.
- The D₂O quench in example 2 has no direct source.
