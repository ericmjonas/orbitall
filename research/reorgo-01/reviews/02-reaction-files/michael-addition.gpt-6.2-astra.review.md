# ChatGPT (gpt-6.2-astra): review of michael-addition

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/michael-addition.yaml`](../../reactions/v1/michael-addition.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 30 s (2318 input and 1124 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `outcome.stereochemistry` — “A new stereocenter at the acceptor's β carbon … forms as a racemate” implies that a β stereocenter always forms and that a racemate describes every stereochemical outcome. **Correction:** “The β carbon becomes stereogenic only if its four substituents in the adduct are different; the same test applies to the donor α carbon. With achiral substrates and conditions, formation of one stereocenter gives a racemate. If two stereocenters form, diastereomeric products are possible, and their amounts need not be equal.” In `examples[0]` the β carbon remains CH₂, and the malonate carbon has two identical ester groups: the adduct is achiral, not racemic or meso. **Confidence: high.**
2. `outcome.regiochemistry`, `competes_with[1]` — “Not the 1,2-adduct” and “is reversible and does not accumulate” turn a useful selectivity rule into a guarantee. **Correction:** “Stabilized carbon enolates generally favor net 1,4-addition to enones. Competing 1,2-addition can be reversible; the extent of competition depends on the partners and conditions.” The stated α-to-β connectivity of the Michael adduct is correct. **Confidence: high.**
3. `fails_when[1]` — The statement that an unstabilized enolate under equilibrating conditions gives aldol products “instead” is wrong as a failure criterion. Ordinary ketone enolates can undergo base-catalyzed Michael addition; that is the first C–C bond-forming step in a Robinson annulation. **Correction:** “With a simple ketone donor, competing aldol reactions can reduce Michael selectivity. If the Michael adduct is suitably disposed for intramolecular aldol reaction, it may cyclize rather than be isolated.” **Confidence: high.**

## Suggestions

1. `examples[1].substrate`, `examples[1].product` — The names and the racemic designation are correct. **Addition:** “In *(E)*-chalcone the high-priority groups across the double bond are benzoyl and phenyl, and they are opposite. Addition destroys that double bond. At the former β carbon the product priorities are phenyl > CH(CO₂Et)₂ > CH₂COPh > H: the three attached carbons compare as [C,C,C], [C,C,H], and [C,H,H], respectively. The products are the side-chain 1*R* and 1*S* enantiomers in equal amounts.” There is no stereocenter at the malonate carbon in either example. **Confidence: high.**
2. `steps[2]`, `summary`, `evidence[0]` — Catalytic base sufficing is an established observation for this chemistry, and the evidence line correctly says it *fits* donor-enolate regeneration. The summary, however, gives only the direct-transfer explanation. **Clarification:** “Protonation by another malonate molecule gives a fresh malonate enolate; protonation by ethanol gives ethoxide, which can deprotonate malonate. Catalytic turnover alone does not distinguish those paths. C-protonation gives the ketone directly; O-protonation gives an enol that must tautomerize.” The three primitive assignments and the order of the steps are appropriate. **Confidence: high.**
3. `examples[0]`, `competes_with[0]`, `competes_with[2]` — The named methyl vinyl ketone adduct is correct, NaOEt in EtOH is appropriate, and both polymerization and double addition are genuine concerns. **Addition:** “For monoaddition, keep the acceptor limiting relative to malonate; adding a reactive acceptor gradually can help limit its concentration. The mono-adduct still has a removable malonate proton. Neutralize residual base during workup if isolating the product.” No special quench is needed to explain formation of the ketone in ethanol. **Confidence: high.**
4. `fails_when[0]` — β steric hindrance is a sound warning, not an absolute exclusion. **Clarification:** “A very hindered β carbon can make conjugate addition too slow to be useful under these conditions.” **Confidence: high.**
5. `related[0]`, `related[1]` — The `variant` links make sense as variants of **conjugate addition**. **Clarification:** “The cuprate reaction shares the 1,4-connectivity but does not use the stabilized-enolate proton-transfer cycle. The Stork comparison applies to conjugate addition of an enamine, followed by hydrolysis, not to enamine alkylation in general.” The Robinson `step-of` link and all three `contrast` links are appropriate as described. **Confidence: high.**

## Claims I couldn't verify

None.
