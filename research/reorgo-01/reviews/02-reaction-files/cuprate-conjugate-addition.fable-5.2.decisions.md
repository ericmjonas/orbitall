# Fable 5.2: decisions on the reviews of cuprate-conjugate-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/cuprate-conjugate-addition.yaml`](../../reactions/v1/cuprate-conjugate-addition.yaml), and what it changed
in [`reactions/v2/cuprate-conjugate-addition.yaml`](../../reactions/v2/cuprate-conjugate-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | regiochemistry: one β substituent doesn't give a quaternary carbon | accepted | Adding R to a β-CH gives a tertiary carbon. A quaternary carbon needs a β,β-disubstituted enone. | high |
| 2 | Gemini E2, Astra E5 | fails_when[0]: it is the preformed cuprate, not RLi, that the substrate protonates | accepted | The cuprate is made before the enone is added. Reworded, keeping the point about the RLi precursor. | high |
| 3 | Gemini E3, Astra E8 | related: enolate-alkylation should be `next-step` | accepted | It uses this reaction's enolate product. | high |
| 4 | Astra E2, Gemini S1 | stereochemistry: a stereocenter doesn't always form; "trans" isn't general | accepted | Now conditional ("if the β carbon becomes a stereocenter"), with the trans rule limited to 4- and 5-substituted cyclohexenones. Left out Gemini's half-chair explanation as too detailed. | high |
| 5 | Astra E3 | steps[0]: add the π complex; present Cu(I)/Cu(III) as a model | accepted | The π complex is well established and precedes Cu–C bond formation. Kept one step and the `oxidative-addition` tag. | high |
| 6 | Astra E4, Astra U2 | summary, evidence[1]: Grignard 1,2-addition isn't categorical | accepted | Grignard reagents can give mixtures with enones. Softened to "mainly" and "often". | high |
| 7 | Astra E6, Gemini fit 4 | fails_when[1]: transferring one R is not a failure | partly accepted | Kept it in `fails_when`, which is the only field for limits, but reworded as "the R group is valuable". Also noted it in example 1. | medium |
| 8 | Astra E7 | evidence[0]: trapping shows connectivity only; "an alkyl halide" is too broad | partly accepted | Changed to methyl iodide, said the trap is added after the addition, and concluded only "an enolate". Didn't add the metal-speciation caveat. | medium |
| 9 | Astra S1 | add CIP analysis of both products | rejected | Clutter. I checked the labels: 3-methylcyclohexanone is chiral (±); trans-3,5-dimethylcyclohexanone is chiral (±); the cis isomer has a mirror plane through C1 and C4 and is meso. All correct in v1. | high |
| 10 | Astra S2 | spell out the order of mixing and stoichiometry | partly accepted | Added one sentence to the example 1 note. | high |
| 11 | Astra S3 | steps[2]: separate C-protonation from O-protonation then tautomerization | rejected | The v1 text already says "directly or through the enol". | high |
| 12 | Astra S4 | competes_with: reword "minor" | accepted | Now "usually negligible with dialkylcuprates and simple enones". | high |
| 13 | Astra S5 | related: say how Suzuki coupling differs | accepted | Added "in a catalytic cycle with a transmetalation step". | high |
| 14 | Astra U1 | example 2: trans as major is unverified | rejected | This is the classic result (House and Fischer's work on 5-methylcyclohex-2-enone, almost all trans). Kept, without a ratio. Not looked up. | medium |
| 15 | Gemini S2 | fails_when: alkynyl groups don't transfer; amides are unreactive; enals give 1,2-addition | partly accepted | Mentioned the non-transferring alkynyl group as the fix for the wasted R. Left out the rest as detail. | medium |
| 16 | Gemini S3 | evidence: rapid-injection NMR of Cu(III) intermediates; retention in alkenyl transfer; radical clocks | partly accepted | Added the NMR observation (Bertz and Ogle, 2007, from memory). Left out the other two. | medium |
| 17 | Gemini S4 | related: add diene-hbr-1-4-addition and epoxide-opening-grignard | accepted | Both exist and already link here. | medium |

## Needs a person

- Row 14: confirm the trans selectivity for Me₂CuLi with 5-methylcyclohex-2-en-1-one against a source (House and Fischer, J. Org. Chem. 1968, is what I remember).
- Row 16: confirm the wording on the NMR detection of copper(III) intermediates (Bertz, Ogle and coworkers, J. Am. Chem. Soc. 2007). Those experiments used specific conditions, some with Me₃SiCl or cyanide present.

## Outside this file

- Gemini fit: the `oxidative-addition` definition ("a metal inserts into a bond") doesn't quite cover Cu(I) adding to a π system.
- Gemini fit: this reaction and `grignard-enone-1-2-addition` are both taught in S2-W5, but neither has `area: conjugated-systems`.
- Gemini fit, Astra E6: the schema has no field for a limitation that isn't a failure.
- Gemini S4: `enolate-alkylation` could link back here as `previous-step`.
