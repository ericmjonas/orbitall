# Fable 5.2: decisions on the reviews of sharpless-asymmetric-epoxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sharpless-asymmetric-epoxidation.yaml`](../../reactions/v1/sharpless-asymmetric-epoxidation.yaml), and what it changed
in [`reactions/v2/sharpless-asymmetric-epoxidation.yaml`](../../reactions/v2/sharpless-asymmetric-epoxidation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | examples[0]: the enantiomers are swapped; (+)-DET should give (2R,3R). | rejected | v1 is right. The Organic Syntheses procedure for this exact substrate (Hill, Sharpless, Exon, Regenye, Org. Synth. 63, 66) is titled "(2S,3S)-3-propyloxiranemethanol" and uses L-(+)-DET; a web search confirmed the title, and a JoVE page states (+)-DET gives 2S,3S and (−)-DET gives 2R,3R. Astra drew the C=C horizontally; I worked both drawings through, and its CIP steps are right but its drawing is the mirror image of the mnemonic's. | high |
| 2 | Fable | (my own find) outcome.stereochemistry: "drawn in a horizontal plane with CH₂OH at the lower right" doesn't fix the drawing, and the horizontal-C=C reading gives the wrong enantiomer (it misled Astra). | fixed | Now: C=C vertical, the CH₂OH carbon at the bottom, CH₂OH to the lower right; (+)-DET from behind the page. I checked that this gives (2S,3S) at both carbons (C2: O > C3 > CH₂OH > H; C3: O > C2 > propyl > H). The Oregon State CH336 page describes the same drawing ("double bond vertical, with the OH on the bottom right"; (+)-tartrate from the bottom). | high |
| 3 | Astra S1 | outcome.stereochemistry: fix the orientation as "C=C left to right". | rejected | That orientation is the one that gives the wrong answer; see rows 1 and 2. Did take its point that stereospecificity and enantioselectivity are separate, and said so. | high |
| 4 | Astra E2 | "Which face depends only on which tartrate" is only true for achiral substrates. | accepted | Limited to achiral allylic alcohols in the summary and evidence. | high |
| 5 | Astra S5 | Add kinetic resolution of racemic secondary allylic alcohols. | accepted | A well-known feature of the reaction; one sentence in the outcome. | high |
| 6 | Astra E3 | outcome.regiochemistry: "only the allylic alkene reacts" is a guarantee. | accepted | Reworded as chemoselectivity; isolated alkenes "usually survive". | high |
| 7 | Astra E4 | steps[0]: the tartrate binds through two OH groups, not one-for-one; the complex is modeled as a dimer. | accepted | Reworded. | high |
| 8 | Astra E5 | steps[2]: an alcohol "swaps in" but the tag is only `proton-transfer`; the oxidant must be reloaded; tert-butanol is the by-product. | accepted | Now `[ligand-exchange, proton-transfer]`, with tert-butanol named. | high |
| 9 | Astra E6 | fails_when[1]: "water destroys the catalyst" is too absolute. | partly accepted | Said what water does and that sieves matter when Ti is catalytic. Still listed as a failure condition. | high |
| 10 | Astra E7 | related[0].note: "the racemic peroxyacid epoxidation" confuses an achiral reagent with a racemic outcome. | accepted | Reworded. Kept `variant`. | high |
| 11 | Astra S2 | steps[1]: say which O is transferred and that both C–O bonds form together. | accepted | Added. | high |
| 12 | Astra S3 | examples and safety: anhydrous TBHP solution, tartrate in slight excess over Ti, workup. | partly accepted | Added "(anhydrous solution)". The rest is lab procedure. | high |
| 13 | Astra S4 | evidence[1] and fails_when[0]: the OH requirement supports, but doesn't prove, a bound alkoxide. | accepted | "which fits" instead of "so". | high |
| 14 | Fable | (my own find) No link to what the epoxy alcohol is used for; v1 had no `changes` list. | fixed | Added `epoxide-opening-basic` as next-step, and a `changes` list holding the v2 entry. | high |

## Needs a person

- Please check the reworded mnemonic against Sharpless's original figure or the course text. I'm confident of the product assignment ((+)-DET gives (2S,3S), from Organic Syntheses), and that the vertical-C=C drawing reproduces it, but the mnemonic is drawn in more than one way in textbooks.
- Sources I looked at: <https://en.wikipedia.org/wiki/Sharpless_epoxidation> (reference list, Org. Synth. 63, 66), <https://jove.com/12108>, <https://sites.science.oregonstate.edu/~gablek/CH336/Chapter9/bare_Sharpless.htm>.

## Outside this file

None.
