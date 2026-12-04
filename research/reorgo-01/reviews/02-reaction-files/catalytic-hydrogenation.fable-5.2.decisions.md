# Fable 5.2: decisions on the reviews of catalytic-hydrogenation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/catalytic-hydrogenation.yaml`](../../reactions/v1/catalytic-hydrogenation.yaml), and what it changed
in [`reactions/v2/catalytic-hydrogenation.yaml`](../../reactions/v2/catalytic-hydrogenation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1 | evidence[0]: "cyclic alkenes give cis products" is false in general | accepted | Only 1,2-disubstituted ring alkenes can show it, and cyclohexene has no cis or trans product. Now cites 1,2-dimethylcyclohexene on Pt. | high |
| 2 | Astra E2 | summary and outcome: syn delivery needs the alkene to stay bound by one face; Pd's isomerization isn't a loss of syn delivery | accepted | Both are right. Added the condition to the summary and reworded the Pd sentence. | high |
| 3 | Astra S1 | examples[0]: add CIP analysis; cis product is meso, trans is racemic | partly accepted | Added "meso" and "a racemate" to the notes; I checked both (cis is (1R,2S) with a mirror plane, trans is a (1R,2R)/(1S,2S) pair). Left out the CIP walk-through. | high |
| 4 | Astra S2, Gemini S1 | examples[0]: PtO₂ is reduced in situ to Pt, and is catalytic | accepted | Explains why an oxide appears under "metal catalyst". Left out the filtration advice. | high |
| 5 | Astra S3 | steps: adsorption order isn't fixed; explain reversal as β-H elimination | accepted | Added one clause to step 2 and a sentence to step 3. | high |
| 6 | Astra S4 | fails_when[0]: tetrasubstitution alone doesn't mean failure | accepted | The main example is tetrasubstituted. Reworded to "both faces very hindered". | high |
| 7 | Astra S5 | related: say what makes Lindlar stop | accepted | Short change to the note. | high |
| 8 | Astra U1 | examples[0].notes: can't verify that Pd gives more trans for this substrate | rejected | This is the known result of Siegel's studies of 1,2-dimethylcyclohexene (Pt mostly cis, Pd mostly trans), and textbooks cite it. Kept, from memory; see below. | medium |
| 9 | Gemini S2 | competes_with: reduction of other groups | accepted | Added a shorter version with the groups I'm sure of. | high |
| 10 | Gemini S3 | related: add birch-reduction, nitroarene-reduction and nabh4-reduction | accepted | All three ids exist and each comparison is sound. | medium |
| 11 | Gemini S4 | weeks.revisited: add S1-W11, S2-W5, S2-W14 | not changed | Weeks are a curriculum decision; see "Outside this file". | high |

## Needs a person

- Row 8: confirm against a source (Siegel and Smith, J. Am. Chem. Soc. 1960, or Clayden) that Pd gives mainly trans-1,2-dimethylcyclohexane from 1,2-dimethylcyclohexene while PtO₂ in acetic acid gives mainly cis.

## Outside this file

- Gemini: add `revisited: [S1-W11, S2-W5, S2-W14]` to `weeks`.
- Gemini: `dissolving-metal-alkyne-reduction` has no link back to this file.
- Gemini: `outcome` has no field for chemoselectivity, and `surface-catalysis` is one tag for four different surface events.
