# Fable 5.2: decisions on the reviews of alcohol-to-bromide-pbr3

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alcohol-to-bromide-pbr3.yaml`](../../reactions/v1/alcohol-to-bromide-pbr3.yaml), and what it changed
in [`reactions/v2/alcohol-to-bromide-pbr3.yaml`](../../reactions/v2/alcohol-to-bromide-pbr3.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E2, Gemini E1 | steps[1–2]: deprotonation by bromide, then Br⁻ displacing ⁻OPBr₂ from neutral ROPBr₂ | accepted | No base is present, and Br⁻ is too weak a base. The textbook path is Br⁻ attacking the protonated intermediate and displacing neutral HOPBr₂. Now two steps. | high |
| 2 | Astra E1, Gemini S3 | summary: 'no carbocation, so inversion', and the HBr contrast | accepted | Inversion comes from backside attack; no carbocation explains no rearrangement. HBr contrast now limited to secondary and tertiary alcohols. | high |
| 3 | Astra E3 | related[0].note: SOCl₂ 'also with inversion' | accepted | Inversion with SOCl₂ needs pyridine; note now says so. | high |
| 4 | Astra E4 | related[2].note: 'any nucleophile can displace it' | accepted | Overstated. Reworded to SN2 displacement with inversion. | high |
| 5 | Astra S1 | add CIP priorities for the octanol example | rejected | The labels are right (I checked: OH or Br > hexyl > methyl > H, so S goes to R). The working is clutter in the file. | high |
| 6 | Astra S2, U1 | examples[1].notes: 2-methylpropan-1-ol + HBr giving tert-butyl bromide by a hydride shift is unverified | accepted | I couldn't confirm it either. Replaced with the standard textbook case, 3-methylbutan-2-ol + HBr giving 2-bromo-2-methylbutane. Reworded evidence[1] to match. | high |
| 7 | Astra S3, Gemini fit 1 | stoichiometry: three ROH per PBr₃, H₃PO₃ product | accepted | Standard. Added to the SN2 step. Left out the workup advice. | high |
| 8 | Astra S4, Gemini S1 | fails_when: tertiary wording; add phenols | accepted | Added why tertiary fails and a phenol (sp² carbon) entry. Left neopentyl as is. | high |
| 9 | Astra S5 | longer Mitsunobu note | rejected | The existing note is correct and short. | high |
| 10 | Gemini S2 | examples[1]: add temperature | partly accepted | Added 0 °C, as in example 1. Didn't add the claim that hot PBr₃ gives tert-butyl bromide, which I can't confirm. | medium |
| 11 | Gemini S4 | evidence: ³¹P NMR observation and trapping of phosphite intermediates | rejected | Plausible, but I can't vouch for the specifics. | medium |
| 12 | Gemini S5 | related: add grignard-formation as next-step | accepted | A common reason to make the bromide. | high |
| 13 | Fable | steps[1]: added via for the SN2 transition state; example 2's 'shows' no longer claims an HBr contrast for this alcohol | fixed | Follows from dropping the unverified HBr claim. | high |

## Needs a person

- Whether PBr₃ gives clean unrearranged bromide from secondary alcohols that rearrange easily (such as 3-methylbutan-2-ol). The file now only claims it for branched primary alcohols. Check a textbook before making the stronger claim.
- Example 2's conditions (Et₂O, 0 °C) are generic; the Organic Syntheses preparation of isobutyl bromide runs neat and cold.

## Outside this file

None.
