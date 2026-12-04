# Fable 5.2: decisions on the reviews of tbs-protection

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/tbs-protection.yaml`](../../reactions/v1/tbs-protection.yaml), and what it changed
in [`reactions/v2/tbs-protection.yaml`](../../reactions/v2/tbs-protection.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary/steps: the neutral N-silylimidazole, not only the silylimidazolium ion, may be the silyl donor | partly accepted | Kept the cationic path that textbooks draw, and said in step 2 that the ion may lose its N–H proton first and that the neutral compound also silylates. Which one acts isn't settled. | medium |
| 2 | Astra E2 | steps[0–1]: substitution at silicon should be tagged ligand-exchange; a discrete pentacoordinate intermediate isn't established | accepted | The vocabulary says so directly. Step 2's via is now the protonated silyl ether, and the five-coordinate silicon is described in the text only. | high |
| 3 | Astra E3 | outcome/fails_when: selectivity is a preference, and tertiary alcohols are slow, not excluded | partly accepted | Added "usually" and "reacts too slowly". Didn't add the longer hedges. | medium |
| 4 | Astra S1 | examples[0]: explain the renumbering and the unchanged stereocenter | accepted | Checked: the diol's C3 is the product's C2, untouched, so (±) stays (±). Added to the notes. | high |
| 5 | Astra S2 | examples: amount of imidazole; some bis-silyl ether forms | partly accepted | Added "about two equivalents" (Corey's procedure uses an excess) and the bis-silyl ether. Left out the workup advice. | medium |
| 6 | Astra S3 | fails_when[1]: acid needn't be strong to remove TBS | accepted | Now "fluoride or aqueous acid". | high |
| 7 | Astra S4 | evidence[1]: stable N-silylimidazoles don't show which species acts here | accepted | One sentence added. | high |
| 8 | Astra U1 | evidence[0]: the Et₃N rate comparison isn't in Corey's paper | accepted | As I recall the 1972 paper, it compares with the older conditions (such as pyridine), under which TBSCl reacts slowly. Reworded to that. | medium |

## Needs a person

- evidence[0]: check the wording against Corey and Venkateswarlu, J. Am. Chem. Soc. 1972, 94, 6190. I didn't look it up.
- Row 1: whether the course wants the silylimidazolium ion or the neutral N-silylimidazole drawn as the silyl donor.

## Outside this file

None.
