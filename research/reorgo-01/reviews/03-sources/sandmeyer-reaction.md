# Sources for sandmeyer-reaction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/sandmeyer-reaction.yaml`](../../reactions/v3/sandmeyer-reaction.yaml). Not checked by a
person.*

## Example 1: 4-methylaniline → 4-chlorotoluene

- **Sources added:** (1) Org. Synth. 1923, 3, 33, o-CHLOROTOLUENE AND p-CHLOROTOLUENE (10.15227/orgsyn.003.0033). Exact by title. Not read. (2) OpenStax Organic Chemistry on LibreTexts, section 24.8 (url). Analogous: the same amine, but the bromide. Read.
- **What the source says:** (2) Section 24.8: "Aryl chlorides and bromides are prepared by reaction of an arenediazonium salt with the corresponding copper(I) halide, CuX." Its scheme takes p-methylaniline, with nitrous acid and sulfuric acid, to p-bromotoluene.
- **Considered and rejected:** Org. Synth. p-BROMOTOLUENE (10.15227/orgsyn.005.0021): the bromide, and the LibreTexts page already covers that. Wikipedia, 'Sandmeyer reaction': no toluidine example.
- **Changes to the example:** None.

## Example 2: 2-methylaniline → 2-methylbenzonitrile

- **Sources added:** (1) OpenStax Organic Chemistry on LibreTexts, section 24.8 (url). Close: H₂SO₄, not HCl. Read. (2) Org. Synth. 1925, 4, 69, o-TOLUNITRILE AND p-TOLUNITRILE (10.15227/orgsyn.004.0069). Exact by title. Not read.
- **What the source says:** (1) Section 24.8, alt text of the scheme: "o-Methylaniline reacts with nitrous acid and sulfuric acid to form o-methylbenzene-diazonium bisulfate" and "This reacts with potassium cyanide and copper cyanide", giving o-methylbenzonitrile.
- **Considered and rejected:** Org. Synth. 3,5-DINITRO-o-TOLUNITRILE: a different compound.
- **Changes to the example:** None. The source uses H₂SO₄ where the example uses HCl, but a textbook scheme is not enough to say that HCl is wrong.

## Needs a person

- Both Org. Synth. procedures are marked exact from titles that name the products only. Someone should read them to confirm that they are Sandmeyer reactions of the toluidines, and to check the example's acids, temperatures and the neutralization before the cyanide.
- The read source diazotizes with H₂SO₄ in both schemes; the examples use HCl.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
