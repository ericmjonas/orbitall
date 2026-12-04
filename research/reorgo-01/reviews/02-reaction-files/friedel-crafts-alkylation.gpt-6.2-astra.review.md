# ChatGPT (gpt-6.2-astra): review of friedel-crafts-alkylation

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/friedel-crafts-alkylation.yaml`](../../reactions/v1/friedel-crafts-alkylation.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 42 s (2496 input and 1602 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `steps[0]` — “The C–Cl bond breaks, giving a carbocation and AlCl₄⁻” makes ionization a separate step for every substrate. “A tertiary halide gives an essentially free tert-butyl cation” also misidentifies the species: only tert-butyl halides have that particular carbon skeleton, and a free ion is not required even for tert-butyl chloride in benzene. **Corrected text:** “Cl coordinates to AlCl₃, polarizing the C–Cl bond [`nucleophilic-addition`]. For tert-butyl chloride, ionization can give a tert-butyl cation paired with AlCl₄⁻ [`heterolysis`]. For 1-chloropropane, ring attack can accompany C–Cl cleavage to give the unrearranged pathway; alternatively, a 1,2-hydride shift can accompany departure of the leaving group to give a secondary electrophile [`1-2-shift`, `heterolysis`]. Neither pathway requires a discrete primary carbocation.” **Confidence: high.**

2. `steps[1]` — “This is the slow step” is too categorical. Formation of the σ complex is usually the slow part of the *ring substitution*, but formation of the electrophile can control the overall rate. **Corrected text:** “The ring attacks the electrophilic carbon, forming a C–C bond and a resonance-stabilized arenium ion. This loss-of-aromaticity step is usually slower than the subsequent deprotonation.” The `electrophilic-addition` tag and the named intermediate are correct. **Confidence: high.**

3. `outcome.stereochemistry` — “Not applicable. A stereocenter in the alkyl halide would be lost” is wrong as a general rule. A remote stereocenter need not be disturbed, and even at the reacting carbon loss of stereochemical memory does not mean the product carbon is necessarily achiral. **Corrected text:** “All named products in these examples are achiral. In other substrates, a planar carbocation at the reacting center can be attacked on either face. If that center is the only source of chirality, complete loss of stereochemical memory gives a racemate when the product is chiral. Ion pairing or attack on a polarized halide can prevent complete racemization. Stereocenters elsewhere are not necessarily affected.” **Confidence: high.**

4. `summary`, `fails_when[0]` — “Deactivated rings don't react at all” confuses *deactivated relative to benzene* with *too deactivated for this reaction*. Halobenzenes, for example, are deactivated but are not categorically excluded. **Corrected text:** “Strongly deactivated rings generally fail under ordinary Friedel–Crafts alkylation conditions. Typical strongly deactivating substituents include –NO₂, –CN, –SO₃H, –NR₃⁺ and carbonyl groups attached through the carbonyl carbon.” The nitrobenzene solvent observation is consistent with its resistance to substitution. **Confidence: high.**

5. `evidence[0]` — “Primary alkyl halides give mainly rearranged, branched products” is not an established class-wide result. Even the existence of a favorable shift depends on the skeleton. The evidence is the **observed product connectivity**; a discrete cation that rearranges before anything else is not an observation. **Corrected text:** “Benzene alkylation with 1-chloropropane and AlCl₃ can give isopropylbenzene as well as propylbenzene. Formation of the branched product is consistent with hydride migration in an electrophile with carbocation character; direct attack on the activated chloride accounts for the straight-chain product.” **Confidence: high.**

6. `evidence[1]` — Alkylation with alkenes or alcohols under suitable acidic conditions is established, but “all three lead to the same carbocation” does not follow from obtaining the same product, nor must the product mixtures always match. **Corrected text:** “Benzene can give tert-butylbenzene with tert-butyl chloride/AlCl₃, or with 2-methylpropene or tert-butanol under suitable acidic conditions. These results are consistent with tert-butyl electrophiles; they do not establish a common free-ion intermediate.” **Confidence: high.**

## Suggestions

1. `outcome.regiochemistry` — “Through the carbon that best carries positive charge” describes the preference for a rearranged electrophile, not the full regiochemical outcome. **Suggested addition:** “Direct substitution bonds the ring to the carbon that bore Cl; rearrangement can put the bond at a different carbon. All positions of benzene are equivalent. On a substituted arene that reacts, existing substituents direct ring substitution; an alkyl group favors ortho and para substitution, with steric crowding often favoring para over ortho.” **Confidence: high.**

2. `examples[0–1].solvent`, `reagents`, `safety` — Excess benzene is appropriate and *is* the solvent; “none” means no **additional** solvent. Catalytic AlCl₃ is appropriate for the tert-butylation: the deprotonation in `steps[2]` regenerates it. **Suggested addition:** “Use dry benzene in excess and anhydrous AlCl₃. Moisture consumes the Lewis acid. If describing isolation, distinguish the controlled aqueous workup after reaction from the dry reaction conditions; hydrolysis is exothermic and releases HCl.” No single reaction temperature is essential to the mechanism as presented. **Confidence: high.**

3. `examples[1].notes` — “Reduce the ketone” names the right strategy but leaves the required endpoint ambiguous: ordinary borohydride reduction gives an alcohol, not propylbenzene. **Suggested text:** “Acylate benzene with propanoyl chloride/AlCl₃, work up to give propiophenone (PhCOCH₂CH₃), then deoxygenate C=O to CH₂, for example by Wolff–Kishner reduction. The straight three-carbon skeleton is retained.” **Confidence: high.**

4. `related[2]` — `contrast` is defensible only as a comparison of **synthetic routes**. Wolff–Kishner reduction by itself does not accomplish arene alkylation, and it is not a `next-step` for the alkylbenzene. **Suggested note:** “Alternative route: Wolff–Kishner reduction follows Friedel–Crafts **acylation**, not this alkylation.” The acylation `contrast` and the example-specific 1,2-shift `uses` links are appropriate. **Confidence: high.**

## Claims I couldn't verify

`examples[1].product` — I recognize isopropylbenzene formation from 1-chloropropane/AlCl₃ as a standard rearrangement example. I cannot verify the stated major/minor ordering specifically for the unspecified temperature and catalyst loading with benzene in large excess. I would name both products without ranking them unless a condition-specific experimental source is supplied.
