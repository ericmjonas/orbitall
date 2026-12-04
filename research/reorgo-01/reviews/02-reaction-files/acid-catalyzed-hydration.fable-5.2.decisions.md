# Fable 5.2: decisions on the reviews of acid-catalyzed-hydration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acid-catalyzed-hydration.yaml`](../../reactions/v1/acid-catalyzed-hydration.yaml), and what it changed
in [`reactions/v2/acid-catalyzed-hydration.yaml`](../../reactions/v2/acid-catalyzed-hydration.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini S1 | outcome.regiochemistry: "more substituted carbon" ignores cation stability and rearrangement | accepted | OH goes where the positive charge is: the more stable cation, or the rearranged one. | high |
| 2 | Astra E2 | outcome.stereochemistry: a racemate doesn't follow from planarity alone | accepted | A racemate forms only if a new stereocenter appears in an achiral molecule; an existing stereocenter gives diastereomers. | high |
| 3 | Astra E3, Gemini E1 | steps[0].via: "tertiary carbocation" is too narrow | accepted | The step is general; renamed to "carbocation". | high |
| 4 | Astra E4, Gemini S4 | fails_when[0] mixes up rate and equilibrium | accepted | Rewrote it: slow protonation, and heating shifts the equilibrium back to the alkene. Left out Gemini's ΔH/ΔS symbols and its K ≈ 1 claim for cyclohexene. | high |
| 5 | Astra E5 | related: carbocation-1-2-shift should be `uses`, not `contrast` | accepted | The shift is an optional step inside this reaction, and e1-alcohol-dehydration already uses `uses` for it. Note says it's optional. | medium |
| 6 | Astra S1 | Say explicitly that both example products are achiral | rejected | Nothing in the file suggests otherwise; it would only add clutter. | high |
| 7 | Astra S2 | Add the 1,2-shift as an optional branch in steps | partly accepted | Not added as a step (steps are the main path), but a rearranging example now shows it. | medium |
| 8 | Gemini S2 | Add a rearranging example and a racemic one; add a temperature | partly accepted | Added 3,3-dimethylbut-1-ene → 2,3-dimethylbutan-2-ol. Skipped the racemic example and the temperature, to keep it short. | high |
| 9 | Astra S3, Gemini S3 | Explain the acid and cosolvent choice | partly accepted | Added Gemini's points (non-nucleophilic counterion; an alcohol cosolvent would give an ether). Rejected Astra's vaguer rewording. | high |
| 10 | Astra S4 | Soften both evidence lines | partly accepted | evidence[1] now says charge builds on carbon in the slow step. evidence[0] kept, with a named substrate. | medium |
| 11 | Gemini S5 | Acid catalysis alone doesn't prove slow protonation; add isotope evidence | accepted | Added the no-deuterium-in-recovered-alkene result. Left out general acid catalysis and the solvent isotope effect as too advanced. | medium |
| 12 | Gemini S6 | steps[1].via: "alkyloxonium ion" | accepted | Avoids confusion with H₃O⁺ and matches e1-alcohol-dehydration. | high |
| 13 | Gemini S7 | Add `revisited: [S1-W10]`; link alkyne-hydration | partly accepted | Added the link. Weeks are not mine to change (see Outside this file). | high |
| 14 | Astra U1 | Water/THF with dilute H₂SO₄ isn't a documented prep of this alcohol | rejected | Kept as an illustrative condition; see Needs a person. | low |

## Needs a person

- evidence[2]: the claim that alkene recovered from hydration in D₂O/D₃O⁺ has no deuterium is from memory (Purlee and Taft's work on 2-methylbut-2-ene, 1956). Check it against a physical organic text.
- examples[0]: water/THF with dilute H₂SO₄ is plausible but not taken from a specific procedure.
- examples[2]: the product ratio isn't given; check that "major, with some unrearranged alcohol" matches a textbook.

## Outside this file

- Gemini S7: add `revisited: [S1-W10]` to this file's weeks.
- Gemini (schema): carbocation files disagree on `uses` versus `contrast` for carbocation-1-2-shift (alkene-hydrohalogenation uses `contrast`); pick one convention.
