# Fable 5.2: decisions on the reviews of e2-bulky-base-hofmann

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/e2-bulky-base-hofmann.yaml`](../../reactions/v1/e2-bulky-base-hofmann.yaml), and what it changed
in [`reactions/v2/e2-bulky-base-hofmann.yaml`](../../reactions/v2/e2-bulky-base-hofmann.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | `fails_when[0]` describes a case that doesn't arise: a less substituted β-carbon (CH₃ or ring CH₂) always has an anti hydrogen available. The real exception is conjugation. | accepted | The argument holds: a CH₃ rotates, and a ring CH₂ next to an axial leaving group always has an axial H. Replaced the entry with the conjugated case (2-bromo-1-phenylpropane) and a plain "no choice of β-hydrogen" entry. | high |
| 2 | Astra S5 | Reword `fails_when` around which anti β-hydrogens exist. | rejected | Superseded by row 1. | high |
| 3 | Astra E1 | "Becomes major" turns a shift in selectivity into a rule. | accepted | Summary and outcome now say the ratio shifts, and that the Hofmann alkene is major in the main example but not always. | high |
| 4 | Astra E2 | The `hofmann-elimination` note gives only a steric reason. | accepted | The ammonium group's effect is electronic as well as steric. The note now just names the leaving group. | high |
| 5 | Gemini S1 | Move the NaOEt comparison out of `examples` and add a second bulky-base example. | rejected | The side-by-side comparison on one substrate is the clearest way to teach this, and `shows` labels it. | medium |
| 6 | Gemini S2 | Add a temperature, since tert-butanol freezes near room temperature. | rejected | True, but I'm not sure of the standard value, and it doesn't change the outcome. | medium |
| 7 | Gemini S3, Astra S4 | `competes_with[1]`: tert-butoxide is hindered rather than weak, and SN2 doesn't apply to the tertiary example. | accepted | Reworded, and named the ether product. | high |
| 8 | Gemini S4, Astra S2 | Stereochemistry: neither product has E/Z isomers; a =CH₂ alkene never does. | partly accepted | Added both facts. Left out Gemini's stereoselective/stereospecific distinction, which belongs in `e2`. | high |
| 9 | Gemini S5 | Add second-order kinetics, a β-deuterium isotope effect, and Brown's substrate series. | partly accepted | Added the kinetics line. The others belong in `e2`. | high |
| 10 | Gemini S6 | Add `next-step` links to hydroboration and radical HBr addition, and a tosylate `previous-step`. | partly accepted | Added `hydroboration-oxidation`, the usual pairing. | high |
| 11 | Gemini S7 | Add `safety`. | accepted | One line. | high |
| 12 | Astra S1 | Two equivalent methyl groups give the terminal alkene, so the number of hydrogens matters too. | accepted | Added "six hydrogens against two" and "no intermediate". | high |
| 13 | Astra S3 | Expand the SN1/E1 note. | partly accepted | Added that this matters at low ethoxide concentration and that E1 gives the same alkenes. | high |
| 14 | Astra S6, Astra U1 | The "steady rise" through larger alkoxides can't be verified. | rejected | This is H. C. Brown's well-known series on this substrate (ethoxide, tert-butoxide, tert-pentoxide, triethylmethoxide). Named the substrate and Brown; gave no numbers. | medium |

## Needs a person

- Row 14: check the Brown series against a source (March's Advanced Organic Chemistry tabulates it) if numbers are wanted.

## Outside this file

- Gemini (schema fit): `examples` has no way to mark an example as a comparison that isn't an instance of the reaction. `examples[1]` here is an ordinary small-base E2.
