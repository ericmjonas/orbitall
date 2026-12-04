# Fable 5.2: decisions on the reviews of acetal-hydrolysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acetal-hydrolysis.yaml`](../../reactions/v1/acetal-hydrolysis.yaml), and what it changed
in [`reactions/v2/acetal-hydrolysis.yaml`](../../reactions/v2/acetal-hydrolysis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: a stereogenic acetal carbon loses its configuration; "not applicable" misses that. | accepted | True: the acetal carbon becomes trigonal. Reworded, and kept the retention in the alcohol. | high |
| 2 | Astra E2 | steps[1], evidence[0]: the slow step and the rate law aren't universal. | partly accepted | Scoped both to "simple acetals in dilute aqueous acid". Didn't take the long wording about hydronium activity, which is too much for this course. | high |
| 3 | Astra E3, U1 | evidence[1]: retention only locates the broken bond if the stereocenter is the carbon bearing oxygen. | partly accepted | Added that condition. Kept it as evidence, not a prediction: this is a classic experiment (acetals of optically active octan-2-ol), though I didn't look up the citation. | medium |
| 4 | Astra E4 | related[2]: relabel lialh4-ester-reduction as previous-step. | rejected | `previous-step` means the linked reaction *usually* makes the starting material, which isn't true here. Gemini also says no relation fits. Kept `contrast`. | medium |
| 5 | Astra S1, Gemini S1 | steps[4]: split protonation from loss of the alcohol; Astra wants `tetrahedral-collapse`. | partly accepted | Split into two steps with a `via`, so the file mirrors acetal-formation's seven steps. Kept `heterolysis`, which acetal-formation uses for the same event in reverse. | high |
| 6 | Astra S2, Gemini S2 | examples[0]: the ethylene glycol coproduct is missing; summary should say two equivalents of alcohol or a diol. | accepted | Mass balance matters to students. Put the diol in `product` (Gemini's form) and fixed the summary. | high |
| 7 | Astra S3 | examples[0].notes: spell out the LiAlH₄ quench and workup. | rejected | Lab detail for a different reaction. The new fails_when wording already warns about acidic workup. | high |
| 8 | Astra S4 | fails_when[0]: the reason is that alkoxide is a poor leaving group. | accepted | More accurate than "no leaving group". Added the acidic-workup caveat. | high |
| 9 | Gemini S3 | Add an acetonide example on a chiral diol. | accepted | I checked the labels: the ring carbons C4 and C5 have the same priority order (O > C > CH₃ > H) and geometry as C2 and C3 of the diol, so (4R,5R) gives (2R,3R). | high |
| 10 | Gemini S4 | Add contrast links to acid-catalyzed-ester-hydrolysis and ether-cleavage-hx. | accepted | Both comparisons are correct and useful. Both ids exist in v1. | high |
| 11 | Gemini S5 | competes_with: enolization of the product; evidence: H₂¹⁸O labeling. | accepted | Both are correct. Left out the named reagents (PPTS and so on) to keep it short. | medium |
| 12 | Fable | summary said acetals are removed "at the end of a synthesis". | fixed | They're removed whenever they're no longer needed; changed to "in a synthesis". | high |

## Needs a person

- evidence[1] and evidence[2]: both are standard physical-organic results, but I wrote them from memory. Check them against a textbook (for example March, or Cordes and Bull's review of acetal hydrolysis) before marking the file checked.

## Outside this file

- `vocabulary.yaml`: Gemini notes that loss of a leaving group to give C=O⁺H or C=O⁺R is tagged `heterolysis` in the acetal files and `tetrahedral-collapse` in the ester files, and addition to those cations is tagged `cation-capture` or `nucleophilic-addition`. A rule in the vocabulary would settle it.
- `vocabulary.yaml`: there's no relation for "the reaction a protecting group was put on to survive", so the link to lialh4-ester-reduction stretches `contrast`.
- The schema has no place for chemoselectivity (Gemini).
