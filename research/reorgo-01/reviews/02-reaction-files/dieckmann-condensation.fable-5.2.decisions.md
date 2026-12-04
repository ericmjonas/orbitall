# Fable 5.2: decisions on the reviews of dieckmann-condensation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/dieckmann-condensation.yaml`](../../reactions/v1/dieckmann-condensation.yaml), and what it changed
in [`reactions/v2/dieckmann-condensation.yaml`](../../reactions/v2/dieckmann-condensation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | fails_when[0]: ring size as a hard cutoff | accepted | Small rings are too strained; larger rings are slow and lose to the intermolecular reaction. Added dilution to competes_with. | high |
| 2 | Astra E2 | stereochemistry: 'epimerizes' is wrong for a single stereocenter; racemic only from achiral diesters | accepted | With one stereocenter it racemizes. Reworded. | high |
| 3 | Astra E3 | related[0]: use intramolecular-version for the Claisen link | rejected | The vocabulary defines that relation as 'the linked reaction is the intramolecular form of this one'. The Claisen is the intermolecular form, so variant is right. | high |
| 4 | Astra S1 | add CIP working for the (±) labels | rejected | The (±) labels are right: C1 has four different groups in both products. The working is clutter. | high |
| 5 | Astra S2, Gemini S1 | regiochemistry of unsymmetrical diesters | accepted | Added the general rule: the product that keeps an H between the carbonyls forms. | high |
| 6 | Astra S3 | 'a full equivalent is needed' and the evidence wording | partly accepted | Now 'uses up' a full equivalent and 'doesn't give a useful yield'. | high |
| 7 | Astra S4 | C- versus O-protonation at workup | rejected | More detail than the step needs. | medium |
| 8 | Gemini S2 | summary: say how a 1,6-diester is counted | accepted | A common counting mistake. | high |
| 9 | Gemini S3 | steps[2]: add via | accepted | Matches the other steps. | high |
| 10 | Gemini S4 | evidence: retro-Dieckmann cleavage; enolate salt precipitating | partly accepted | Added ring opening of a non-enolizable cyclic β-keto ester by ethoxide, in general terms. Left out the named compound and the precipitation claim. | medium |
| 11 | Gemini S5 | related: add enolate-alkylation and beta-keto-acid-decarboxylation as next-step | accepted | The standard follow-up sequence. | high |

## Needs a person

- The retro-Dieckmann evidence is stated generally. A person could add a named, cited example.

## Outside this file

- Gemini S5: aldol-condensation and acetoacetic-ester-synthesis could link back here.
- Gemini (fit): there is no 'intermolecular-version' relation, the inverse of intramolecular-version.
