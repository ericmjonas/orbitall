# Fable 5.2: decisions on the reviews of boron-aldol-zimmerman-traxler

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/boron-aldol-zimmerman-traxler.yaml`](../../reactions/v1/boron-aldol-zimmerman-traxler.yaml), and what it changed
in [`reactions/v2/boron-aldol-zimmerman-traxler.yaml`](../../reactions/v2/boron-aldol-zimmerman-traxler.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E3, Gemini E1 | steps[4]: peroxide oxidizes the reagent's B–alkyl bonds; it doesn't free the aldol by a B-to-O shift | accepted | The aldol oxygen is already on boron. Hydrolysis of the borate ester frees it; added `ligand-exchange` and rewrote the text. | high |
| 2 | Astra E6, Gemini E2 | related: hydroboration note "C–B or O–B compound" is misleading | accepted | Only C–B bonds are oxidized; here that just removes boron. | high |
| 3 | Astra E1 | outcome.stereochemistry: an achiral boron reagent alone doesn't make the product racemic | accepted | A chiral ketone, aldehyde or auxiliary gives a non-racemic product. Now says all partners must be achiral. | high |
| 4 | Astra E2 | The reagent → geometry and geometry → product rules aren't absolute | partly accepted | Added "mainly" and limited the reagent rule to ethyl ketones. Didn't adopt the longer wording. | high |
| 5 | Astra E4, Gemini S3 | fails_when[0]: no α substituent is a limit of the model, not a failure; add ketone electrophiles and protic groups | partly accepted | Rewrote entry 1 and added that ketones are poor electrophiles. Skipped protic groups as generic. | medium |
| 6 | Astra E5 | "Higher than with lithium" and "no syn/anti control" are too absolute | partly accepted | Now "usually higher" and "usually less selective". The aldol-addition note now gives the reason. | high |
| 7 | Gemini E3 | related: aldol-addition should be `variant`, to match the link back | accepted | It is the same reaction with a different reagent, like directed-aldol-lda. | medium |
| 8 | Gemini S1, Astra S2 | steps[0]: cover R₂BCl, and don't name a free oxocarbenium ion | accepted | Generalized the text; intermediate is now "ketone–boron Lewis acid complex". | high |
| 9 | Gemini S2, Astra S5 | −78 °C can't be the temperature of every stage | partly accepted | Temperature now applies to the aldehyde addition only. Didn't add Gemini's 0 °C enolization figures; see Needs a person. | medium |
| 10 | Gemini S4 | Add regiochemistry of unsymmetrical ketones and the Z(O)/E(O) convention | rejected | The regiochemistry claim is doubtful, and the convention only matters for esters, which this file doesn't cover. | medium |
| 11 | Gemini S5 | evidence: say geometry is measured by NMR; contrast open transition states | partly accepted | Added "by NMR". The Mukaiyama contrast is beyond this file. | medium |
| 12 | Gemini S6, Astra S5 | safety: the peroxide workup is exothermic | accepted | Added one line. Left out the TfOH/HCl and pyrophoric details. | high |
| 13 | Astra S1 | Give the R/S pairs for syn and anti | accepted | I worked them out: syn is (1R,2R)/(1S,2S), anti is (1R,2S)/(1S,2R). Added to the example notes. | high |
| 14 | Astra S3 | Say the addition step gives a boron aldolate | accepted | Needed to make sense of the workup step. | high |
| 15 | Astra S4 | A less favored transition state also gives the minor diastereomer; product configuration doesn't prove the chair | partly accepted | Added the first part to competes_with. The second is a truism. | high |
| 16 | Astra U1 | Exact procedures and enolization temperatures unverified | rejected | No change to the file, since nothing is shown wrong; see Needs a person. | low |

## Needs a person

- Enolization temperatures: Gemini says (c-C₆H₁₁)₂BCl/Et₃N enolization is run at 0 °C and the Bu₂BOTf one at −78 °C, with workup at 0 °C. I left the numbers out; check against Brown's and Evans's procedures.
- fails_when[1] (ketone electrophiles react poorly) is the usual statement but I didn't check a source.
- evidence: confirm that boron enolate geometry was assigned by NMR in the original work.

## Outside this file

- Gemini E2: hydroboration-oxidation has no link back to this file.
