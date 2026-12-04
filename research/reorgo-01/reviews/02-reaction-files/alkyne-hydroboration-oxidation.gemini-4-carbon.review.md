# Gemini (gemini-4-carbon): review of alkyne-hydroboration-oxidation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/alkyne-hydroboration-oxidation.yaml`](../../reactions/v1/alkyne-hydroboration-oxidation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 25 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`steps[3]` and `steps[4]`** (`text`, `via`, and `primitives`)
   - **What it says:**
     - `steps[3]`: `primitives: [ligand-exchange]`, `text: Hydroxide cleaves the B–O bond, releasing the enolate or enol.`, `via: {kind: intermediate, name: enol}`
     - `steps[4]`: `primitives: [proton-transfer]`, `text: The enol (or enolate) is protonated on carbon by water, giving the aldehyde.`
   - **What is wrong:** A neutral **enol** (`steps[3].via`) cannot become a neutral aldehyde in a single `proton-transfer` step (`steps[4]`). Protonating a neutral enol ($\text{RCH=CHOH}$) on carbon with $\text{H}_2\text{O}$ violates atom and charge balance unless it forms the protonated carbonyl ($\text{RCH}_2\text{CH=O}^+\text{H} + \text{HO}^-$), which is impossible to generate with water in aqueous $\text{NaOH}$ ($\text{p}K_\text{a}$ of $\text{RCH}_2\text{CH=O}^+\text{H} \approx -7$) and still lacks an O-deprotonation step; `vocabulary.yaml` explicitly notes that neutral keto–enol tautomerization requires **two** `proton-transfer` steps. In basic $\text{H}_2\text{O}_2/\text{NaOH}$, cleavage of the neutral alkenylborinate ester ($\text{R}^1\text{CH=C(R}^2\text{)–O–BR}'_2$) by $\text{HO}^-$ directly expels the **enolate** ($\text{R}^1\text{CH=C(R}^2\text{)–O}^- + \text{HO–BR}'_2$, net charge $-1$ on both sides; $\text{p}K_\text{a}$ of a simple enol $\text{O–H}$ is $\sim 10.5\text{–}11$), and water then protonates the **enolate** on carbon in a single charge-balanced `proton-transfer` step (the C-protonation half of base-catalyzed keto–enol tautomerization).
   - **Corrected text:**
     - `steps[3]`: `primitives: [ligand-exchange]`, `text: Hydroxide cleaves the B–O bond, releasing the enolate (the conjugate base of the enol in basic solution).`, `via: {kind: intermediate, name: enolate}`
     - `steps[4]`: `primitives: [proton-transfer]`, `text: Water protonates the enolate on carbon, giving the aldehyde (from a terminal alkyne) or ketone (from an internal alkyne).`
   - **Confidence:** high

2. **`steps[0]`** (`text` and `via.name`) **and `steps[4].text`**
   - **What it says:**
     - `steps[0].text`: `"The B–H bond adds across one π bond in a four-center step, boron to the terminal carbon and H to the other, from the same face. The bulky groups on boron stop a second addition."`
     - `steps[0].via`: `{kind: intermediate, name: (E)-alkenylborane}`
     - `steps[4].text`: `"...giving the aldehyde."`
   - **What is wrong:** Although the entry covers alkynes in general and `examples[1]` is an internal alkyne (`hex-3-yne` $\to$ `hexan-3-one`), `steps` is written exclusively for a terminal alkyne, and `via.name: (E)-alkenylborane` is **stereochemically wrong** for dialkyl internal alkynes such as `examples[1]`. By CIP priority rules, *syn* $\text{B–H}$ addition to `hex-1-yne` gives an **$(E)$-alkenylborane** because $-\text{BR}'_2$ ($Z = 5$) outranks $-\text{H}$ ($Z = 1$) at C1 while $-\text{Bu}$ ($Z = 6$) outranks $-\text{H}$ ($Z = 1$) at C2; on `hex-3-yne`, however, $-\text{Et}$ ($Z = 6$) outranks $-\text{BR}'_2$ ($Z = 5$) at C3 and $-\text{Et}$ ($Z = 6$) outranks $-\text{H}$ ($Z = 1$) at C4, so *syn* addition puts the two ethyl groups *cis* and gives the **$(Z)$-alkenylborane** (`(Z)-3-(disiamylboryl)hex-3-ene`), which oxidizes to a ketone rather than an aldehyde.
   - **Corrected text:**
     - `steps[0].text`: `"The B–H bond adds across one π bond from the same face in a four-center step, placing boron on the less substituted (or less hindered) carbon and H on the other. The bulky groups on boron stop a second addition."`
     - `steps[0].via`: `{kind: intermediate, name: syn-alkenylborane ((E) from a terminal alkyne)}`
     - `steps[4].text`: `"Water protonates the enolate on carbon, giving the aldehyde (from a terminal alkyne) or ketone (from an internal alkyne)."`
   - **Confidence:** high

