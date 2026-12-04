# Gemini (gemini-4-carbon): review of aldol-addition

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/aldol-addition.yaml`](../../reactions/v1/aldol-addition.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 56 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`evidence[1]`**
   - **What it says:** `"In D₂O with base, the α-H atoms of the starting aldehyde exchange, so the enolate forms under the conditions."`
   - **What is wrong:** For the reaction's primary example (`examples[0]`, acetaldehyde self-aldol in aqueous base), this states the opposite of the classic physical-organic isotope-exchange experiment (Bell, *J. Chem. Soc.* 1937; Bonhoeffer & Walters, *Z. Physik. Chem.* 1938). Because unhindered acetaldehyde is so reactive as an electrophile, trapping of the acetaldehyde enolate by a second acetaldehyde molecule ($k_2[\text{CH}_3\text{CHO}]$) outcompetes reprotonation by solvent ($k_{-1}[\text{D}_2\text{O}]$) at ordinary synthetic concentrations; consequently, the reaction is first-order in acetaldehyde ($\text{rate} = k[\text{CH}_3\text{CHO}][\text{OH}^-]$) and proceeds in $\text{D}_2\text{O}/\text{OD}^-$ **without** carbon-bound deuterium exchange in unreacted acetaldehyde or newly formed 3-hydroxybutanal. By contrast, **ketones** (such as acetone) and more hindered aldehydes have $k_{-1}[\text{D}_2\text{O}] \gg k_2[\text{C=O}]$, so they exhibit rapid prior $\alpha$-H/D exchange in $\text{D}_2\text{O}/\text{OD}^-$ and second-order kinetics in carbonyl ($\text{rate} = k[\text{C=O}]^2[\text{OH}^-]$).
   - **Specific correction:** Rewrite `evidence[1]` to capture both kinetic/exchange regimes accurately, e.g.: `"Kinetics and D₂O labeling together establish the discrete enolate intermediate: for ketones (such as acetone) and hindered aldehydes in D₂O/OD⁻, α-H/D exchange is much faster than addition and the rate is second-order in carbonyl (rate = k[C=O]²[OH⁻]), whereas for unhindered acetaldehyde at typical concentrations, trapping of the enolate by a second aldehyde outcompetes reprotonation, shifting the rate law to rate = k[CH₃CHO][OH⁻] with little prior α-deuteration."`
   - **Confidence:** high

2. **`related[0]`**
   - **What it says:** `id: keto-enol-tautomerization`, `relation: uses` (no `note`).
   - **What is wrong:** In `vocabulary.yaml`, `uses` means `"The linked reaction is a step of this one."` Keto–enol tautomerization ($\text{C=O} \rightleftharpoons \text{enol}$ via two proton transfers) is **not** a step of the hydroxide-catalyzed aldol addition shown in `steps[0..2]`: base-catalyzed aldol uses a single proton transfer to form the **enolate** and traps it directly with $\text{C=O}$ without ever O-protonating to the neutral enol. (Indeed, `keto-enol-tautomerization.yaml` lists base-catalyzed aldol under `competes_with` and omits `aldol-addition` from its `step-of` links.) Labeling `keto-enol-tautomerization` as `uses` reinforces the common student error of drawing neutral enols as intermediates under $\text{NaOH}$ catalysis.
   - **Specific correction:** Change `related[0]` to `relation: contrast` with `note: under base, a second C=O traps the enolate intermediate before it O-protonates to the neutral enol` (and optionally add `id: proton-transfer-equilibrium`, `relation: uses`, `note: reversible α-deprotonation forms the enolate`).
   - **Confidence:** high

3. **`outcome.stereochemistry` and `examples[0].shows`**
   - **What it says:** `outcome.stereochemistry`: `"Each new stereocenter forms as a racemate. When two form, both diastereomers (syn and anti) are obtained, because hydroxide-catalyzed conditions give no control."` `examples[0].shows`: `"the basic reaction and a racemic stereocenter"`.
   - **What is wrong:**
     1. A **racemate** is an equimolar mixture of enantiomeric *molecules*, not a property of an individual stereocenter (`"a racemic stereocenter"` / `"Each new stereocenter forms as a racemate"` is a category error). Moreover, if a substrate already carries a stereocenter, a new stereocenter does not form in a 1:1 ratio, and when two new stereocenters form from an achiral aldehyde (`examples[1]`), they do not form four stereoisomers in an obligatory 1:1:1:1 ratio; rather, *each diastereomer* (`syn` and `anti`) is formed as a racemate (`(±)-syn` and `(±)-anti`).
     2. Saying hydroxide-catalyzed conditions `"give no control"` can mislead students into assuming `syn:anti` must be strictly 50:50 like a racemate; because `syn` and `anti` transition states (and equilibrated products) are diastereomeric, they differ in free energy, giving **poor / low diastereoselectivity** (an uncontrolled mixture of unequal or comparable amounts) rather than symmetry-enforced 1:1 formation.
   - **Specific correction:** Change `outcome.stereochemistry` to: `"Starting from achiral partners, chiral aldol products form as racemates. When one new stereocenter forms (at Cβ), a single racemate is obtained; when two form (at Cα and Cβ), both syn and anti diastereomers form (each as a racemate) with poor diastereoselectivity, because solvated enolates in protic media lack a tight cyclic transition state and react reversibly."` Change `examples[0].shows` to `"the basic reaction forming one new stereocenter as a racemate"`.
   - **Confidence:** high

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` handle the elementary arrow-pushing events of base-catalyzed aldol addition cleanly (`proton-transfer` → `nucleophilic-addition` → `proton-transfer`, with `via` intermediates `enolate` and `alkoxide (aldolate)`), but show **minor strain** in four places:

