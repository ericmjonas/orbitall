# ChatGPT (gpt-6.2-astra): review of sulfonate-ester-formation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/sulfonate-ester-formation.yaml`](../../reactions/v1/sulfonate-ester-formation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 55 s (2443 input and 1736 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.regiochemistry` — “Only the oxygen reacts” and “the less hindered (primary) OH reacts faster” overstate the chemoselectivity. It is the **alcohol oxygen rather than the carbinol carbon** that reacts in activation; other nucleophilic groups can compete. Primary-OH preference is useful but not universal, and one equivalent does not ensure monosulfonylation of every diol molecule. **Corrected text:** “Sulfonylation occurs at the alcohol oxygen. In a primary/secondary diol the less hindered OH is often favored, especially in tosylation, but site selectivity depends on substrate and conditions. A mixture of regioisomers, unreacted diol and disulfonate is possible.” **Confidence: high.**

2. `steps[0]`–`steps[2]` — The numbered sequence mixes alternative pathways. In particular, if pyridine attacks TsCl first, the stated next step, deprotonation of the alcohol-derived oxonium ion, cannot follow until the alcohol has displaced **pyridine**. The sulfene pathway is not a third step after tosylation. **Corrected text:**
   - **Direct tosylation:** ROH replaces Cl at sulfonyl sulfur (`ligand-exchange`); pyridine removes the O–H proton (`proton-transfer`). The protonated ester is a formal intermediate in this stepwise depiction.
   - **Pyridine-mediated alternative:** Pyridine replaces Cl at sulfur to give an N-sulfonylpyridinium chloride (`ligand-exchange`); ROH replaces pyridine at sulfur (`ligand-exchange`); deprotonation gives ROTs (`proton-transfer`).
   - **Separate MsCl/Et₃N pathway:** Base-promoted loss of HCl from MsCl gives sulfene (`concerted-elimination` in the E2-like depiction). Alcohol oxygen adds at **sulfur** of the polarized C=S bond (`nucleophilic-addition`), and proton transfer to **carbon** gives RO–S(=O)₂–CH₃ (`proton-transfer`).
   
   **Confidence: high.**

3. `fails_when[0]` — “The alcohol is tertiary; it reacts slowly” treats slow sulfonylation as a general explanation for failure. Formation of the O–S bond is not an SN2 reaction at tertiary carbon. The important limitation is often what happens **after** the sulfonate forms. **Corrected text:** “Steric hindrance can impede sulfonylation, and a tertiary sulfonate, even if formed, is often difficult to isolate because it readily eliminates or undergoes ionization under suitable conditions. It is not a substrate for ordinary SN2 displacement.” **Confidence: high.**

4. `fails_when[1]` — “Amines … react with the sulfonyl chloride first” does not distinguish a competing sulfonamide-forming group from a tertiary amine used as base or nucleophilic catalyst in this very reaction. **Corrected text:** “An unprotected primary or secondary amine can outcompete an alcohol for sulfonylation, giving a sulfonamide. Protect it or establish selective conditions if O-sulfonylation is required.” **Confidence: high.**

5. `evidence[1]` — “The mesylate's CH₂ group” conflates the sulfene with its trapped product. The mesyl group is a **methyl**sulfonyl group; trapping CH₂=SO₂ with R–OD gives the monodeuterated methyl isotopologue, not a mesylate bearing an ordinary methylene group. **Corrected text:** “Deuterium incorporation at the sulfonyl-bound methyl carbon (RO–S(=O)₂–CH₂D) is consistent with alcohol addition to sulfene followed by deuteration at carbon.” **Confidence: high.**

## Suggestions

1. `examples[0].product`, `examples[1].product`, `outcome.stereochemistry` — Both names and both assignments are correct. **Add:** “At C2 the priorities in the alcohol and its sulfonate are O > hexyl > methyl > H; in the azide they are N > hexyl > methyl > H. Thus retention gives the **S** sulfonate, and backside displacement gives the **R** azide. Each is a single enantiomer on the stated stereospecific pathway from enantiopure starting material.” This distinguishes a change in geometry from a change in a CIP descriptor, which need not coincide in general. **Confidence: high.**

2. `examples[1].reagents`, `examples[1].solvent` — The reagent sequence and solvent choices are sound, but “CH₂Cl₂, then DMF” should explicitly require separation, not merely addition of DMF. **Add:** “Complete the mesylation and work it up; remove CH₂Cl₂ before treating the mesylate with NaN₃ in DMF. Do not mix inorganic azide with CH₂Cl₂: hazardous polyazidated methane derivatives can form.” **Confidence: high.**

3. `summary`, `competes_with[1]` — The leaving-group comparison to bromide is reasonable, and heating with base can give elimination. **Add:** “It is the resonance-stabilized sulfonate anion, not hydroxide, that leaves on C–O cleavage. SN2 is a choice of subsequent reaction, not an inevitable consequence of activation: at secondary carbon a good nucleophile that is a weak base, such as azide, favors substitution, whereas a strong base can give E2 even without deliberate heating if a suitable β-H is present.” **Confidence: high.**

4. `related[e2]` — `contrast` captures the comparison to halides in the note, but misses the direct synthetic relationship. **Suggested replacement:** “`relation: next-step`; `note: A sulfonate with a suitably oriented β-H can undergo E2 instead of substitution on treatment with base.`” The `sn2` next-step link and the three one-pot conversion contrasts are appropriate as written. **Confidence: medium.**

5. `evidence[0]` — The stereochemical comparison is sound, but the two acetate products alone establish the **relative outcome of the routes**, not the stereochemistry of each elementary operation independently. **Add:** “Direct O-acetylation leaves the stereogenic C–O bond intact. O-tosylation likewise leaves it intact, so the opposite acetate configuration in the second route locates the inversion at displacement.” **Confidence: high.**

## Claims I couldn't verify

- `evidence[0]`: I recognize the classical use of optically active alkyl sulfonates in establishing Walden inversion, but cannot verify the exact attribution of this paired acetate experiment to “Phillips and Kenyon's Walden cycles” as phrased.
- `evidence[1]`: Deuterium incorporation on trapping sulfene with an O-deuterated alcohol is an established mechanistic test. I cannot verify the precise original King experiment—specifically that it used the stated MsCl/Et₃N combination—from the attribution “(King)” alone.
