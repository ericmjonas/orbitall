# Sources for radical-cyclization-tin-hydride

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/radical-cyclization-tin-hydride.yaml`](../../reactions/v3/radical-cyclization-tin-hydride.yaml). Not checked by a
person.*

## Example 1: 6-bromohex-1-ene → methylcyclopentane

- **Sources added:** Wikipedia, Radical cyclization (url). Analogous (a bromo acetal, not named more exactly on the page), read. A secondary source that quotes an experimental procedure.
- **What the source says:** Example procedure: "A mixture of bromo acetal 1 (549 mg, 1.78 mmol), AIBN (30.3 mg, 0.185 mmol), and Bu3SnH (0.65 mL, 2.42 mmol) in dry benzene (12 mL) was heated under reflux for 1 hour", which "gave tetrahydropyran 2 (395 mg, 97%) as an oily mixture of two diastereomers". This supports Bu₃SnH, about 0.1 equivalent of AIBN, and refluxing benzene. The Bu₃SnH is not added slowly there.
- **Considered and rejected:** Wikipedia, Radical clock: gives the 5-hexenyl radical's cyclization rate constant ("2.3×105 s−1 at 298 K") but no tin hydride experiment. Org. Synth. 1976, 55, 57 (FREE-RADICAL CYCLIZATION: ETHYL 1-CYANO-2-METHYLCYCLOHEXANECARBOXYLATE) and 1988, 66, 75 (VINYL RADICAL CYCLIZATION VIA ADDITION OF TIN RADICALS TO TRIPLE BONDS): radical cyclizations, but the titles show other ways of making the radical and other ring types. Org. Synth. 2005, 81, 121: cyclization of 5-hexenyllithium, an anion. Two PubMed Central searches for the reduction of 6-bromohex-1-ene with Bu₃SnH found nothing.
- **Changes to the example:** None.

## Example 2: (±)-6-bromohept-1-ene → cis- and trans-1,2-dimethylcyclopentane

- **Sources added:** None.
- **What the source says:** Nothing specific to this example. The Wikipedia page says in general that "Placing substituents in pseudoequatorial positions in the transition state leads to cis products", which agrees with the example but isn't a source for it.
- **Considered and rejected:** No source for the 1-methyl-5-hexenyl radical was found.
- **Changes to the example:** None.

## Needs a person

- The product ratios in both examples (5-exo against direct reduction and 6-endo; cis against trans) have no source. They come from the physical organic literature on the 5-hexenyl radical (Beckwith, Ingold, Walling), which I couldn't reach.
- The Wikipedia example's product is called "tetrahydropyran 2" there; I could not see the structures, so the note in the file quotes the page's name for it.
- The session's web search budget ran out partway through this batch, so fewer searches of PubMed Central and Beilstein were made than planned.
