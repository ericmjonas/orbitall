# Gemini (gemini-4-carbon): review of acid-chloride-aminolysis

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/acid-chloride-aminolysis.yaml`](../../reactions/v1/acid-chloride-aminolysis.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 4 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`summary` (stoichiometry without an added base)**
   - **What it says:** `"A second base, either another equivalent of the amine, Et₃N, or aqueous NaOH, takes up the HCl so that the amine isn't all turned into its unreactive ammonium salt."`
   - **What is wrong:** Without an added base, reacting 1 equiv of an acid chloride with 1 equiv of an amine converts at most **half** of the amine—never **all** of it—into its unreactive ammonium salt, because 1 equiv of HCl is generated only per 1 equiv of amide formed (`1 RCOCl + 1 R'NH₂ → 0.5 RCONHR' + 0.5 R'NH₃⁺Cl⁻ + 0.5 RCOCl`, capping the yield at 50%). Saying `"isn't all turned into"` contradicts `fails_when[0]` (`"half of the amine is lost as its HCl salt"`) and encourages a classic student stoichiometry mistake (predicting 0% amide yield rather than a 50% maximum yield).
   - **Specific correction:** Change `"so that the amine isn't all turned into its unreactive ammonium salt"` to `"so that half of the amine isn't lost as its unreactive ammonium salt"`.
   - **Confidence:** `high`

2. **`summary` (amine substrate scope and role of tertiary amine bases)**
   - **What it says:** `"An amine adds to the C=O of an acid chloride..."` and `"The amine is the nucleophile; the tertiary amine base is not."`
   - **What is wrong:** First, `"An amine"` omits the essential restriction that only **ammonia, primary amines, or secondary amines** (`NH₃`, `RNH₂`, `R₂NH`) give neutral amides; tertiary amines (`R₃N`) lack an N–H proton and cannot form amides. Second, stating flatly that `"the tertiary amine base is not [a nucleophile]"` is over-broad: less hindered tertiary/heteroaromatic amine bases such as pyridine and DMAP (and reversibly trialkylamines) *do* attack acid chlorides as nucleophiles to form reactive *N*-acylammonium ions (`[RCONR'₃]⁺Cl⁻`, nucleophilic catalysis, as explicitly noted in `acid-chloride-alcoholysis.yaml` `evidence[1]`). A tertiary amine base never ends up in an amide product because it has **no N–H proton to lose** (and for hindered `Et₃N`, direct attack is also kinetically outcompeted by a primary or secondary amine).
   - **Specific correction:** Specify `"Ammonia or a primary or secondary amine adds to the C=O of an acid chloride..."` and revise the tertiary-amine sentence to `"A tertiary amine such as Et₃N has no N–H proton to lose (and is sterically hindered), so it scavenges HCl rather than forming an amide; even when pyridine or DMAP attacks reversibly as a nucleophilic catalyst, the N-acylpyridinium salt transfers the acyl group to the primary or secondary amine."`
   - **Confidence:** `high`

## Schema and vocabulary fit

The core elementary-step vocabulary fits the textbook uncatalyzed mechanism cleanly: `[nucleophilic-addition]`, `[tetrahedral-collapse]`, and `[proton-transfer]` map 1-to-1 onto the three curved-arrow steps without distortion. However, three minor schema limitations show up on this file:

