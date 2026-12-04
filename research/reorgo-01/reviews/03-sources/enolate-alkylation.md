# Sources for enolate-alkylation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/enolate-alkylation.yaml`](../../reactions/v3/enolate-alkylation.yaml). Not checked by a
person.*

## Example 1: cyclohexanone → (±)-2-methylcyclohexan-1-one

- **Sources added:** LibreTexts, OpenStax Organic Chemistry, section 22.7, Alkylation of Enolate Ions (url). Analogous (2-methylcyclohexanone), read. A secondary source.
- **What the source says:** "Ketones, esters, and nitriles can all be alkylated using LDA or related dialkylamide bases in tetrahydrofuran (THF)." The page's worked example is 2-methylcyclohexanone (see example 2), not cyclohexanone. It gives no temperature.
- **Considered and rejected:** Org. Synth. searches for "2-methylcyclohexanone" gave procedures that start from that ketone, not ones that make it by methylating cyclohexanone.
- **Changes to the example:** None.

## Example 2: (±)-2-methylcyclohexan-1-one → 2,6-dimethylcyclohexan-1-one

- **Sources added:** (1) The same LibreTexts page (url). Exact, read. (2) Org. Synth. 1972, 52, 39 (doi 10.15227/orgsyn.052.0039), THE FORMATION AND ALKYLATION OF SPECIFIC ENOLATE ANIONS FROM AN UNSYMMETRICAL KETONE: 2-BENZYL-2-METHYLCYCLOHEXANONE AND 2-BENZYL-6-METHYLCYCLOHEXANONE. Analogous (benzyl, not methyl), not read.
- **What the source says:** Reaction scheme (figure text): "2-Methylcyclohexanone reacts with L D A in T H F to form two intermediates, which react with methyl iodide" to give "2,6-dimethylcyclohexanone (56 percent) and 2,2-dimethylcyclohexanone (6 percent), respectively." Text: "Thus, alkylation of 2-methylcyclohexanone occurs primarily at C6 (secondary) rather than C2 (tertiary)." No temperature, and no cis to trans ratio.
- **Considered and rejected:** Org. Synth. 1999, 76, 239 (manganese enolates, 2-benzyl-6-methylcyclohexanone): a different metal. Org. Synth. 1968, 48, 40 (2-n-butyl-2-methylcyclohexanone): alkylation at C2, the opposite regiochemistry. Wikipedia's Triethylborane page was reported by a search to give 2,6-dimethylcyclohexanone with KHMDS and BEt₃; different reagents, and I didn't read it.
- **Changes to the example:** Added to the notes that 2,2-dimethylcyclohexan-1-one also forms (6%, against 56% of the 2,6 isomer), as the read source reports. The product, reagents, solvent and temperature are unchanged.

## Needs a person

- The −78 °C in both examples is standard, but the read source gives no temperature.
- The read source gives no cis to trans ratio for 2,6-dimethylcyclohexanone, so that part of example 2 is unsupported.
- Reading Org. Synth. 1972, 52, 39 would give real conditions for kinetic alkylation of this ketone at C6.
