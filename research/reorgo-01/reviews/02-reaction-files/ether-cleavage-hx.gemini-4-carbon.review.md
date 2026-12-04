# Gemini (gemini-4-carbon): review of ether-cleavage-hx

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/ether-cleavage-hx.yaml`](../../reactions/v1/ether-cleavage-hx.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 16 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. **`outcome.regiochemistry`** — Self-contradictory substrate condition that excludes methyl and aryl alkyl ethers, plus a misleading statement about vinyl ethers.
   - **What it says:** `SN2 at the less hindered carbon (methyl before primary before secondary) when both are primary or secondary. SN1 at a tertiary, benzylic or allylic carbon. Never at an aryl or vinyl carbon.`
   - **What is wrong:**
     1. Saying `(methyl before primary before secondary) when both are primary or secondary` contradicts itself (methyl is neither primary nor secondary) and excludes both methyl dialkyl ethers and aryl alkyl ethers such as `examples[0]` (anisole, where one group is methyl and the other is aryl — neither is primary or secondary).
     2. Grouping `vinyl` with `aryl` in `regiochemistry` (`Never at an aryl or vinyl carbon.`) misleads students about which C–O bond breaks in vinyl alkyl ethers. While neither aryl nor vinyl $sp^2$ carbons undergo $\text{S}_\text{N}1$ or $\text{S}_\text{N}2$, vinyl ethers are **enol ethers**: in aqueous HX they protonate rapidly at the $\beta$-carbon of the $\text{C=C}$ bond to give an oxocarbenium ion ($\text{R}_2\text{CH–CH=O}^+\text{R}'$) that hydrolyzes *at the former vinyl carbon* to an aldehyde/ketone and $\text{R}'\text{OH}$ (retaining configuration at $\text{R}'$), rather than undergoing $\text{S}_\text{N}2$ at $\text{R}'$ like an aryl ether.
   - **Corrected text:**
     ```yaml
     regiochemistry: >
       When neither group forms a stabilized carbocation (methyl, primary,
       secondary, or aryl groups), SN2 occurs at the less hindered sp³ carbon
       (methyl before primary before secondary). When a tertiary, benzylic, or
       allylic group is present, that C–O bond breaks preferentially (by SN1 at
       tertiary and substituted benzylic/allylic carbons, or accelerated SN2/SN1
       at primary benzylic/allylic carbons). Aryl–O bonds never break; vinyl
       sp² carbons also never undergo SN1 or SN2, though vinyl ethers instead
       protonate on C=C as enol ethers and hydrolyze at the former vinyl carbon.
     ```
   - **Confidence:** `high`

2. **`steps[0].via`** — Intermediate name excludes aryl alkyl ethers (`examples[0]`).
   - **What it says:** `via: {kind: intermediate, name: dialkyloxonium ion}`
   - **What is wrong:** Protonating an aryl alkyl ether such as anisole (`examples[0]`) gives an alkylaryloxonium ion ($\text{PhO}^+(\text{H})\text{CH}_3$), not a `dialkyloxonium ion` ($\text{R}_2\text{OH}^+$). Compare `epoxide-opening-acidic`, which uses `protonated epoxide (oxonium ion)`.
   - **Corrected text:** `via: {kind: intermediate, name: protonated ether (oxonium ion)}`
   - **Confidence:** `high`

3. **`steps[3].primitives` and `steps[3].text`** — Assigns `backside-substitution` ($\text{S}_\text{N}2$) to all aliphatic alcohol products, including secondary, tertiary, and benzylic alcohols.
   - **What it says:**
     ```yaml
     - primitives: [proton-transfer, backside-substitution]
       text: >
         With excess HX and heat, an aliphatic alcohol product is protonated and
         converted to a second alkyl halide. A phenol is not.
     ```
   - **What is wrong:** `steps[3].text` applies unqualified to *"an aliphatic alcohol product"*, yet `primitives` lists only `[proton-transfer, backside-substitution]`. Whenever the aliphatic alcohol released by the first cleavage is **tertiary** (e.g., from di-*tert*-butyl ether or *tert*-butyl benzyl ether), **benzylic/allylic**, or **secondary** (e.g., $(R)$-butan-2-ol from methyl cleavage of $(R)$-2-methoxybutane), hot concentrated HX converts that alcohol to the second alkyl halide predominantly or exclusively via **$\text{S}_\text{N}1$** (`heterolysis` + `cation-capture`), never by `backside-substitution` at a tertiary carbon.
   - **Corrected text:** Either restrict `steps[3].text` to methyl/primary alcohols to match `backside-substitution` while noting $\text{S}_\text{N}1$ for more substituted alcohols:
     ```yaml
     - primitives: [proton-transfer, backside-substitution]
       text: >
         With excess HX and heat, a methyl or primary alcohol product is
         protonated and converted by SN2 to a second alkyl halide (secondary,
         tertiary, and benzylic alcohols react further by SN1). A phenol does not
         react.
     ```
     (See also `## Schema and vocabulary fit` regarding bundling two elementary steps into one `steps` item.)
   - **Confidence:** `high`

