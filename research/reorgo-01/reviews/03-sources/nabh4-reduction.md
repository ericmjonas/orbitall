# Sources for nabh4-reduction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/nabh4-reduction.yaml`](../../reactions/v3/nabh4-reduction.yaml). Not checked by a
person.*

## Example 1: methyl 4-acetylbenzoate → methyl 4-(1-hydroxyethyl)benzoate

- **Sources added:** Beilstein J. Org. Chem. 2010, 6, 748 (doi 10.3762/bjoc.6.94), a primary paper read on PubMed Central (PMC2956461) and on the journal's site. Analogous (an unnamed 4-alkyl-4-oxoester), read.
- **What the source says:** Introduction: "Chemoselective reductions of aldehydes, ketones and imines are generally accomplished using NaBH4 in methanol" "where other reducible functional groups, e.g. esters, nitro, nitriles, etc., remain unaffected". Results: "only the oxo function of 4-alkyl-4-oxoester 3 was selectively reduced under the same conditions to yield lactone 4", the conditions being "methanolic NaBH4 (4 equiv) at room temperature". But also: "4-aryl-4-oxoesters undergo facile reduction of both the keto and the ester groups with methanolic NaBH4 at room temperature". The experimental section is in the supporting information, which was not read.
- **Considered and rejected:** A flow-chemistry paper on PubMed Central (PMC7187139) reduces methyl 4-acetylbenzoate with borane dimethyl sulfide, which is a different reagent and reduces the ester too; seen only in a search summary. Patents with NaBH₄ in MeOH at 0 °C on other keto esters were not opened. An Org. Synth. search for the product was rate-limited.
- **Changes to the example:** None.

## Example 2: 4-tert-butylcyclohexan-1-one → trans-4-tert-butylcyclohexan-1-ol

- **Sources added:** (1) J. Org. Chem. 2014, 79, 11609 (doi 10.1021/jo5022635), a primary paper read on PubMed Central (PMC4260662). Close: same ketone, reagent and major product, but it states no solvent or temperature. Read. (2) Org. Synth. 1967, 47, 16 (doi 10.15227/orgsyn.047.0016), "trans-4-t-BUTYLCYCLOHEXANOL". Analogous by the brief's rule, since the title does not name the reducing agent; not read.
- **What the source says:** J. Org. Chem., introduction: "NaBH4 and LiAlH4 both deliver hydride to the axial face of 4-tert-butylcyclohexanone (1)", giving the equatorial alcohol as the major product, while bulky reagents such as L-Selectride "preferentially yield the axial alcohol via equatorial hydride delivery". It is a statement citing earlier work, not an experiment.
- **Considered and rejected:** A 2020s paper on NaBH₄ reduction by kneading on silica gel (PMC13818140; cis/trans 7:93 in a search summary): PubMed Central returned a browser check both times, so it was not read or cited. Org. Synth. 1970, 50, 13, "cis-4-tert-BUTYLCYCLOHEXANOL": the other isomer.
- **Changes to the example:** None.

## Needs a person

- Example 1: no source runs this substrate. The Beilstein paper shows that methanolic NaBH₄ in excess at room temperature can reduce some aryl keto esters at the ester too, so the claim of clean ketone-over-ester selectivity depends on using about one equivalent in the cold. Worth a person's look.
- Example 2: ethanol as solvent and the trans:cis ratio are unconfirmed. Reading Org. Synth. 1967, 47, 16 would show whether it is a NaBH₄ reduction at all.
- The session's web search budget ran out partway through this batch, and Crossref rate-limited the Org. Synth. title searches heavily, so fewer searches were made than planned.
