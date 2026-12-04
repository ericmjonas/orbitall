# Fable 5.2: decisions on the reviews of curtius-rearrangement

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/curtius-rearrangement.yaml`](../../reactions/v1/curtius-rearrangement.yaml), and what it changed
in [`reactions/v2/curtius-rearrangement.yaml`](../../reactions/v2/curtius-rearrangement.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1; Gemini E1 | examples[1]: "then aqueous acid" gives the ammonium salt, not the neutral amine named as product. | accepted | Added "then aqueous NaOH" and a note. | high |
| 2 | Gemini E2; Astra S4 | steps[2]: the text includes loss of CO₂, which the primitives don't cover. | accepted | Split it into a fourth step tagged [proton-transfer, heterolysis], as `hofmann-rearrangement` does, and said it happens only with water. | high |
| 3 | Astra E4; Gemini E3 | related: acid-chloride-formation is `previous-step`, not `uses`. | accepted | It makes the starting material and isn't one of this file's steps. | high |
| 4 | Astra E2 | evidence[1]: the C–H insertion evidence is stated as universal. | accepted | Reworded to "some acyl azides", and noted that photolysis also gives isocyanate. | medium |
| 5 | Astra E3 | fails_when[0]: free OH or NH doesn't stop the rearrangement; it changes what traps the isocyanate. | accepted | Moved to competes_with. Made water the fails_when entry, for when a carbamate or isocyanate is wanted. | high |
| 6 | Astra S1 | Stereochemistry: say retention at the migrating atom; the labels are both S. | accepted | I checked both descriptors: CO₂H > Ph > CH₃ > H and NH₂ > Ph > CH₃ > H, with N in the place of the carboxyl C, so (S) stays (S). Reworded the outcome and added the reason to example 2. | high |
| 7 | Astra S2; Gemini S2 | steps[0] and examples[1]: say that the tetrahedral intermediate expels chloride, and that DPPA works through a mixed anhydride. | accepted | Both correct. The DPPA route is now explained in example 2's notes. | high |
| 8 | Astra S3; Gemini S3 | steps[1]: describe the electron flow more fully. | partly accepted | Added that R moves with its bonding pair to the nitrogen attached to the carbonyl. Didn't add Gemini's resonance-form arrow count, which is more than the text needs. | high |
| 9 | Astra S5; Gemini S1 | examples[0]: make the two stages and the solvent change explicit; add temperature. | accepted | Added the temperature and a note. Kept the warning that the acyl azide is never isolated dry. | medium |
| 10 | Gemini S4 | competes_with[0]: say when urea formation applies and how to avoid it. | accepted | Reworded. | high |
| 11 | Gemini S5 | evidence: add first-order kinetics and the isocyanate IR band. | partly accepted | Added isolation and the IR band near 2270 cm⁻¹, a standard value. Left out the kinetics claim, which I couldn't cite. | high |
| 12 | Gemini S6 | related: add beckmann-rearrangement and boc-deprotection. | partly accepted | Added beckmann-rearrangement. The Boc link depends on a tert-butanol trap this file doesn't show. | medium |
| 13 | Astra S6; Gemini S7 | safety: gas evolution, isocyanate hazards, azide waste. | accepted | All standard. | high |
| 14 | Gemini fit 1–4 | Linear steps, single via, single solvent string. | rejected | Schema points. See "Outside this file". | high |

## Needs a person

- Example 1's procedure (aqueous acetone at 0 °C, extraction and drying, then reflux in ethanol) is a typical one, not taken from a specific source. Check it against a published preparation.

## Outside this file

- Gemini notes that `steps` can't show two ways into the acyl azide or several traps for the isocyanate, and that `solvent` is a single string for a two-stage procedure.
