# Fable 5.2: decisions on the reviews of swern-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/swern-oxidation.yaml`](../../reactions/v1/swern-oxidation.yaml), and what it changed
in [`reactions/v2/swern-oxidation.yaml`](../../reactions/v2/swern-oxidation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | −78 °C isn't a requirement; activation also works near −60 °C. | partly accepted | `fails_when[0]` now says "cold, below about −60 °C, and used promptly". Kept the −60 °C figure, which is the usual stated limit. | medium |
| 2 | Astra E2 | "Bleach the glassware" is unsafe unqualified. | partly accepted | A bleach rinse is the standard way to remove the dimethyl sulfide smell. Said it comes after the workup, and added "don't seal the flask". Didn't adopt the prohibition. | high |
| 3 | Astra E3 | The PCC and Dess–Martin links should be `contrast`, not `variant`. | rejected | `variant` is defined as the same reaction with a different reagent, which fits, and `pcc-oxidation` and `dess-martin-oxidation` use `variant` for each other and for this file. | medium |
| 4 | Astra S1 | Note dry solvent, excess Et₃N and the workup. | partly accepted | Added "dry" and "(excess)". The product name is right. | high |
| 5 | Astra S2 | Name the leaving group in the activation. | accepted | Step 2 now shows ⁻O–CO–COCl falling apart to CO₂, CO and chloride. | high |
| 6 | Astra S3, Astra U1 | The labeling evidence is better stated as H transfer to the sulfide, and may not have been done with oxalyl chloride. | accepted | See row 8. | medium |
| 7 | Astra S4 | A hindered base reduces epimerization but doesn't guarantee against it. | accepted | Now "reduces the risk", and only if the α stereocenter carries H. | high |
| 8 | Fable | (my own find) `evidence[0]` describes an experiment with DMSO-d₆ in the Swern reaction. The classic experiment I know is Fenselau and Moffatt's: an alcohol labeled with D on the carbinol carbon, oxidized with DMSO and a carbodiimide, gives monodeuterated dimethyl sulfide. | fixed | Rewrote the evidence as that experiment and said it's on the related Pfitzner–Moffatt oxidation. From memory, not looked up. | medium |

## Needs a person

- Row 8: check the labeling experiment (Fenselau and Moffatt, J. Am. Chem. Soc. 1966, 88, 1762) and whether an equivalent one exists for the Swern conditions.
- Row 1: confirm the temperature limit for the oxalyl chloride–DMSO adduct (Mancuso and Swern give about −60 °C).

## Outside this file

- Astra E3: if the oxidations should be `contrast` to each other, change it in `pcc-oxidation`, `dess-martin-oxidation` and this file together.
