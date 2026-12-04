# Fable 5.2: decisions on the reviews of alcohol-to-chloride-socl2

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alcohol-to-chloride-socl2.yaml`](../../reactions/v1/alcohol-to-chloride-socl2.yaml), and what it changed
in [`reactions/v2/alcohol-to-chloride-socl2.yaml`](../../reactions/v2/alcohol-to-chloride-socl2.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.regiochemistry: "no rearrangement" reads as a guarantee by substitution class | partly accepted | Tied the claim to the SN2 path and named the substrates that ionize. Left out neighboring-group participation, which is beyond this entry. | high |
| 2 | Astra E2, Gemini E1 | evidence[1]: "largely retained without pyridine" is too general, and "two paths are drawn" doesn't match `steps` | accepted | Retention without base is seen for some substrates and solvents (benzylic alcohols, chlorosulfites in dioxane), not for secondary alcohols in general. Reworded, with 1-phenylethanol as the example, and pointed to the outcome field instead of "drawn". | high |
| 3 | Astra U1, Gemini U1 | evidence[1]: credit to Hughes, Ingold and coworkers for the experiments | partly accepted | They named and formulated SNi (Cowdrey, Hughes, Ingold, Masterman and Scott, 1937); the stereochemical experiments are older. Now credits them only with the name. | medium |
| 4 | Astra E3, Gemini E2 | fails_when[0]: "SN1 dominates" isn't a failure to make the chloride | accepted | Rewrote: elimination with pyridine, chloride and alkene mixtures without base, HCl as the usual method. | high |
| 5 | Astra E4 | related: acid-chloride-formation should be `contrast`, not `variant` | accepted | Substitution there is at an acyl carbon, by a different mechanism; the note now says so. | medium |
| 6 | Gemini S1 | examples[1]: butan-1-ol can't show "without rearrangement" | accepted | Took the simpler option: `shows` is now "a simple primary alcohol". | high |
| 7 | Gemini S2 | steps[1]: say pyridinium chloride supplies soluble chloride | accepted | Explains why pyridine is stoichiometric and why it favors SN2. | high |
| 8 | Gemini S3 | competes_with: allylic transposition (SN2′, SNi′) | accepted | Well known for allylic alcohols with SOCl₂; one short entry. | high |
| 9 | Gemini S4 | evidence: add second-order and first-order kinetics of chlorosulfite decomposition | rejected | I'm not sure enough of the rate laws as stated to teach them. | medium |
| 10 | Gemini S5 | related: add mitsunobu-reaction as a contrast | accepted | The id exists and the comparison is useful. | high |
| 11 | Astra S1 | examples[0]: add a CIP priority walk-through | rejected | Too long for an example. I checked the labels: OH (or Cl) > hexyl > methyl > H at C2 in both, so inversion turns (S) into (R). | high |
| 12 | Astra S2 | Explain what makes SNi retentive | accepted | Added one sentence to outcome.stereochemistry, not a second step list. | high |
| 13 | Astra S3 | Add equivalents of pyridine and quench instructions | rejected | Lab procedure detail; the stoichiometry point is covered by row 7. | high |
| 14 | Astra S4 | fails_when[1], [2]: say the neopentyl chlorosulfite forms but displacement is slow | partly accepted | Added that to the neopentyl entry. Left entry [2] as it was; it was already correct. | high |
| 15 | Astra S5 | evidence[0]: only some chlorosulfites are isolable; this doesn't tell SN2 from SNi | accepted | Reworded. | high |

## Needs a person

- Row 3: check the 1937 Cowdrey, Hughes, Ingold, Masterman and Scott paper to confirm the wording "named the retentive path SNi".
- Row 2: 1-phenylethanol as the retention example is the standard textbook case, but I didn't check a primary source.

## Outside this file

- Gemini: `mitsunobu-reaction` could link back to this file as a contrast.
- Gemini: the vocabulary has no primitive for a leaving group that fragments (loss of SO₂, CO₂ or N₂), and `steps` can't show two branches.
