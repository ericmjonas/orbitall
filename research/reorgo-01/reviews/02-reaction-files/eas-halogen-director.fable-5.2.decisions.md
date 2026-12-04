# Fable 5.2: decisions on the reviews of eas-halogen-director

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/eas-halogen-director.yaml`](../../reactions/v1/eas-halogen-director.yaml), and what it changed
in [`reactions/v2/eas-halogen-director.yaml`](../../reactions/v2/eas-halogen-director.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: "para major" is true of the example, not of every halobenzene substitution. | accepted | Tied "para major" to the nitration of chlorobenzene. | high |
| 2 | Astra E2 | summary and evidence[0]: "rate and position are set by different effects" overstates; both effects act on every rate. | partly accepted | Kept the teaching contrast but reworded: withdrawal slows every position, donation makes ortho and para slower by less. Not an error in v1, only loose. | high |
| 3 | Astra S1 | steps[1]: say why meta attack gets no C=Cl⁺ form. | accepted | It completes the argument in one sentence. | high |
| 4 | Astra S2, Gemini S6 | evidence[1]: the σ constants are all positive and come from reference reactions. | accepted | Said they're all positive (σ⁺ para is smaller than σ meta; both above zero). Gave no values. | high |
| 5 | Astra S3 | fails_when[0]: slower isn't impossible; separate nitration from Friedel–Crafts. | partly accepted | v1 already said "needs much harsher conditions". Named the reactions that still go. | high |
| 6 | Astra S4 | examples and safety: add temperature control, quench, "oxidizing". | partly accepted | Added "oxidizing". The rest is lab procedure. | high |
| 7 | Gemini S1 | steps[1]: name the slow step; explain net deactivation by poor 3p–2p overlap. | partly accepted | Named the slow step. Left out the orbital-overlap explanation: it doesn't explain fluorobenzene, and the file would need the caveats. | medium |
| 8 | Gemini S2 | Add a temperature of 40–60 °C, and dinitration. | partly accepted | Added dinitration to 1-chloro-2,4-dinitrobenzene (Cl and the first NO₂ both direct there). No temperature: I'm not sure of a standard value. | high |
| 9 | Gemini S3 | regiochemistry: an activating group on the ring outranks the halogen. | accepted | A standard rule and a common student error. | high |
| 10 | Gemini S4 | related: add `snar` (next-step) and `eas-bromination`; add `weeks.revisited`. | partly accepted | Added both links. `weeks` is a curriculum decision. | high |
| 11 | Gemini S5 | steps[0]: split into protonation and loss of water, as in `eas-nitration`. | accepted | Matches the vocabulary's "single events" rule and the nitration file. | high |

## Needs a person

None.

## Outside this file

- Gemini: add `weeks.revisited: [S2-W8, S2-W14]`.
- Gemini: the three directing-effect files are concepts, not single reactions, but `steps` forces one concrete reagent sequence.
