# Fable 5.2: decisions on the reviews of aldol-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/aldol-addition.yaml`](../../reactions/v1/aldol-addition.yaml), and what it changed
in [`reactions/v2/aldol-addition.yaml`](../../reactions/v2/aldol-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E3 | outcome.stereochemistry, examples[0–1].shows: a stereocenter isn't "racemic"; syn and anti are diastereomers and need not be 1:1. | accepted | Correct. Reworded so products are racemic and the syn:anti ratio is not fixed. | high |
| 2 | Astra E2 | competes_with[2]: "all four possible aldols" is too definite. | accepted | Now "up to four", with the unsymmetrical-ketone case noted. | high |
| 3 | Astra E3, Gemini S3 | fails_when[0]: ketone self-aldol is equilibrium-limited, not impossible; the file's own evidence uses diacetone alcohol. | accepted | Correct. Kept under fails_when but reworded, with the intramolecular exception. | high |
| 4 | Astra E4, Gemini E2 | related[0]: keto–enol tautomerization is not a step of the base-catalyzed aldol. | accepted | Only the enolate is shared; no enol forms. Changed `uses` to `contrast` with a note. Did not add Gemini's optional proton-transfer-equilibrium link. | high |
| 5 | Gemini E1, Astra S4 | evidence[1]: for acetaldehyde, D₂O exchange is not observed; enolate formation is rate-limiting (Bell; Bonhoeffer and Walters). | accepted | This is the classic result. Replaced by two items: acetone exchanges fast; acetaldehyde is first order in aldehyde with almost no C–D. Used shorter wording than Gemini's. | high |
| 6 | Astra S1 | examples[1].product: give descriptors; syn = (2R,3R)/(2S,3S), anti = (2R,3S)/(2S,3R). | partly accepted | Descriptors are useful, but Astra's are swapped. Worked out from the zigzag drawing: syn = (2R,3S)/(2S,3R), anti = (2R,3R)/(2S,3S). Matches the known syn acid, (2S,3R)-3-hydroxy-2-methylpentanoic acid. | high |
| 7 | Astra S2 | Add workup advice (neutralize cold, don't heat). | rejected | Lab detail beyond the file's purpose. Only reworded "cold conditions" in the summary slightly. | medium |
| 8 | Gemini S2 | reagents: write "catalytic dilute NaOH"; use H₂O alone as solvent for acetaldehyde. | partly accepted | Added "catalytic". Kept the solvent; either is fine. | high |
| 9 | Astra S3 | Say the donor needs an α-H, the acceptor need not, and the donor keeps its C=O. | accepted | Added to outcome.regiochemistry in one sentence. | high |
| 10 | Gemini S1 | related: add e1cb-dehydration, michael-addition, mannich-reaction. | partly accepted | Added the first two. Mannich is a weaker comparison here. | medium |
| 11 | Gemini S4 | steps[1–2]: add "reversibly" to each. | rejected | The summary already says every step is reversible; repetition adds nothing. | medium |
| 12 | Astra U1 | Can't confirm both diastereomers are observed for propanal under these exact conditions. | rejected | Both must form under reversible, uncontrolled conditions; no ratio is claimed. | medium |

## Needs a person

None.

## Outside this file

- `keto-enol-tautomerization` and `e1cb-dehydration` may want reciprocal links checked against the new relation labels.
- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
- `boron-aldol-zimmerman-traxler` links back as `contrast` while this file calls it `variant` (Gemini S1).