1. **No `outcome.chemoselectivity` field:** `outcome` only allows `regiochemistry` and `stereochemistry` (`additionalProperties: false`), so `regiochemistry` has to say `"Not applicable"`, while a central exam-tested selectivity of aminolysis—**chemoselectivity** of amines over water, hydroxide, and alcohols (which underpins Schotten–Baumann acylation in `examples[1]` and selective *N*-acylation of amino alcohols)—has to be tucked into `examples[1].notes` (compare `anhydride-acyl-substitution.yaml`, which had to shoehorn `"Chemoselective..."` into `outcome.regiochemistry`).
2. **Single linear `steps` array across condition variants and competing pathways:** `summary` and `examples` cover three different HCl-scavenging bases (`Et₃N` in `CH₂Cl₂`, biphasic `aqueous NaOH` in `examples[1]`, or a second equivalent of starting amine), yet the single `steps` list hardcodes `Et₃N` and `Et₃NH⁺Cl⁻` in `steps[2].text`. A single linear `steps` array also cannot represent parallel mechanistic branches such as deprotonation of the zwitterionic tetrahedral intermediate *before* `Cl⁻` expulsion, nucleophilic catalysis via an *N*-acylpyridinium ion, or competing ketene elimination–addition (`RCH₂COCl + Et₃N`).
3. **Inconsistent partitioning of bimolecular coupling partners between `substrate` and `reagents`:** Because `example.substrate` is a single free-text string rather than a structured reactant list, `examples[0]` puts only `"benzoyl chloride"` in `substrate` and puts `CH₃NH₂` in `reagents`, whereas `examples[1]` puts both `"benzoyl chloride and (S)-1-phenylethan-1-amine"` in `substrate` and puts `[aqueous NaOH]` in `reagents`. (Also, having a single `area` places this reaction solely under `acyl-derivatives`, even though acylation + `LiAlH₄` reduction and amine derivatization are equally central to `amines`.)

## Suggestions

1. **`fails_when`**
   - **Current state:** Lists only `"No base is present and only one equivalent of amine is used; half of the amine is lost as its HCl salt."`
   - **Suggested change:** Add an item noting that **tertiary amines (`R₃N`) cannot form neutral amides** because nitrogen has no N–H proton to lose (giving only a reversible *N*-acylammonium salt, or eliminating HCl to a ketene if α-protons are present). Trying to make an amide from an acid chloride and a tertiary amine is one of the most common undergraduate exam errors.
   - **Confidence:** `high`

2. **`outcome.stereochemistry` and `competes_with` (α-stereocenters and ketene formation with `Et₃N`)**
   - **Current state:** `outcome.stereochemistry` states `"No bond to a stereocenter of the amine is broken, so its configuration is kept."` and `competes_with` lists only `"Hydrolysis of the acid chloride by water or hydroxide."`
   - **Suggested change:** Note in `outcome.stereochemistry` that the acyl carbon is sp² before and after, while an **α-stereocenter on the acid chloride** (`R¹R²CH–COCl`) can racemize under basic conditions (especially with `Et₃N`). Add to `competes_with` that acid chlorides bearing α-protons can undergo **HCl elimination with `Et₃N` to give a ketene** (`RCH=C=O`), which still traps the amine to give the amide constitutional isomer but erases an α-stereocenter (explaining why `carbodiimide-amide-coupling` is preferred for chiral α-amino acids).
   - **Confidence:** `high`

3. **`evidence`**
   - **Current state:** `"The same tetrahedral addition–elimination as other acyl substitutions; the rate follows leaving-group ability, so acid chlorides react far faster than esters with the same amine."`
   - **Suggested change:** Opening with `"The same tetrahedral addition–elimination as other acyl substitutions"` asserts the conclusion rather than citing experimental evidence, and faster reaction of `RCOCl` vs `RCOOR'` does not by itself distinguish two-step addition–elimination from concerted substitution (`SN2` shows the same leaving-group trend, and `Cl` also activates `C=O` inductively with much weaker ground-state resonance donation than `OR`). Replace or supplement with direct mechanistic evidence:
     - **Kinetics and Hammett substituent effects:** Aminolysis of benzoyl chlorides is second order overall (first order in acid chloride and first order in amine, often with an additional third-order `[RCOCl][amine]²` general-base term in nonpolar solvents) and exhibits a positive Hammett `ρ` (`ρ > 0` for substituted benzoyl chlorides), ruling out unimolecular `ArCO⁺` ionization and supporting nucleophilic addition to `C=O`.
     - **Stereochemical retention at the amine carbon:** Enantiopure `(S)-1-phenylethan-1-amine` gives `(S)-N-(1-phenylethyl)benzamide` without racemization, proving that substitution occurs at the acyl carbon without cleaving the amine's `C–N` bond (matching `acid-chloride-alcoholysis.yaml` `evidence[0]`).
     - **Curved Brønsted plots / observable acylammonium catalysts:** Biphasic Brønsted-type correlations across series of amines/pyridines and directly observable *N*-acylpyridinium salts (with pyridine or DMAP) support a stepwise addition–elimination pathway with a change in rate-determining step.
   - **Confidence:** `high`

