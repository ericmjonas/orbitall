# Fable 5.2: decisions on the reviews of alpha-halogenation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alpha-halogenation.yaml`](../../reactions/v1/alpha-halogenation.yaml), and what it changed
in [`reactions/v2/alpha-halogenation.yaml`](../../reactions/v2/alpha-halogenation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S2 | examples[1].notes: 6-bromo-2-methylcyclohexan-1-one is misnumbered | accepted | Locants {2,6} tie, so the first-cited prefix (bromo) gets 2: 2-bromo-6-methylcyclohexan-1-one. Added that it forms as cis and trans isomers. | high |
| 2 | Gemini E2, E3, Astra E1 | summary, fails_when[1], related note: base does not lead to haloform for every ketone | accepted | Only methyl ketones can lose CX₃⁻. Other ketones are polyhalogenated. Reworded all three places. | high |
| 3 | Gemini E3(a) | fails_when[1]: in base, halogenation is not confined to "that carbon" | accepted | Dropped "on that carbon"; now says the reaction doesn't stop at one halogen. | medium |
| 4 | Astra E2 | outcome.regiochemistry: "more substituted enol" stated too strongly; rate of enol formation matters | partly accepted | Kept the textbook rule (Clayden, McMurry) but as a usual preference, with the reason given as the faster-forming enol. | high |
| 5 | Astra E3 | "Only one halogen is added" with one equivalent is too absolute | accepted | Now "the main product has one halogen". | high |
| 6 | Astra E4, Gemini S3 | outcome.stereochemistry: racemate statement is not general | accepted | Made it conditional on the enol having no other stereocenter, and added the diastereomer case. | high |
| 7 | Astra E5 | evidence[0]: equality of rates is not unconditional | partly accepted | Kept the classic result but added "under the same conditions" and "at the same α carbon". Astra's replacement text was too long for a student. | high |
| 8 | Gemini S1 | explain why the first halogen slows further enolization | accepted | Added to the summary: the C=O oxygen becomes less basic. | high |
| 9 | Gemini S2 | I₂ alone is reversible preparatively; needs an oxidant | rejected | Not in the course textbooks, and the file is about the mechanism; not sure enough of the detail to add it. See Needs a person. | medium |
| 10 | Gemini S4, Astra S4 | safety: α-halo ketones are lachrymators; HBr is given off | accepted | True and matters in a teaching lab. | high |
| 11 | Gemini S5 | related: add thermodynamic-enolate-formation, e2 and sn2 | accepted | Dehydrobromination to the enone is the standard use of the product (McMurry). | high |
| 12 | Astra S1 | add CIP priorities for the (±) products | rejected | The (±) labels are right as they stand; the priorities add length, not content. | high |
| 13 | Astra S3 | steps[2–3]: make the electron flow explicit | accepted | Added that the OH lone pair reforms the C=O as C–Br forms. | high |
| 14 | Astra S5 | evidence[1]: say it is a substrate isotope effect | partly accepted | Added "a primary kinetic isotope effect" only. | high |
| 15 | Astra S6 | related[3].note: contrast arene bromination in more detail | rejected | The existing note is enough. | high |
| 16 | Astra U1 | can't confirm 2-bromo-2-methylcyclohexanone is the major product | rejected | It is the standard textbook example (McMurry). Kept as major, but see Needs a person. | medium |

## Needs a person

- examples[1]: the major/minor assignment for 2-methylcyclohexanone with Br₂ in AcOH is the textbook answer; a person may want a primary source for the ratio.
- Gemini S2: whether to warn that preparative α-iodination with I₂ alone is reversible (HI reduces the α-iodo ketone).

## Outside this file

- Gemini S5: `eas-bromination` has no link back to this file.
