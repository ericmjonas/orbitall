# ChatGPT (gpt-6.2-astra): review of cyanohydrin-formation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/cyanohydrin-formation.yaml`](../../reactions/v1/cyanohydrin-formation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 46 s (2293 input and 1546 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “An aldehyde or an unsymmetrical ketone gives a new stereocenter” and “the product is racemic.” Formaldehyde gives HOCH₂CN, which has no stereocenter. Even when a stereocenter forms, planarity alone does not imply equal rates of attack on the two faces. **Corrected text:** “A new stereocenter forms if the former carbonyl carbon bears four different substituents in the product. For an achiral substrate with enantiotopic carbonyl faces, addition in an achiral environment gives a racemate. If the substrate already has a stereocenter, the faces can be diastereotopic and addition need not give equal amounts of the two diastereomers.” **Confidence: high.**

2. `steps[1]` — “HCN (or water) protonates the alkoxide, which gives the cyanohydrin and regenerates cyanide.” The conjugate base of water is hydroxide, not cyanide. The primitive `proton-transfer` is correct; the error is in the products assigned to that transfer. **Corrected text:** “The alkoxide takes a proton from HCN, forming the cyanohydrin and regenerating CN⁻. Thus CN⁻ catalyzes the net addition of HCN. If water is drawn as the proton donor, that step produces OH⁻ instead; a separate proton transfer from HCN to OH⁻ would regenerate CN⁻.” **Confidence: high.**

3. `summary`, `examples[0].reagents` — The file presents “less than one equivalent of acid” as a general requirement and implies that this amount necessarily leaves cyanide free. It does not specify the reference compound for the equivalent or distinguish moles of acid from proton equivalents; HCl and H₂SO₄ are not interchangeable on a molecule-for-molecule basis in that accounting. **Corrected text:** “The net reaction adds HCN to the carbonyl. CN⁻ is the attacking species, and the acid–base equilibrium determines how much is available. A cyanide salt with an acid is one way to represent the reagent system on paper; a particular substoichiometric amount of acid is not a mechanistic requirement.” **Confidence: high.**

4. `fails_when[0]` — “The ketone is hindered. The equilibrium then lies on the ketone side.” Steric crowding disfavors the tetrahedral adduct, but hindrance alone does not establish which species predominates. Electronic effects and reactant concentrations also matter. **Corrected text:** “Steric crowding generally makes cyanohydrin formation less favorable; for some ketones little adduct is present at equilibrium.” **Confidence: high.**

## Suggestions

1. `outcome.regiochemistry`, `steps[0]` — “Cyanide adds only at the carbonyl carbon” is correct for the simple carbonyl compounds shown, but should not be generalized to conjugated substrates. **Suggested text:** “In cyanohydrin formation, the **carbon** end of CN⁻ bonds to the **carbonyl carbon**, and the C=O π electrons move onto oxygen, giving a tetrahedral alkoxide. For an α,β-unsaturated carbonyl compound, conjugate addition is a distinct possible outcome.” The `nucleophilic-addition` tag and the identification of the alkoxide as an intermediate are correct. **Confidence: high.**

2. `examples[0].product`, `examples[1].product` — Both names and structures are correct. The pair makes a useful stereochemical check. **Suggested addition:** “At C2 of mandelonitrile, the CIP order is OH > CN > phenyl > H: the nitrile carbon compares as [N,N,N], ahead of the phenyl ipso carbon’s [C,C,C]. The product is an equal mixture of (2R) and (2S). Acetone cyanohydrin has two identical methyl groups, so it is achiral, not racemic or meso.” Neither example calls for an E/Z label. **Confidence: high.**

3. `examples[1].shows`, `examples[1].notes` — Acetone is a legitimate example of a ketone that forms an appreciable amount of cyanohydrin. “The equilibrium still favors the cyanohydrin” should not be read as a composition guarantee for every aqueous mixture. Also, “gives back HCN … especially with base” conflates fragmentation with protonation of the departing species. **Suggested text:** “Acetone is an unhindered ketone that readily forms a cyanohydrin. Base promotes retro-addition: the cyanohydrin alkoxide reforms C=O and expels CN⁻. The balance of HCN and CN⁻ in solution depends on pH.” This also explains `fails_when[2]` and supports `evidence[1]`, which describes established behavior. **Confidence: high.**

4. `competes_with[0]` — Cyanide-catalyzed benzoin condensation is a real competing pathway for benzaldehyde. “No acid” describes a possible setting, not the defining mechanistic distinction. **Suggested addition:** “In the competing pathway, a cyanohydrin-derived carbon nucleophile attacks a second aldehyde molecule, ultimately giving an α-hydroxy ketone.” **Confidence: high.**

5. `evidence[0]` — Acceleration by added cyanide, or by base that increases the available CN⁻, is established evidence for Lapworth’s interpretation. The rate observation supports the identity of the attacking species; it is distinct from the historical priority claim. **Suggested text:** “Lapworth’s kinetic work on cyanohydrin formation supported attack by CN⁻ rather than neutral HCN.” **Confidence: high.**

6. `related`, `safety`, `examples[*]` — Both `contrast` relations fit: hydration compares two reversible additions, while ordinary Grignard addition contrasts with readily reversible cyanide addition. The aqueous reagent systems are chemically plausible as paper examples. **Suggested addition:** “Unlike the alkoxide in a Grignard addition, the cyanohydrin alkoxide can receive a proton from the reaction medium; no separate protonating workup is needed to explain the product as drawn.” No special temperature is needed to state the textbook transformation. Retain the paper-only warning for **both** examples. **Confidence: high.**

## Claims I couldn't verify

`evidence[0]` — I recognize Lapworth’s mechanistic work, but cannot verify the priority claim that this was “the first carbonyl addition whose mechanism was worked out this way.” Omit “the first” unless a historical source establishes that specific comparison.
