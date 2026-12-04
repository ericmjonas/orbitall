# Gemini (gemini-4-carbon): review of benzyne-substitution

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/benzyne-substitution.yaml`](../../reactions/v1/benzyne-substitution.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 33 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`outcome.regiochemistry` and `examples[0].shows`**
   - **What it says:**
     - `outcome.regiochemistry`: `"The nucleophile adds to either end of the benzyne. With a substituent on the ring this gives a mixture (cine substitution), unless an inductive effect favors one end. The nucleophile adds so that the aryl anion forms closer to an electron-withdrawing group such as OMe."`
     - `examples[0].shows`: `"cine substitution gives a mixture of positions"`
   - **What is wrong:** *Cine* substitution (IUPAC Gold Book; Clayden 2nd ed., Ch. 22) does not mean forming a mixture of regioisomers; it specifically means aromatic substitution in which the entering group occupies a position **adjacent (*ortho*)** to the carbon vacated by the leaving group, in contrast to *ipso* (direct) substitution at the carbon that bore the leaving group. In `examples[0]` (`4-chlorotoluene`), `4-methylaniline` is the *ipso* product and `3-methylaniline` is the *cine* product — a mixture arises because *ipso* and *cine* addition compete across `4-methylbenzyne`. Conversely, in `examples[1]` (`2-bromoanisole → 3-methoxyaniline`), where the inductive effect favors one end, the reaction gives **exclusively *cine* substitution**, yet `outcome.regiochemistry` ("gives a mixture (cine substitution), unless an inductive effect favors one end") misleads students into thinking *cine* means "mixture" and that `examples[1]` is an exception to *cine* substitution. In addition, an inductively withdrawing group such as `OMe` strongly directs addition when it sits **adjacent** to the benzyne triple bond (as in 3-methoxybenzyne from 2- or 3-bromoanisole; 4-bromoanisole via 4-methoxybenzyne still gives roughly a 1:1 mixture of 3- and 4-methoxyaniline).
   - **Corrected text:**
     - `outcome.regiochemistry`: `"The nucleophile can add to either end of the benzyne, giving substitution at the carbon that held the leaving group (ipso substitution) or at the adjacent carbon (cine substitution). With a weakly biasing or distant substituent this gives a mixture of ipso and cine products, whereas an inductively electron-withdrawing group such as OMe adjacent to the triple bond directs addition so that the intermediate aryl anion forms closer to it."`
     - `examples[0].shows`: `"competing ipso and cine substitution gives a mixture of regioisomers"`
   - **Confidence:** `high`

2. **`competes_with[0]`**
   - **What it says:** `"Mixtures of position isomers whenever the benzyne is unsymmetrical."`
   - **What is wrong:** First, `"whenever the benzyne is unsymmetrical"` is factually false and directly contradicted by `examples[1]`: `2-bromoanisole` reacts through an **unsymmetrical** benzyne (`3-methoxybenzyne`) yet gives a single major regioisomer (`3-methoxyaniline`), not a mixture. Mixtures form when an unsymmetrical benzyne lacks a strong inductive or steric bias between its two aryne carbons (e.g., `4-methylbenzyne` or `4-methoxybenzyne`). Second, internal regioselectivity of benzyne addition belongs in `outcome.regiochemistry`, whereas `competes_with` should describe genuinely competing reaction pathways.
   - **Corrected text:**
     - `"SNAr substitution (ipso only, without benzyne) when the ring carries a strong ortho or para electron-withdrawing group such as NO₂ or CN."`
     - `"Nucleophilic addition of the product anilide ion (ArNH⁻) to benzyne to form diarylamines if excess NaNH₂ is not used."`
     - `"Deprotonation of acidic groups or nucleophilic attack on electrophilic functional groups (carbonyls, nitriles) by NaNH₂."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` model this reaction with minor strain in three places:
- **`primitives` (`steps[1]` and `steps[2]`)**: `vocabulary.yaml` has no primitive for **carbanion $\beta$-elimination** (the leaving-group expulsion step of an $E1\text{cB}$ pathway, shared with `e1cb-dehydration`), since `concerted-elimination` specifies one-step E2 proton removal and `tetrahedral-collapse` specifies an $sp^3$ tetrahedral intermediate. `steps[1]` therefore uses `heterolysis`, whose gloss ("such as a leaving group departing to give a cation") fits awkwardly on anionic $\pi$-bond-forming $\text{Cl}^-$ expulsion. Similarly, `nucleophilic-addition` in `steps[2]` is the right tag, but its gloss enumerates polarized heteroatom $\pi$ acceptors (`C=O, C=N, C≡N, C=C–C=O`) and omits strained C–C multiple bonds such as arynes.
- **Single linear `steps` across halides**: Committing `steps` to discrete two-step $E1\text{cB}$ elimination (`proton-transfer` then `heterolysis`) accurately models aryl chlorides (`examples[0]`, reversible carbanion formation), while aryl bromides and iodides (`examples[1]`) undergo irreversible carbanion formation ($k_2 \gg k_{-1}$) or borderline concerted syn-elimination; for undergraduate instruction, one stepwise sequence is a clean pedagogical choice.
- **`area` vs `weeks` and `relations`**: Filing `benzyne-substitution` under `area: aromatic-substitution` with `weeks.taught: S2-W13` works well in the absence of a `reactive-intermediates` area, though `areas.aromatic-substitution.weeks` in `vocabulary.yaml` lists only `[S1-W14]`. In `related[2]`, `relation: contrast` to `diels-alder` must stand in for "alternative trapping pathway of a shared intermediate" because `relations` has no intermediate-trapping link type.

## Suggestions

1. **`examples[0].reagents` and `examples[1].reagents` (excess base and protonative workup)**
   - **Current state:** `reagents: [NaNH₂]` with no separate quench step.
   - **Suggested change:** Use `reagents: [NaNH₂ (excess), then NH₄Cl]` or `[NaNH₂ (excess), then H₂O]` (as in McMurry 9th ed., Ch. 16.8). Because anilines ($\text{p}K_\text{a} \approx 31$ in DMSO, $\sim 28$ in $\text{NH}_3$) are far more acidic than $\text{NH}_3$ ($\text{p}K_\text{a} \approx 38$), neutral aniline formed in situ is deprotonated by $\text{NH}_2^-$ to the anilide ion ($\text{ArNH}^-$); synthetic runs therefore require $\ge 2$ equiv of $\text{NaNH}_2$ (to prevent stalling at 50% conversion and diarylamine formation from $\text{ArNH}^-$ attacking benzyne) followed by an $\text{NH}_4\text{Cl}$ or aqueous quench to protonate $\text{ArNH}^-$ and safely destroy unreacted $\text{NaNH}_2$.
   - **Confidence:** `high`

2. **`fails_when` (aryl fluorides and base-incompatible functional groups)**
   - **Current state:** Only `"There is no hydrogen ortho to the halogen. No benzyne can form, and the halide doesn't react."`
   - **Suggested change:** Specify `"An unactivated ring has no hydrogen ortho to the halogen..."` and add two important MIT 5.12/5.13 failure cases:
     - `"Aryl fluorides with NaNH₂ in liquid NH₃: ortho deprotonation is reversible, and F⁻ is too poor a leaving group to depart before NH₃ reprotonates the anion (reactivity order Br > I > Cl ≫ F, the opposite of SNAr; aryl fluorides require stronger non-protic bases such as RLi)."`
     - `"Substrates with unprotected acidic protons (OH, NH, CO₂H, terminal alkynes, enolizable carbonyls) or electrophilic carbonyl/nitrile groups that react with NaNH₂."`
   - **Confidence:** `high`

3. **`steps[1].text` and `steps[2].via` (halide generality and explicit regioselectivity-determining intermediate)**
   - **Current state:** `steps[1].text` says `"Chloride leaves, giving benzyne..."` (while `summary` and `steps[0]` refer generally to a halogen and `examples[1]` uses a bromide), and `steps[2]` omits `via` even though `steps[0]` names its aryl-anion intermediate and `outcome.regiochemistry` / `examples[1].notes` explain regioselectivity via the stability of the `steps[2]` anion.
   - **Suggested change:** Generalize `steps[1].text` to `"The halide ion leaves, giving benzyne..."` and add `via: {kind: intermediate, name: ortho-aminoaryl anion}` to `steps[2]`.
   - **Confidence:** `high`

4. **`evidence[1]` (qualify for unactivated aryl halides)**
   - **Current state:** `"Aryl halides with substituents on both ortho positions don't react with NaNH₂."`
   - **Suggested change:** Clarify to `"Unactivated aryl halides with substituents on both ortho positions (such as 2-bromo-1,3-dimethylbenzene) don't react with NaNH₂ in liquid NH₃."` (An activated ortho,ortho-disubstituted halide such as 1-chloro-2,6-dinitrobenzene still reacts rapidly by $\text{S}_\text{N}\text{Ar}$.)
   - **Confidence:** `high`

5. **`related` (synthetic contrast to ipso diazonium substitution and E1cB)**
   - **Current state:** Links `snar`, `e2`, and `diels-alder`.
   - **Suggested change:** Add `sandmeyer-reaction` or `diazonium-to-phenol` (`relation: contrast`, `note: regiospecific ipso replacement on unactivated rings via an aryl diazonium salt, avoiding benzyne regioisomer mixtures`) and/or `e1cb-dehydration` (`relation: contrast`, `note: stepwise carbanion elimination (E1cB) to form a π bond`).
   - **Confidence:** `medium`

## Claims I couldn't verify

None.
