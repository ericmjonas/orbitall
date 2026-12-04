# Sources for grignard-enone-1-2-addition

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/grignard-enone-1-2-addition.yaml`](../../reactions/v3/grignard-enone-1-2-addition.yaml). Not checked by a
person.*

## Example 1: cyclohex-2-en-1-one → (±)-1-methylcyclohex-2-en-1-ol

- **Sources added:** LibreTexts (OpenStax) 19.13, "Conjugate Nucleophilic Addition to α,β-Unsaturated Aldehydes and Ketones", a secondary text. Match `close`, read.
- **What the source says:** the figure in the organocopper section: "2-cyclohexenone reacts with methyl magnesium bromide or methyl lithium, then hydronium, to yield 1-methyl-2-cyclohexen-1-ol, or with Gilman reagent, then hydronium, to yield 3-methylcyclohexanone." It gives no solvent, and its workup is H₃O⁺, not NH₄Cl. It doesn't mention a minor 1,4-product.
- **Considered and rejected:** a Crossref search for "1-methyl-2-cyclohexen-1-ol" gave no Organic Syntheses title that fits. LibreTexts (Vollhardt map) 18.10 has general statements only.
- **Changes to the example:** None.

## Example 2: cyclohex-2-en-1-one → (±)-cyclohex-2-en-1-ol (Luche reduction)

- **Sources added:** Wikipedia, "Luche reduction", a secondary text. Match `analogous` (enones in general, not this one), read.
- **What the source says:** "The active reductant is described as "cerium borohydride", which is generated in situ from NaBH4 and CeCl3(H2O)7." and "An enone forms an allylic alcohol in a 1,2-addition, and the competing conjugate 1,4-addition is suppressed." Methanol is named as the solvent. The page has no cyclohexenone example and no ratios.
- **Considered and rejected:** Crossref searches for "2-cyclohexen-1-ol" and "2-cyclohexenol" gave no Organic Syntheses title that fits. Luche's 1978 paper (10.1021/ja00475a040, as cited in a search result) isn't open access and wasn't read, so it isn't cited.
- **Changes to the example:** None.

## Example 3: chalcone → (E)-1,1,3-triphenylprop-2-en-1-ol

- **Sources added:** None.
- **What the source says:** Not applicable.
- **Considered and rejected:** one web search for chalcone with PhLi and PhMgBr found only general pages. Wikipedia, "Organolithium reagent", has general statements on 1,2- against 1,4-addition, and not this compound.
- **Changes to the example:** None.

## Needs a person

- Example 3 has no source for either claim: that PhLi adds 1,2 to chalcone, or that PhMgBr adds 1,4. Both need a primary paper or a textbook that a person reads.
- Example 2's note, that NaBH₄ alone gives cyclohexanol as the by-product, has no source here; Luche's paper should settle it.
- The web search budget for the session ran out partway through this batch, so the search for open primary papers (PMC, Beilstein) was short and found no experimental section that runs this example. Another pass could look again.
