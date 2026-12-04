# Fable 5.2: decisions on the reviews of radical-hbr-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/radical-hbr-addition.yaml`](../../reactions/v1/radical-hbr-addition.yaml), and what it changed
in [`reactions/v2/radical-hbr-addition.yaml`](../../reactions/v2/radical-hbr-addition.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | Benzoyl peroxide gives benzoyloxy radicals, not alkoxy radicals. | accepted | Correct. The step now names both, by peroxide type. Left out the decarboxylation to phenyl radical. | high |
| 2 | Astra E2 | "Cyclic alkenes give cis and trans products" doesn't hold for, say, cyclohexene. | accepted | Made it conditional on the product having cis and trans isomers. | high |
| 3 | Astra E3 | "More stable" isn't always "more substituted", and the radical is tertiary in example 2. | partly accepted | Limited the rule to alkyl-substituted alkenes and renamed the `via` so it's secondary only for hex-1-ene. Kept "less substituted carbon" in step 3, which is right for both examples. | high |
| 4 | Astra E4 | Radical halogenation doesn't have "the same initiation": it starts by X–X homolysis. | accepted | Rewrote the note. | high |
| 5 | Astra E5 | Inhibitors suppress the chain, not all HBr addition. | accepted | `evidence[1]` now says the anti-Markovnikov addition is suppressed. | high |
| 6 | Astra S1 | Give the enantiomeric composition of the 1-methylcyclohexene products. | accepted | Both cis and trans are chiral, so each is (±). Left out the CIP working. | high |
| 7 | Astra S2 | Say how much peroxide, the form of HBr, and how the chain is started. | partly accepted | Added "a small amount" to the peroxide. Step 1 already says heat or light. | high |
| 8 | Astra S3 | Suppressing the chain doesn't speed up the ionic reaction. | rejected | The note and `competes_with` don't claim that it does. | high |
| 9 | Astra S4 | "HBr only" should be scoped to the hydrogen halides. | accepted | Added "Of the hydrogen halides". The reasons given for HCl and HI are right. | high |
| 10 | Astra U1 | Is the 1-methylcyclohexene example documented with both diastereomers? | partly accepted | See row 11. | medium |
| 11 | Fable | (my own find) The cis/trans mixture isn't even. Goering's studies of radical HBr addition to 1-substituted cyclohexenes found mostly anti addition, which here gives the cis isomer. | fixed | Added a hedged sentence to the example's notes. From memory, not looked up. | medium |
| 12 | Fable | (my own find) `also_known_as` lists "Kharasch addition", which usually means the radical addition of polyhalomethanes to alkenes. | fixed | Replaced with "Kharasch–Mayo peroxide effect". | medium |

## Needs a person

- Row 11: check Goering, Abell and Aycock (J. Am. Chem. Soc. 1952) and later work for the cis:trans result from 1-methylcyclohexene and its conditions. If it can't be confirmed, delete the last sentence of the example's notes.
- Row 12: confirm the preferred alternative name.

## Outside this file

None.
