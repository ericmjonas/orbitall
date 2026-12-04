# Fable 5.2: decisions on the reviews of mitsunobu-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/mitsunobu-reaction.yaml`](../../reactions/v1/mitsunobu-reaction.yaml), and what it changed
in [`reactions/v2/mitsunobu-reaction.yaml`](../../reactions/v2/mitsunobu-reaction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: the conjugate base, not the acid, attacks carbon | accepted | The acid loses its proton to the betaine first. | high |
| 2 | Astra E2 | evidence[0]: "clean inversion" is too broad | partly accepted | Dropped "clean" and said "enantiopure secondary alcohols give inverted products". Astra's wording was heavier than needed. | high |
| 3 | Astra E3 | outcome.stereochemistry: say the hydrolysis doesn't touch the stereocenter | accepted | Added that saponification breaks the acyl–oxygen bond. | high |
| 4 | Astra S1 | add the CIP analysis for S to R | rejected | Checked: O (or N) > hexyl > methyl > H in substrate and both products, so inversion gives (R) in both. Not needed in the file. | high |
| 5 | Astra S2 | steps[1–2]: name the counterion and the reduced DIAD | accepted | Makes the proton bookkeeping easier to follow. | high |
| 6 | Astra S3 | reagents: say they are stoichiometric, dry THF | rejected | The summary already names the by-products, which shows the reagents are consumed. | medium |
| 7 | Astra S4 | fails_when[0], competes_with[1]: pKa limit is a rule of thumb; name the competing nucleophile | accepted | Named the hydrazide anion and called the pKa limit a rule of thumb. | high |
| 8 | Astra S5 | evidence[1]: say which oxygen ends up where | accepted | Moved to steps[3], since the evidence line was replaced (row 9). | high |
| 9 | Astra S6 | safety: DIAD is also hazardous | accepted | Reworded. | high |
| 10 | Astra U1 | evidence[1]: no published alcohol-¹⁸O experiment identified | accepted | A web search (Wikipedia; a 2024 Synthesis review via nottingham-repository.worktribe.com; CSIRO Aust. J. Chem. 1982, 35, 767) found no such experiment, only labeling from the acid side. Replaced the line with the argument from inversion and with the ³¹P NMR observation of intermediates. | medium |

## Needs a person

- Row 10: if a published alcohol-¹⁸O study of the Mitsunobu reaction exists, the original evidence line could be restored with its citation.
- The new ³¹P NMR line rests on the Aust. J. Chem. 1982 study (title confirmed by search) and on Hughes and co-workers' later work; a person should check that both the betaine and the alkoxyphosphonium salt were observed.

## Outside this file

None.
