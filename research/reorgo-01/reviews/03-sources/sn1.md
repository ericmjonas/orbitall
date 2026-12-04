# Sources for sn1

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/sn1.yaml`](../../reactions/v3/sn1.yaml). Not checked by a
person.*

## Example 1: tert-butyl chloride → tert-butanol

- **Sources added:**
  - Wikipedia, "tert-Butyl chloride". Secondary; close (water alone, no acetone); read.
  - Wikipedia, "SN1 reaction". Secondary; analogous (tert-butyl bromide); read.
- **What the source says:**
  - "tert-Butyl chloride", Reactions section: "When tert-butyl chloride is dissolved in water, it undergoes a hydrolysis to tert-butyl alcohol." "When dissolved in alcohols, the corresponding t-butyl ethers are produced."
  - "SN1 reaction": its example is "the hydrolysis of tert-butyl bromide forming tert-butanol".
- **Considered and rejected:**
  - Org. Synth. 1928, 8, 50, "tert.-BUTYL CHLORIDE": makes the chloride, the reverse of this example.
  - Org. Synth. search "tert-butyl chloride hydrolysis": nothing else.
- **Changes to the example:** None.

## Example 2: (R)-3-bromo-3-methylhexane → 3-methylhexan-3-ol, racemic or nearly so

- **Sources added:**
  - Wikipedia, "SN1 reaction". Secondary; analogous (the chloride, with iodide as the nucleophile); read.
- **What the source says:**
  - Its stereochemistry example is the reaction of "(S)-3-chloro-3-methylhexane with an iodide ion, which yields a racemic mixture of 3-iodo-3-methylhexane". It adds that "backside attack, which leads to inversion of configuration, is preferred", so racemization is usually incomplete.
- **Considered and rejected:** No Organic Syntheses search was run for this one: it is a teaching example, not a preparation.
- **Changes to the example:** None.

## Needs a person

- All sources are Wikipedia. Neither example has a primary source, and nothing read mentions aqueous acetone. These are classic solvolysis examples from the kinetics literature, not preparative reactions, so Organic Syntheses is unlikely to have them.
- Example 2 looks like a textbook illustration. I found no report of this hydrolysis with measured optical purity.
