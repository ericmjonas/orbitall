# Fable 5.2: decisions on the reviews of mannich-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/mannich-reaction.yaml`](../../reactions/v1/mannich-reaction.yaml), and what it changed
in [`reactions/v2/mannich-reaction.yaml`](../../reactions/v2/mannich-reaction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | stereochemistry: no stereocenter forms in the main example | accepted | PhCOCH₂CH₂NMe₂ has none. Now says when one forms. | high |
| 2 | Astra E2 | related: imine-formation should be `contrast`, not `uses` | partly accepted | The addition and dehydration steps of imine formation are steps here, so I kept `uses`. Fixed the note to say it stops at the iminium ion. | medium |
| 3 | Astra E3 | evidence: Eschenmoser's salt shows the iminium ion is competent, not that it's proven | accepted | Reworded. | high |
| 4 | Astra S1 | examples[1]: add the CIP working | rejected | No change needed. I checked: C1 (O,O,C) > CH₂N (N,H,H) > C3 (C,H,H) > H, one stereocenter, so (±) is right. | high |
| 5 | Astra S2 | steps[0–1]: the free amine, not the ammonium ion, is the nucleophile | accepted | Added a phrase to each step. | high |
| 6 | Astra S3 | steps[3–4]: O-deprotonation doesn't itself give the ammonium salt | accepted | Step 4 now ends at the O-protonated ketone; step 5 says the nitrogen is protonated by the acidic mixture. | high |
| 7 | Astra S4 | regiochemistry: unsymmetrical ketones | accepted | One sentence, without predicting which side wins. | high |
| 8 | Astra S5 | competes_with: what each side reaction needs | accepted | Added the α-H requirement for elimination. | high |
| 9 | Astra S6 | examples: avoid excess reagent; keep acidic to isolate the salt | rejected | Lab advice; the product is already named as the hydrochloride. | high |
| 10 | Astra U1 | couldn't verify the cyclohexanone example | rejected | It's a well-known preparation: this hydrochloride is the intermediate in the industrial synthesis of tramadol. | high |
| 11 | Fable | (my own find) steps[2]: enol formation was tagged as one proton transfer | fixed | It's two: protonation on O, then loss of the α-H. | high |

## Needs a person

- Point 2: decide whether `uses` or `contrast` is the right relation to `imine-formation`, whose file is about primary amines giving neutral imines.

## Outside this file

- A link from here to `robinson-annulation` could be useful (Mannich bases are used as enone precursors), but no relation in the vocabulary fits well.
