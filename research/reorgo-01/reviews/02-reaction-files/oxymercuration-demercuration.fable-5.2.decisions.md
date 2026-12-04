# Fable 5.2: decisions on the reviews of oxymercuration-demercuration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/oxymercuration-demercuration.yaml`](../../reactions/v1/oxymercuration-demercuration.yaml), and what it changed
in [`reactions/v2/oxymercuration-demercuration.yaml`](../../reactions/v2/oxymercuration-demercuration.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: the racemate isn't caused by the radical step | accepted | In both examples the carbon that loses Hg becomes CH₃. The racemate comes from attack on either face of the alkene. Now two separate statements. | high |
| 2 | Astra E2 | related: alkyne-hydration should be `contrast`, not `variant` | partly accepted | Kept `variant`: textbooks teach it as the alkyne counterpart. Took the substance into the note (no NaBH₄, ketone through the enol). | medium |
| 3 | Astra E3 | summary, steps[1], evidence[0]: "nothing rearranges" and "so no free carbocation forms" overstate | partly accepted | Now "the carbon skeleton doesn't rearrange", "doesn't undergo the 1,2-shifts of a carbocation" and "argues against". Didn't use Astra's longer text. | high |
| 4 | Astra S1 | examples: add CIP priorities | rejected | Not needed. I checked that both products are chiral with one stereocenter, so (±) is right, and that acid hydration gives 2,3-dimethylbutan-2-ol by a methyl shift. | high |
| 5 | Astra S2 | Regiochemistry needn't be complete; water or acetate takes the proton | partly accepted | Added "or acetate" to step 3. Left the regiochemistry as it was. | high |
| 6 | Astra S3 | steps[3]: say what gives the H atom and where Hg metal comes from | accepted | Wrote the usual radical chain: R–Hg–H loses Hg to give R•, which takes H from another R–Hg–H. | medium |
| 7 | Astra S4, Astra U1 | evidence[2]: say what makes the NaBD₄ experiment diagnostic; no source given | partly accepted | Reworded: D ends up both cis and trans to OH from one stereoisomer of a cyclic hydroxy-mercury compound. Still no named substrate; see below. | medium |
| 8 | Astra S5 | Stoichiometric Hg(OAc)₂; reduction of C=O is a chemoselectivity failure; mercury waste | partly accepted | Added "(one equivalent)" and a sentence to fails_when. Safety already covers the waste. | high |
| 9 | Astra S6 | competes_with[0]: demercuration follows alkoxymercuration to give the ether | accepted | Small rewording. | high |

## Needs a person

- Rows 6 and 7: check the demercuration mechanism and the NaBD₄ stereochemistry experiment against a source (the work of Pasto and of Whitesides on reduction of alkylmercury compounds by borohydride), and name the substrate in evidence[2] if you can.

## Outside this file

None.
