# Fable 5.2: decisions on the reviews of aldol-condensation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/aldol-condensation.yaml`](../../reactions/v1/aldol-condensation.yaml), and what it changed
in [`reactions/v2/aldol-condensation.yaml`](../../reactions/v2/aldol-condensation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1, Gemini E1 | outcome.stereochemistry: the (E) rule doesn't apply to the cyclic product of example 2. | accepted | The ring fixes the C=C geometry in 3-methylcyclopent-2-en-1-one. v2 limits (E) to acyclic products and says dehydration removes the α and β stereocenters. I didn't label the ring alkene (Z): the name needs no descriptor. | high |
| 2 | Astra E2 | summary: "clean" overstates crossed selectivity. | partly accepted | Changed "is clean" to "works best". The rest of Astra's rewrite is vaguer than v1. | medium |
| 3 | Astra E3, Gemini S2 | outcome.regiochemistry: state which atoms the C=C joins; don't exclude self-condensation; widen "strained ring". | partly accepted | Added the connectivity, scoped the nucleophile rule to crossed reactions, and named three-, four- and larger rings. Left out the methyl-versus-CH₂ selectivity of unsymmetrical ketones: too detailed, and I wasn't sure enough of it. | high |
| 4 | Gemini E2, Astra S1 | steps[4]: hydroxide loss isn't "effectively irreversible". | accepted | Hydroxide does add back to enones. v2 says the step is usually favorable and pulls the equilibria forward. | high |
| 5 | Gemini S1, Astra S1 | summary: say the steps are the base pathway, and that acid catalysis exists. | accepted | Students shouldn't draw E1cB in acid. One sentence added. | high |
| 6 | Gemini S3 | steps[2–4]: add a via to step 4, say which α-H, and use aldehyde-inclusive wording. | accepted | All correct and small. | high |
| 7 | Gemini S4 | examples: mark NaOH as catalytic and aqueous; add room temperature to example 1. | accepted | Standard conditions for benzalacetone. | medium |
| 8 | Gemini S5, Astra S2 | fails_when: scope the mixture warning to two different partners; add that dehydration needs a second α-H. | accepted | Both right. 2-Methylpropanal is the usual example. | high |
| 9 | Gemini S6 | evidence: add D₂O exchange and syn/anti evidence for E1cB. | partly accepted | Added a general E1cB argument (alcohols don't lose hydroxide in base without the acidifying C=O). Didn't add the specific exchange experiment: I couldn't confirm it for a named substrate. | medium |
| 10 | Astra S4 | evidence[0]: give a concrete case (ethanal to 3-hydroxybutanal to but-2-enal). | accepted | A standard textbook example, and more precise than v1's general claim. | high |
| 11 | Astra S3 | examples[0].notes: explain where double condensation comes from. | accepted | Benzalacetone keeps an enolizable CH₃. One sentence added. | high |
| 12 | Gemini S7 | related: add horner-wadsworth-emmons, dieckmann-condensation and claisen-condensation. | partly accepted | Added HWE and Claisen as contrasts. Dieckmann is one step further away and reachable through claisen-condensation. | medium |
| 13 | Fable | Checked the names: benzalacetone is (E) (acetyl and phenyl opposite); hexane-2,5-dione closes a five-membered ring from the CH₃ enolate and gives 3-methylcyclopent-2-en-1-one. | no change | v1 was right. | high |

## Needs a person

None.

## Outside this file

- Gemini: `heterolysis` is a poor fit for E1cB loss of hydroxide from an enolate; a primitive for enolate β-elimination would fit better (also affects `e1cb-dehydration` and `robinson-annulation`).
- Gemini: no way to record an acid-catalyzed pathway alongside the base one in a single `steps` list.
