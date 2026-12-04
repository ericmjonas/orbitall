# Fable 5.2: decisions on the reviews of allylic-bromination-nbs

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/allylic-bromination-nbs.yaml`](../../reactions/v1/allylic-bromination-nbs.yaml), and what it changed
in [`reactions/v2/allylic-bromination-nbs.yaml`](../../reactions/v2/allylic-bromination-nbs.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S2 | `steps[0]` is tagged only `homolysis`, but an initiator's radicals must then take an atom to make Br•. | accepted | Tagged `[homolysis, atom-transfer]` and separated the light and initiator routes in the text. | high |
| 2 | Gemini E2, Astra E2, Astra E3 | `outcome.stereochemistry` overgeneralizes: a stereocenter or an (E)/(Z) pair doesn't always form. | accepted | Made both statements conditional. But-2-ene's transposed product, 3-bromobut-1-ene, has no (E)/(Z) isomers. | high |
| 3 | Astra E1 | Transposition depends on the ends of the allyl radical being different, not on the alkene being unsymmetrical (propene). | accepted | Correct. Reworded `outcome.regiochemistry` and `evidence[1]`. | high |
| 4 | Astra E4 | "Catalytic" is the wrong word for an initiator. | accepted | The initiator is consumed. Now "a small amount, as initiator". | high |
| 5 | Astra E5 | "Too little for ionic addition" and "stopped by inhibitors" are too absolute. | partly accepted | Now "too little ... to compete" and "slowed or stopped". Kept the plain statement that light or an initiator starts the chain. | high |
| 6 | Astra E6 | Same products with dilute Br₂ supports, but doesn't prove, that Br₂ is the donor. | accepted | Changed "so" to "which supports". | high |
| 7 | Gemini S1 | Add that Br• addition to C=C is reversible, and that wet polar solvent gives a bromohydrin. | accepted | Standard account (Clayden). Added to `competes_with`. | high |
| 8 | Gemini S2 | Give selectivity rules: weaker allylic C–H is abstracted; the less hindered end of the radical bonds. | partly accepted | Added the second rule and marked 1-bromooct-2-ene as major, which is McMurry's own example. Left out the C–H ranking, which is less reliable. | medium |
| 9 | Gemini S3 | Add links to `halohydrin-formation`, `eas-bromination` and `e2`. | partly accepted | Added the first and last. The `eas-bromination` link is about benzylic bromination, which this file only mentions in passing. | high |
| 10 | Gemini S4 | Add the selectivity evidence that Br•, not succinimidyl, abstracts H. | accepted | The classic evidence for the Goldfinger mechanism. Added without names. | medium |
| 11 | Gemini S5 | Add hazards of allylic bromides and AIBN. | partly accepted | Added the lachrymator line. Left the AIBN detail out. | high |
| 12 | Gemini U1 | Is acetonitrile really a replacement solvent for allylic bromination of simple alkenes? | accepted | I'm not sure either. It's well known for benzylic bromination. Dropped acetonitrile and kept trifluoromethylbenzene. | medium |
| 13 | Astra S1 | Spell out the CIP priorities of the products. | rejected | Too much detail for the file. I checked the names: C3 of each 3-bromo product is a stereocenter, and 1-bromooct-2-ene has (E)/(Z) isomers. | high |
| 14 | Astra S3 | Say step 3 is an auxiliary ionic reaction, with bromide attacking Br. | accepted | Added to the step text. | high |
| 15 | Astra S4 | Give the amount of NBS. | accepted | Now "NBS (1 equivalent)". | high |
| 16 | Astra S5 | `related[2].note` oversimplifies the contrast with radical HBr addition. | accepted | Rewrote the note. | high |
| 17 | Astra U1 | Were both (E)- and (Z)-1-bromooct-2-ene seen? | rejected | McMurry reports both from oct-1-ene. Kept. | medium |

## Needs a person

- Row 8: check the oct-1-ene product ratio against McMurry (I recall about 4:1 in favor of 1-bromooct-2-ene, mostly (E)). The file gives no numbers.
- Row 12: which replacement solvents for CCl₄ to name.

## Outside this file

- Gemini (schema fit): `vocabulary.yaml` doesn't say where substitution at a halogen atom belongs. `ligand-exchange` lists I but not Br or Cl. This file keeps `backside-substitution` for bromide attacking the Br of NBS.
- Gemini (schema fit): `area: radicals` with `taught: S2-W5` means the reaction doesn't appear under conjugated systems on the by-area page. Not changed.
- Gemini S3: `eas-bromination` and `benzylic-oxidation` link here. A separate benzylic bromination file may be worth having.
