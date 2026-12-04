# ChatGPT (gpt-6.2-astra): review of gabriel-synthesis

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/gabriel-synthesis.yaml`](../../reactions/v1/gabriel-synthesis.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 32 s (2307 input and 1081 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `fails_when[0]` — “Secondary and hindered, or tertiary (slow SN2, E2 instead)” predicts elimination whenever substitution fails. At a tertiary carbon, ordinary SN2 is effectively blocked, not merely slow. Phthalimide anion is a relatively weak base, so poor substitution does not guarantee appreciable E2. **Corrected text:** “Hindered secondary halides are poor substrates, and tertiary halides do not undergo the required SN2 reaction. Elimination can compete when a suitable β-H is present; little reaction is also possible.” **Confidence: high.**
2. `steps[4]` — “Collapse expels the primary amine” omits a consequential detail even though `proton-transfer` is tagged. The amide nitrogen in the ring-opened intermediate is **–NHR**; simply breaking its acyl C–N bond with the electron pair going to N would give **RNH⁻**, not **RNH₂**. **Corrected text:** “The terminal NH₂ of the hydrazide attacks the neighboring amide carbonyl, forming a cyclic tetrahedral intermediate. Proton transfer to the departing nitrogen and collapse of the intermediate give RNH₂ and phthalhydrazide.” This describes the required proton accounting without prescribing a unique proton shuttle. **Confidence: high.**

## Suggestions

1. `steps[2]`–`steps[3]` — The addition and ring-opening primitives are appropriate, but “expelling the alkylated nitrogen as an amide anion” can sound as though an amine fragment has already left the molecule. **Suggested text:** “Collapse breaks **one** imide C–N bond. In the formal collapse-before-proton-transfer drawing, the nitrogen bears a negative charge but remains attached to the *other* carbonyl. Proton transfers give a single ring-opened molecule, ortho-C₆H₄[C(O)NHNH₂][C(O)NHR].” The product connectivity matters more than asserting that a discrete amidate must form before proton transfer. **Confidence: high.**
2. `outcome.stereochemistry`, `examples[0]` — Backside substitution does give inversion, but there is no observable configurational inversion in the example. **Suggested addition:** “In 1-bromobutane the attacked carbon is CH₂, so neither substrate nor butan-1-amine has an R/S designation; the product is achiral, not racemic. Where the reacting carbon is stereogenic, SN2 inverts its geometry, and cleavage at the imide carbonyls leaves that geometry intact. Assign the product’s CIP descriptor independently.” **Confidence: high.**
3. `fails_when` — The scope discussion misses an important primary-halide exception. **Suggested addition:** “Even a primary halide can react very slowly if the adjacent carbon is highly branched, as in neopentyl bromide.” This is also a useful case where failed SN2 does **not** imply E2: neopentyl bromide has no β-H. **Confidence: high.**
4. `examples[0].reagents`, `examples[0].notes` — Potassium phthalimide in DMF followed by hydrazine in refluxing ethanol is a standard sequence. The entry stops before distinguishing isolation of an ammonium salt from isolation of the named free base. **Suggested addition:** “After hydrazinolysis, an acidic workup can retain the product as butylammonium salt while insoluble phthalhydrazide is filtered off. Basify if free butan-1-amine is wanted.” The same salt/free-base distinction applies to the acid-hydrolysis alternative. **Confidence: high.**
5. `summary`, `evidence[0]` — Isolation of N-alkylphthalimides before cleavage is well established, as is the absence of ordinary repeated N-alkylation. The claim is best bounded to the reaction being taught. **Suggested text:** “Under the Gabriel alkylation conditions, the neutral N-alkylphthalimide does not undergo further N-alkylation by the alkyl halide. It has no N–H from which to regenerate an imide anion, and its nitrogen lone pair is delocalized over the two carbonyls.” **Confidence: high.**
6. `safety[0]` — “Toxic and a suspected carcinogen” flags the hazard but understates the IARC classification. **Suggested text:** “Hydrazine is acutely toxic and corrosive; IARC classifies it as probably carcinogenic to humans (Group 2A).” **Confidence: high.**

## Claims I couldn't verify

None.
