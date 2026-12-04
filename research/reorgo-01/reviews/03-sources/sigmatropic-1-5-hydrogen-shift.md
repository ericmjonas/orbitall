# Sources for sigmatropic-1-5-hydrogen-shift

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/sigmatropic-1-5-hydrogen-shift.yaml`](../../reactions/v3/sigmatropic-1-5-hydrogen-shift.yaml). Not checked by a
person.*

## Example 1: 5-methylcyclopenta-1,3-diene → 1- and 2-methylcyclopenta-1,3-diene

- **Sources added:** Chem. Rev. 2021, 121, 6777, "Click Chemistry with Cyclopentadiene" (doi 10.1021/acs.chemrev.0c01055), a review read on PubMed Central. Exact, read. It reports others' experiments (it credits Csicsery, Mironov and Elizarova, and McLean).
- **What the source says:** Section 4.2, 1,5-Sigmatropic Shifts: "Csicsery showed that methylcyclopentadiene exists as a mixture of the 5-methyl, 1-methyl, and 2-methyl isomers" "in a 3:45:52 ratio at thermodynamic equilibrium". "The isomerization occurs via a rapid 1,5-hydrogen shift of 5-methylcyclopentadiene to 1-methylcyclopentadiene" "that is complete within 3–4 h", "followed by a slower 1,5-hydrogen shift of 1-methylcyclopentadiene to 2-methylcyclopentadiene with equilibration occurring over 2–3 days." McLean's rate constant is "1.8 × 10−4 s−1 at 25 °C". This agrees with the example: room temperature, 1-methyl first, then 2-methyl.
- **Considered and rejected:** Wikipedia, Methylcyclopentadiene: names the three isomers but says nothing about their interconversion. PMC11855239 (dimerization in cucurbit[7]uril) and PMC13442506 (substituent effects on cyclopentadiene isomerization) came up in the search but weren't read.
- **Changes to the example:** None.

## Needs a person

- The source is a review; the primary papers it cites weren't read. The quotes were returned in fragments by the fetch tool, so the sentences above are pieced together from them.
- The equilibrium mixture still holds about 3% of the 5-methyl isomer, a detail the example doesn't give. Not changed.
- An Organic Syntheses search for methylcyclopentadiene wasn't completed (Crossref rate limits).
