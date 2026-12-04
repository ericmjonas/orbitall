# Gemini (gemini-4-carbon): review of sn2

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/sn2.yaml`](../../reactions/v1/sn2.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 19 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`fails_when[3]`**
   - **What it says:** `"The leaving group is poor, such as OH, OR or NH₂, unless it is first protonated or converted to a sulfonate."`
   - **What is wrong:** The activation clause (`"unless it is first protonated or converted to a sulfonate"`) is true only for `OH`, not for `NH₂` or `OR`. Protonating an amine gives $-\text{NH}_3^+$ ($\text{p}K_\text{a} \approx 9\text{–}11$), which is still far too poor a leaving group for SN2 ($\text{RNH}_2 + \text{HBr}$ stops at the alkylammonium salt rather than forming $\text{RBr}$), and reacting $\text{RNH}_2$ with $\text{TsCl}$ or $\text{MsCl}$ forms a sulfonamide ($\text{RNHTs}$), which is not a sulfonate ester and not an SN2 leaving group. Likewise, an ether `OR` cannot be converted directly to a sulfonate; unstrained ethers require protonation by strong acid ($\text{HBr}$ or $\text{HI}`), while epoxides open by SN2 without protonation because ring strain offsets the poor alkoxide leaving group. Even for `OH`, acid protonation works only with weakly basic nucleophiles (such as $\text{Br}^-$ or $\text{I}^-$) that survive strong acid; basic nucleophiles ($\text{N}_3^-$, $\text{CN}^-$, $\text{RO}^-$, $\text{RC}\equiv\text{C}^-$) require converting `OH` to a sulfonate or halide first.
   - **Correction:** Separate the poor leaving groups cleanly, e.g.: `"The leaving group is poor, such as OH, OR, NH₂ or H (conjugate bases of weak acids). An OH group must first be converted to a sulfonate or halide (or protonated with HBr/HI when halide is the nucleophile), and an unstrained OR group requires strong acid (HBr or HI; strained epoxides are an exception); NH₂ does not leave in SN2 even when protonated to NH₃⁺."`
   - **Confidence:** `high`

2. **`related[2]` and `related[3]`**
   - **What they say:** `related[2]` links to `williamson-ether-synthesis` with `relation: variant` (`note: an alkoxide as the nucleophile`), and `related[3]` links to `epoxide-opening-basic` with `relation: variant` (`note: an epoxide as the electrophile`).
   - **What is wrong:** Both linked files model their mechanisms as two-step sequences (`proton-transfer` then `backside-substitution` in `williamson-ether-synthesis`; `backside-substitution` then `proton-transfer` in `epoxide-opening-basic`) and link back to `sn2` with `relation: uses`. In `vocabulary.yaml`, `variant` is symmetric, whereas the inverse of `uses` ("The linked reaction is a step of this one") is `step-of` ("This reaction is one step of the linked one")—which `sn2.yaml` already uses for the identically structured two-step `acetylide-alkylation` in `related[4]`. Using `variant` in `related[2]` and `related[3]` creates asymmetric `variant` ↔ `uses` pairs.
   - **Correction:** Change `relation` in both `related[2]` (`williamson-ether-synthesis`) and `related[3]` (`epoxide-opening-basic`) from `variant` to `step-of` (keeping or lightly adapting the notes, e.g., `deprotonation of an alcohol or phenol, then SN2` and `SN2 ring opening of an epoxide, then protonation`).
   - **Confidence:** `high`

## Schema and vocabulary fit

The core elementary step fits cleanly: `steps[0].primitives: [backside-substitution]` and `via: {kind: transition-state, name: trigonal bipyramidal SN2 transition state with Nu and X apical}` capture concerted backside displacement and its pentacoordinate transition state without distortion. Minor strain shows up in three places:

1. **`relations` on a foundational mechanistic archetype:** `sn2` is both a standalone S1-W7 reaction and a general elementary mechanism reused across functional-group chapters. Because `vocabulary.yaml` has no `generalizes` / `instance-of` relation distinct from symmetric `variant` and multistep `step-of`/`uses`, any functional-group SN2 reaction that includes an accompanying acid–base step (`williamson-ether-synthesis`, `epoxide-opening-basic`, `thioether-synthesis`, `amine-alkylation`) sits awkwardly between `variant` and `step-of`/`uses`. This directly led to the `variant` ↔ `uses` mismatch in `related[2]`–`related[3]` and inconsistency across incoming links (`amine-alkylation` links to `sn2` as `variant`, whereas `williamson-ether-synthesis` and `thioether-synthesis` link to `sn2` as `uses`).
2. **Single linear `steps` array and equilibrium driving forces:** Because `steps` is one linear list shared across the entry, `sn2.yaml` depicts only the one-step anionic-nucleophile case and omits the subsequent `proton-transfer` step required when neutral protic nucleophiles ($\text{RNH}_2$, $\text{ROH}$) attack. In addition, neither `step` nor `primitives` can represent step reversibility or phase-change driving forces, so the equilibrium nature of the Finkelstein reaction (`examples[1]`) and its driving force ($\text{NaBr}$ precipitation from acetone) can only be stated in `examples[1].notes`.
3. **`outcome` fields:** Having only `regiochemistry` and `stereochemistry` works well for ipso substitution and Walden inversion, but leaves no structured slot for **chemoselectivity** (such as leaving-group reactivity $\text{OTf} > \text{I} \approx \text{OTs} > \text{Br} > \text{Cl} \gg \text{F}$, or soft-nucleophile $C$- vs $O$-/halide selectivity).

