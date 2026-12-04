# Fable 5.2: decisions on the reviews of stork-enamine-reaction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/stork-enamine-reaction.yaml`](../../reactions/v1/stork-enamine-reaction.yaml), and what it changed
in [`reactions/v2/stork-enamine-reaction.yaml`](../../reactions/v2/stork-enamine-reaction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary: "clean monoalkylation" and "avoids polymerizing the acceptor" overpromise. | accepted | Now "favors monoalkylation", with the reason, and "spare base-sensitive Michael acceptors". | high |
| 2 | Astra E2 | outcome.regiochemistry: the less-substituted-enamine rule isn't general; mark the example's product as the favored regioisomer. | accepted | Rule limited to 2-alkylcyclohexanones with pyrrolidine; product marked major. | high |
| 3 | Astra E3 | outcome.stereochemistry: racemate isn't general. | accepted | Racemate for achiral ketones; diastereomers when a stereocenter is present. | high |
| 4 | Astra E4 | steps[4]–[5]: water is sent to an iminium ion even if step 5 left an enamine. | accepted | Step 5 says where the proton comes from; step 6 first protonates any enamine back to the iminium ion (tags updated). | high |
| 5 | Astra E5 | steps[6]: use tetrahedral-collapse, since C=O forms as pyrrolidine leaves. | accepted | Matches the vocabulary's definition better than heterolysis. | high |
| 6 | Astra E6 | competes_with, fails_when: too categorical; "α-halo carbonyl halides" is wrong. | accepted | "α-halo carbonyl compounds"; N-alkylation takes "much or most"; unactivated halides give poor yields. | high |
| 7 | Astra S1 | steps: no step covers the alkyl halide example. | accepted | Added the SN2 branch to step 4's text. Kept one primitive tag, since `steps` is a single line of events. | high |
| 8 | Astra S2 | Add procedural detail (dry conditions, no free pyrrolidine with MVK). | rejected | Lab detail; the reagents already say "with water removal". | medium |
| 9 | Astra S3 | examples[2]: add descriptors; cis is (2R,6R)/(2S,6S), trans is (2R,6S)/(2S,6R). | accepted | Worked it out myself: at C2, C1 > C3 > CH₃ > H; at C6, C1 > side chain > C5 > H. Cis is R,R/S,S. Added to notes. | high |
| 10 | Astra U1 | examples[2]: both cis and trans aren't shown to form. | accepted | Product now says its cis and trans forms are each racemic, without claiming a ratio. | medium |
| 11 | Astra S4 | evidence: limit the vinyl H to cyclohexanone's enamine and the iminium salt to the halide case. | accepted | Reworded. | high |
| 12 | Astra S5 | related robinson-annulation: say an aldol and dehydration must still follow. | accepted | Note reworded; kept `contrast`. | high |

## Needs a person

None.

## Outside this file

- `steps` can't show two branches (Michael acceptor and alkyl halide), so the SN2 branch has no `backside-substitution` tag.
