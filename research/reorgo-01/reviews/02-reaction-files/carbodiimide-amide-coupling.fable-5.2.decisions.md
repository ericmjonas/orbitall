# Fable 5.2: decisions on the reviews of carbodiimide-amide-coupling

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/carbodiimide-amide-coupling.yaml`](../../reactions/v1/carbodiimide-amide-coupling.yaml), and what it changed
in [`reactions/v2/carbodiimide-amide-coupling.yaml`](../../reactions/v2/carbodiimide-amide-coupling.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E3, Astra E1 | also_known_as: Steglich esterification is a different reaction, not another name. | accepted | It makes esters. Removed it from the names and described it in one sentence of the summary, since there is no file to link to. Kept a peptide-coupling name, qualified with "carbodiimide". | high |
| 2 | Astra E2 | summary: the HOBt route is shown as the only mechanism; "most amides in medicinal chemistry" overstates. | accepted | The amine can attack the O-acylisourea directly. Replaced "most" with "a standard way". | high |
| 3 | Gemini E1, Astra E3 | steps[2]: missing proton transfer from HOBt; "expels the urea" blurs isourea and urea; addition and collapse are merged. | accepted | The neutral O-acylisourea has one N–H and the urea has two, so a proton must be added. Now one step of proton transfer plus addition, and a separate collapse. Didn't make the proton transfer its own step as Gemini wrote it; the order isn't known well enough to insist on. | high |
| 4 | Gemini E2, Astra E4 | steps[4]: the HOBt anion leaves, not HOBt; collapse and proton transfer are two steps. | accepted | Charge bookkeeping. Split into two steps and said HOBt is returned. | high |
| 5 | Gemini E4, Astra E5 | related[1]: Boc protection is a previous step, not a contrast. | accepted | It makes the example's starting material. | high |
| 6 | Astra E6 | evidence[0]: N-acylurea isolation isn't the general result of omitting the trap. | accepted | Reworded as "have been isolated, most easily when nothing traps the O-acylisourea quickly". Didn't add the symmetrical anhydride pathway. | medium |
| 7 | Astra S1 | Spell out the CIP check on Phe. | partly accepted | Checked: N > C(O,O,O) or C(O,O,N) > CH₂Ph > H, so L-Phe is S in both acid and dipeptide. Added one short sentence to the notes, and "reduces but doesn't remove" for HOBt. | high |
| 8 | Gemini S1, Astra S2 | examples[0]: order the reagents as added; explain i-Pr₂NEt and the HCl salt; DCU precipitation isn't complete. | accepted | All correct and practical. | high |
| 9 | Gemini S2 | outcome.stereochemistry: carbamate groups suppress the oxazolone; the amine's stereocenters are kept. | accepted | Standard peptide chemistry and the reason for Boc/Cbz/Fmoc. | high |
| 10 | Gemini S3 | weeks: add `revisited`. | rejected | A curriculum decision; see "Outside this file". | high |
| 11 | Gemini S4, Astra S3 | fails_when: unprotected bifunctional partners; hindered amines are a limitation, not a categorical failure. | accepted | Added the protection item and explained why slow amines fail. | high |
| 12 | Gemini S5 | evidence: add an ¹⁸O-labeling result. | rejected | Plausible, but I can't point to the experiment, and the brief says not to add what I'm unsure of. | medium |
| 13 | Gemini S6 | related: add `amide-hydrolysis` (reverse), `boc-deprotection`, `acid-chloride-formation`. | partly accepted | Added `boc-deprotection` as next-step. Amide hydrolysis isn't the mechanistic reverse of a coupling, and the acid chloride route is already linked through `acid-chloride-aminolysis`. | medium |
| 14 | Astra S4 | related notes: reword; the acid chloride needn't be isolated. | partly accepted | Dropped "isolated" from the note. | high |
| 15 | Astra S5 | evidence[1]: "some" OBt esters; safety: don't dry HOBt. | partly accepted | Added "some". The safety line already says HOBt is explosive when dry. | high |
| 16 | Gemini U1, Astra U1 | summary: "most amides in medicinal chemistry" can't be verified for carbodiimides alone. | accepted | Same change as row 2. | high |

## Needs a person

- Step 3 has HOBt protonate the isourea nitrogen as it adds. The timing of that proton transfer is a teaching convention; check it against the course text.

## Outside this file

- Gemini: add `revisited: [S2-W10, S2-W14]` to `weeks`.
- Gemini: `boc-protection` could link here as `next-step`.
- Both: a separate `steglich-esterification` file would let this file link to it as a `variant`.