4. **`evidence[1]`** — Flawed acidity-versus-nucleophilicity comparison and false generalization to tertiary ($\text{S}_\text{N}1$) ethers.
   - **What it says:** `HI and HBr cleave ethers but HCl barely does, following the nucleophilicity of the halide rather than the acidity.`
   - **What is wrong:**
     1. Brønsted acidity increases in the **exact same order** as protic halide nucleophilicity ($\text{HI} > \text{HBr} > \text{HCl}$; $\text{p}K_\text{a} \approx -10, -9, -7$), so comparing $\text{HI}$, $\text{HBr}$, and $\text{HCl}$ alone does not separate nucleophilicity from acid strength unless paired with strong non-nucleophilic acids (such as $\text{HClO}_4$ or cold concentrated $\text{H}_2\text{SO}_4$, which protonate primary/methyl ethers without cleaving them, whereas $\text{KI}$ in $\text{H}_3\text{PO}_4$ cleaves them cleanly, and $\text{S}_\text{N}2$ cleavage rates depend on $[\text{X}^-]$).
     2. Concentrated $\text{HCl}$ (and even non-nucleophilic acids like $\text{TFA}$ or $\text{H}_2\text{SO}_4$) *does* cleave **tertiary** ethers (e.g., *tert*-butyl or trityl ethers) because rate-determining $\text{S}_\text{N}1/\text{E}1$ heterolysis does not require a strong nucleophile; the unreactivity of $\text{HCl}$ applies specifically to methyl, primary, and secondary ethers that cleave via $\text{S}_\text{N}2$.
   - **Corrected text:** `For methyl and primary ethers, HI cleaves faster than HBr while HCl and strong non-nucleophilic acids (HClO₄, cold H₂SO₄) barely cleave them at all (whereas KI in H₃PO₄ does), showing that a strong halide nucleophile (I⁻ > Br⁻ ≫ Cl⁻)—not protonation alone—is required in the rate-determining SN2 step.`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit `ether-cleavage-hx` with **minor strain** (`minor-strain`):
- **Linear `steps` array vs. mechanistic bifurcation and stoichiometry-dependent continuation:** After `steps[0]` (`proton-transfer`), acidic ether cleavage branches by substrate structure into *either* `steps[1]` ($\text{S}_\text{N}2$) *or* `steps[2]` ($\text{S}_\text{N}1$), followed optionally (only with excess HX, heat, and a non-phenolic product) by `steps[3]` (which itself branches into $\text{S}_\text{N}2$ vs. $\text{S}_\text{N}1$). Because `steps` is a flat sequential array with no branching or conditional-continuation construct, mutually exclusive pathways have to appear as consecutive steps disambiguated only by prose (`"For a methyl or primary group..."`, `"For a tertiary or benzylic group..."`, `"With excess HX and heat..."`).
- **Single-event `primitives` rule and single `via` per step:** `vocabulary.yaml` specifies that steps represent *"single events, not multistep pathways"*, and `reaction.schema.yaml` allows at most one `via` per step. To keep the flat `steps` array short alongside the $\text{S}_\text{N}2/\text{S}_\text{N}1$ branches, `steps[2]` packs `[heterolysis, cation-capture]` into one step (unlike `sn1.yaml`, which splits them) and `steps[3]` packs `[proton-transfer, backside-substitution]` into one step (dropping the `alkyloxonium ion` intermediate $\text{ROH}_2^+$). Unpacking both into strictly elementary steps would obey `vocabulary.yaml` but make the unbranched list 6–8 items long with multiple interleaved conditional paths.
- **No `chemoselectivity` field in `outcome`:** `outcome` permits only `regiochemistry` and `stereochemistry`, forcing key chemoselectivity facts (survival of aryl–O bonds to give phenols, survival vs. second displacement of alcohols depending on stoichiometry/temperature, and functional-group intolerance motivating $\text{BBr}_3$) to be split across `summary`, `outcome.regiochemistry`, `steps[3]`, `competes_with`, and `examples[0].notes`.
- **Clean vocabulary coverage elsewhere:** The primitive tags (`proton-transfer`, `backside-substitution`, `heterolysis`, `cation-capture`), `area: ethers-epoxides-sulfides`, `weeks.taught: S2-W4`, and `relations` (`contrast`, `uses`) fit cleanly.

