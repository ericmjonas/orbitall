# Sources for e1-alcohol-dehydration

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/e1-alcohol-dehydration.yaml`](../../reactions/v3/e1-alcohol-dehydration.yaml). Not checked by a
person.*

## Example 1: (±)-2-methylcyclohexan-1-ol → 1-methylcyclohexene and 3-methylcyclohexene

- **Sources added:** (1) Wikipedia, Evelyn effect (url). Close, read. (2) J. Chem. Educ. 1994, 71, 440 (doi 10.1021/ed071p440), The Dehydration of 2-Methylcyclohexanol Revisited: The Evelyn Effect. Close, not read; the DOI came from the Wikipedia page and passed `orgsyn.py info`. (3) LibreTexts lab procedure, Preparation of Cyclohexene from Cyclohexanol (url). Analogous (cyclohexanol), read.
- **What the source says:** Wikipedia: "there are 3 possible products, 3-methyl-cyclohexene,1-methyl-cyclohexene, methylene-cyclohexane"; "1-methylcyclohexene is preferentially formed in the early stages of the reaction"; in the first tenth of the distillate "the alkene is about 93% l-methylcyclohexene", and "at the end of the distillation one finds a value as low as 55% of l-methyl isomer". The page does not name the acid. LibreTexts: "Pour cyclohexanol (10.0 g, 10.6 mL, b.p. 161°) into a 50 mL round bottom flask", "cautiously add 85% phosphoric acid (3 mL)", "Heat the round bottom flask slowly with a small flame", collecting the distillate. This supports the 85% H₃PO₄ and the distillation.
- **Considered and rejected:** Org. Synth. 1977, 56, 101, 3-METHYLCYCLOHEXENE: the title says it is a reductive cleavage of an allylic alcohol derivative, a different reaction. Org. Synth. 1925, 5, 33, CYCLOHEXENE: the title doesn't show how it is made. A LibreTexts search found no procedure for 2-methylcyclohexanol itself.
- **Changes to the example:** None.

## Example 2: (±)-3,3-dimethylbutan-2-ol → 2,3-dimethylbut-2-ene

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Org. Synth. searches for "2,3-dimethyl-2-butene" and "pinacolyl alcohol" found nothing relevant.
- **Changes to the example:** None.

## Example 3: (±)-1,2-diphenylethan-1-ol → (E)-1,2-diphenylethene

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Org. Synth. 1943, 23, 86, trans-STILBENE: the title names the product but not the starting material or the reaction, so I left it out. A web search for the TsOH dehydration found only patents on other alcohols.
- **Changes to the example:** None.

## Needs a person

- **Possible contradiction with the mechanism.** Wikipedia's Evelyn effect page says of a later study of the 2-methylcyclohexanol dehydration: "Their conclusion was that the mechanism is neither E1 or E2 but rather 'E-2 like', exhibiting first order kinetics", and that the product ratio changes during the distillation (cis and trans alcohols react at different rates). The file uses this reaction as its main E1 example and gives one product ratio. I changed nothing outside `examples`; a person should decide whether the notes should mention this, or whether another example suits E1 better.
- The J. Chem. Educ. paper (doi 10.1021/ed071p440) was not read. It would confirm the acid used.
- Org. Synth. 1943, 23, 86 (trans-stilbene) and 1925, 5, 33 (cyclohexene) may be worth a look.
- Examples 2 and 3 have no sources. The session's web search budget ran out partway through this batch, so fewer searches of PubMed Central and Beilstein were made than planned.
