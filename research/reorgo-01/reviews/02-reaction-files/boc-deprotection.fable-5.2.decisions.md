# Fable 5.2: decisions on the reviews of boc-deprotection

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/boc-deprotection.yaml`](../../reactions/v1/boc-deprotection.yaml), and what it changed
in [`reactions/v2/boc-deprotection.yaml`](../../reactions/v2/boc-deprotection.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S3 | `steps[3]`: the primitives don't match the text, the decarboxylation hides a proton transfer, and the `via` names the reactant. | partly accepted | Split off the final protonation of the amine, and wrote the decarboxylation as O-to-N proton transfer then N–C heterolysis. Didn't adopt Gemini's `concerted-elimination` tag or its N-protonated intermediate, which is more detail than is known. | medium |
| 2 | Gemini E2, Astra E2 | `steps[2]` is tagged `proton-transfer` but also describes cation capture. | accepted | The step now covers only loss of a proton to trifluoroacetate. Capture is in `competes_with`. | high |
| 3 | Gemini E3 | Triethylsilane with TFA reduces indoles to indolines, so it's a bad scavenger to pair with indoles. | accepted | Correct: TFA/Et₃SiH is a known indole reduction, and triisopropylsilane is the usual scavenger. Named triisopropylsilane without the aside. | medium |
| 4 | Gemini E4, Astra E5 | The `sn1` link should be `contrast`, not `variant`. | accepted | Boc removal isn't a substitution; the cation mostly eliminates. | high |
| 5 | Astra E1 | "Stable" cation and "shows that a cation is released" overstate; it may be an ion pair. | partly accepted | Now "relatively stable" and "as expected if". The free-cation picture is the textbook one and stays. | high |
| 6 | Astra E3 | "Unless a scavenger is added" implies alkylation is certain without one. | accepted | Reworded: a scavenger "suppresses it". | high |
| 7 | Astra E4 | `fails_when`: other groups don't stop Boc removal, and whether they cleave depends on conditions. | accepted | Reworded as a selectivity failure, with tert-butyl esters the sure case. | high |
| 8 | Gemini S1 | Give a reason with "Not applicable." | accepted | Added the alkyl–oxygen cleavage reason. | high |
| 9 | Gemini S2, Astra S2 | Say the acid is in excess and how to get the free amine. | accepted | Added to the example's notes, without Gemini's ratios. | high |
| 10 | Gemini S3 | Add `via` to step 1 and name both fragments in step 2. | accepted | Clearer, and puts the carbamic acid where it forms. | high |
| 11 | Gemini S4, Astra S5 | Add links to `tbs-deprotection`, `amide-hydrolysis`, `e1-alcohol-dehydration`; clarify the ester note. | partly accepted | Added `tbs-deprotection` and rewrote the ester note. The other two links add little. | high |
| 12 | Gemini S5 | Say TFA is volatile and needs a hood. | accepted | Also named the gases. | high |
| 13 | Astra S1 | Spell out the CIP priorities at Cα. | rejected | Too much detail. I checked: N > CO₂CH₃ > CH₂Ph > H, and L-phenylalanine is (S) before and after. | high |
| 14 | Astra S4 | CO₂ and isobutylene have different significance as evidence. | accepted | Reworded: isobutylene only appears if the cation isn't trapped. | high |

## Needs a person

- Row 1: whether the course wants the carbamic acid decarboxylation drawn as one step or through a zwitterion. The file describes it as a proton transfer and a heterolysis without naming an intermediate.

## Outside this file

- Gemini (schema fit): `reverse` covers both true microscopic reverses and protect/deprotect pairs with different mechanisms. Not changed.
- Gemini (schema fit): `via` holds one name, so a step that makes two fragments has to name both in one string.
