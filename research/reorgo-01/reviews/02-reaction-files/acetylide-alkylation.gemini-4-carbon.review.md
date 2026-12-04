# Gemini (gemini-4-carbon): review of acetylide-alkylation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/acetylide-alkylation.yaml`](../../reactions/v1/acetylide-alkylation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 0 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`outcome.stereochemistry`**
   - **What it says:** `Not applicable to the examples. At a stereocenter in the alkyl halide the SN2 would invert, but secondary halides mostly eliminate instead.`
   - **What is wrong:** Saying `"At a stereocenter in the alkyl halide"` conflates a stereocenter *anywhere* in the alkyl halide with a stereocenter *at the attacked C–X carbon*. A chiral primary alkyl halide such as `(S)-1-bromo-2-methylbutane` has a stereocenter at C2, reacts cleanly with an acetylide by SN2 at C1, and **retains** its C2 configuration because no bond to C2 is broken. Inversion applies only at the electrophilic carbon bearing the leaving group (for example, in a chiral α-deuterated primary substrate `R–CHD–X`, or in the minor substitution product of a chiral secondary substrate). Compare `williamson-ether-synthesis` (`"A stereocenter at the attacked carbon inverts, as in any SN2"`).
   - **Specific correction:** Change to: `Not applicable to the examples. SN2 inverts configuration at the attacked C–X carbon (unlabelled methyl and primary carbons are achiral, and secondary halides mostly eliminate); stereocenters elsewhere in either partner keep their configuration.`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction cleanly. The two elementary events map directly onto `[proton-transfer]` and `[backside-substitution]`, sequential reagent addition (`"then ..."`) handles preformed acetylide generation followed by alkylation naturally, `outcome.stereochemistry` uses the schema's `"Not applicable"` convention while `competes_with` and `fails_when` capture the SN2-versus-E2 substrate-scope rules, and `area: alkynes` / `weeks.taught: S1-W11` align directly with the syllabus. The only slight structural mismatch is that `examples[1]` executes two sequential iterations of the mechanism on ethyne (`[proton-transfer] -> [backside-substitution]` twice), whereas `steps` represents a single pass.

## Suggestions

1. **`steps[0].via` and `steps[0].text`**
   - **Current state:** `via: {kind: intermediate, name: sodium acetylide}` and `"The sp carbon holds the negative charge well."`
   - **Suggested change:** Change `via.name` to `acetylide anion` (or `sodium alkynide (acetylide)`), since unqualified `sodium acetylide` strictly names `HC≡CNa` from ethyne rather than a substituted `RC≡CNa` such as sodium but-1-yn-1-ide in `examples[0]`. In `steps[0].text`, add the orbital reason taught in S1-W2/S1-W3/S1-W11: the `sp` hybrid orbital has **50% s character**, holding the lone pair closer to the positively charged nucleus.
   - **Confidence:** `high`

2. **`steps[1].via`**
   - **Current state:** `steps[1]` omits `via`.
   - **Suggested change:** Add `via: {kind: transition-state, name: trigonal bipyramidal SN2 transition state}` for consistency with `sn2`, `williamson-ether-synthesis`, and `enolate-alkylation`.
   - **Confidence:** `high`

3. **`examples[1].reagents` and `examples[0].notes`**
   - **Current state:** `examples[1].reagents` is `[NaNH₂, then 1-bromobutane, then NaNH₂, then CH₃I]` without stoichiometry, and `examples[0]` shows only `NaNH₂` / `liquid NH₃`.
   - **Suggested change:** Specify `[NaNH₂ (1 equivalent), then 1-bromobutane (1 equivalent), then NaNH₂ (1 equivalent), then CH₃I]` in `examples[1].reagents` (matching the style of `alkyne-double-elimination` and `lindlar-hydrogenation`) so students see why ethyne is monoalkylated first rather than dialkylated. Optionally add a `notes` line on `examples[0]` noting that `n-BuLi` (or `LDA`) in `THF` is a common modern alternative for forming the acetylide, and that primary sulfonates (`OTs`, `OMs`) also serve as SN2 electrophiles.
   - **Confidence:** `high`

4. **`fails_when`**
   - **Current state:** Lists only secondary/tertiary alkyl halides and weak bases (`OH⁻`, `RO⁻`).
   - **Suggested change:** Add two classic MIT 5.12 synthesis pitfalls: (a) **aryl and vinyl halides** (`sp²` C–X, such as bromobenzene) and **neopentyl halides**, which do not undergo SN2 (consistent with `enolate-alkylation` and `williamson-ether-synthesis`); and (b) **unprotected acidic groups** (`–OH`, `–NH`, `–CO₂H`, or enolizable carbonyls with `pKa < 25`) in either partner, which protonate `NH₂⁻` and the acetylide instead of allowing C-alkylation. In `fails_when[1]`, also note that unreacted `OH⁻` or `RO⁻` consumes the alkyl halide directly (giving an alcohol, ether, or alkene).
   - **Confidence:** `high`

5. **`evidence`**
   - **Current state:** `evidence[0]` says `"With base in D₂O, a terminal alkyne exchanges its C–H for C–D, showing that the C–H is acidic"`, and `evidence[1]` gives only the substrate-class substitution-versus-elimination trend.
   - **Suggested change:** Clarify `evidence[0]` so an attentive student does not see an unexplained contradiction with `fails_when[1]` (`OH⁻` leaves almost all alkyne protonated): in `D₂O`, `OD⁻` generates only a tiny equilibrium fraction (`~10⁻⁹`) of `RC≡C⁻`, which is enough for reversible H/D washout in excess `D₂O` even though `OH⁻` fails for preparative alkylation; moreover, stoichiometric deprotonation of `RC≡CH` with `NaNH₂` or `n-BuLi` followed by a `D₂O` quench gives `RC≡CD` quantitatively, directly trapping the discrete acetylide intermediate of Step 1. In `evidence[1]`, add **second-order kinetics** (`rate = k[RC≡C⁻][R'X]`) and **inversion of configuration** at chiral α-deuterated primary electrophiles as direct evidence for the SN2 step.
   - **Confidence:** `high`

6. **`related`**
   - **Current state:** Links to `proton-transfer-equilibrium` (`uses`), `sn2` (`uses`), `e2` (`contrast`), and `alkyne-double-elimination` (`contrast`), leaving `enolate-alkylation`'s incoming link unreciprocated and omitting the signature S1-W11 synthetic follow-ups.
   - **Suggested change:** Add:
     - `{id: enolate-alkylation, relation: contrast, note: another carbon nucleophile alkylated by SN2, with the same primary/methyl halide limit}` (reciprocal to `enolate-alkylation`'s existing `contrast` link);
     - `{id: lindlar-hydrogenation, relation: next-step, note: reduces the internal alkyne to a (Z) alkene}`;
     - `{id: dissolving-metal-alkyne-reduction, relation: next-step, note: reduces the internal alkyne to an (E) alkene}`;
     - optionally `{id: williamson-ether-synthesis, relation: contrast, note: O-alkylation by deprotonation and SN2, with the same primary/methyl halide limit}`.
   - **Confidence:** `high`

7. **`safety`**
   - **Current state:** Warns only about `NaNH₂` (water reactivity and explosive aged/yellowed samples).
   - **Suggested change:** Briefly add that `liquid NH₃` is a toxic, corrosive gas boiling at −33 °C (matching `dissolving-metal-alkyne-reduction`) and that `CH₃I` is a volatile, toxic methylating agent (matching `williamson-ether-synthesis`).
   - **Confidence:** `high`

## Claims I couldn't verify

None.
