# Fable 5.2: decisions on the reviews of beckmann-rearrangement

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/beckmann-rearrangement.yaml`](../../reactions/v1/beckmann-rearrangement.yaml), and what it changed
in [`reactions/v2/beckmann-rearrangement.yaml`](../../reactions/v2/beckmann-rearrangement.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E4 | steps[0]/[1]: tosylation isn't a proton transfer, and tosylate, not water, leaves. | accepted | Step 1 is now the acid route, with the tosylate route as a clearly separate aside naming its leaving group. | high |
| 2 | Gemini E1, Astra E2 | examples[0]: "H₂SO₄, or PCl₅" with no solvent and no water can't give the amide from PCl₅. | accepted | PCl₅ gives the imidoyl chloride; water must supply the oxygen. Now PCl₅ in Et₂O, then H₂O. Left out Gemini's temperature, which I'm not sure of. Step 3 notes the dry route. | high |
| 3 | Gemini E2, Astra S5 | examples[1]: needs aqueous workup, neutralization and heat. | partly accepted | Added the workup and "heat". Did not add Gemini's 90–130 °C or pKaH figure. | high |
| 4 | Gemini E3 | steps[4]: two proton transfers tagged as one. | accepted | The vocabulary says tautomerization is two proton transfers. Tagged `[proton-transfer, proton-transfer]`. | high |
| 5 | Gemini E5, Astra S6 | related imine-formation should be previous-step. | accepted | `imine-formation`'s summary covers oxime formation, which is Astra's condition too. | high |
| 6 | Gemini E6, Astra E4 | related amide-hydrolysis: concentrated acid doesn't hydrolyze the amide; Gemini wants next-step. | partly accepted | Fixed the note (aqueous acid is needed). Kept `contrast`, as Astra does: hydrolysis isn't the usual next step. | high |
| 7 | Astra E3 | competes_with[0]: mixture isn't inevitable and doesn't apply to symmetrical oximes. | accepted | Now "unsymmetrical oxime ... can give a mixture". | high |
| 8 | Gemini S1 | steps[2]: use nucleophilic-addition instead of cation-capture. | rejected | Either fits a nitrilium ion; a matter of taste. | medium |
| 9 | Gemini S2, Astra S1 | Say ketoxime; aldoximes dehydrate to nitriles; fragmentation in fails_when. | partly accepted | Summary says ketoxime and aldoximes are in fails_when. Fragmentation is already in competes_with, so not repeated; added "such as a tertiary one". | high |
| 10 | Gemini S3, Astra S1 | outcome.regiochemistry: qualify for oximes that isomerize; OH is usually anti to the larger group. | accepted | Reconciles the rule with competes_with. | high |
| 11 | Gemini S4 | evidence: add ¹⁸O labeling and nitrilium trapping. | accepted | Both are standard (March). Kept the wording general; left out spectroscopic observation. | medium |
| 12 | Gemini S5 | Add safety: exotherm and corrosive reagents. | accepted | Both real hazards. Left out the POCl₃ detail. | high |
| 13 | Gemini S6 | Add links to curtius-rearrangement and lialh4-amide-reduction. | partly accepted | Added Curtius as a contrast. LiAlH₄ reduction isn't a usual next step. | medium |
| 14 | Astra S2 | Add the CIP reasoning for (E)-acetophenone oxime. | rejected | The file already says "OH anti to phenyl". Checked: Ph > CH₃ and OH > lone pair, so OH anti to Ph is E. | high |
| 15 | Astra S3 | Say retention is at the migrating atom; the R/S label may change. | partly accepted | Added "retention at the migrating carbon". The descriptor caveat is general CIP, not Beckmann. | high |
| 16 | Astra S4 | Spell out steps 3–5 as medium-assisted proton transfers. | partly accepted | Step 4 now says the proton is lost from oxygen. The rest was already there. | high |

## Needs a person

- The caprolactam example's temperature is given only as "heat". Add a figure from a procedure if wanted.
- The ¹⁸O-labeling evidence is from memory of advanced texts; check the wording against a source.

## Outside this file

- Gemini (schema fit): no way to mark alternative activation branches or a workup boundary in `steps`; no `workup` field on examples.
- Gemini (schema fit): `vocabulary.yaml` doesn't say whether adding to a nitrilium, iminium or oxocarbenium ion is `cation-capture` or `nucleophilic-addition`.
