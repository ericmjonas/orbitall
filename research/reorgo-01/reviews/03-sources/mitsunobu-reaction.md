# Sources for mitsunobu-reaction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/mitsunobu-reaction.yaml`](../../reactions/v3/mitsunobu-reaction.yaml). Not checked by a
person.*

## Example 1: (S)-octan-2-ol → (R)-octan-2-yl 4-nitrobenzoate

- **Sources added:** (1) US Patent 7,947,816 B2, Comparative Example 9. Match: close (DIAD added at 20 °C, not 0 °C). Read: yes, from the page images of the patent PDF (columns 26–27). (2) Org. Synth. 1996, 73, 110, "A GENERAL PROCEDURE FOR MITSUNOBU INVERSION OF STERICALLY HINDERED ALCOHOLS: INVERSION OF MENTHOL. (1S,2S,5R)-5-METHYL-2-(1-METHYLETHYL)CYCLOHEXYL 4-NITROBENZOATE" (doi 10.15227/orgsyn.073.0110). Match: analogous (menthol). Read: no, title only.
- **What the source says:** Patent, column 27: "After (S)-2-octanol (300 mg, 2.30 mmol), triphenylphosphine (724 mg, 2.76 mmol), 4-nitrobenzoic acid (465 mg, 2.76 mmol), and THF (12 ml) were added to a 50 ml flask, a 40% azodicarboxylic acid diisopropyl ester-toluene solution (1.45 ml, 2.76 mmol) dissolved in THF (6 ml) was added dropwise thereto at 20° C., and the reaction was allowed to proceed for two hours." It gave "(R)-2-(4-nitrobenzoyloxy)octane as a pale yellow liquid substance (616 mg, yield: 96%/(S)-2-octanol)".
- **Considered and rejected:** ACS Omega 2019 (PMC6648318, a nitrosobenzene variant): no 2-octanol and no 4-nitrobenzoic acid. Wikipedia's "Mitsunobu reaction" page gives the general method (THF, cooled to 0 °C, azodicarboxylate added slowly, then room temperature) but names no substrate, so it is not cited; it does agree with the example's "0 °C to rt". A general DIAD procedure in a prolinol paper (PMC11089518) appeared in a search summary and was not read.
- **Changes to the example:** None. The patent runs it at 20 °C throughout; cooling to 0 °C for the addition is the usual practice, so the example isn't wrong.

## Example 2: (S)-octan-2-ol → (R)-N-(octan-2-yl)phthalimide

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** Org. Synth. searches for "Mitsunobu phthalimide" and "phthalimide alcohol triphenylphosphine azodicarboxylate" gave no fitting title. The planned web search could not be run.
- **Changes to the example:** None.

## Needs a person

- The patent's Comparative Example 9 gives a yield but no rotation. The same product from Example 21 (a different azodicarboxylate) has [α]D²⁰ = −43.9 (c 1.21, MeOH), and the patent draws it as (R). So the inversion rests on the patent's drawing and name, not on a measured ee.
- Example 2 has no source.
- The patent PDF is scanned images. I read it by rendering the pages; the quotes were typed from the images.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
