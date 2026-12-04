# Fable 5.2: decisions on the reviews of cyanohydrin-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/cyanohydrin-formation.yaml`](../../reactions/v1/cyanohydrin-formation.yaml), and what it changed
in [`reactions/v2/cyanohydrin-formation.yaml`](../../reactions/v2/cyanohydrin-formation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E3 | "Less than one equivalent of acid" is ambiguous: the product needs a full equivalent of H⁺, and H₂SO₄ gives two. | partly accepted | The chemistry is right: acid must be less than the cyanide, not less than the aldehyde. Reworded the summary and examples[0], and dropped H₂SO₄. Didn't add Gemini's "~1.2 equiv", which isn't a number I can vouch for. Didn't take Astra's vaguer rewording. | high |
| 2 | Gemini E2, Astra E1 | outcome.stereochemistry: formaldehyde gives no stereocenter; a racemate forms only from an achiral substrate. | accepted | Both correct. | high |
| 3 | Astra E2, Gemini S3 | steps[1]: water protonating the alkoxide gives hydroxide, not cyanide. | accepted | Rewrote: HCN is the donor; if water is, hydroxide then deprotonates HCN. Also said the step is reversible. | high |
| 4 | Astra E4, Gemini S2 | fails_when[0]: hindrance alone doesn't fix the equilibrium position; aryl ketones are poor substrates too. | partly accepted | Softened to "lies further toward the ketone" and added aryl conjugation with benzophenone. Left out acetophenone, where I'm unsure how unfavorable it is. | medium |
| 5 | Astra S1, Gemini S5 | Conjugate addition to α,β-unsaturated carbonyls is a different outcome. | accepted | Added to the regiochemistry and to competes_with. The kinetic and thermodynamic contrast is the standard Clayden account. | high |
| 6 | Astra S2 | Add CIP priorities for mandelonitrile and say acetone cyanohydrin is achiral. | partly accepted | Added "achiral" to the acetone note. The CIP order given (OH > CN > Ph > H) is right but not needed for a (±) product. | high |
| 7 | Astra S3 | examples[1]: "gives back HCN with base" conflates reversal with protonation. | accepted | Now "goes back to acetone and cyanide". Kept "the equilibrium still favors the cyanohydrin", which is true for acetone. | high |
| 8 | Astra S4 | competes_with[0]: say what the benzoin condensation gives. | accepted | Added the product type. | high |
| 9 | Astra S5, U1 | evidence[0]: the claim that this was "the first" such mechanism can't be verified. | accepted | Changed to "one of the first organic mechanisms worked out from kinetics (Lapworth, 1903)". | high |
| 10 | Gemini S4 | evidence[0]: state the rate law. | accepted | rate = k[carbonyl][CN⁻] is the standard result. Put in words. | high |
| 11 | Astra S6 | Add a note contrasting the proton source with a Grignard workup. | rejected | The related note already makes the contrast. | medium |
| 12 | Gemini S1 | related: next-step links to nitrile-hydrolysis and nitrile-reduction; add revisited S2-W10. | partly accepted | Added both links; the ids exist in v1. `weeks` is not mine to change. | high |
| 13 | Gemini S6 | safety: HCN boils at 26 °C and cyanohydrins are toxic; add a temperature to examples[0]. | partly accepted | Added both safety facts. No temperature: it's a paper example. | high |

## Needs a person

- fails_when[0]: I named benzophenone as an aryl ketone that gives little cyanohydrin. Check the example, and whether acetophenone should be named too.

## Outside this file

- `weeks`: Gemini suggests `revisited: [S2-W10]`, where the nitrile reactions are taught.
- `nitrile-hydrolysis.yaml` and `nitrile-reduction.yaml` could link back with `previous-step`.
- Schema: no place for equilibrium position or chemoselectivity in `outcome`, and no way to mark a step reversible (Gemini).