1. **No `chemoselectivity` field in `outcome`:** In carbonyl-plus-carbonyl reactions (crossed aldol, Claisen), *partner selection* — which carbonyl compound reacts as the $\alpha$-nucleophile and which reacts as the $\text{C=O}$ electrophile — is a primary exam concept alongside regioselectivity (which $\alpha$-carbon of an unsymmetrical ketone reacts) and stereoselectivity (`syn`/`anti`). Because `outcome` permits only `regiochemistry` and `stereochemistry`, partner chemoselectivity is split awkwardly between `outcome.regiochemistry` and `competes_with[2]`.
2. **Purely linear `steps` without reversibility metadata or acid/base branching:** Base-catalyzed aldol addition is a reversible catalytic cycle in $\text{HO}^-$ where $K_{\text{eq}} < 1$ in `steps[0]` and retro-aldol reverses `steps[1..2]`, yet `step` has no structured way to mark reversible equilibria or catalyst turnover outside free-text prose. Likewise, because `steps` is a single linear array, the acid-catalyzed aldol pathway (via neutral enol + protonated carbonyl) cannot be represented alongside the base-catalyzed pathway without either omitting it (as done here, reasonably, since acid catalysis usually continues to dehydration) or concatenating two mechanisms sequentially (as `keto-enol-tautomerization.yaml` had to do).
3. **`relations` lacks a "shares intermediate / builds on" relation:** The misuse of `uses` on `keto-enol-tautomerization` in `related[0]` stems directly from `vocabulary.yaml` having `uses`/`step-of` (strictly whole-reaction containment) and `contrast`, but no relation for a reaction that intercepts an intermediate introduced in a foundational reactivity entry.
4. **No structured catalytic vs stoichiometric indicator in `examples[*].reagents`:** Distinguishing *catalytic* base in `aldol-addition` (`[dilute NaOH]`) from *stoichiometric* base in `claisen-condensation` (`NaOEt`) and `directed-aldol-lda` (`LDA`) relies entirely on whether the author remembers to write `"catalytic"` inside the free-text reagent string.

## Suggestions

1. **`related` (missing outgoing links and one reciprocal asymmetry)**
   - **Current state:** Outgoing links omit `e1cb-dehydration` and `michael-addition` (and `mannich-reaction`), even though all three link incoming to `aldol-addition`; also, `aldol-addition` links to `boron-aldol-zimmerman-traxler` as `variant` while `boron-aldol-zimmerman-traxler` links back as `contrast`.
   - **Suggested change:** Add `{id: e1cb-dehydration, relation: next-step, note: warming dehydrates the β-hydroxy carbonyl compound to the conjugated enone}` (note that `e1cb-dehydration.yaml`'s `examples[0]` literally uses `(±)-3-hydroxybutanal`, the product of `aldol-addition.yaml`'s `examples[0]`, as its substrate) and `{id: michael-addition, relation: contrast, note: 1,4-conjugate addition of an enolate to an enone rather than 1,2-addition to C=O}` (plus optionally `{id: mannich-reaction, relation: contrast, note: addition of an enol or enolate to an iminium ion instead of C=O}`).
   - **Confidence:** high

2. **`examples[0].reagents` and `examples[1].reagents`**
   - **Current state:** Both say `[dilute NaOH]`, while catalytic stoichiometry is mentioned only in `summary`.
   - **Suggested change:** Write `[catalytic dilute NaOH]` in both examples so students immediately contrast catalytic hydroxide here with stoichiometric alkoxide in `claisen-condensation` and stoichiometric `LDA` in `directed-aldol-lda` (and optionally use `solvent: H₂O` in `examples[0]`, since acetaldehyde is completely water-miscible, while keeping `H₂O/EtOH` for propanal in `examples[1]`).
   - **Confidence:** high

3. **`fails_when[0]`**
   - **Current state:** `"The partners are simple ketones; the equilibrium then lies on the side of the starting ketone."`
   - **Suggested change:** Clarify that this applies to **intermolecular self-aldol** of ketones (or ketones as the electrophile) in homogeneous solution: `"Intermolecular addition between simple ketones; steric crowding and ketone C=O stabilization make the equilibrium favor the starting ketone (unless closed intramolecularly to a 5- or 6-membered ring, or pulled forward by dehydration)."` This prevents students from thinking ketones cannot serve as nucleophiles toward aldehydes or undergo intramolecular aldol reactions.
   - **Confidence:** high

4. **`steps[1].text` and `steps[2].text`**
   - **Current state:** `steps[0].text` explicitly specifies `"reversibly"`, whereas `steps[1].text` and `steps[2].text` do not, even though `summary` notes `"every step is reversible"` and retro-aldol cleavage (`competes_with[1]`, `evidence[0]`) is specifically the reverse of `steps[2]` and `steps[1]`.
   - **Suggested change:** Add `"reversibly"` to `steps[1].text` (e.g., `"The enolate's α carbon adds reversibly to the carbonyl carbon of a second aldehyde molecule, forming the C–C bond."`) and `steps[2].text` so all three elementary steps reflect microscopic reversibility.
   - **Confidence:** high

## Claims I couldn't verify

None.
