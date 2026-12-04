# Fable 5.2: decisions on the reviews of robinson-annulation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/robinson-annulation.yaml`](../../reactions/v1/robinson-annulation.yaml), and what it changed
in [`reactions/v2/robinson-annulation.yaml`](../../reactions/v2/robinson-annulation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E2 | outcome.stereochemistry: the quaternary carbon isn't a stereocenter until the aldol step | accepted | The triketone is achiral; the aldol picks one of two equivalent carbonyls. Rewrote it. | high |
| 2 | Astra E1 | "Other enolates would make strained rings" is false: a ring enolate can close a bridged six-membered ring | accepted | Rewrote: other closures give four-membered or bridged rings, and only the fused aldol can dehydrate to a conjugated enone. | medium |
| 3 | Astra E3 | steps[3–7] show base, but the main example closes the ring with pyrrolidine | partly accepted | Step 4 now says the steps show the base pathway and that an enamine replaces the enolate with an amine. Didn't add a second step list. | high |
| 4 | Astra E4 | summary: the Wieland–Miescher ketone comes from one pair of reactants, not from the donor class; MVK isn't required | accepted | Split the sentence and added "or another enone". | high |
| 5 | Astra E5 | fails_when[0]: a simple ketone gives a poor yield, not no reaction | accepted | Softened. | high |
| 6 | Astra S1 | Add CIP priority lists for both products | rejected | I checked the names; both are right, and (S) from L-proline is right. The lists would be clutter. | high |
| 7 | Astra S2 | steps[2]: add enol tautomer detail | rejected | Over-detailed. | high |
| 8 | Astra S3 | Spell out the Stork route | accepted | One sentence in example 2's notes. | high |
| 9 | Astra S4 | evidence[0]: limit to the staged synthesis | rejected | The existing sentence already claims only the Michael-then-aldol order. | medium |
| 10 | Astra U1, U2 | Example 1's recipe and "works poorly" are unverified | rejected | Example 1 matches the Organic Syntheses route (KOH/MeOH, then pyrrolidine/benzene). "Works poorly" is the standard textbook view. | medium |

## Needs a person

- outcome.regiochemistry: the argument that the bridged aldol forms reversibly and can't dehydrate is the usual explanation; check the wording against Clayden.
- examples[0]: confirm the conditions against Organic Syntheses (Ramachandran and Newman).

## Outside this file

- Astra E3: a separate entry or example for the amine-catalyzed (enamine) ring closure, including the proline version, might be worth having.
