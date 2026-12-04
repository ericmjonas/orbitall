# Fable 5.2: decisions on the reviews of birch-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/birch-reduction.yaml`](../../reactions/v1/birch-reduction.yaml), and what it changed
in [`reactions/v2/birch-reduction.yaml`](../../reactions/v2/birch-reduction.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | steps[3]: "where the negative charge is largest" isn't the reason for central protonation | partly accepted | The central carbon having the highest electron density is the standard explanation (Clayden; Zimmerman's calculations), so I kept it as "electron density is highest". Added Astra's useful sentence on what each protonation site would give. | medium |
| 2 | Astra E2, Gemini E1 | examples[1]: benzoic acid reacts as benzoate; the acid needs an acid workup | accepted | Certain in Na/NH₃. Added the workup to `reagents` and a note on the extra charge. | high |
| 3 | Astra E3 | "Always" and the donor/acceptor rule are too absolute | partly accepted | Dropped "Always" and added reducible groups to fails_when. Kept the rule, which is the textbook one. | high |
| 4 | Astra E4 | `area: aromatic-substitution` is wrong for a reduction | not changed | Agreed on the chemistry, but `area` is a curriculum decision. See "Outside this file". | high |
| 5 | Gemini E2, Astra S1 | stereochemistry: the benzoic acid product has a new CH, not CH₂; substituted rings can give stereocenters | accepted | C1 is not a stereocenter only because its two ring arms are identical. Reworded generally, without Gemini's cis/trans clause. | high |
| 6 | Astra S2 | examples[0]: say the workup must not be acidic | accepted | The enol ether hydrolyzes in acid, as the note already implied. | high |
| 7 | Astra S3 | evidence: the EPR evidence is for naphthalene under aprotic conditions | accepted | Added "in an ether solvent with no proton source". | high |
| 8 | Astra S4 | related[1].note: qualify "goes all the way" | accepted | Added "needs forcing conditions". | high |
| 9 | Gemini S1 | fails_when: more easily reduced groups on the ring | accepted | Ketones, nitro groups and aryl halides react under these conditions. Left out the acetal advice. | high |
| 10 | Gemini S2 | competes_with: isomerization and over-reduction without alcohol; H₂ from metal and alcohol | partly accepted | Added the first, which is why the alcohol is there. The H₂ point is a lab optimization. | medium |
| 11 | Gemini S3 | regiochemistry: explain why donors and acceptors differ | accepted | Added: acceptors stabilize charge at ipso and para; donors destabilize it at ipso, so protons go ortho and meta. | high |
| 12 | Gemini S4 | evidence: ROD labeling; trapping the anion with alkyl halides | partly accepted | Added the reductive alkylation of benzoic acid at C1, which is well known. Left out the labeling and NMR claims, which I couldn't confirm in detail. | medium |

## Needs a person

- Step 4's reason for central protonation. Textbooks say the central carbon has the highest electron density (or largest HOMO coefficient); Astra disputes that as a general explanation. Check the wording against Clayden.

## Outside this file

- Astra E4 and Gemini: Birch reduction is a dearomatizing reduction, not a substitution. `vocabulary.yaml` has no general aromatic area; one named "Aromatic chemistry" would fit this file, `benzylic-oxidation` and others.
- Gemini: `outcome` has no chemoselectivity field, which would suit this reaction (isolated C=C bonds survive; conjugated ones don't).