## Suggestions

1. **`steps[0].text`, `steps[1].text`, `steps[2].text`**
   - **Current state:** `steps[0]–[2]` hardcode `HBr` and `bromide` (whereas the reaction covers `HBr or HI`, `examples[1]` uses `HI`, and `steps[3]` uses `HX`), `steps[1]` mentions only `methyl or primary` (omitting `secondary`, which `outcome.regiochemistry` includes), and `steps[2]` mentions only `tertiary or benzylic` (omitting `allylic`, which `outcome.regiochemistry` includes).
   - **Suggested change:** Use `HX (HBr or HI)` and `halide (Br⁻ or I⁻)` consistently across `steps[0]–[2]`; include `secondary` in `steps[1]` (or note borderline $\text{S}_\text{N}2/\text{S}_\text{N}1$ behavior at secondary carbons in hot concentrated HX) and `allylic` in `steps[2]`.
   - **Confidence:** `high`

2. **`examples[1]` (`reagents`, `temperature`)**
   - **Current state:** `reagents: [HI]`, `solvent: water`, `temperature` omitted, `product: 2-iodo-2-methylpropane and ethanol`.
   - **Suggested change:** Specify `reagents: [57% aqueous HI (1 equiv)]` (or `aqueous HI (1 equiv)`) and `temperature: 0 °C to rt`. Explicitly stating 1 equiv and mild temperature explains why ethanol survives in `examples[1]` instead of undergoing the second substitution to iodoethane described in `steps[3]` (which requires excess concentrated HI at reflux).
   - **Confidence:** `high`

3. **`examples` and `evidence` (stereochemistry)**
   - **Current state:** Both `examples[0]` and `examples[1]` use achiral substrates and products, and `evidence` contains no stereochemical support for `outcome.stereochemistry` (retention at the unattacked $\text{C–O}$ carbon, $\text{S}_\text{N}2$ inversion, and $\text{S}_\text{N}1$ racemization).
   - **Suggested change:** Add a chiral ether example such as `(R)-2-methoxybutane` with `48% aqueous HBr (1 equiv)` giving `bromomethane and (R)-butan-2-ol` ($\text{S}_\text{N}2$ at methyl; $(R)$ configuration is retained at C2 because the $\text{C2–O}$ bond stays intact and CIP priorities $-\text{OCH}_3/-\text{OH} > -\text{CH}_2\text{CH}_3 > -\text{CH}_3 > -\text{H}$ are unchanged) or `(R)-2-methoxy-2-phenylbutane` giving `(±)-2-bromo-2-phenylbutane and methanol` ($\text{S}_\text{N}1$ racemization at the tertiary benzylic stereocenter), and add a stereochemical item in `evidence` (cleavage of chiral secondary alkyl methyl ethers $\text{R}^*\text{OMe}$ retains configuration in $\text{R}^*\text{OH}$, $\text{S}_\text{N}2$ cleavage at a stereocenter inverts it, and $\text{S}_\text{N}1$ cleavage at a tertiary/benzylic stereocenter racemizes it).
   - **Confidence:** `high`

4. **`related` and `weeks.revisited`**
   - **Current state:** Links `williamson-ether-synthesis`, `sn2`, `sn1`, and `epoxide-opening-acidic`; `weeks.revisited` is omitted.
   - **Suggested change:** Add `related` links to `acetal-hydrolysis` (`contrast`, note: `acetals cleave in mild dilute aqueous acid via a resonance-stabilized oxocarbenium ion, whereas ordinary ethers require concentrated HBr or HI`) and `tbs-deprotection` (`contrast`, note: `silyl ethers cleave selectively with fluoride or mild acid while alkyl and aryl ethers survive`), and consider `weeks.revisited: [S2-W10, S2-W14]` where protecting-group stability and chemoselectivity are revisited.
   - **Confidence:** `high`

5. **`safety`**
   - **Current state:** `Concentrated HBr and HI are corrosive. Bromomethane is a toxic gas.`
   - **Suggested change:** Add that cleaving methyl ethers with `HI` forms volatile **iodomethane** ($\text{CH}_3\text{I}$), a toxic methylating agent and suspected carcinogen, so all HBr/HI ether cleavages should be run in a fume hood.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
