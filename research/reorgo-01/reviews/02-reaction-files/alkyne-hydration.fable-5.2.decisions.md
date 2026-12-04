# Fable 5.2: decisions on the reviews of alkyne-hydration

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alkyne-hydration.yaml`](../../reactions/v1/alkyne-hydration.yaml), and what it changed
in [`reactions/v2/alkyne-hydration.yaml`](../../reactions/v2/alkyne-hydration.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S1 | steps[3]: loss of mercury is two events (C-protonation, then loss of Hg²⁺), and the C-protonation was tagged differently from the one in steps[4]. | accepted | Split into two steps, `proton-transfer` then `heterolysis`, which also makes the tags consistent. Astra called the v1 tags defensible, but the split is clearer. | high |
| 2 | Gemini E2, Astra E1 | Acetylene is a terminal alkyne and gives acetaldehyde, not a methyl ketone. | accepted | Correct. Wrote terminal alkynes as RC≡CH and added acetylene in the summary. Kept "the ketone" in the steps for readability. | high |
| 3 | Astra E2, Gemini S2 | steps[0]: the charge on the more substituted carbon is partial, not localized. | accepted | Reworded to "more of the positive charge". | high |
| 4 | Astra E3, Gemini S1 | "More substituted carbon" doesn't apply to internal alkynes, and unsymmetrical ones don't always give mixtures. | accepted | Rewrote the regiochemistry, steps[1] and fails_when. 1-Phenylprop-1-yne giving mainly 1-phenylpropan-1-one is the standard example (benzylic-type stabilization). Also limited the hydroboration comparison to terminal alkynes. | high |
| 5 | Astra E4 | evidence[0]: the product shows the orientation, not the charge distribution. | accepted | Reworded as "this fits". | high |
| 6 | Astra S2 | Add condensed formulas and "no stereocenter" notes to the examples. | rejected | Adds nothing a student needs. | high |
| 7 | Astra S3 | evidence[1]: scope to simple enols, and say it shows feasibility. | accepted | Short rewording. | high |
| 8 | Astra S4 | related[1].note: say why mercury is stoichiometric for alkenes and catalytic here. | accepted | A useful contrast, and correct. | high |
| 9 | Astra S5 | safety: add a waste-disposal instruction. | rejected | Lab procedure, not what the field is for. | medium |
| 10 | Astra U1 | safety: "gold catalysts now often replace them" can't be confirmed. | accepted | Changed to "are a less toxic alternative". | high |
| 11 | Astra U2 | examples[0].temperature: 60 °C not verified for hex-1-yne. | rejected | It's an illustrative standard condition inside the original table's range, and the provenance says so. | medium |
| 12 | Gemini S2 | Rename "α-mercurio enol" to "mercurated enol". | accepted | "α" is confusing here, and the text now says where OH and Hg are. | high |
| 13 | Gemini S3 | Use THF/water as the solvent; add 60 °C to examples[1]. | partly accepted | Added the temperature. Kept water: textbooks write H₂O, H₂SO₄, HgSO₄, and I'm not sure which cosolvent is right for these substrates. | medium |
| 14 | Gemini S4 | Add competes_with: alkenes and acid-labile groups. | partly accepted | Added both briefly. Left out the claim that alkene adducts trap the catalyst and stop turnover, which I couldn't confirm. | medium |
| 15 | Gemini S5 | evidence: no hydration without Hg²⁺; isolable vinylmercury intermediates. | partly accepted | Added the first (standard textbook statement, worded as "very slowly"). Left out the isolated intermediates, which I couldn't confirm in detail. | medium |

## Needs a person

- examples: the solvent is given as water, but hexynes barely dissolve in it. A real procedure would use a cosolvent (aqueous methanol or acetic acid are common). Decide whether to name one.

## Outside this file

- `vocabulary.yaml`: Gemini notes that C-protonation of a π bond fits both `proton-transfer` and `electrophilic-addition`, and that opening a bridged mercurinium ion is `cation-capture` here but `backside-substitution` in oxymercuration-demercuration. A rule would make the files consistent.
