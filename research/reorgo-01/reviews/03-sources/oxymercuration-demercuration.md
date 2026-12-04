# Sources for oxymercuration-demercuration

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/oxymercuration-demercuration.yaml`](../../reactions/v3/oxymercuration-demercuration.yaml). Not checked by a
person.*

## Example 1: hex-1-ene → (±)-hexan-2-ol

- **Sources added:**
  - Org. Synth. 1973, 53, 94, "OXYMERCURATION-REDUCTION: ALCOHOLS FROM OLEFINS: 1-METHYLCYCLOHEXANOL" (10.15227/orgsyn.053.0094). Analogous (a different alkene, giving a tertiary alcohol); not read.
- **What the source says:** Not read; title only.
- **Considered and rejected:**
  - Wikipedia "Oxymercuration reaction": general, with cyclohexene examples only. It says the organomercury compound "is almost always treated with sodium borohydride (NaBH4) in aqueous base". No hex-1-ene and no THF.
  - LibreTexts (Liu) 10.6: general only; its table gives "Hg(OAc)2/THF·H2O 2)NaBH4" and says "the yield is usually greater than 90%".
  - Org. Synth. searches "2-hexanol" and "mercuric acetate sodium borohydride": nothing relevant.
- **Changes to the example:** None.

## Example 2: 3,3-dimethylbut-1-ene → (±)-3,3-dimethylbutan-2-ol

- **Sources added:**
  - LibreTexts (Morsch et al.) 8.4, "Hydration of Alkenes: Addition of H₂O by Oxymercuration". Secondary; analogous (3-methylbut-1-ene, which makes the same point about rearrangement); read.
  - Org. Synth. 1973, 53, 94 (10.15227/orgsyn.053.0094). Analogous (method only); not read.
- **What the source says:**
  - Morsch 8.4, figure descriptions: "oxymercuration-demercuration of 3-methyl-1-butene with Hg(OAc)2, H2O followed by NaBH4,NaOH,H2O produces 3-methyl-2-butanol", and "electrophilic hydration of 3-methyl-1-butene with H2SO4 and H2O does not produce 3-methyl-2-butanol". Text: "Oxymercuration is the reaction of an alkene with mercury(II) acetate in aqueous THF".
- **Considered and rejected:**
  - Org. Synth. search "3,3-dimethyl-2-butanol pinacolyl alcohol": nothing relevant.
- **Changes to the example:** None.

## Needs a person

- Neither example's own substrate has a source. Org. Synth. 1973, 53, 94 is worth reading: it should give real amounts, solvent and the NaBH₄/NaOH step, and its discussion may list other alkenes, such as hex-1-ene or 3,3-dimethylbut-1-ene.
