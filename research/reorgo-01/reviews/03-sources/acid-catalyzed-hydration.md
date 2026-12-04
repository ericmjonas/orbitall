# Sources for acid-catalyzed-hydration

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/acid-catalyzed-hydration.yaml`](../../reactions/v3/acid-catalyzed-hydration.yaml). Not checked by a
person.*

## Example 1: 1-methylcyclohexene → 1-methylcyclohexan-1-ol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Org. Synth. 1973, 53, 94 (doi 10.15227/orgsyn.053.0094), "OXYMERCURATION-REDUCTION: ALCOHOLS FROM OLEFINS: 1-METHYLCYCLOHEXANOL": it names the product, but the title shows it is oxymercuration, a different reaction. OpenStax section 8.4 shows oxymercuration of 1-methylcyclopentene, also a different reaction.
- **Changes to the example:** None.

## Example 2: 2-methylpropene → 2-methylpropan-2-ol

- **Sources added:** OpenStax Organic Chemistry, section 8.4, on LibreTexts (secondary). Exact, read. It is a textbook mechanism, not a procedure.
- **What the source says:** Mechanism figure description: "A 3-step reaction mechanism shows 2-methylpropene reacting with hydronium ion to form 2-methyl-2-propanol." Body text: "The reaction takes place on treatment of the alkene with water and a strong acid catalyst, such as H2SO4". No concentration or temperature.
- **Considered and rejected:** Org. Synth. searches ("tert-butyl alcohol", "hydration olefin sulfuric acid") found no acid-catalyzed alkene hydration.
- **Changes to the example:** None.

## Example 3: 3,3-dimethylbut-1-ene → 2,3-dimethylbutan-2-ol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** LibreTexts pages on carbocation rearrangements came up in a search, but the search summary said they show HCl and HBr addition to this alkene, not hydration. Not read, not cited.
- **Changes to the example:** None.

## Needs a person

- Examples 1 and 3 have no source. Organic Syntheses seems to have no simple acid-catalyzed alkene hydration; a primary kinetics paper would be the place to look for example 3's product ratio.
- The Org. Synth. oxymercuration of 1-methylcyclohexene (doi 10.15227/orgsyn.053.0094) suggests that the practical route to example 1's product is oxymercuration. Someone could consider saying so in the notes.
- The session's web search budget ran out partway through this batch, and Crossref rate-limited the Org. Synth. title searches heavily, so fewer searches were made than planned.
