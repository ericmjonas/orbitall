# Sources for cuprate-conjugate-addition

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/cuprate-conjugate-addition.yaml`](../../reactions/v3/cuprate-conjugate-addition.yaml). Not checked by a
person.*

## Example 1: cyclohex-2-en-1-one → (±)-3-methylcyclohexan-1-one

- **Sources added:** LibreTexts (OpenStax) 19.13, "Conjugate Nucleophilic Addition to α,β-Unsaturated Aldehydes and Ketones", a secondary text. Match `close`, read.
- **What the source says:** the figure in the organocopper section: "2-cyclohexenone reacts with methyl magnesium bromide or methyl lithium, then hydronium, to yield 1-methyl-2-cyclohexen-1-ol, or with Gilman reagent, then hydronium, to yield 3-methylcyclohexanone." On the reagent: "Two equivalents of this react with copper iodide in ether to form lithium diorganocopper (Gilman reagent)." It gives no temperature, and its workup is H₃O⁺, not NH₄Cl.
- **Considered and rejected:** Wikipedia, "Gilman reagent" and "Reactions of organocopper reagents": neither runs this enone with Me₂CuLi. Crossref searches for "3-methylcyclohexanone", "lithium dimethylcuprate" and "conjugate addition cuprate cyclohexenone" gave no Organic Syntheses title for this addition; Org. Synth. 1988, 66, 52 (a cyanocuprate addition and cyclization) is too far from it.
- **Changes to the example:** None.

## Example 2: (±)-5-methylcyclohex-2-en-1-one → (±)-trans-3,5-dimethylcyclohexan-1-one

- **Sources added:** None.
- **What the source says:** Not applicable.
- **Considered and rejected:** Wikipedia, "Reactions of organocopper reagents": it doesn't mention 5-substituted cyclohexenones or trans addition. A Crossref search for "3,5-dimethylcyclohexanone" gave no title that fits.
- **Changes to the example:** None.

## Needs a person

- Example 2's trans selectivity has no source. It probably needs a primary paper that isn't open access.
- The temperature in both examples, −78 °C to 0 °C, has no source.
- The web search budget for the session ran out partway through this batch, so the search for open primary papers (PMC, Beilstein) was short and found no experimental section that runs this example. Another pass could look again.
