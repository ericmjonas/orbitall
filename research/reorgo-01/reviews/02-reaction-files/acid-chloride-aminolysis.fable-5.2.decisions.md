# Fable 5.2: decisions on the reviews of acid-chloride-aminolysis

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/acid-chloride-aminolysis.yaml`](../../reactions/v1/acid-chloride-aminolysis.yaml), and what it changed
in [`reactions/v2/acid-chloride-aminolysis.yaml`](../../reactions/v2/acid-chloride-aminolysis.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | summary: "isn't all turned into its ammonium salt" misstates the stoichiometry; at most half is lost. | partly accepted | The v1 wording was loose, not wrong. Reworded the summary to "one HCl per amide", and put the half-and-half limit in `fails_when`. | high |
| 2 | Gemini E2, Astra E1 | summary: "the tertiary amine base is not [the nucleophile]" is too broad; only NH₃, primary and secondary amines give amides. | accepted | Tertiary amines can attack acid chlorides (acylammonium ions); they can't give an amide because they have no N–H. Left out Gemini's DMAP/pyridine catalysis sentence as too much for a summary. | high |
| 3 | Astra E2 | summary: "bottom of the reactivity ladder, so it doesn't react further" is unconditional. | partly accepted | Reworded to give the two real reasons (less electrophilic C=O, non-nucleophilic N), more briefly than Astra's text. | high |
| 4 | Astra E3, Gemini S3 | evidence[0]: the acid chloride/ester rate comparison doesn't establish a tetrahedral intermediate. | accepted | Right: Cl changes both electrophilicity and leaving-group ability. Kept the comparison with that caveat, and added retention at the amine carbon and the substituent effect on benzoyl chlorides (no ρ value given). Left out third-order terms and Brønsted plots. | medium |
| 5 | Astra E4 | related[3]: Weinreb synthesis isn't a usual next step for this entry's products. | partly accepted | Kept the link, since Weinreb amides are normally made this way, but the note now says it needs N,O-dimethylhydroxylamine as the amine. | high |
| 6 | Astra S1 | Spell out the CIP priorities to show S stays S. | accepted | Checked: N > phenyl > CH₃ > H in both amine and amide, so (S) to (S) is right. Added one sentence to the example's notes. | high |
| 7 | Astra S2, Gemini S4 | steps: show the O⁻/N⁺ intermediate, add a `via` to step 2, don't hardcode Et₃N in step 3, and note the other order of proton loss. | accepted | Step 3 named Et₃N although example 2 uses NaOH. | high |
| 8 | Astra S3 | fails_when[0]: reword the "half is lost" limit. | partly accepted | Said that at most half of the amine and half of the acid chloride become amide; didn't use Astra's longer text. | high |
| 9 | Astra S4 | examples[1].notes: "faster than water or hydroxide" isn't a general rate ordering. | accepted | Reworded as effective competition, with some loss to benzoate. | high |
| 10 | Gemini S1 | fails_when: add that tertiary amines can't give amides. | accepted | A common student error. | high |
| 11 | Gemini S2 | Add α-racemization and ketene formation with Et₃N. | accepted | Standard chemistry for acid chlorides with an α-H and a tertiary amine. | high |
| 12 | Gemini S5 | examples[0]: methylamine is a gas; name both partners in `substrate`; mention phase partitioning. | partly accepted | Added a note that methylamine is added as a solution. Left the substrate and the phase-partitioning detail alone. | high |
| 13 | Gemini S6 | related: add `lialh4-amide-reduction`, `amine-alkylation`, `anhydride-acyl-substitution`. | accepted | All three exist in v1 and are useful comparisons. | high |

## Needs a person

- evidence[1]: I'm confident that electron-withdrawing groups speed up the aminolysis of benzoyl chlorides (positive Hammett ρ), but I didn't look up a source. Worth a citation.

## Outside this file

- Gemini: `weinreb-ketone-synthesis` links back here with `uses`; `previous-step` would fit better.
- Gemini: the schema has no `outcome.chemoselectivity` field, and `substrate` is used inconsistently for two-partner reactions (one partner in `substrate` in example 1, both in example 2).
