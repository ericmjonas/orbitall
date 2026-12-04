# ChatGPT (gpt-6.2-astra): review of diazonium-to-iodide

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/diazonium-to-iodide.yaml`](../../reactions/v1/diazonium-to-iodide.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 40 s (2030 input and 1095 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `fails_when[0]` and `evidence[0]` — “They don't react without copper(I)” and “chloride and bromide need copper(I)” turn a useful preparative rule into an absolute mechanistic claim. Failure of Cl⁻ or Br⁻ to initiate electron transfer readily does not rule out halide trapping during uncatalyzed dediazoniation. **Corrected `fails_when`:** “Simply substituting aqueous KCl or KBr for KI is not a reliable preparation of the aryl chloride or bromide; the standard Sandmeyer procedures use CuCl or CuBr.” **Corrected `evidence`:** “Copper-free iododediazoniation with KI is well established. Its contrast with the usual Cu(I)-mediated chlorination and bromination is consistent with I⁻ being easier to oxidize than Br⁻ or Cl⁻, but does not by itself establish the mechanism.” **Confidence: high.**

2. `steps[0–2]` — The file presents a particular radical sequence, ending in iodine abstraction from I₂ or I₃⁻, as *the* mechanism. The first two primitives are reasonable for the proposed one-electron pathway, and `atom-transfer` fits abstraction from I₂. What is not justified is specifying the iodine donor in the product-forming step as though it had been identified for this example. **Corrected text:** “In a proposed radical pathway, electron transfer from I⁻ to ArN₂⁺ gives a diazenyl radical and an iodine radical, represented initially as a radical pair. Rapid N₂ loss gives Ar·. Cage coupling of Ar· with I· (`radical-coupling`) can give ArI; iodine-atom transfer from I₂, when present, is another possible product-forming step (`atom-transfer`).” These last events are alternatives, not successive steps. **Confidence: high** that the mechanism needs qualification; **medium** on the relative importance of the alternatives under the stated conditions.

3. `related[diazotization].relation` — `uses` treats diazotization as a step in converting **a diazonium salt** into an aryl iodide. It is a step in the overall preparation *from the amine*, but it makes the starting material of the named reaction. **Corrected text:** `relation: previous-step`. **Confidence: high.**

## Suggestions

1. `examples[0].substrate`, `.reagents`, and `.solvent` — The compounds and aqueous sequence are correct, but “4-bromoaniline (as 4-bromobenzenediazonium hydrogen sulfate)” blurs when the functional group changes. **Suggested text:** “Diazotize 4-bromoaniline with NaNO₂ in cold aqueous H₂SO₄ at 0–5 °C. Use the resulting 4-bromobenzenediazonium solution directly, without isolating or drying the salt; add aqueous KI in sufficient quantity to supply at least one equivalent of iodide per diazonium group.” If excess nitrite remains after diazotization, it can be quenched with sulfamic acid before adding KI to avoid oxidizing iodide. **Confidence: high.**

2. `competes_with[0]` — Premature warming does favor phenol formation. **Suggested addition:** “In this example the hydrolysis product is 4-bromophenol. The timing matters: keep the solution cold before adding iodide; controlled warming *after* iodide addition is used in some preparations to complete dediazoniation.” **Confidence: high.**

3. `outcome` and `examples[0].notes` — The ipso assignment, product name, stereochemistry, and ortho/para comparison are correct. **Suggested addition:** “The carbon bonded to N₂⁺ becomes the carbon bonded to I; the existing C–Br bond is retained. Thus 1-bromo-4-iodobenzene is obtained without having to select between the ortho and para C–H sites of bromobenzene.” Neither R/S nor E/Z applies. **Confidence: high.**

## Claims I couldn't verify

I could not verify that I₃⁻ directly donates the product-forming iodine atom in the stated 4-bromobenzenediazonium preparation. Formation of triiodide when I₂ and excess I⁻ coexist is established, but its presence would not identify it as the atom donor.
