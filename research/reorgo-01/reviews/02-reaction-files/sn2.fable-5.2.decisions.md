# Fable 5.2: decisions on the reviews of sn2

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sn2.yaml`](../../reactions/v1/sn2.yaml), and what it changed
in [`reactions/v2/sn2.yaml`](../../reactions/v2/sn2.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E3 | fails_when[3]: sulfonate formation and protonation don't rescue NH₂ or OR as the text implies. | accepted | Correct. Rewritten group by group. | high |
| 2 | Gemini E2 | related: williamson-ether-synthesis and epoxide-opening-basic should be `step-of`, matching their `uses` links back. | accepted | Consistent with the vocabulary and with acetylide-alkylation in the same list. | medium |
| 3 | Astra E1 | also_known_as: Finkelstein is a case of SN2, not another name for it. | accepted | Removed; named in example 2's `shows`. | high |
| 4 | Astra E2 | examples[0].notes: speaks of iodide in a product that is an azide. | accepted | Rewritten to say what would happen if NaI were used. | high |
| 5 | Astra E4 | fails_when[0], evidence[2]: tertiary carbons don't react by SN2 at all; blocked SN2 doesn't guarantee another reaction. | accepted | Reworded both. | high |
| 6 | Astra E5 | related[0].note: SN1 racemization is often incomplete. | accepted | Added three words. | high |
| 7 | Gemini S1 | Add safety (azide, alkylating agents). | accepted | Two lines. Left out the CH₂Cl₂/diazidomethane detail. | high |
| 8 | Gemini S2 | fails_when: bridgehead carbons and sp carbons. | partly accepted | Added bridgeheads (1-bromonorbornane), a classic test. 1-Haloalkynes are too rare to mention. | high |
| 9 | Gemini S3, Astra S1 | Allylic and benzylic substrates are fast; inversion need not flip the (R)/(S) label. | accepted | One sentence each. Checked example 1: Br > hexyl > CH₃ > H and N₃ > hexyl > CH₃ > H, so (R) gives (S). | high |
| 10 | Gemini S4 | related: add sulfonate-ester-formation, snar, azide-reduction-amine-synthesis; weeks.revisited. | partly accepted | Added the three links. `weeks` is a curriculum decision; listed below. | high |
| 11 | Gemini S5, Astra U1 | evidence[1]: the 1935 paper is by Hughes and others, without Ingold. | accepted | Now "Hughes and co-workers, 1935" (Hughes, Juliusburger, Masterman, Topley and Weiss, J. Chem. Soc. 1935), from memory; not looked up. | medium |
| 12 | Astra S2 | steps[0]: the trigonal bipyramid is a transition state, not an intermediate. | accepted | One sentence added. | high |
| 13 | Astra S3 | evidence[1]: explain the factor of two. | accepted | Added one sentence. | high |
| 14 | Astra S4 | examples: dry acetone; no acid workup with azide. | rejected | Lab detail; the azide hazard is in safety. | medium |
| 15 | Astra S5 | outcome.regiochemistry: mention SN2′ for allylic substrates. | rejected | Beyond this file's scope and likely to confuse in week 7. | medium |

## Needs a person

- evidence[1]: confirm the author list and year of the 2-iodooctane radio-iodide experiment.

## Outside this file

- Consider `weeks.revisited` for the later weeks where SN2 returns (Gemini S4).
- `amine-alkylation` links to sn2 as `variant` while the Williamson and thioether files use `uses`; make these consistent (Gemini, schema section).
- A possible SN2′ reaction file or note (Astra S5).
- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
