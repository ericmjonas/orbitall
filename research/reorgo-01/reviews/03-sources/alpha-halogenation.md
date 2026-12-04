# Sources for alpha-halogenation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/alpha-halogenation.yaml`](../../reactions/v3/alpha-halogenation.yaml). Not checked by a
person.*

## Example 1: cyclohexanone → (±)-2-bromocyclohexan-1-one

- **Sources added:** (1) OpenStax Organic Chemistry, section 22.3, on LibreTexts. Match: analogous (acetophenone). Read: yes. (2) Org. Synth. 1930, 10, 12, "BROMOACETONE" (doi 10.15227/orgsyn.010.0012). Match: analogous (acetone). Read: no, title only.
- **What the source says:** OpenStax 22.3, figure description: "Acetophenone reacts with bromine in acetic acid to form alpha-bromoacetophenone in 72 percent yield." Body text: "Bromine in acetic acid solvent is often used."
- **Considered and rejected:** Org. Synth. searches for "2-bromocyclohexanone" found nothing. A polymer paper on PubMed Central (PMC9606805) appears, from a search summary, to make α-bromocyclohexanone with bromine at 25–30 °C, but the page returned a browser check and could not be read, so it is not cited.
- **Changes to the example:** None.

## Example 2: (±)-2-methylcyclohexan-1-one → (±)-2-bromo-2-methylcyclohexan-1-one

- **Sources added:** (1) OpenStax Organic Chemistry, section 22.3, on LibreTexts. Match: exact. Read: yes. (2) Org. Synth. 1957, 37, 8, "2-CHLORO-2-METHYLCYCLOHEXANONE and 2-METHYL-2-CYCLOHEXENONE" (doi 10.15227/orgsyn.037.0008). Match: analogous (chlorination of the same ketone). Read: no, title only.
- **What the source says:** OpenStax 22.3, figure description: "2-methyl cyclohexanone reacts with bromine in acetic acid to form 2-bromo-2-methyl-cyclohexanone, which when heated reacts with pyridine to form 2-methyl-2-cyclohexenone in 63 percent yield." It gives no temperature and doesn't mention the minor 6-bromo product.
- **Considered and rejected:** None.
- **Changes to the example:** None.

## Needs a person

- The Org. Synth. BROMOACETONE title doesn't say how the compound is made. Someone should read it to confirm that it is an acid-promoted bromination of acetone, and drop it if not.
- The Org. Synth. 2-chloro-2-methylcyclohexanone procedure is worth reading: it would confirm halogenation at the more substituted carbon of 2-methylcyclohexanone.
- Example 2's note about the minor 2-bromo-6-methyl product has no source.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
