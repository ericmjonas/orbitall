# ChatGPT (gpt-6.2-astra): review of nitrile-hydrolysis

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/nitrile-hydrolysis.yaml`](../../reactions/v1/nitrile-hydrolysis.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 41 s (2338 input and 1513 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary` — “Water adds twice to a C≡N group” confuses the net stoichiometry with the mechanism. After the first hydration, the nitrile is gone. **Correction:** “The nitrile is hydrated to a primary amide. The amide then undergoes nucleophilic acyl substitution to give a carboxylic acid in acid or a carboxylate in base.” **Confidence: high.**

2. `steps[4]` and `steps[5]` — “Nitrogen leaves, taking a proton from water as it goes” presents one particular timing and source of proton transfer as established. The net release of NH₃ is correct, but it does not establish that concerted event. **Correction:** A consistent textbook arrow-pushing sequence is: “The tetrahedral oxyanion reforms C=O and the C–N bond breaks, formally giving RCO₂H and NH₂⁻” (`tetrahedral-collapse`); “proton transfer gives RCO₂⁻ and NH₃” (`proton-transfer`). This bookkeeping does not require a long-lived, free NH₂⁻ ion in water; solvent can mediate proton transfer during breakdown of the intermediate. **Confidence: high.**

3. `steps[6]` — “Aqueous acid protonates the carboxylate to give benzoic acid” is specific to benzonitrile, whereas the mechanism starts with generic R–C≡N. **Correction:** “In the workup, aqueous acid protonates RCO₂⁻ to give RCO₂H (benzoic acid in `examples[0]`).” The primitive is correct. **Confidence: high.**

4. `related[3].relation` — The stated reason for linking the Sandmeyer reaction is that “CuCN makes aryl nitriles.” That is a precursor relationship, not the contrast described by the other links. **Correction:** `previous-step`: “Sandmeyer cyanation of an arenediazonium salt supplies an aryl nitrile for hydrolysis.” **Confidence: high.**

## Suggestions

1. `steps[0–3]` — These steps and their tags are suitable for the **basic** pathway. Make the charge and proton shuttle explicit: “OH⁻ addition gives R–C(OH)=N⁻. Protonation at N by water gives R–C(OH)=NH. Base removes the O–H proton; the resulting anion has the resonance contributor R–C(=O)–NH⁻. Protonation at N gives R–C(=O)–NH₂.” The resonance contributors are not successive intermediates. OH⁻ addition to the amide then gives R–C(OH)(O⁻)–NH₂. **Confidence: high.**

2. `steps` / `examples[1]` — Acidic hydrolysis is a valid example, but it does not follow the listed hydroxide mechanism. **Addition:** “Protonate nitrile N (`proton-transfer`), then add water at nitrile C (`nucleophilic-addition`). Deprotonation and acid-catalyzed tautomerization give the amide. Protonate the amide carbonyl O, add water, and transfer protons to give a tetrahedral intermediate bearing –NH₃⁺. Collapse expels NH₃, and deprotonation gives the acid.” The protonation steps use `proton-transfer`, water addition uses `nucleophilic-addition`, and C–N cleavage with C=O reformation uses `tetrahedral-collapse`. The nitrogen coproduct is present as NH₄⁺ in the acidic solution. **Confidence: high.**

3. `examples[0].reagents` / `examples[1].reagents` — Both substrate–product pairs, solvent choices, and reflux conditions are appropriate. **Addition:** “Use at least one net equivalent of OH⁻ per nitrile for complete basic hydrolysis to carboxylate; after heating, acidify sufficiently to obtain the free acid. For acidic hydrolysis, use sufficient aqueous acid to maintain acidic conditions as ammonium forms.” The acidic example starts with phenylacetonitrile, **not** a mixture still containing NaCN: acidifying residual cyanide can release HCN. **Confidence: high.**

4. `outcome` / `summary` — The carbon mapping and the absence of a stereochemical choice at nitrile carbon are correct. **Addition:** “Ph–C≡N gives Ph–CO₂H; Ph–CH₂–C≡N gives Ph–CH₂–CO₂H. The extra carbon relative to benzyl chloride was introduced by C-attack of cyanide in the preceding SN2, not during hydrolysis.” Both examples have achiral substrates and products; no R/S, E/Z, racemic, or meso designation applies. The SN2 homologation requires an SN2-suitable substrate, not an arbitrary alkyl halide. **Confidence: high.**

5. `competes_with` / `evidence` — Isolation of a primary amide by partial nitrile hydrolysis is an established preparative result. It is interception of an on-path intermediate, not a competing reaction. **Qualification:** “For suitable nitriles and conditions, partial hydrolysis affords an isolable primary amide. Early stopping alone does not guarantee useful amide accumulation: the amide is itself being hydrolyzed.” **Confidence: high.**

6. `fails_when` — The warning about reflux is useful but depends on the route chosen. **Qualification:** “A functional group incompatible with the chosen acidic or basic conditions may react before hydrolysis is complete. Sensitivity to acid alone does not rule out basic hydrolysis, or vice versa; also consider the acid workup if the free acid is required.” **Confidence: high.**

7. `related[0–2]` / `related[4]` — `uses` is correct for amide hydrolysis, and `contrast` fits nitrile reduction, Grignard addition to a nitrile, and Grignard carboxylation. **Clarify the notes:** “Full hydride reduction gives a primary amine. Grignard addition to a nitrile gives an imine salt; the ketone appears only on hydrolytic workup. Grignard carboxylation is *another* one-carbon route to a carboxylic acid, with CO₂ supplying the carboxyl carbon.” **Confidence: high.**

## Claims I couldn't verify

None.