4. **`steps[1]` and `steps[2].text`**
   - **Current state:** `steps[1]` omits a `via` entry (putting `"giving the N-protonated amide"` only in `text`, whereas `acid-chloride-alcoholysis.yaml` includes `via: {kind: intermediate, name: protonated ester (oxonium ion)}`), and `steps[2].text` names `Et₃N` specifically (`"Et₃N removes the N–H proton, giving the neutral amide and Et₃NH⁺Cl⁻."`), which does not apply to `examples[1]` (`aqueous NaOH`).
   - **Suggested change:** Add `via: {kind: intermediate, name: N-protonated amide}` to `steps[1]` for consistency with `acid-chloride-alcoholysis.yaml`, and generalize `steps[2].text` slightly to `"The base (Et₃N, OH⁻, or a second equivalent of the amine) removes the N–H proton, giving the neutral amide and the chloride salt."` (Optionally note that under basic conditions, proton removal from the zwitterionic tetrahedral intermediate can also precede or accompany chloride expulsion, avoiding a discrete strongly acidic *N*-protonated amide.)
   - **Confidence:** `high`

5. **`examples[0]` and `examples[1].notes`**
   - **Current state:** `examples[0]` uses `substrate: benzoyl chloride`, `reagents: [CH₃NH₂, Et₃N]`, `solvent: CH₂Cl₂`, `temperature: 0 °C to rt`; `examples[1].notes` says `"The amine reacts with the acid chloride faster than water or hydroxide does."`
   - **Suggested change:** Because neat `CH₃NH₂` is a gas (`bp −6.3 °C`), in `CH₂Cl₂` it is practically added as a solution (`CH₃NH₂ (solution in THF)`), generated in situ from weighable `CH₃NH₂·HCl` with `2 equiv Et₃N`, or illustrated with a liquid primary amine such as `propan-1-amine` or `benzylamine` (where using `Et₃N` to save a second equivalent of amine is also synthetically realistic); also consider naming both coupling partners in `substrate` to match `examples[1]`. In `examples[1].notes`, consider mentioning phase partitioning as well: in biphasic `H₂O/CH₂Cl₂`, the neutral amine and benzoyl chloride react in the `CH₂Cl₂` phase while `OH⁻` remains largely in the aqueous phase to neutralize `HCl` and keep the amine unprotonated.
   - **Confidence:** `high`

6. **`related` (missing links and cross-file reciprocity)**
   - **Current state:** Links to `acid-chloride-alcoholysis` (`variant`), `acid-chloride-formation` (`previous-step`), `carbodiimide-amide-coupling` (`contrast`), and `weinreb-ketone-synthesis` (`next-step`). Meanwhile, `lialh4-amide-reduction` (`previous-step`) and `anhydride-acyl-substitution` (`variant`) link here without reciprocal outgoing links.
   - **Suggested change:**
     - Add `lialh4-amide-reduction` (`relation: next-step`, `note: reduces the amide to an amine, giving clean monoalkylation overall`) to reciprocate `lialh4-amide-reduction.yaml` and highlight the standard acylation–reduction sequence.
     - Add `amine-alkylation` (`relation: contrast`, `note: alkyl halides overalkylate nitrogen, whereas acylation stops cleanly once`) to connect with the reactivity-ladder point in `summary`.
     - Add `anhydride-acyl-substitution` (`relation: variant`, `note: acylates amines with a milder, easier-to-handle reagent`) to reciprocate `anhydride-acyl-substitution.yaml` and parallel `acid-chloride-alcoholysis.yaml`.
     - *(Cross-file note on `weinreb-ketone-synthesis.yaml`)*: `related[3]` here (`weinreb-ketone-synthesis`, `relation: next-step`) has the right relation, whereas `weinreb-ketone-synthesis.yaml` links back with `relation: uses` instead of `relation: previous-step` (aminolysis makes the isolated Weinreb amide starting material prior to the reaction rather than acting as an internal step of the Weinreb ketone synthesis).
   - **Confidence:** `high`

## Claims I couldn't verify

None.
