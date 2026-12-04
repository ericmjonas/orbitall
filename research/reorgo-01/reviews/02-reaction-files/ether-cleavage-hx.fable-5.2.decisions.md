# Fable 5.2: decisions on the reviews of ether-cleavage-hx

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/ether-cleavage-hx.yaml`](../../reactions/v1/ether-cleavage-hx.yaml), and what it changed
in [`reactions/v2/ether-cleavage-hx.yaml`](../../reactions/v2/ether-cleavage-hx.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | outcome.regiochemistry: "methyl before primary before secondary when both are primary or secondary" contradicts itself and leaves out anisole. | accepted | Rewrote the condition as "when neither group can give a stabilized carbocation". | high |
| 2 | Astra E1, Gemini E1 | Benzylic and allylic are assigned to SN1 by position alone; SN2 step omits secondary carbons. | accepted | Primary benzylic and allylic carbons are good SN2 sites. Steps 2 and 3 and the outcome now say so. | high |
| 3 | Gemini E1, Astra E4 | "Never at an aryl or vinyl carbon" hides that vinyl ethers are hydrolyzed at the vinyl carbon. | accepted | Enol ethers protonate on carbon and hydrolyze. Kept "halide never substitutes at an aryl or vinyl carbon" and added the hydrolysis. | high |
| 4 | Gemini E2, Astra S1 | steps[0].via: "dialkyloxonium ion" excludes protonated anisole; no alkoxide is actually present. | accepted | Renamed "protonated ether (oxonium ion)" and reworded the summary. | high |
| 5 | Gemini E3, Astra E3 | steps[3]: SN2 is tagged for every aliphatic alcohol, including tertiary. | accepted | Limited the tagged path to methanol and primary alcohols and noted SN1 for tertiary in the text. | high |
| 6 | Gemini E4, Astra E5 | evidence[1]: HX acidity runs the same way as nucleophilicity, so the comparison doesn't separate them; HCl does cleave tertiary ethers. | accepted | Reworded with that caveat. Didn't add Gemini's HClO₄ and KI/H₃PO₄ comparison or its pKa values, which I'm not sure enough of. | high |
| 7 | Astra E2 | outcome.stereochemistry: "racemizes" promises an exact racemate. | partly accepted | Now "largely racemized, because halide can add to either face". Left out ion pairing and the R/S-label caveat. | high |
| 8 | Astra S2, Gemini S1 | steps[1–2] are alternatives, not a sequence; HBr is hardcoded. | accepted | Text now says "one of two paths" and uses HX and "halide ion". | high |
| 9 | Astra S3 | examples[0]: "or acetic acid" is ambiguous with aqueous HBr; BBr₃ needs a water workup. | accepted | Acetic acid is now a cosolvent; added "followed by water". | high |
| 10 | Astra S4, Gemini S2 | examples[1]: say one equivalent, so ethanol survives. | partly accepted | Added "(1 equiv)" and a note on excess HI. Didn't add Gemini's "57%" or "0 °C to rt". | medium |
| 11 | Gemini S3 | Add a chiral example and stereochemical evidence. | partly accepted | Added (R)-2-methoxybutane to (R)-butan-2-ol and iodomethane. Checked: O > ethyl > methyl > H in both, and the C2–O bond isn't broken, so R stays R. Didn't add the SN1 racemization example or an evidence line without a known experiment. | medium |
| 12 | Astra S5 | fails_when[0], evidence[2]: HCl fails only for SN2-type ethers; tertiary ethers are the exception. | accepted | Qualified both. Used CF₃CO₂H as the non-nucleophilic acid (McMurry's tert-butyl ether cleavage). | high |
| 13 | Astra S6 | evidence[0]: the products locate the bond broken; SN2 follows because a methyl cation is implausible. | accepted | Reworded that way. | high |
| 14 | Gemini S4 | related: add `acetal-hydrolysis` and `tbs-deprotection`; add `weeks.revisited`. | partly accepted | Added both links. `weeks` is a curriculum decision. | high |
| 15 | Gemini S5 | safety: iodomethane. | accepted | HI on a methyl ether makes it. | high |
| 16 | Astra U1 | evidence[2]: "cleave much faster" has no comparison. | accepted | Replaced by "under much milder conditions". | high |

## Needs a person

- The new third example ((R)-2-methoxybutane with one equivalent of HI) is a textbook-style illustration, not a cited procedure. Check that the course is happy with it, and that selective attack at methyl over the secondary carbon is fair to present as clean.

## Outside this file

- Gemini: add `weeks.revisited: [S2-W10, S2-W14]`.
- Gemini: the flat `steps` list can't mark steps 2 and 3 as alternative branches; this file does it in prose.
