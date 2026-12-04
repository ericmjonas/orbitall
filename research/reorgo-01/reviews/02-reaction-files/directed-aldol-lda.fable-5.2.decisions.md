# Fable 5.2: decisions on the reviews of directed-aldol-lda

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/directed-aldol-lda.yaml`](../../reactions/v1/directed-aldol-lda.yaml), and what it changed
in [`reactions/v2/directed-aldol-lda.yaml`](../../reactions/v2/directed-aldol-lda.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | summary: "one partner" wrongly implies an aldehyde can be the preformed enolate | accepted | Aldehyde enolates self-condense before deprotonation is complete. Summary now names ketones, esters and amides. | high |
| 2 | Gemini E2 | examples[0].substrate: list only butan-2-one | rejected | Other files (`boron-aldol-zimmerman-traxler`, `michael-addition`) list both carbon partners in `substrate` and the order in `reagents`. Kept for consistency; the note gives the order. | medium |
| 3 | Astra E1 | summary, notes, fails_when: preformation doesn't guarantee a single nucleophile or product | partly accepted | Dropped "alone" and "only"; said what goes wrong when the enolate is incomplete. Kept "one main product", which is the point of the method. | high |
| 4 | Astra E2 | regiochemistry, steps[0]: completeness and regioselectivity are different things | accepted | Rewrote both. "Mainly the less hindered" replaces the flat claim. | high |
| 5 | Astra E3 | stereochemistry: "new stereocenters form as racemates" is loose | accepted | Now "each product forms as a racemate", with syn/anti as a separate question. | high |
| 6 | Astra E4 | Zimmerman–Traxler is a model; boron isn't always more selective | partly accepted | Text says "modeled by" and "usually drawn as"; boron "usually" gives higher selectivity. Kept the `via`. | high |
| 7 | Astra S1 | add CIP analysis of the product | rejected | Clutter. I checked the product: the methyl-side enolate of butan-2-one plus propanal gives CH₃CH₂COCH₂CH(OH)CH₂CH₃, 5-hydroxyheptan-3-one, with one stereocenter, so (±) is right. | high |
| 8 | Astra S2 | spell out order, stoichiometry and cold quench | partly accepted | Added to the example note in two short sentences. | high |
| 9 | Astra S3 | competes_with: separate retro-aldol from proton exchange | rejected | The v1 line is correct and short enough. | medium |
| 10 | Astra S4, Astra U1 | evidence[0]: the matched trapping experiment isn't sourced | partly accepted | Reworded as a general observation and made clear what "matches" means. It is the standard way enolate regiochemistry is assigned. | medium |
| 11 | Astra S5 | related[1].note: "if both are enolizable" | accepted | Added. | high |
| 12 | Gemini S1 | fails_when: aldehyde as enolate precursor; protic groups | accepted | Both correct and standard. | high |
| 13 | Gemini S2 | steps[1]: name the aldolate; mention ketone electrophiles | partly accepted | Named the aldolate. Left the electrophile as an aldehyde, which is the usual case. | high |
| 14 | Gemini S3 | evidence: (Z)-enolates give syn aldols; crown ethers or HMPA destroy selectivity | partly accepted | Added the ethyl tert-butyl ketone result (Heathcock). Left out the additive claim, which I'm not sure of. | medium |
| 15 | Gemini S4 | competes_with: minor internal enolate from butan-2-one; proton transfer from enolizable ketone electrophiles | accepted | Both real. Marked the product "(major)" and named the minor regioisomer, 4-hydroxy-3-methylhexan-2-one, without a ratio. | medium |
| 16 | Gemini S5 | related: add aldol-condensation and e1cb-dehydration | accepted | Both exist and fit. | high |
| 17 | Gemini S6 | safety: LDA and THF peroxide hazards | partly accepted | Added LDA. THF peroxides aren't specific to this reaction. | high |

## Needs a person

- Row 15: butan-2-one is a weak example of kinetic regiocontrol, since LDA discriminates only moderately between its CH₃ and CH₂. A more biased ketone, such as 3-methylbutan-2-one, would make a cleaner main example. I kept butan-2-one and flagged the minor product.

## Outside this file

- Gemini E2, fit 1: the schema has one `substrate` string, so a second partner added later appears in both `substrate` and `reagents`. A convention should be chosen for all files.
- Gemini fit 2: one `via` per step can't hold both a transition state and the intermediate it leads to.
- Gemini S5: `enolate-alkylation` has no link back to this file.
