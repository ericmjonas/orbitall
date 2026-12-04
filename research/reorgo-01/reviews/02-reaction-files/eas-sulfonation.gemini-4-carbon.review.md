# Gemini (gemini-4-carbon): review of eas-sulfonation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/eas-sulfonation.yaml`](../../reactions/v1/eas-sulfonation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 5 min 31 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[0].text` (and consistency with `steps[2].text`)**
   - **What it says:** `"The ring attacks the sulfur of SO₃ (or HSO₃⁺), giving an arenium ion that carries an SO₃⁻ group."` followed in `steps[2].text` by `"The sulfonate is protonated in the strong acid, giving the sulfonic acid."`
   - **What is wrong:** Including `(or HSO₃⁺)` inside this step violates proton and charge conservation and contradicts `steps[2]`. Attack of a neutral arene ($\text{ArH}$, charge $0$) on $\text{HSO}_3^+$ (charge $+1$) gives a cationic arenium ion ($[\text{Ar(H)SO}_3\text{H}]^+$, net charge $+1$) carrying an $-\text{SO}_3\text{H}$ group, **not** an $-\text{SO}_3^-$ group; moreover, the $\text{HSO}_3^+$ pathway would require an initial `proton-transfer` step ($\text{SO}_3 + \text{H}_2\text{SO}_4 \rightleftharpoons \text{HSO}_3^+ + \text{HSO}_4^-$) before `steps[0]` and would leave no unprotonated sulfonate for `steps[2]`. Only attack on neutral $\text{SO}_3$ forms the net-neutral zwitterionic arenium intermediate ($\text{Ar(H)}^+{-}\text{SO}_3^-$) that matches the three-step `[electrophilic-addition]` $\rightarrow$ `[proton-transfer]` $\rightarrow$ `[proton-transfer]` sequence.
   - **Corrected text:** Keep the mention of $\text{HSO}_3^+$ in `summary`, and change `steps[0].text` to: `"The ring attacks the sulfur of SO₃, giving a zwitterionic arenium intermediate that carries a positive charge on the ring and an SO₃⁻ group."` (Optionally tighten `steps[1].text` to `"HSO₄⁻ removes the proton from the sp³ carbon, restoring aromaticity and giving the arylsulfonate ion."` and `steps[2].text` to `"H₂SO₄ protonates the sulfonate oxygen, giving the sulfonic acid."` so all species and charges balance explicitly.)
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit most of this reaction well (`area: aromatic-substitution`, `weeks.taught: S1-W14`, `electrophilic-addition` + `proton-transfer` primitives, and `via.kind: intermediate` for the σ-complex), with **minor strain** in three places:

1. **Single linear `steps` array vs. condition-dependent protonation order and step reversibility:** Forward sulfonation comprises one `electrophilic-addition` and two `proton-transfer` events whose order depends on medium acidity ($O$-protonation of $\text{SO}_3$ to $\text{HSO}_3^+$ before C–S bond formation, $O$-protonation of the zwitterionic σ-complex $\text{Ar(H)}^+{-}\text{SO}_3^-$ before C–H loss, or $O$-protonation of $\text{ArSO}_3^-$ after C–H loss). Because `steps` enforces a single linear sequence without branching or per-step reversibility flags, trying to mention $\text{HSO}_3^+$ parenthetically inside `steps[0]` directly produced the charge/proton mismatch above, and the crucial reversibility of `steps[0]` ($k_{-1} \sim k_2[\text{B}]$, which explains `evidence[1]`) cannot be encoded structurally on the step.
2. **Bundling the reverse reaction into `examples[1]` without a separate `reverse` entry:** Unlike `acetal-formation`/`acetal-hydrolysis` or `boc-protection`/`boc-deprotection`, the 149-reaction catalog has no `eas-desulfonation` entry for `relation: reverse`. As a result, `examples[1]` illustrates protodesulfonation in hot dilute aqueous acid even though `steps` only models forward sulfonation in neat/fuming $\text{H}_2\text{SO}_4$.
3. **`outcome` limited to `regiochemistry` and `stereochemistry`:** Sulfonation's defining outcome relative to other EAS reactions is thermodynamic reversibility (equilibration to the less hindered *para* isomer and clean removal in dilute aqueous acid), which must be split across `summary`, `outcome.regiochemistry`, `examples[1]`, and `competes_with`, while `examples[0]` (`benzene` $\rightarrow$ `benzenesulfonic acid`) cannot display the *para* regioselectivity noted in `outcome.regiochemistry`.

