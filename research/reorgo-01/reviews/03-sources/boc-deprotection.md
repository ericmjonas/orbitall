# Sources for boc-deprotection

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/boc-deprotection.yaml`](../../reactions/v3/boc-deprotection.yaml). Not checked by a
person.*

## Example 1: N-Boc-L-phenylalanine methyl ester → L-phenylalanine methyl ester TFA salt

- **Sources added:** J. Med. Chem. 2020, 63, 1178 (doi 10.1021/acs.jmedchem.9b01508), read in its open copy at pmc.ncbi.nlm.nih.gov/articles/PMC8215855: analogous, read.
- **What the source says:** General Procedure E: "To a solution of dichloromethane (0.2 M) and the appropriate Boc protected pyrrolidine (1.0 equiv), 1.0 M TFA (10 equiv) was added and allowed to stir at room temperature for 3 – 12 hours." The products were isolated as TFA salts. The quote came through WebFetch in two pieces.
- **Considered and rejected:** No open paper was found that runs this substrate. Search snippets from US patents showed TFA and CH₂Cl₂ (1:1, rt, 2 h) on a methoxyphenylalanine methyl ester, but the patent PDFs are scans and weren't read. Org. Synth. 1985, 63, 171 makes N-Boc-L-phenylalanine: protection, not removal.
- **Changes to the example:** None.

## Needs a person

- A source that runs the phenylalanine ester itself would be better than the general procedure.
