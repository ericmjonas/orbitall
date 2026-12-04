# Fable 5.2: decisions on the reviews of sulfonate-ester-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sulfonate-ester-formation.yaml`](../../reactions/v1/sulfonate-ester-formation.yaml), and what it changed
in [`reactions/v2/sulfonate-ester-formation.yaml`](../../reactions/v2/sulfonate-ester-formation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: "only the oxygen reacts" and the primary-OH preference are overstated. | partly accepted | Reworded to "at its oxygen, not at carbon" and "usually", and mentioned the disulfonate. Kept the primary-OH rule, which is the useful generalization. | high |
| 2 | Astra E2 | steps: the list mixes three alternative paths, and the sulfene path isn't a third step. | partly accepted | The schema has one linear list, so I kept three entries but said plainly that the sulfene route replaces steps 1 and 2, and that the alcohol must displace pyridine from the sulfonylpyridinium ion. Added that the alcohol adds at sulfur and the proton goes to carbon. | high |
| 3 | Astra E3 | fails_when[0]: slow reaction isn't the main reason tertiary alcohols fail. | accepted | Reworded: crowding slows it, and the tertiary sulfonate ionizes or eliminates too easily to isolate. | high |
| 4 | Astra E4 | fails_when[1]: "amines" would include the tertiary amine base. | accepted | Limited to primary and secondary amines, which give sulfonamides. | high |
| 5 | Astra E5 | evidence[1]: the product has a CH₂D methyl group, not a "CH₂ group". | accepted | A mesylate has a methyl group. Wrote RO–SO₂–CH₂D. | high |
| 6 | Astra S1 | examples: confirm the descriptors and add the priorities. | no change | I checked both. Alcohol and tosylate: O > hexyl > CH₃ > H, same arrangement, so (S) stays (S). Azide: N > hexyl > CH₃ > H with the arrangement inverted, so (R). The priorities need not go in the file. | high |
| 7 | Astra S2 | examples[1]: remove CH₂Cl₂ before adding NaN₃; azide and CH₂Cl₂ are a hazard. | accepted | A real hazard (diazidomethane). Added to the note and to a new safety section. | high |
| 8 | Astra S3 | summary, competes_with: it is the sulfonate anion that leaves; strong base gives E2 without heating. | accepted | Both added briefly. | high |
| 9 | Astra S4 | related: e2 should be `next-step`. | accepted | Elimination of a tosylate is a standard use, so `next-step` fits better than `contrast`. | medium |
| 10 | Astra S5 | evidence[0]: say that acetylation also leaves the C–O bond intact. | accepted | One clause added; it completes the argument. | high |
| 11 | Astra U1 | evidence[0]: can't verify the attribution to Phillips and Kenyon. | partly accepted | The experiment is the one McMurry describes (1-phenylpropan-2-ol, 1923) and credits to Kenyon and Phillips, as I remember it. Changed the name order to match. Not looked up. | medium |
| 12 | Astra U2 | evidence[1]: can't verify the King experiment. | rejected | Monodeuteration of the methyl group on trapping with ROD is the classic evidence for sulfene (King and Durst; Truce and co-workers), as I remember it. Kept. Not looked up. | medium |
| 13 | Fable | (my own find) the file had no safety section, though it uses TsCl, MsCl and NaN₃. | fixed | Added one. | high |
| 14 | Fable | (my own find) summary: "about as good as bromide" undersells tosylate. | fixed | Tosylate is a somewhat better leaving group than bromide. Wrote "at least as good as". | high |

## Needs a person

- The two attributions in `evidence` (Kenyon and Phillips; King) are from memory, not looked up. Check them against McMurry's SN2 chapter and King's sulfene papers.

## Outside this file

- The step list can't show alternative paths (Astra E2). A way to mark a step as "alternative to steps n–m" would help here and in other files.
