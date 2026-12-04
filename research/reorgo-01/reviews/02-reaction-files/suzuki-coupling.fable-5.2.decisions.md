# Fable 5.2: decisions on the reviews of suzuki-coupling

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/suzuki-coupling.yaml`](../../reactions/v1/suzuki-coupling.yaml), and what it changed
in [`reactions/v2/suzuki-coupling.yaml`](../../reactions/v2/suzuki-coupling.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[1]: the boronate and Pd–OH routes are alternatives, not both required; the tag covers only one | accepted | Both routes are in the literature, and studies (Hartwig; Amatore and Jutand) favor Pd–OH plus neutral boronic acid under common aqueous conditions. Wrote them as alternatives and added `ligand-exchange`. | high |
| 2 | Astra E2 | fails_when[0]: bulky phosphines are a remedy, not a requirement | accepted | Reworded, with the reason (slow oxidative addition). | high |
| 3 | Astra E3 | fails_when[1]: neutrality of the boronic acid isn't itself the obstacle | accepted | It's the Pd halide plus neutral boronic acid pair that is slow. | high |
| 4 | Astra E4 | related[1].note calls the Suzuki aryl halide a route to a carbon nucleophile | accepted | In Suzuki coupling the halide is the electrophile. Rewrote the note. | high |
| 5 | Astra S1 | "three steps"; phosphine dissociation; cis requirement | partly accepted | "Three main steps", and step 1 mentions ligand loss. The cis requirement was already there. | high |
| 6 | Astra S2 | I > Br > Cl isn't unconditional | accepted | Added "generally" and "with an ordinary catalyst". | high |
| 7 | Astra S3 | stereochemistry: retention is of arrangement, not of the E/Z letter | partly accepted | Added one clause. Checked that example 2's product is (E): Ph and Bu are the higher-priority groups and are trans. | high |
| 8 | Astra S4 | examples: say the base is in excess | rejected | "(catalytic)" on Pd already makes the contrast. | high |
| 9 | Astra S5 | evidence[1] is less diagnostic than it reads | partly accepted | Kept "fits", and said which steps must keep geometry, including oxidative addition for a vinyl halide. | medium |
| 10 | Astra S6 | related[0].note: "only on an activated ring" is too broad | accepted | Now "the usual addition–elimination needs an electron-poor ring". | high |
| 11 | Astra S7 | safety: removing O₂ is for yield, not safety; add solvent and base hazards | accepted | Split into two items. | high |

## Needs a person

None.

## Outside this file

- `area: aromatic-substitution` fits loosely (the reaction is a cross-coupling, and also works with vinyl partners). As with `birch-reduction`, a broader aromatic area would fit better. Not raised by Astra.
