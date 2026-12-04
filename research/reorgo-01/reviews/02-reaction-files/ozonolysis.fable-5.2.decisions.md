# Fable 5.2: decisions on the reviews of ozonolysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/ozonolysis.yaml`](../../reactions/v1/ozonolysis.yaml), and what it changed
in [`reactions/v2/ozonolysis.yaml`](../../reactions/v2/ozonolysis.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: the C=C geometry is lost, not stereocenters elsewhere. | accepted | v1's "the alkene's stereocenters" was wrong or at best unclear. | high |
| 2 | Astra E2 | outcome.regiochemistry: only a C=C within the ring opens the ring. | accepted | Reworded. | high |
| 3 | Astra E3 | summary: the second step is a cycloreversion, not a cycloaddition. | accepted | Now "two cycloadditions with a reverse cycloaddition between them". The primitive tags stay; the vocabulary's `cycloaddition` includes the reverse. | high |
| 4 | Astra E4 | competes_with[1], examples[0].solvent: in CH₂Cl₂/MeOH the carbonyl oxide is trapped, so the example doesn't follow steps 3–4. | accepted | Main example now uses CH₂Cl₂ alone, with a note on methanol; the competes_with item says the products are the same. | high |
| 5 | Astra S1 | Add explanations of the product names and of (E)/(Z). | partly accepted | Names checked and correct (6-oxoheptanal; ethanal). Added only that the (Z) isomer gives the same product. | high |
| 6 | Astra S2 | steps[2–3]: say how the fragments join; describe the Me₂S step more fully. | accepted | Added the connectivity to step 3 and the O–O cleavage and ring-opened intermediate to step 4. Kept the primitive. | medium |
| 7 | Astra S3 | evidence: crossed ozonides "can" form; not every primary ozonide is observable. | accepted | Softened both. | high |
| 8 | Astra S4 | competes_with[0]: oxidative workup is a choice, not a competing path; ketones are unchanged. | accepted | Reworded; example 2's note now names ethanoic acid. | high |
| 9 | Astra S5 | temperature: don't warm before adding the reductant. | accepted | Temperature now reads "−78 °C; warm to rt only after adding Me₂S". | high |
| 10 | Astra S6 | Add fails_when: several C=C bonds; other oxidizable groups. | accepted | Added two items. | medium |

## Needs a person

- steps[3]: the `backside-substitution` tag for Me₂S attacking a peroxide oxygen. It is an SN2-like attack at O, but the vocabulary defines the primitive for carbon; a person may prefer another tag.

## Outside this file

None.
