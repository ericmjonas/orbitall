# Fable 5.2: decisions on the reviews of benzylic-oxidation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/benzylic-oxidation.yaml`](../../reactions/v1/benzylic-oxidation.yaml), and what it changed
in [`reactions/v2/benzylic-oxidation.yaml`](../../reactions/v2/benzylic-oxidation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, steps[0]: H-atom abstraction is a model, and shouldn't be extended to chromic acid | accepted | The mechanism of hot aqueous KMnO₄ oxidation isn't settled. Text now says "thought to be" and "usual model for permanganate"; `via` is marked proposed. | high |
| 2 | Astra E2 | steps[1]: drop the rebound step and its `radical-coupling` tag | partly accepted | Hedged the text, but kept the step: students need some picture, and the file says the later steps aren't well defined. `radical-coupling` is the nearest primitive for rebound. | medium |
| 3 | Gemini S2 | steps[1]: add `ligand-exchange` for the hydrolysis | accepted | The text describes hydrolysis of an Mn–O–C bond, which is ligand exchange at Mn. | high |
| 4 | Astra E3 | fails_when[1]: OH and NH₂ rings aren't always destroyed | accepted | Now "oxidized themselves, often with breakdown of the ring, so the reaction isn't clean". | high |
| 5 | Astra E4 | evidence[0]: the tert-butylbenzene result shows the need for a benzylic H, not the first step | accepted | Reworded to claim only that. | high |
| 6 | Astra E5 | related notes for NBS and radical halogenation overstate the parallel | partly accepted | Reworded both notes: NBS is an established radical chain; halogenation replaces H and keeps the chain. Kept them short. | medium |
| 7 | Astra S1, Gemini S4 | remove MnO₂ and excess KMnO₄ before adding HCl (chlorine hazard) | accepted | Both oxidize HCl to Cl₂. Added to the example 1 note and to safety. Also added Gemini's Cr(VI) warning, since the summary mentions chromic acid. | high |
| 8 | Astra S2 | each oxidizable chain gives its own COOH; a benzylic stereocenter is lost | accepted | Correct (xylenes give diacids). | high |
| 9 | Astra S3 | competes_with: the ketone comes from ArCH₂R, and isn't the endpoint | accepted | Reworded. | high |
| 10 | Astra S4 | fails_when[2]: it's a failure of selectivity | accepted | Reworded, and limited "alcohols" to primary and secondary. | high |
| 11 | Astra S5, Gemini fit 1 | `area` aromatic-substitution is a misnomer for this reaction | not changed | Curriculum decision. See "Outside this file". | high |
| 12 | Gemini S1 | reagents: show NaOH, or explain why the mixture is basic | partly accepted | Kept the textbook reagent list. steps[2] now says reduction of MnO₄⁻ to MnO₂ releases hydroxide, and the example note says procedures often add NaOH. | high |
| 13 | Gemini S3 | evidence: add the deuterium isotope effect and the ¹⁸O, racemization and Hammett results | partly accepted | Added the primary isotope effect, without a number. Left out the ¹⁸O, racemization and ρ details: I'm not sure they hold for these conditions. | medium |
| 14 | Gemini S5 | related: add friedel-crafts-alkylation, eas-meta-director, wolff-kishner-reduction, grignard-carboxylation | partly accepted | Added three. Left out wolff-kishner-reduction: "opposite redox switch" is a loose link. | medium |
| 15 | Gemini S6 | competes_with: cumene stalls at the tertiary alcohol; diarylmethanes stop at the ketone; add `revisited` weeks | rejected | Textbooks show isopropyl groups going to COOH; the stalling claim is too uncertain to teach. `weeks` is not mine to change. | medium |
| 16 | Gemini U1 | example 1 in plain water is unverified for a water-insoluble substrate | partly accepted | Kept the textbook conditions and added a note that preparative runs often use NaOH and a cosolvent or phase-transfer catalyst. | medium |

## Needs a person

- Row 13: confirm from a source that permanganate oxidation of toluene shows a primary deuterium isotope effect (I recall the work of Mayer and of earlier kinetic studies, but didn't look it up).
- Row 2: decide whether a `steps` list with a proposed radical and rebound is what you want here, or a single "net oxidation" step as Astra suggests.

## Outside this file

- Astra S5, Gemini fit 1: the area name "Aromatic substitution" doesn't fit side-chain reactions (also `wolff-kishner-reduction`, `birch-reduction`). The vocabulary might rename it "Aromatic chemistry".
- Gemini S6: consider `weeks.revisited: [S2-W9, S2-W14]` for this file.
- Gemini S5: `allylic-bromination-nbs` and `radical-halogenation` have no links back to this file.
- Gemini fit 2: `atom-transfer` and `radical-coupling` are worded for main-group radical chains, not metal-oxo hydrogen abstraction and rebound.
