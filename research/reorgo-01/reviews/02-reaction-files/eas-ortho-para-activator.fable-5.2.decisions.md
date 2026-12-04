# Fable 5.2: decisions on the reviews of eas-ortho-para-activator

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/eas-ortho-para-activator.yaml`](../../reactions/v1/eas-ortho-para-activator.yaml), and what it changed
in [`reactions/v2/eas-ortho-para-activator.yaml`](../../reactions/v2/eas-ortho-para-activator.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini S1 | summary: "a lone pair next to the ring" also describes halogens, which deactivate; alkyl groups don't share a lone pair | accepted | Limited to O and N donors, added hyperconjugation for alkyl groups, and added a sentence on halogens. | high |
| 2 | Astra E2 | outcome.regiochemistry: "para usually major" doesn't hold for the class | accepted | Toluene gives more ortho than para on nitration. Reworded; para stays major for the anisole example. | high |
| 3 | Astra E3, Gemini E1 | fails_when[1]: aryl ethers don't fail in Friedel–Crafts reactions | accepted | Anisole is a standard Friedel–Crafts acylation substrate. Only amines are listed as failing now. | high |
| 4 | Gemini E2, Astra S4 | competes_with[1]: polysubstitution can happen with one equivalent | accepted | True for aniline and for phenol in water. Reworded. | high |
| 5 | Gemini E3, Astra S1 | steps[0]: the text merges two resonance forms; in the oxonium form the charge is on O | accepted | v1 said the charge "sits on the carbon" and gave "every atom an octet" in one form, which is wrong. Now two forms. | high |
| 6 | Astra E4 | evidence[0]: a σ⁺ correlation needs a reaction series and a position | partly accepted | Now "in reactions such as bromination, the rates of para substitution". Kept "large negative ρ", which is right for bromination, with no number. | medium |
| 7 | Astra S2 | steps[1]: CH₂Cl₂ isn't a base | accepted | "or another base in the mixture". | high |
| 8 | Astra S3 | outcome.stereochemistry: planarity isn't the reason | accepted | Now "the products are regioisomers, and no stereocenter forms". | high |
| 9 | Astra S5, Gemini S3 | fails_when[0]: add the amide fix; free amine may still react | partly accepted | Added the acetanilide fix. Left out the residual free amine point, which is beyond this entry. | high |
| 10 | Astra S6 | evidence[1]: FeBr₃ isn't the only possible activator | accepted | "a Lewis acid such as FeBr₃". Left the related note as it was. | high |
| 11 | Astra S7, Gemini S5 | safety: add phenol, and bromine's volatility | accepted | Both are real teaching-lab hazards. | high |
| 12 | Gemini S2 | competes_with: hedge the ortho isomer; add ring oxidation | accepted | Both are standard textbook points. | high |
| 13 | Gemini S4 | related: add diazonium-deamination, nitroarene-reduction and friedel-crafts-alkylation | partly accepted | Added diazonium-deamination and friedel-crafts-alkylation as contrasts. Left out nitroarene-reduction: `previous-step` overstates it. | medium |

## Needs a person

None.

## Outside this file

- Gemini: the single `steps` list is tied to anisole bromination, and can't show the alkyl case or the electrophile-forming steps of other substitutions.
- Gemini: `relations` has no value for "used earlier in the same synthesis, with a step between".
