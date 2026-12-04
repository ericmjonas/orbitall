# Sources for epoxidation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/epoxidation.yaml`](../../reactions/v3/epoxidation.yaml). Not checked by a
person.*

## Example 1: cyclohexene → cyclohexene oxide

- **Sources added:** Wikipedia, Cyclohexene oxide: close, read.
- **What the source says:** Production section: the epoxidation "can take place either in a homogeneous reaction by peracids" or by heterogeneous catalysis, and in the laboratory cyclohexene oxide "can also be prepared by reacting cyclohexene with magnesium monoperoxyphthalate (MMPP)" in "a mixture of isopropanol and water as solvent at room temperature".
- **Considered and rejected:** Org. Synth. 1925, 5, 35, "CYCLOHEXENE OXIDE": names the product, but the title does not say the method, and it is too early to use mCPBA, so it was not added.
- **Changes to the example:** None. The source uses a different peroxyacid and solvent, but doesn't show mCPBA in CH₂Cl₂ is wrong.

## Example 2: (Z)-stilbene → cis-2,3-diphenyloxirane

- **Sources added:** Org. Synth. 1958, 38, 83, "trans-STILBENE OXIDE" (10.15227/orgsyn.038.0083): analogous, not read.
- **What the source says:** Nothing read.
- **Considered and rejected:** Org. Synth. 1997, 74, 91, "SYNTHESIS OF EPOXIDES USING DIMETHYLDIOXIRANE: trans-STILBENE OXIDE": the title names a different oxidant. A PMC paper on manganese porphyrin catalysts epoxidizes cis-stilbene, but not with a peroxyacid, and gives a cis and trans mixture.
- **Changes to the example:** None.

## Example 3: (R)-limonene → limonene 1,2-oxide

- **Sources added:** Wikipedia, Limonene: close, read.
- **What the source says:** Chemical reactions section: "epoxidation with m-CPBA occurs at the trisubstituted alkene."
- **Considered and rejected:** Chem. Eur. J. 2020 on PMC (10.1002/chem.201905561): a table footnote reads "5 mmol limonene, 5.5 mmol mCPBA, 5 mL DCM, assumed 90 % yield", but it is a made-up case for a cost estimate, not an experiment. Beilstein J. Org. Chem. 2019 (10.3762/bjoc.15.13): uses cis- and trans-limonene oxide but does not make them in the main text. Org. Synth. search for "limonene" found only a photoprotonation.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 38, 83 should be read to see which oxidant it uses; I added it from the title, which names only the product, the trans isomer.
- Nothing I read gives the diastereomer mixture claimed in example 3, or shows that cis-stilbene gives only the cis epoxide with mCPBA.
- Web search ran out partway through this batch (the session's shared limit), and pmc.ncbi.nlm.nih.gov began answering WebFetch with a browser-check page, so fewer primary papers were read than planned.
