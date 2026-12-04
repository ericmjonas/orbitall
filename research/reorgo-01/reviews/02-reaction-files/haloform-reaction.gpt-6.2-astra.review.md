# ChatGPT (gpt-6.2-astra): review of haloform-reaction

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/haloform-reaction.yaml`](../../reactions/v1/haloform-reaction.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 42 s (2247 input and 1336 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** `major`

## Errors

1. `also_known_as` — “Iodoform test” is not a synonym for the whole haloform reaction. **Correction:** “The iodoform test is the qualitative test based on the iodine variant of the haloform reaction; a positive result is a yellow precipitate of CHI₃.” The chlorine example is a haloform reaction but not an iodoform test. **Confidence: high.**

2. `outcome.regiochemistry`, `examples[0].shows` — “Only the methyl group” and “only the methyl side reacts” confuse the site of productive cleavage with exclusive initial halogenation. Butan-2-one has α-hydrogens on **both** sides. A halogen already on the methyl side favors further deprotonation there; that argument does not select the site of the *first* deprotonation. **Correction:** “In the haloform pathway, the acyl methyl carbon becomes CX₃ and leaves as CHX₃; the original carbonyl carbon becomes the carboxylate carbon. Halogenation at another enolizable α-position can compete.” The stated propanoic acid and iodoform are the correct products of the illustrated pathway. **Confidence: high.**

3. `steps[1]`, `evidence` — “Each time faster than the last” presents a strict kinetic ordering as both a general rule and an experimental observation. The established trend is that base-promoted α-halogenation is difficult to stop after one substitution. Increased α-H acidity favors further enolate formation; it does not by itself establish a rate ordering for every successive reaction under every set of conditions. **Correction:** In the step, say “Deprotonation and halogen transfer repeat until the methyl group has become CX₃.” For evidence, use an observable result: “Butan-2-one gives a yellow CHI₃ precipitate with iodine and aqueous hydroxide.” Isolation of haloform is real; it does not measure the rates of the intermediate steps. **Confidence: high.**

4. `competes_with`, `fails_when` — Oxidation of CH₃CH(OH)R is an *entry into* the haloform pathway, not a reaction competing with it. The failure criterion is valid for simple ketones but is not a general criterion for a negative iodoform test. **Correction:** “A simple ketone lacking a –C(O)CH₃ unit does not undergo ordinary haloform cleavage. Secondary alcohols CH₃CH(OH)R give a positive iodoform test after oxidation to methyl ketones. Ethanal also gives the test, and ethanol gives it after oxidation to ethanal.” Move alcohol oxidation out of `competes_with`; halogenation at another α-position is a genuine possible competitor. **Confidence: high.**

5. `related[1]` — `uses: keto-enol-tautomerization` implies that conversion of the ketone into its neutral enol is a step of this reaction. The base-promoted pathway intercepts the **enolate** with a halogen electrophile instead of protonating its oxygen to give the enol. **Correction:** Use `contrast` if the linked reaction is keto–enol tautomerization as named, with the note “shared enolate under basic conditions, different fate.” **Confidence: high.**

## Suggestions

1. `examples[0].reagents`, `examples[1].reagents`, `steps[1]` — The reagent sets work, but sufficient halogenating agent and base matter. **Addition:** “Three halogen transfers are required per acyl methyl group. With elemental halogen, the net equation before workup is RCOCH₃ + 3 X₂ + 4 OH⁻ → RCOO⁻ + CHX₃ + 3 X⁻ (X = Cl, Br, I).” For the bleach example, describe the corresponding step as electrophilic chlorine transfer from aqueous hypochlorite chemistry, not as a requirement to generate Cl₂. The `electrophilic-addition` tag is the closest listed primitive for enolate π-electron donation; the net change at the α-carbon is substitution of H by X. **Confidence: high.**

2. `steps[3]`–`steps[5]`, `examples[*].product` — The collapse and proton-transfer tags are appropriate, and both named acids are correct **after workup**. **Addition:** “Collapse gives RCOOH and CX₃⁻ in the formal mechanism; proton transfer strongly favors RCOO⁻ and CHX₃. Acidification is an optional isolation step for RCOOH, not part of haloform formation and not needed to observe a positive iodoform test.” “Effectively irreversible under the reaction conditions” is the appropriate sense of `steps[4]`. Retain the warning against acidifying residual bleach. **Confidence: high.**

3. `outcome.stereochemistry` — Neither example needs an R/S or E/Z label, and the haloform carbon has three identical halogens. **Addition:** “No stereocenter is created by the net cleavage. For other substrates, a pre-existing stereocenter at an enolizable α-carbon on the retained side can epimerize under the basic conditions.” **Confidence: high.**

4. `related[0]` — `contrast` is appropriate for the stated comparison. **Addition:** “Acid-catalyzed halogenation proceeds through the enol; the first halogen disfavors further acid-catalyzed enolization. Under basic conditions, it instead increases the acidity of the remaining hydrogens on that carbon.” This distinguishes the two regimes without implying that acid-catalyzed halogenation must always stop after one substitution. **Confidence: high.**

## Claims I couldn't verify

I do not recognize the strict successive-rate ordering in `evidence` as a specific established experimental result. No substrate-specific kinetic observation or source is given for it.
