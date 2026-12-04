# Fable 5.2: decisions on the reviews of epoxide-opening-acidic

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/epoxide-opening-acidic.yaml`](../../reactions/v1/epoxide-opening-acidic.yaml), and what it changed
in [`reactions/v2/epoxide-opening-acidic.yaml`](../../reactions/v2/epoxide-opening-acidic.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E5 | The `anti-dihydroxylation` link should be `step-of`, not `variant`. | accepted | That file starts from the alkene and links here with `uses`. | high |
| 2 | Gemini E2, Astra E1 | "From the back, so the product is trans" is only true of cyclic epoxides; neither example has a trans product. | accepted | The summary now says inversion, with trans for cyclic epoxides. Also added allylic to the summary. | high |
| 3 | Gemini E3, Astra E2 | "More substituted carbon" is the wrong rule: a benzylic or allylic carbon needn't be more substituted. | accepted | Reworded as the carbon that better stabilizes positive charge, in the outcome and step 2. | high |
| 4 | Astra E2 | The charge is formally on oxygen, and there's no threshold where electronic effects switch off. | partly accepted | The summary now says the charge "builds up as its C–O bond breaks". Kept the plain rule for primary/secondary epoxides, which v1 already hedges. | high |
| 5 | Gemini E4, Astra E3 | `evidence[1]`: epoxides can rearrange under acid, so "rearrangements are not seen" is wrong and proves little. | accepted | Replaced with inversion at a tertiary carbon (1-methylcyclohexene oxide gives trans). Left out Gemini's "exclusively" and its activation parameters. | high |
| 6 | Gemini E4 | Add nucleophile-dependent kinetics as evidence; `evidence[2]` omits allylic and states a rule, not evidence. | partly accepted | Rewrote `evidence[2]` as the change of site between acid and base. Left out the kinetics, which I can't state with confidence for these conditions. | medium |
| 7 | Astra E4 | "Large share" and the `fails_when` entry are too general; a symmetric epoxide has no regiochemistry problem. | partly accepted | Added "unsymmetrical" to `fails_when`. Kept "large share", which is the textbook position. | high |
| 8 | Astra E6 | The `ether-cleavage-hx` note is too absolute (tert-butyl ethers). | partly accepted | Now "unstrained ethers need concentrated HBr or HI, usually with heat". | high |
| 9 | Astra E7 | "The same regiochemistry" as the bromonium ion overstates the analogy. | partly accepted | The note now states what is shared: backside attack at the carbon that better stabilizes positive charge. | high |
| 10 | Gemini S1, Astra S3 | Say what step 2 produces, and that water gives a diol. | accepted | Added one sentence to each of steps 2 and 3. Kept methanol as the worked nucleophile. | high |
| 11 | Gemini S2 | Note that very stabilized cations erode inversion; rearrangement also happens with Brønsted acids. | partly accepted | Added a general caveat to the stereochemistry and to `competes_with`, without Gemini's named substrates. | medium |
| 12 | Gemini S3 | Add basic nucleophiles and acid-labile groups to `fails_when`. | partly accepted | Added basic nucleophiles, a common exam trap. Left out acid-labile groups. | high |
| 13 | Gemini S4 | Add links to `epoxide-opening-grignard` and `epoxidation`. | accepted | Both are natural. | high |
| 14 | Gemini S5 | Add `safety`. | partly accepted | Added the alkylating-agent line. Left out the exotherm advice and its number. | medium |
| 15 | Astra S1 | The basic comparison uses methoxide, not methanol alone. | accepted | The note now says NaOCH₃ in methanol. Both product names checked. | high |
| 16 | Astra S2 | Spell out the CIP priorities for the styrene oxide example. | rejected | The existing note is enough. I checked: O > CH₂(O) > phenyl > H in both, so inversion turns (R) into (S). | high |
| 17 | Astra S4 | Name the Meinwald rearrangement. | accepted | Added. | high |
| 18 | Astra U1 | No measured ratio for propylene oxide or ee for the styrene oxide product. | rejected | The file gives neither. | high |

## Needs a person

- Row 11: how much inversion the styrene oxide example really keeps under H₂SO₄ in methanol. The file names the (S) product as the inversion product and warns in general terms that very stabilized cations lose stereospecificity.

## Outside this file

- Gemini S4: `halohydrin-formation` doesn't link back here.
- Gemini (schema fit): `via` can hold a transition state or the intermediate a step ends at, but not both.
