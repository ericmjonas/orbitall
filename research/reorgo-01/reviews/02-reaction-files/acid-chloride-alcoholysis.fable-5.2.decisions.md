# Fable 5.2: decisions on the reviews of acid-chloride-alcoholysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acid-chloride-alcoholysis.yaml`](../../reactions/v1/acid-chloride-alcoholysis.yaml), and what it changed
in [`reactions/v2/acid-chloride-alcoholysis.yaml`](../../reactions/v2/acid-chloride-alcoholysis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1 | summary: "the base is not" a nucleophile is wrong for pyridine and contradicts the evidence | accepted | Pyridine and DMAP do form N-acylpyridinium ions. The summary now separates Et₃N from pyridine/DMAP. | high |
| 2 | Astra E2 | fails_when: tertiary alcohols don't strictly need a catalyst | partly accepted | They do react, slowly. Reworded to "slow, a catalyst is usually needed". | medium |
| 3 | Astra E3, Gemini S4 | evidence[0]: retention alone doesn't prove the C–O bond is intact (double inversion) | accepted | Reworded to "consistent with", and added the tosylate/carboxylate route, which gives the opposite enantiomer (the Phillips–Kenyon argument). Didn't add an ¹⁸O experiment I can't name for acid chlorides. | high |
| 4 | Astra E4, Gemini S5 | related: sulfonate-ester-formation should be contrast, not variant | accepted | It's substitution at sulfur, a different reaction by the vocabulary's definitions. | medium |
| 5 | Astra S1 | steps: give the charges on the tetrahedral intermediate | accepted | Lets students account for the proton. | high |
| 6 | Gemini S1 (also Astra S1) | steps: put the proton transfer before the collapse | partly accepted | Both orders are drawn in textbooks (Clayden deprotonates first, McMurry last), and it isn't settled by experiment. Kept the v1 order and said the proton may go first. | medium |
| 7 | Astra S2 | example 1: state the CIP priorities | accepted | Checked: O > ethyl > methyl > H before and after, so (R) stays (R). Added one sentence. | high |
| 8 | Astra S3, Gemini S2 | say a full equivalent of Et₃N is used, and DMAP doesn't replace it | accepted | Added to the summary and example 1's notes. Left out the workup advice. | high |
| 9 | Astra S4 | evidence[1]: the acylpyridinium salt needn't build up every time | accepted | Short qualification added. | high |
| 10 | Astra S5 | summary: bound the claim that chloride is the "best leaving group" | rejected | Already bounded by "among the acyl derivatives". | high |
| 11 | Gemini S3 | competes_with: ketene formation with Et₃N and α-H acid chlorides; N-acylation of free amines | partly accepted | Added the ketene path, a real and common one. Left out amine acylation, which is the aminolysis file's subject. | high |
| 12 | Gemini S5 | related: add mitsunobu-reaction and ester-saponification | accepted | Both are referred to in the file's own text. | high |
| 13 | Gemini S6 | add safety for acid chlorides | accepted | Corrosive lachrymators that give HCl. | high |

## Needs a person

- Step order (row 6): whether the course wants proton loss before or after chloride leaves. The file keeps collapse first and mentions the other order.

## Outside this file

- Gemini: `sulfonate-ester-formation` has no link back to this file.
- Gemini (schema): `steps` can't show the pyridine/DMAP pathway beside the direct one; `outcome` has no chemoselectivity field; the alcohol is in `substrate` in example 1 and in `reagents` in example 2.