## Suggestions

1. **`examples[1].notes`**
   - **Current state:** `"Large excess of water drives the equilibrium back. This lets SO₃H block the para position while another group goes ortho, and then be removed."` placed on `substrate: benzenesulfonic acid` $\rightarrow$ `product: benzene`.
   - **Suggested change:** Explicitly state that *para*-blocking requires a ring **already bearing an *ortho*/*para*-directing substituent**: `"Large excess of water drives the equilibrium back. On a ring carrying an ortho/para-directing group (such as toluene or phenol), this lets SO₃H temporarily block the para position so another electrophile enters ortho to the activator, and then be removed."` (Alternatively, use `4-methylbenzenesulfonic acid (p-toluenesulfonic acid)` $\rightarrow$ `toluene` for `examples[1]`, which connects directly to `outcome.regiochemistry` and desulfonates under milder conditions than unsubstituted benzenesulfonic acid.) Pairing the current note with unsubstituted `benzenesulfonic acid` invites the classic undergraduate synthesis error of forgetting that $-\text{SO}_3\text{H}$ on benzene directs *meta*, not *ortho*.
   - **Confidence:** `high`

2. **`related`**
   - **Current state:** Links only to `eas-nitration` (`variant`) and `eas-bromination` (`variant`), with neither target linking back (leaving `eas-sulfonation` with zero incoming links across the catalog).
   - **Suggested change:**
     - Add `{id: eas-ortho-para-activator, relation: variant, note: "Sulfonation of ortho/para-activated rings favors the less hindered para position, enabling temporary para-blocking."}` and `{id: eas-meta-director, relation: next-step, note: "Once installed, the electron-withdrawing SO₃H group directs subsequent electrophilic substitutions meta to itself."}` (and optionally `friedel-crafts-alkylation` / `friedel-crafts-acylation` as fellow core S1-W14 EAS `variant`s).
     - Add reciprocal `{id: eas-sulfonation, relation: variant}` links in `eas-nitration.yaml` and `eas-bromination.yaml`.
   - **Confidence:** `high`

3. **`outcome.regiochemistry`**
   - **Current state:** `"Not applicable for benzene. Toluene gives mainly the para product."`
   - **Suggested change:** Briefly state the physical reason for *para* preference and point to the directing-effect entries (matching `eas-nitration` and `eas-bromination`): `"Not applicable for benzene, whose six positions are equivalent. For substituted rings, see the directing-effect reactions; the bulky SO₃H group and reversible equilibration on heating strongly favor the less sterically crowded para product (as with toluene)."`
   - **Confidence:** `high`

4. **`competes_with` and `fails_when`**
   - **Current state:** `competes_with` mentions only reverse desulfonation in hot water, and `fails_when` mentions only loss of $-\text{SO}_3\text{H}$ during subsequent heating in aqueous acid.
   - **Suggested change:**
     - Add to `competes_with`: `"Formation of diaryl sulfones (Ar₂SO₂) or polysulfonation when excess SO₃ or high temperature is used."`
     - Add to `fails_when`: `"Strongly deactivated rings (such as dinitrobenzenes) fail to react under normal conditions; acid-sensitive heterocycles or functional groups (such as furan, pyrrole, or acid-labile protecting groups) decompose in fuming H₂SO₄ and require milder SO₃·amine complexes; unprotected basic amines such as aniline are protonated to strongly deactivating, meta-directing ammonium ions."`
   - **Confidence:** `high`

5. **`safety`**
   - **Current state:** `"Fuming sulfuric acid is very corrosive and gives off SO₃ fumes."`
   - **Suggested change:** Add the violent quench exotherm with water: `"Fuming sulfuric acid (oleum) is extremely corrosive, releases choking SO₃ fumes (use a fume hood), and reacts violently and exothermically with water—quench cautiously onto ice, never by adding water to the acid."`
   - **Confidence:** `high`

6. **`weeks`**
   - **Current state:** `weeks: {taught: S1-W14, order: 3}` with no `revisited` entry.
   - **Suggested change:** Consider adding `revisited: [S2-W14]`, since temporary *para*-blocking via sulfonation/desulfonation is a hallmark retrosynthetic tactic in S2-W14 (*Synthesis and mechanism together*).
   - **Confidence:** `medium`

## Claims I couldn't verify

None.
