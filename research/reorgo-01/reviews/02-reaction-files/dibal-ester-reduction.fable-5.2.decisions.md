# Fable 5.2: decisions on the reviews of dibal-ester-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/dibal-ester-reduction.yaml`](../../reactions/v1/dibal-ester-reduction.yaml), and what it changed
in [`reactions/v2/dibal-ester-reduction.yaml`](../../reactions/v2/dibal-ester-reduction.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E4 | evidence[1] and examples[1].notes: the isolated lactol isn't the aluminum-bound intermediate, and it doesn't show when collapse happened. | accepted | The lactol is the ring tautomer of 5-hydroxypentanal and would be isolated either way. Rewrote the note and replaced the evidence line. | high |
| 2 | Gemini E1 | Replace it with the aldehyde-reactivity control, low-temperature spectroscopy, or Rychnovsky's trapping. | partly accepted | Added the reactivity argument and the reductive acetylation (from memory: Dahanukar and Rychnovsky, J. Org. Chem. 1996). Left out the low-temperature NMR/IR claim, which I can't source. | medium |
| 3 | Gemini E2, Astra E3 | steps[3]: needs a second proton transfer, and "loses methanol" only fits methyl esters. | accepted | One proton transfer leaves an alkoxide or a protonated aldehyde. Now three primitives, written for RCH(OH)OR′, with the lactone case noted. | high |
| 4 | Gemini E3, Astra E5 | outcome.stereochemistry: the stereocenter isn't lost in a lactol; "not touched" is too strong for an α-stereocenter. | accepted | Example 2 itself keeps the new stereocenter, as a racemate. Added the α-epimerization caveat. Ignored Astra's formate exception as pedantic. | high |
| 5 | Astra E1 | summary and steps[1].via: "stable" and "doesn't collapse" state a kinetic model as a guarantee. | accepted | Reworded as "lasts long enough" and "persists", and said what happens if it breaks down early. | high |
| 6 | Astra E2 | steps[2]: use `[proton-transfer, ligand-exchange]` for cleaving O–Al. | partly accepted | Kept `[proton-transfer]`, which Gemini notes is the convention in the other metal alkoxide workups, but the text now separates destroying Al–H (H₂) from freeing the hemiacetal. | medium |
| 7 | Astra S1 | regiochemistry: say "carbonyl carbon". | accepted | Clearer. Dodecanal's name and carbon count checked. | high |
| 8 | Astra S2 | examples[1].product: add the CIP analysis for (±)-oxan-2-ol. | rejected | (±) is right (C2 has ring O, OH, C3, H; achiral reagents). A racemate needs no priority analysis. | high |
| 9 | Gemini S1, Astra S3 | temperature: the aqueous workup isn't at −78 °C. | accepted | Both examples now give the reduction and workup temperatures. | high |
| 10 | Gemini S2, Astra S3 | examples[0].notes: explain MeOH and Rochelle salt; safety of the quench. | partly accepted | Added both roles and the H₂ hazard. Left out the claim that THF degrades selectivity, which I'm not sure is general. | medium |
| 11 | Gemini S3 | competes_with/fails_when: faster reduction of aldehydes and ketones, α,β-unsaturated esters, and the reduce-then-oxidize workaround. | accepted | All standard. Kept each to one sentence. | medium |
| 12 | Gemini S4, Astra S4 | evidence[0]: add the aldehyde control; one equivalent is only an average. | accepted | Covered by the new first evidence line and the reworded second. | high |
| 13 | Gemini S5, Astra S5 | related: clarify the acetal-hydrolysis and nitrile-reduction notes; add `nabh4-reduction` and `swern-oxidation`. | accepted | Notes reworded; both links added as `contrast`. | high |
| 14 | Astra U1 | The two examples aren't cited procedures. | rejected | They're presented as typical conditions, which they are. Nothing to change. | medium |

## Needs a person

- evidence[2]: check the Rychnovsky reductive acetylation reference and conditions (I recalled it as DIBAL-H at −78 °C, then Ac₂O, pyridine and DMAP, giving α-acetoxy ethers; I did not look it up).
- fails_when[1]: "α,β-unsaturated esters usually go on to the allylic alcohol" is the common experience; confirm the wording is fair.

## Outside this file

- Gemini: a `lewis-coordination` primitive would separate Al–O coordination from hydride addition; both are `nucleophilic-addition` now.
- Gemini: the schema can't mark the reaction/workup boundary or give a temperature per stage.
