# Fable 5.2: decisions on the reviews of baeyer-villiger-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/baeyer-villiger-oxidation.yaml`](../../reactions/v1/baeyer-villiger-oxidation.yaml), and what it changed
in [`reactions/v2/baeyer-villiger-oxidation.yaml`](../../reactions/v2/baeyer-villiger-oxidation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S1 | steps[0–1]: the proton count doesn't work; two pathways are merged. | accepted | Correct. Split into protonation (or hydrogen bonding), addition, and one deprotonation to the Criegee intermediate. | high |
| 2 | Astra E1, Gemini S2 | summary, outcome: migratory aptitude is a tendency; the migrating bond must be anti-periplanar to O–O. | accepted | Added "usually", the alignment condition, and the effect of aryl substituents. | high |
| 3 | Astra E2, Gemini S1 | outcome.regiochemistry: aldehydes don't always give acids; electron-rich aryl aldehydes give formates. | accepted | Standard exception (as in the Dakin reaction). Did not add Gemini's pivalaldehyde claim, which I'm not sure of. | high |
| 4 | Astra E3 | fails_when[0]: another site reacts first; the reaction doesn't "fail". | accepted | Reworded as a selectivity failure. | high |
| 5 | Astra S2 | examples[0]: name the other regioisomer. | accepted | Marked the product major and named 3-methyloxepan-2-one in a note, with no ratio. | high |
| 6 | Astra S3 | examples[1]: retention need not keep the CIP label; explain why it does here. | partly accepted | Added one sentence. Checked the labels: acyl > Ph > Me > H becomes OAc > Ph > Me > H, so (S) stays (S). | high |
| 7 | Astra S4, Gemini S4 | safety and reagents: commercial mCPBA is wet and impure; quench peracid before concentrating. | partly accepted | Added both to safety. Left out stoichiometry and temperature advice. | high |
| 8 | Astra S5 | evidence: tighten wording (partial positive charge in the transition state; relative migration, not overall rate). | partly accepted | Reworded evidence[2] only. The other two were already right. | high |
| 9 | Gemini S3 | related: add ester-saponification (and lialh4-ester-reduction) as next-step. | partly accepted | Added ester-saponification, the usual follow-up. One link is enough. | medium |
| 10 | Fable | steps[3]: say that no carbocation forms. | fixed | Students often draw one; supports the retention evidence. | high |

## Needs a person

None.

## Outside this file

- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
