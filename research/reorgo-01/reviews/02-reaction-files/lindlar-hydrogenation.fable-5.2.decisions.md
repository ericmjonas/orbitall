# Fable 5.2: decisions on the reviews of lindlar-hydrogenation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/lindlar-hydrogenation.yaml`](../../reactions/v1/lindlar-hydrogenation.yaml), and what it changed
in [`reactions/v2/lindlar-hydrogenation.yaml`](../../reactions/v2/lindlar-hydrogenation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, outcome, steps[3]: "(Z) alkene" holds only for internal alkynes. | accepted | A terminal alkyne gives a terminal alkene with no E/Z isomers. Reworded all three places. | high |
| 2 | Astra E2 | steps[1]: "through one π bond" claims a specific binding mode. | accepted | Alkynes bind to Pd surfaces in more than one way. Changed to "through its π electrons". | medium |
| 3 | Astra E3 | examples[0].reagents: the comma inside the catalyst's parentheses splits the flow list into three items. | accepted | A real YAML bug: v1 parses as "Lindlar catalyst (Pd on CaCO₃" and "poisoned with Pb(OAc)₂ and quinoline)". Rewrote as a block list with the catalyst quoted, and quinoline as its own item, since it is added separately. | high |
| 4 | Astra S1 | examples[0]: spell out why the product is (Z). | no change | I checked: ethyl outranks H on each carbon, and syn addition puts the two H on one side, so the ethyls are cis: (Z)-hex-3-ene. The file already says syn gives (Z). | high |
| 5 | Astra S2 | steps: H₂ and alkyne adsorption aren't strictly ordered; D₂ shows only net syn delivery. | rejected | True, but the file doesn't claim otherwise, and the caveats would clutter a teaching mechanism. | high |
| 6 | Astra S3 | steps[3]: the alkene can bind again; protection isn't automatic. | accepted | Reworded step 4 and added a fails_when entry. | high |
| 7 | Astra S4 | examples, fails_when: room temperature; stop at one equivalent of H₂; filter the catalyst. | accepted | Standard practice. Added `fails_when`, which v1 lacked. | high |
| 8 | Astra S5 | examples[0].notes: P-2 Ni is usually used with ethylenediamine. | accepted | That is the Brown–Ahuja procedure for cis alkenes. | medium |
| 9 | Astra S6 | related: sharpen the two notes. | accepted | Short rewording. | high |
| 10 | Fable | (my own find) related: no link to how the internal alkyne is made. | fixed | Added acetylide-alkylation as previous-step, matching the dissolving-metal file. | high |

## Needs a person

None.

## Outside this file

- Other v1 files may have the same YAML bug: a comma inside parentheses in a flow list such as `reagents: [a (b, c), d]` splits the item. Worth a scan of every `reagents:` line, or a check in `check_reactions.py` for items with unbalanced parentheses.