## Suggestions

1. **`safety` (missing field)**
   - **Current state:** `safety` is omitted.
   - **Suggested change:** Add a `safety` field covering the hazards of `examples[0]` and SN2 electrophiles: sodium azide ($\text{NaN}_3$) is acutely toxic, reacts with acid to form volatile, toxic, and explosive $\text{HN}_3$, and reacts with $\text{CH}_2\text{Cl}_2$ to form explosive diazidomethane; low-molecular-weight organic azides can explode on heating or shock (cf. `azide-reduction-amine-synthesis.yaml`); and reactive methyl/primary SN2 substrates (e.g., $\text{CH}_3\text{I}$, sulfonate esters) are toxic biological alkylating agents because cellular nucleophiles attack them by SN2.
   - **Confidence:** `high`

2. **`fails_when`**
   - **Current state:** Lists tertiary carbons, neopentyl/β-crowded carbons, $sp^2$ (vinyl or aryl) carbons, and poor leaving groups.
   - **Suggested change:** Also mention **bridgehead bicyclic $sp^3$ carbons** (e.g., 1-bromonorbornane or 1-bromoadamantane, where the rigid cage blocks backside attack and prevents umbrella inversion—a classic MIT 5.12 test of the SN2 mechanism) and **$sp$ carbons** (1-haloalkynes) alongside $sp^2$ vinyl/aryl halides.
   - **Confidence:** `high`

3. **`summary` / `evidence[2]` and `outcome.stereochemistry`**
   - **Current state:** `summary` and `evidence[2]` state the steric rate trend `methyl > primary > secondary`, while allylic and benzylic carbons appear only under `competes_with[1]` (`SN1`); `outcome.stereochemistry` states `"Inversion of configuration at the carbon attacked (Walden inversion). Stereospecific."`
   - **Suggested change:** (a) Note briefly in `summary` or `evidence[2]` that **primary allylic and benzylic** halides undergo SN2 even faster than simple primary alkyl halides (conjugation with the adjacent π system stabilizes the $2p$ orbital in the trigonal bipyramidal transition state), so students do not infer from `competes_with[1]` that allylic/benzylic halides react only by SN1. (b) Consider noting in `outcome.stereochemistry` that 3D Walden inversion reverses `(R)` ↔ `(S)` whenever the incoming nucleophile and departing leaving group hold the same relative CIP priority rank (as $\text{Br}$ and $\text{N}_3$ do in `examples[0]`), but need not flip the `(R)`/`(S)` label if their CIP priority ranks differ.
   - **Confidence:** `high`

4. **`related` and `weeks.revisited`**
   - **Current state:** `related` lists 6 outgoing links while 14 other reactions link into `sn2` unreciprocated; `weeks.revisited` is omitted.
   - **Suggested change:** Without turning `related` into an exhaustive list, three reciprocal links have high teaching value here: `sulfonate-ester-formation` (`relation: previous-step`, reciprocating its `next-step` link and showing how alcohols are activated with retention before SN2 inversion), `snar` (`relation: contrast`, reciprocating its `contrast` link and showing how activated aryl halides substitute despite `fails_when[2]`), and `azide-reduction-amine-synthesis` (`relation: step-of`, showing the synthetic purpose of `(S)-2-azidooctane` in `examples[0]`). Optionally add `weeks.revisited: [S1-W11, S2-W4, S2-W8, S2-W11]` where SN2 returns centrally in the syllabus.
   - **Confidence:** `high`

5. **`evidence[1]`**
   - **Current state:** Attributes the radioiodide + optically active 2-iodooctane experiment (`rate of racemization is twice the rate of iodide exchange`) to `(Hughes and Ingold)`.
   - **Suggested change:** Although "Hughes and Ingold" is standard textbook shorthand because the work came out of Ingold's UCL laboratory as part of their joint SN1/SN2 program, the 1935 2-iodooctane + $\text{Na}{}^{128}\text{I}$ paper was published by Hughes, Juliusburger, Masterman, Topley, and Weiss (*J. Chem. Soc.* **1935**, 1525) without Ingold as a coauthor. Writing `(Hughes and coworkers, in Ingold's laboratory)` or `(Hughes et al.)` is slightly more exact historically.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
