# Fable 5.2: decisions on the reviews of sn1

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/sn1.yaml`](../../reactions/v1/sn1.yaml), and what it changed
in [`reactions/v2/sn1.yaml`](../../reactions/v2/sn1.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | also_known_as: "solvolysis" isn't a synonym for SN1 | accepted | Solvolysis names the nucleophile, not the mechanism. Removed, and defined the word in the summary instead. | high |
| 2 | Astra E2 | fails_when[1]: "aprotic" isn't "nonpolar" | accepted | Polar aprotic solvents do stabilize ions, though less well for a departing halide. Reworded. | high |
| 3 | Astra E3 | competes_with[0]: weakly nucleophilic counterions don't predict E1 over solvent capture | accepted | The claim only makes sense for acid-catalyzed dehydration. Now "when it has a β-hydrogen. Heat favors it." | medium |
| 4 | Astra E4, Astra U1 | examples[1].product: the (S) excess for this substrate isn't a measured fact | partly accepted | I checked the labels: Br (or OH) > propyl > ethyl > methyl, so inversion of (R) gives (S). Now "racemic or nearly so; any excess is of the inverted (S) alcohol". | high |
| 5 | Astra E5 | evidence[0]: say what's held fixed | partly accepted | Added "in a given solvent" and "added nucleophile". Astra's full version is too heavy for S1-W7. | high |
| 6 | Astra E6 | evidence[1], [2]: the ranking isn't universal, and rearrangement isn't obligatory | partly accepted | Added "often" to the rearrangement line. Kept the rate ranking, which is the standard statement. | high |
| 7 | Astra S1 | summary: add secondary substrates and leaving-group quality | accepted | One clause each. | high |
| 8 | Astra S2 | outcome.regiochemistry: allylic cations can be captured at either end | accepted | One sentence. | high |
| 9 | Astra S3 | outcome.stereochemistry: give the scope; other stereocenters give diastereomers | partly accepted | Added the diastereomer sentence. Kept the rest of v1's wording. | high |
| 10 | Astra S4 | steps: ion pair first; anionic nucleophiles skip the proton transfer | accepted | A sentence in step 1 and one in step 3. | high |
| 11 | Astra S5 | examples[0] and competes_with[2]: E1 also occurs in aqueous acetone; only nucleophilic cosolvents compete | accepted | Updated the note and the entry. | high |
| 12 | Astra S6 | related: the 1,2-shift note implies the shift must happen | accepted | Now "what the cation can do before capture". Relation unchanged. | high |

## Needs a person

None.

## Outside this file

None.
