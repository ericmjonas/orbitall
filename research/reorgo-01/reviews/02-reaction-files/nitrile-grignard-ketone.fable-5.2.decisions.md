# Fable 5.2: decisions on the reviews of nitrile-grignard-ketone

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/nitrile-grignard-ketone.yaml`](../../reactions/v1/nitrile-grignard-ketone.yaml), and what it changed
in [`reactions/v2/nitrile-grignard-ketone.yaml`](../../reactions/v2/nitrile-grignard-ketone.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[3]: neutral NH₃ leaves and is protonated afterward | accepted | The leaving group from –NH₃⁺ is NH₃. | high |
| 2 | Astra E2 | related: imine-formation isn't the reverse of this whole reaction | accepted | Only the workup is. Now contrast, with a note. | high |
| 3 | Astra E3 | related: nitrile-reduction should be contrast | partly accepted | Kept `variant`: the DIBAL-H reduction in that file is the direct hydride analog. Rewrote the note to give both the DIBAL-H and LiAlH₄ outcomes. | medium |
| 4 | Astra S1 | summary: say why the ketone survives | accepted | The ketone forms only in the workup, after the Grignard reagent is gone. This is the main teaching point. | high |
| 5 | Astra S2 | steps[1–2]: show the neutral imine and where the proton goes | accepted | Added R₂C=NH, R₂C=NH₂⁺ and R₂C(OH)NH₂. | high |
| 6 | Astra S3 | competes_with/fails_when: not every nitrile has α-hydrogens; say what the other groups do | accepted | Small rewording. | high |
| 7 | Astra S4 | example: add the atom mapping | accepted | One sentence in the notes. | high |
| 8 | Fable | (my own find) steps[1] says nitrogen is protonated twice but lists one proton-transfer | fixed | The vocabulary wants one primitive per event. | high |

## Needs a person

None.

## Outside this file

None.
