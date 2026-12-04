# Gemini (gemini-4-carbon): review of grignard-addition

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/grignard-addition.yaml`](../../reactions/v1/grignard-addition.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 4 min 27 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`related[4]`** — Says `relation: variant` for `epoxide-opening-grignard` (with no `note`). This both contradicts the reciprocal link on `epoxide-opening-grignard` (`relation: contrast`, note: *"addition to C=O puts the OH on the carbon that forms the new bond"*) and misclassifies the reaction: epoxide opening by a Grignard reagent proceeds by SN2 backside attack on an sp³ C–O σ bond (`[backside-substitution]`) and places the –OH on the carbon *adjacent* to the new C–C bond, whereas carbonyl addition (`[nucleophilic-addition]`) places the –OH on the *same* carbon. Corrected entry:
   ```yaml
   - id: epoxide-opening-grignard
     relation: contrast
     note: SN2 opening of an epoxide puts the OH on the adjacent carbon
   ```
   Confidence: `high`.

2. **`related[0]`** — Says `relation: uses` for `grignard-formation`. In `vocabulary.yaml`, `uses` means *"The linked reaction is a step of this one"*, whereas `grignard-addition` starts from preformed `RMgX` in both `steps` (`[nucleophilic-addition]` then `[proton-transfer]`, with no Mg-insertion/radical steps) and `examples` (`CH₃MgBr`, `CH₃CH₂MgBr`). Because `grignard-formation` is a separate preparatory reaction whose product (`RMgX`) is consumed here, `relation: previous-step` (with `note: prepares the Grignard reagent from an organohalide and Mg`, and updating `grignard-formation`'s reciprocal link from `step-of` to `next-step`) matches `steps` and `examples` more accurately. Confidence: `medium`.

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model this reaction reasonably well overall, with four points of minor strain:

- **Separate workup boundary in `steps` and `examples[*].reagents`**: Because adding water or acid in the same pot destroys `RMgX`, the anhydrous addition and the aqueous quench must be strictly separated. Neither the linear `steps` array nor `examples[*].reagents` (`text[]`) has a structural stage/workup delimiter, forcing the separation into prose (`"In a separate step..."` in `steps[1].text` and `"then aqueous NH₄Cl..."` baked into the second string of `reagents`).
- **No Lewis-acid coordination primitive and a single `via` per step**: `steps[0].text` describes Mg²⁺ coordinating the carbonyl oxygen, C–C bond formation through a cyclic transition state, and formation of the magnesium alkoxide intermediate. Because `vocabulary.yaml` has no `lewis-acid-coordination` primitive (unlike `proton-transfer` for Brønsted activation) and `steps[*].via` accepts only one `{kind, name}` object—used here for `intermediate: magnesium alkoxide`—neither the initial Mg–O=C coordination nor the cyclic transition state can be represented structurally.
- **No `chemoselectivity` field in `outcome`**: Contrast with `NaBH₄` hinges on chemoselectivity (reacting with protic groups, esters, acid chlorides, anhydrides, nitriles, epoxides, and nitro groups while sparing alkenes, ethers, acetals, and silyl ethers). Because `outcome` allows only `regiochemistry` and `stereochemistry`, the author has to place ester double-addition under `fails_when` even though an ester is a different substrate class (`grignard-ester-addition`) rather than a failure on an aldehyde or ketone.
- **Reagent-preparation gap in `relations`**: `previous-step` is defined as *"making this reaction's starting material"*, which reads as making the organic `substrate` rather than a stoichiometric `reagent` (`RMgX`), nudging authors toward `uses`/`step-of` for `grignard-formation`.

## Suggestions

1. **`related` (missing reciprocal and high-value links)** — Currently omits `aldol-addition`, even though `aldol-addition` already links to `grignard-addition` with `relation: contrast` (*"another carbon nucleophile adding to C=O, irreversibly"*). Add `{id: aldol-addition, relation: contrast, note: an enolate carbon nucleophile adding to C=O}` to restore reciprocity, and consider `{id: wittig-reaction, relation: contrast, note: converts C=O to C=C instead of adding R and OH}` as the key `S1-W13` carbon-nucleophile comparison. Confidence: `high`.
2. **`outcome.stereochemistry`** — Currently says *"A new stereocenter forms as a racemate when the carbonyl compound and the reagent are achiral, because both faces of the C=O are attacked equally."* Clarify that a new stereocenter arises only when the carbinol carbon ends up with three different carbon/hydrogen groups (symmetrical ketones such as cyclohexanone in `examples[1]` give achiral alcohols), and briefly note that chiral aldehydes/ketones or substituted cyclohexanones have diastereotopic faces and give unequal mixtures of diastereomers (for example, bulky Grignard reagents favor equatorial attack on cyclohexanones, in contrast to axial hydride attack in `nabh4-reduction`). Confidence: `high`.
3. **`fails_when`** — Currently lists only acidic `O–H` or `N–H` groups and esters. Expand the first bullet to include `S–H` and terminal alkyne `C≡C–H` bonds (pKa ≈ 25, quantitatively deprotonated by `RMgX`), and broaden the second bullet to chemoselectivity in multifunctional aldehydes/ketones: unprotected esters, acid chlorides, anhydrides, nitriles, epoxides, and nitro groups elsewhere in the molecule also react with `RMgX` (whereas acetals and TBS ethers survive). Confidence: `high`.
4. **`steps[0].text`** — Currently says *"...probably through a cyclic transition state."* Consider specifying *"often through a six-membered cyclic transition state involving two RMgX molecules"* so students do not picture a strained four-membered monomeric ring that violates the Bürgi–Dunitz (~107°) trajectory. Confidence: `medium`.
5. **`evidence[1]`** — Currently cites quenching the magnesium alkoxide with `D₂O` to put D on oxygen rather than carbon. Because `O–D` exchanges rapidly with adventitious `H₂O`, consider adding more direct pre-workup evidence: IR spectroscopy of the dry ethereal solution shows disappearance of the `C=O` stretch (~1700–1720 cm⁻¹) with no `O–H` band appearing until aqueous quench, and adding an electrophile such as `AcCl` or `TMSCl` before workup traps the alkoxide directly as an ester or silyl ether. Confidence: `high`.

## Claims I couldn't verify

None.
