# Fable 5.2: decisions on the reviews of anhydride-acyl-substitution

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/anhydride-acyl-substitution.yaml`](../../reactions/v1/anhydride-acyl-substitution.yaml), and what it changed
in [`reactions/v2/anhydride-acyl-substitution.yaml`](../../reactions/v2/anhydride-acyl-substitution.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S1 | steps[2]: two proton transfers, and the text doesn't say where the proton goes. | accepted | The proton must end on the bridging oxygen for neutral acetic acid to leave in step 4. Now `[proton-transfer, proton-transfer]` with the destination named. | high |
| 2 | Gemini E2, Astra E3, Astra S2 | The steps are the aspirin case only; summary says carboxylate leaves but steps say acetic acid; amines don't need C=O protonation. | accepted | Generalized the steps to "alcohol or phenol", scoped them as the acid-catalyzed pathway, described the amine pathway in step 1's text, and made the summary name both leaving groups. | high |
| 3 | Astra E1 | fails_when[0]: slow isn't the same as fails. | partly accepted | Kept the item and added that the reaction is too slow to be useful under mild conditions. | high |
| 4 | Astra E2 | outcome.regiochemistry: the rule for unsymmetrical anhydrides is too categorical. | accepted | Either acyl group can transfer; the two factors can disagree. Kept the usual preference as a tendency. | high |
| 5 | Astra S3 | "Amines are acylated faster" needs a free amine; "configuration kept" needs a CIP caveat. | partly accepted | Wrote "free amine" and added the strong-acid failure. Left out the CIP caveat: no example here has a stereocenter. | high |
| 6 | Astra S4, Gemini S2 | examples[0]: add the water quench. | accepted | Added "then H₂O" and a note. Both products checked: achiral, names right. | high |
| 7 | Gemini S3, Astra S2, Astra S5 | examples[1]: explain sodium acetate; say what acid hydrolysis removes; add a temperature. | partly accepted | Notes now say acetate is a base that keeps aniline free, and that acid then base removes the acetyl group. Didn't add a temperature: not needed for the outcome. | high |
| 8 | Astra S6 | evidence[1]: "in the order of the leaving groups' basicity" reads backwards. | accepted | Reworded: weaker base as leaving group, more reactive derivative, for comparable cases. | high |
| 9 | Astra S7, Gemini S1 | summary: cyclic anhydrides keep the second acyl group in the product; DMAP needs a stoichiometric base. | accepted | Both correct and short to state. Left out the pKaH number. | high |
| 10 | Gemini S4 | fails_when: add amine protonation in strong acid, and E1 of tertiary alcohols. | accepted | Put the amine case in `fails_when` and the tertiary alcohol case in `competes_with`. | medium |
| 11 | Gemini S5 | Add a safety field. | accepted | Acetic anhydride's hazards and delayed exotherm with water matter in the teaching lab. | high |
| 12 | Gemini S6 | evidence: add retention at a secondary alcohol and ¹⁸O labeling. | partly accepted | Added retention of configuration. Left out the ¹⁸O result: I don't know a specific experiment on anhydrides to cite. | medium |
| 13 | Gemini S7 | related: add `boc-protection`, `fischer-esterification`, `eas-ortho-para-activator`. | accepted | All exist in v1 and fit. | high |

## Needs a person

- The new competes_with item (E1 of a tertiary alcohol under strong-acid catalysis) is sound in principle; check that it's worth a line at this level.

## Outside this file

- Gemini: `friedel-crafts-acylation` could link back here. (`acid-chloride-aminolysis` v2 now does.)
- Gemini: the schema has one linear `steps` list, which can't show the uncatalyzed amine, acid-catalyzed and DMAP-catalyzed pathways separately, and no chemoselectivity field under `outcome`.
