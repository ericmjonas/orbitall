# Gemini (gemini-4-carbon): review of electrocyclic-4pi-thermal

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/electrocyclic-4pi-thermal.yaml`](../../reactions/v1/electrocyclic-4pi-thermal.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 53 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`fails_when[0]`**
   - **What it says:** `"The diene product would contain a trans double bond in a small ring, as in bicyclic cyclobutenes; these open only at much higher temperatures."`
   - **What is wrong:** Two things are overgeneralized in a way that can mislead students:
     1. Not all bicyclic cyclobutenes must place a *trans* double bond in a ring upon conrotation. **1,2-Fused** bicyclic cyclobutenes (most importantly benzocyclobutenes) open to exocyclic *s-cis* dienes (*o*-quinodimethanes) with no *trans* ring alkene, and **`trans`-3,4-fused** bicyclic cyclobutenes (e.g., `trans-bicyclo[4.2.0]oct-7-ene`) can undergo allowed *inward* conrotation of the ring tether to give unstrained `(1Z,3Z)`-cycloalka-1,3-dienes directly. Only **`cis`-3,4-fused** small/medium-ring bicyclic cyclobutenes must form an `(E,Z)` cyclic diene under conrotation.
     2. For truly small rings (`cis-bicyclo[2.2.0]hex-2-ene` / Dewar benzene, `cis-bicyclo[3.2.0]hept-6-ene`), heating to much higher temperatures does **not** make the conrotatory 4π opening proceed to a small-ring *trans* alkene; instead, the concerted conrotatory pathway remains geometrically blocked and a high-barrier non-concerted (biradical) pathway takes over to give the `(1Z,3Z)` cyclic diene (formally the disrotatory product). Only once the ring is at least eight-membered (`cis-bicyclo[4.2.0]oct-7-ene`) can strained `(1E,3Z)-cycloocta-1,3-diene` form conrotatorily on heating.
   - **Corrected text:** `"Conrotatory opening would place a trans (E) double bond inside a small ring, as in cis-3,4-fused bicyclic cyclobutenes (e.g. cis-bicyclo[3.2.0]hept-6-ene or Dewar benzene). Eight-membered rings open conrotatorily only at elevated temperatures to strained (1E,3Z)-cyclooctadienes, whereas smaller rings resist concerted opening and instead isomerize only at much higher temperatures via a non-concerted biradical path to the (Z,Z)-diene."`
   - **Confidence:** `high`

## Schema and vocabulary fit

The mechanistic core fits cleanly: a concerted one-step pericyclic isomerization maps directly onto a single `steps` entry with `primitives: [electrocyclic]` and `via: {kind: transition-state, name: conrotatory transition state}`, and `outcome.regiochemistry` handles non-applicability cleanly via the `"Not applicable; ..."` convention. Where `reaction.schema.yaml` shows minor strain is in `examples[*]`: requiring `reagents` (`minItems: 1`, "in addition order") and a non-blank `solvent` while leaving `temperature` optional is backwards for unimolecular, reagentless, neat/gas-phase thermal pericyclic reactions—forcing the file to list `"heat"` as a pseudo-reagent and `"none (gas phase or neat)"` as a pseudo-solvent while omitting the actual reaction temperature altogether.

## Suggestions

1. **`examples[0].temperature` and `examples[1].temperature`**
   - **Current state:** Omitted on both examples (`reagents: [heat]` is given with no temperature), leaving students without a benchmark to interpret `"at the usual temperatures"` in `competes_with` or `"at much higher temperatures"` in `fails_when`.
   - **Suggested change:** Add `temperature: 150–175 °C` to both examples (matching the classic gas-phase/sealed-tube isomerizations of `cis-` and `(±)-trans-3,4-dimethylcyclobut-1-ene`, Winter, *Tetrahedron Lett.* 1965).
   - **Confidence:** `high`

2. **`outcome.stereochemistry` (and `summary`)**
   - **Current state:** `outcome.stereochemistry` states without qualification that outward conrotation is preferred and that `trans-3,4-disubstituted` cyclobutenes give `(E,E)`-dienes; `summary` states that each cyclobutene stereoisomer gives one specific diene isomer.
   - **Suggested change:** Identify this preference between the two allowed conrotatory modes as **torquoselectivity** and qualify that outward rotation holds for **alkyl/sterically bulky groups and π-donors** (`–OR`, `–NR2`, halogens), whereas **strong π-acceptors** (such as `–CHO`) can prefer inward rotation; also note briefly that unsymmetrically substituted `cis-3-R¹-4-R²-cyclobutenes` must rotate one substituent inward and one outward, giving `(E,Z)`/`(Z,E)` mixtures unless one group has a strong outward preference.
   - **Confidence:** `high`

3. **`evidence`**
   - **Current state:** Single bullet citing stereospecificity (`"Each cyclobutene stereoisomer gives a single diene isomer, the one conrotation predicts, so the reaction is concerted and stereospecific."`).
   - **Suggested change:** Specify in `evidence[0]` that `cis-3,4-dimethylcyclobut-1-ene` yields exclusively the *thermodynamically less stable* `(2E,4Z)-hexa-2,4-diene` with no crossover to the more stable `(2E,4E)` isomer that a freely rotating stepwise biradical would form, and add a second bullet noting clean first-order unimolecular kinetics and insensitivity of the rate to solvent polarity and radical inhibitors (supporting a concerted, isopolar pericyclic transition state).
   - **Confidence:** `high`

4. **`related`**
   - **Current state:** Links only to `electrocyclic-6pi-thermal` (`contrast`) and `electrocyclic-photochemical` (`contrast`).
   - **Suggested change:** Add `{id: diels-alder, relation: next-step, note: traps the stereodefined 1,3-diene (or o-quinodimethane from a benzocyclobutene) in situ}`, since tandem thermal 4π cyclobutene/benzocyclobutene ring opening followed by Diels–Alder cycloaddition is the main synthetic application taught in S2-W6/S2-W7.
   - **Confidence:** `high`

5. **`safety`**
   - **Current state:** Omitted.
   - **Suggested change:** Add a note that simple cyclobutenes (e.g. `3,4-dimethylcyclobut-1-ene`, bp ~70 °C) and conjugated dienes are volatile and highly flammable, so heating them neat to 150–175 °C builds significant pressure and requires a properly rated sealed pressure vessel behind a blast shield or a gas-phase flow apparatus.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