3. **`fails_when[0]`**
   - **What it says:** `The molecule has groups that borane reduces, such as a carboxylic acid or an aldehyde.`
   - **What is wrong:** This conflates $\text{BH}_3\cdot\text{THF}$ with the bulky dialkylboranes ($\text{Sia}_2\text{BH}$, $\text{Cy}_2\text{BH}$) used in alkyne hydroboration. Unlike $\text{BH}_3\cdot\text{THF}$, $\text{Sia}_2\text{BH}$ has only one $\text{B–H}$ bond and does **not** reduce carboxylic acids; instead, carboxylic acids (along with alcohols, phenols, and other protic $-\text{OH}$/$-\text{NH}$ groups) destroy 1 equiv of dialkylborane per acidic proton by rapid protonolysis ($\text{H}_2$ evolution). Meanwhile, dialkylboranes *do* reduce aldehydes and unhindered ketones.
   - **Corrected text:** `The substrate has unprotected aldehydes or unhindered ketones (which dialkylboranes reduce) or protic groups such as alcohols or carboxylic acids (which quench the B–H bond by evolving H₂).`
   - **Confidence:** high

4. **`examples[0].notes`**
   - **What it says:** `Dicyclohexylborane works too. With BH₃ or 9-BBN, a terminal alkyne can add two boranes unless it is in excess.`
   - **What is wrong:** Two issues: (a) With 9-BBN (one $\text{B–H}$ bond), using excess terminal alkyne suppresses dihydroboration, whereas with $\text{BH}_3\cdot\text{THF}$ (three $\text{B–H}$ bonds), terminal alkynes still undergo predominant dihydroboration to 1,1-diboryl species even at a 3:1 alkyne:$\text{BH}_3$ stoichiometric ratio (unlike internal alkynes, which form trialkenylboranes cleanly). (b) The pronoun `"it"` in `"unless it is in excess"` is ambiguous between `"a terminal alkyne"` and `"borane"` (excess borane makes dihydroboration worse, not better).
   - **Corrected text:** `Dicyclohexylborane (Cy₂BH) works too. BH₃ adds twice to terminal alkynes (dihydroboration), and even 9-BBN can add twice unless the terminal alkyne is in excess.`
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction with **minor strain**:
- **Single `via` per step (`steps[*].via`):** Step 1 (`concerted-addition`) passes through a stereochemistry-defining cyclic transition state (`four-center B–H/C≡C transition state`) *and* produces a key isolable intermediate (`alkenylborane`). Because `steps[*]` allows only one `via` object, `hydroboration-oxidation` chose `kind: transition-state` while `alkyne-hydroboration-oxidation` chose `kind: intermediate`, forcing the four-center transition state into `steps[0].text` and creating an inconsistency between paired `variant` entries.
- **Linear `steps` across two-stage (`then`) conditions and reagent pre-equilibria:** There is no structural separator between stage 1 (hydroboration in $\text{THF}$) and stage 2 (oxidative workup with $\text{H}_2\text{O}_2/\text{NaOH}$), so $\text{HOO}^-$ (formed in situ from $\text{H}_2\text{O}_2 + \text{HO}^-$) enters `steps[1]` without an explicit formation step, and oxidation of the spectator alkyl groups on boron must be tacitly omitted.
- **Primitives and `outcome`:** `concerted-addition`, `nucleophilic-addition`, `ligand-exchange`, and `proton-transfer` fit cleanly; `1-2-shift` ("to an adjacent electron-poor atom (C, N or O)") stretches slightly for concerted B-to-O migration into $\sigma^*_{\text{O–O}}$ with $\text{HO}^-$ departure (where oxygen is never cationic), though this matches `hydroboration-oxidation`. Because `outcome` lacks a `chemoselectivity` field, the critical monoaddition control (`Sia₂BH`/`Cy₂BH` vs `BH₃`) and alkene competition have to be dispersed across `summary`, `examples[0].notes`, `competes_with`, and `fails_when`.

