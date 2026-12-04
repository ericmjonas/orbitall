# Sources for boc-protection

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/boc-protection.yaml`](../../reactions/v3/boc-protection.yaml). Not checked by a
person.*

## Example 1: L-phenylalanine methyl ester hydrochloride → N-Boc-L-phenylalanine methyl ester

- **Sources added:** (1) US Patent 7,951,834 B2, Example 15. Match: close (THF, not CH₂Cl₂). Read: yes, from the page images of the patent PDF (column 17). (2) Org. Synth. 1985, 63, 160, "tert-BUTOXYCARBONYLATION OF AMINO ACIDS AND THEIR DERIVATIVES: N-tert-BUTOXYCARBONYL-l-PHENYLALANINE" (doi 10.15227/orgsyn.063.0160). Match: analogous (the free acid). Read: no, title only.
- **What the source says:** Patent, Example 15, column 17: "To a suspension of the methyl ester hydrochloride in THF (30 mL) at 0° C. was added Et₃N (5.50 mL, 39.45 mmol, 1.2 eq) and then followed by a solution of (Boc)₂O (8.61 g, 39.45 mmol, 1.2 eq) in THF (30 mL). The resulting mixture was stirred at room temperature for 8 h." The product was obtained "as a pale yellow oil in quantitative yield".
- **Considered and rejected:** Org. Synth. 1985, 63, 171, "N-tert-BUTOXYCARBONYL-l-PHENYLALANINE": the same product as the one cited, and the title doesn't name the reagent. Two PubMed Central papers (PMC11858552, PMC11552086) returned a browser check and could not be read. Wikipedia's "Di-tert-butyl dicarbonate" page names only NaHCO₃ in water and DMAP in acetonitrile.
- **Changes to the example:** None. THF and CH₂Cl₂ are both ordinary solvents for this reaction, so the source doesn't show the example to be wrong.

## Example 2: 2-aminoethan-1-ol → tert-butyl N-(2-hydroxyethyl)carbamate

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** A search summary pointed to a patent that uses NaOH in water with Boc₂O in THF (83%), but it didn't say which patent, and the one tried (US 8,980,322) is a long scanned PDF that was not read. Org. Synth. search "hydroxyethyl carbamate": no fitting title.
- **Changes to the example:** None.

## Needs a person

- The patent calls 39.45 mmol of Et₃N "1.2 eq" of 30.27 mmol (it is 1.3). Either way it is barely more than the 1 equivalent that the hydrochloride uses up, which fits the example's note.
- Example 2 has no source. Selective N-protection of ethanolamine is very common, so a read source should be easy to find with more searches.
- The patent PDFs are scanned images. I read them by rendering the pages; the quotes were typed from the images.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
