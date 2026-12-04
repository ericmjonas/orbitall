# Fable 5.2: decisions on the reviews of carbocation-1-2-shift

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/carbocation-1-2-shift.yaml`](../../reactions/v1/carbocation-1-2-shift.yaml), and what it changed
in [`reactions/v2/carbocation-1-2-shift.yaml`](../../reactions/v2/carbocation-1-2-shift.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E2 | fails_when[0]: "shifts still happen, but they don't change the product" is wrong | accepted | Uphill shifts don't compete; shifts between similar cations can change the product; only degenerate shifts are invisible. Rewritten as two items. | high |
| 2 | Gemini E2, Astra E4 | examples[0].product: 3-chloro-2,2-dimethylbutane needs (±) | accepted | C3 carries Cl, tert-butyl, methyl and H, and forms from a planar cation. The rearranged chloride is achiral. | high |
| 3 | Gemini E3 | outcome: a free primary cyclobutylmethyl cation shouldn't be the ring-expansion example | accepted | Replaced by the secondary 1-cyclobutylethyl cation going to 2-methylcyclopentyl, which matches example 4. | high |
| 4 | Astra E5 | examples[3]: the hydride shift isn't required | accepted | Worked it through: after expansion the cation is next to the CH that bears the methyl group, and losing that proton gives 1-methylcyclopentene directly. Both paths are now given. | high |
| 5 | Gemini E4 | examples[3]: editorial note in `notes`; "secondary cyclopentyl cation" loses the methyl; neat concentrated H₂SO₄ would char the alkene | partly accepted | Removed the editorial sentence (it's in provenance) and named the cations. Dropped "concentrated" and reworded the solvent; didn't specify 85% H₃PO₄, since no specific procedure is known for this substrate. | medium |
| 6 | Astra E6, Gemini E5 | related: the four carbocation reactions are where the shift happens, so step-of, not contrast; add friedel-crafts-alkylation | accepted | Matches the vocabulary's definition of step-of. Notes say the step is optional. | medium |
| 7 | Astra E1 | summary: "happens whenever a free carbocation forms" | accepted | It can happen, in competition with capture, as the file's own minor products show. | high |
| 8 | Astra E3 | outcome.stereochemistry: planarity alone doesn't mean a racemate | partly accepted | Added the exception for a cation with another stereocenter. Kept the v1 wording on the migrating group. | high |
| 9 | Gemini S1 | summary/outcome: add aryl shifts, Friedel–Crafts, driving forces, H over alkyl preference, alignment in rings | partly accepted | Added aryl shifts, Friedel–Crafts and the three driving forces. Left out the H-versus-alkyl rule, which has too many exceptions to state briefly. | medium |
| 10 | Gemini S2 | steps via: don't call the cations just "secondary" and "tertiary" | accepted | Now "less stable (secondary in the main example)" and "more stable (tertiary in the main example)". | high |
| 11 | Gemini S3, Gemini U1, Astra U1 | examples[1]: the rearranged chloride isn't clearly "major" | accepted | Textbooks report roughly equal amounts (McMurry about 1:1; Carey about 60:40). Now "in comparable amounts", with no numbers. | medium |
| 12 | Gemini S4 | examples[2] and [3]: add (±) to the alcohols; add heat; reword the solvent | partly accepted | Added (±), which is accurate for both. Didn't add a temperature or change the solvent wording. | high |
| 13 | Gemini S5 | related: add hydroboration-oxidation | accepted | The evidence already cites it. | high |
| 14 | Gemini S6 | evidence: NMR of carbocations in superacid | accepted | Standard (Olah, Saunders). Stated in general terms. | high |
| 15 | Astra S1 | steps: give the atom mapping for the main example; show alcohol steps separately | partly accepted | Added the C1/C2/C3 mapping. The alcohol entry and exit steps stay in parentheses, since `steps` is one linear path. | high |
| 16 | Astra S2 | examples[1–3]: stereo and E/Z check | rejected | A check, not a change. I agree with its labels: (±) on the minor chloride is right, the other products are achiral. | high |
| 17 | Astra S3 | examples: say the HCl is anhydrous; reword the solvent | rejected | Taste. "HCl in CH₂Cl₂" already reads as dry HCl. | medium |
| 18 | Astra S4, Astra U3 | evidence: qualify each item; the hydration controls on 3,3-dimethylbut-1-ene aren't a known comparison | rejected | That comparison is the standard one (Brown's oxymercuration and hydroboration of this alkene, against acid hydration). The other qualifications are pedantic. | medium |

## Needs a person

- Example 2: the ratio of the two chlorides from 3-methylbut-1-ene and HCl, and whether CH₂Cl₂ is a documented solvent for either HCl example. The file now says "comparable amounts".
- Example 4: no source was found for the product distribution from 1-cyclobutylethan-1-ol. It is a predicted textbook-style outcome.

## Outside this file

- Gemini: add S1-W14 to `weeks.revisited` for Friedel–Crafts rearrangements; `sn1` (S1-W7) and `e1-alcohol-dehydration` (S1-W8) use shifts before this file's taught week, S1-W9. Not changed, as weeks are curriculum decisions.
- Gemini: `area: rearrangements` files a first-semester topic under a second-semester heading.
- Gemini (schema): a single linear `steps` list can't cover the SN1 and E1 examples; one `via` can't hold both the bridged transition state and the new cation.
- `alkene-hydrohalogenation`, `acid-catalyzed-hydration` and `sn1` may want `uses` links back, to match `e1-alcohol-dehydration` and `friedel-crafts-alkylation`.