## Suggestions

1. **`outcome.regiochemistry`**
   - **Current state:** `Anti-Markovnikov. Boron, and then oxygen, goes to the less substituted carbon, so a terminal alkyne gives an aldehyde.` (Does not state the outcome for unsymmetrical vs symmetrical internal alkynes, unlike the contrasting `alkyne-hydration` entry.)
   - **Suggested change:** Append: `A symmetrical internal alkyne gives a single ketone; an unsymmetrical internal alkyne gives a mixture of two ketones unless steric bulk strongly differentiates the two carbons (boron prefers the less hindered carbon).`
   - **Confidence:** high

2. **`summary` and `outcome.stereochemistry`**
   - **Current state:** `summary` says `"Oxidation replaces boron by OH, giving an enol, which tautomerizes"`, and `outcome.stereochemistry` ends with `"so the product has none"` (which reads literally as if a substrate bearing an existing stereocenter elsewhere would lose all stereochemistry).
   - **Suggested change:** In `summary`, clarify `"giving an enol (or enolate in base), which tautomerizes to the carbonyl compound"` so it aligns with the basic mechanism in `steps[3]`–`steps[4]` while preserving the S1-W11 connection to `keto-enol-tautomerization`. In `outcome.stereochemistry`, replace `"so the product has none"` with `"so no alkene geometry or new stereocenter remains at the former alkyne carbons."`
   - **Confidence:** high

3. **`competes_with`**
   - **Current state:** Lists only second hydroboration of the alkenylborane when the borane is not bulky.
   - **Suggested change:** Add two synthetically important competing processes: (a) `Hydroboration of a C=C bond if an unhindered alkene is also present in the substrate.` and (b) `Base-promoted aldol condensation (or over-oxidation) of the product aldehyde if the H₂O₂/NaOH oxidation of a terminal alkyne is too warm or strongly basic (oxidation of terminal alkynes is often kept cold or buffered near pH 7–8).`
   - **Confidence:** high

4. **`evidence`**
   - **Current state:** Relies on $\text{AcOH}$ protonolysis giving the $(Z)$-alkene (which implicitly assumes retention during C–B protonolysis) and terminal alkynes giving aldehydes.
   - **Suggested change:** Mention direct spectroscopic observation of the intermediate `(E)-1-alkenylborane` from a terminal alkyne by ¹H NMR (large *trans* vinylic coupling, $^{3}J_{\text{HH}} \approx 18\text{ Hz}$), which proves *syn* $\text{B–H}$ addition independently of a second reaction, and/or note that $\text{AcOH}$ protonolysis proceeds with retention of configuration.
   - **Confidence:** high

5. **`safety`**
   - **Current state:** `Boranes are flammable and give H₂ with water.` (Covers only stage 1.)
   - **Suggested change:** Add a note on stage 2: `Oxidation of organoboranes with H₂O₂ and aqueous NaOH is strongly exothermic; H₂O₂ is corrosive and should be added slowly with cooling to prevent runaway heating and THF boiling.`
   - **Confidence:** high

## Claims I couldn't verify

None.
