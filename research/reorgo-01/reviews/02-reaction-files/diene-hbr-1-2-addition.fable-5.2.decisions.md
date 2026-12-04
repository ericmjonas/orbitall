# Fable 5.2: decisions on the reviews of diene-hbr-1-2-addition

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diene-hbr-1-2-addition.yaml`](../../reactions/v1/diene-hbr-1-2-addition.yaml), and what it changed
in [`reactions/v2/diene-hbr-1-2-addition.yaml`](../../reactions/v2/diene-hbr-1-2-addition.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E4 | evidence[1]: the same equilibrium mixture from both adducts doesn't prove a common cation. | accepted | Correct logic. Reworded to "fits". Did not add Gemini's solvolysis-ratio or superacid NMR claims; the solvolysis ratios are not exactly equal in practice. | high |
| 2 | Gemini E2, Astra S2 | steps: "secondary C2, primary C4" is only true of buta-1,3-diene; the capture step ignores the minor branch. | accepted | Scoped both steps to buta-1,3-diene and mentioned capture at C4. | high |
| 3 | Gemini E3, Astra E1 | outcome.stereochemistry: the isoprene adduct has no stereocenter. | accepted | Correct. 3-Chloro-3-methylbut-1-ene has two methyls on the C–Cl carbon. | high |
| 4 | Gemini E4, Astra E2 | summary: "1,2 is less stable" is not general; "terminal carbon" excludes cyclic dienes. | accepted | Scoped the stability statement to buta-1,3-diene, with the reason; "one end" replaces "terminal". | high |
| 5 | Astra E3, Gemini S5, Astra U1 | fails_when, evidence[0], examples[1].notes: equilibration needs conditions that allow ionization (HBr present); "it isomerizes" is ambiguous. | accepted | Reworded all three. The neat isolated adduct is no longer said to equilibrate on warming alone. | high |
| 6 | Gemini S1 | Add safety. | accepted | One line on HBr, HCl and butadiene. | high |
| 7 | Gemini S2 | Add radical addition with peroxides, and a link. | partly accepted | Added the competing path and the link. Left out "gives mainly 1,4 even cold", which I didn't verify. | medium |
| 8 | Gemini S3, Astra S1, Astra S4 | HCl stoichiometry and temperature; (E)/(Z) of the minor product; an also_known_as. | partly accepted | Added "1 equiv" and "mainly the (E) isomer". No temperature numbers, no new name, and no claim about why HCl is used. | medium |
| 9 | Gemini S4 | outcome.regiochemistry: "more substituted allylic cation" is easy to misread. | accepted | Now "more stable allylic cation, the one whose charge-bearing carbons are more substituted". | high |
| 10 | Astra S3 | Add advice on peroxide-free conditions and on specifying the medium for ratios. | partly accepted | Peroxides are covered in competes_with. The rest is lab detail. | medium |
| 11 | Astra S5 | related[2].note: say atom transfer, not capture. | accepted | Reworded briefly. | high |
| 12 | Gemini S6 | Add a reciprocal link in grignard-enone-1-2-addition. | rejected | Outside this file; listed below. | high |
| 13 | Fable | evidence: added DCl with (E)-penta-1,3-diene, which gives mainly the 1,2-adduct although the cation is symmetrical apart from the label (Nordlander). | fixed | This is the direct evidence for the ion-pair explanation that steps[1] gives. From memory of Carey and Sundberg; not looked up. | medium |

## Needs a person

- The new evidence item (DCl with penta-1,3-diene, mainly 1,2-adduct): check against Carey and Sundberg, Part A, or Nordlander's paper (J. Am. Chem. Soc. 1979).
- "Mainly the (E) isomer" for the minor 1-bromobut-2-ene: expected, and what textbooks draw, but I have no ratio.
- Whether peroxide-initiated HBr addition to butadiene gives mainly the 1,4-adduct (Gemini S2). The file doesn't say.

## Outside this file

- Add `{id: diene-hbr-1-2-addition, relation: contrast}` to `grignard-enone-1-2-addition` (Gemini S6).
- The vocabulary should say when C-protonation of a π bond is `electrophilic-addition` and when `proton-transfer` (Gemini, schema section).
- Add a `chemoselectivity` field to `outcome` and a way to mark reversible steps (Gemini, schema section).
