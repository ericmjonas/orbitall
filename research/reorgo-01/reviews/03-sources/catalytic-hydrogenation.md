# Sources for catalytic-hydrogenation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/catalytic-hydrogenation.yaml`](../../reactions/v3/catalytic-hydrogenation.yaml). Not checked by a
person.*

## Example 1: 1,2-dimethylcyclohexene → cis-1,2-dimethylcyclohexane

- **Sources added:**
  - LibreTexts (OpenStax Organic Chemistry) 8.6, "Reduction of Alkenes: Hydrogenation". Secondary; close (ethanol, not acetic acid); read.
  - Org. Synth. 1950, 30, 29, "DIETHYL cis-Δ4-TETRAHYDROPHTHALATE AND DIETHYL cis-HEXAHYDROPHTHALATE" (10.15227/orgsyn.030.0029). Analogous (hydrogenation of a cyclohexene diester); not read.
- **What the source says:**
  - OpenStax 8.6, text description of the reaction scheme: "A reaction shows 1,2-dimethyl-cyclohexene reacting with hydrogen, and platinum dioxide in ethanol solvent to form cis-1,2-dimethyl-cyclohexane (82 percent yield)." Body text: "Platinum is normally used as PtO2, a reagent known as Adams' catalyst".
- **Considered and rejected:**
  - Org. Synth. 1928, 8, 92, "PLATINUM CATALYST FOR REDUCTIONS": about making the catalyst, not a hydrogenation of an alkene.
  - Org. Synth. 1973, 53, 63, "HOMOGENEOUS CATALYTIC HYDROGENATION: DIHYDROCARVONE": homogeneous, so a different mechanism from this file's.
  - Org. Synth. 1971, 51, 103, "HYDROGENATION OF AROMATIC NUCLEI: 1-DECALOL": an arene, not an alkene.
  - Org. Synth. search "cis-1,2-dimethylcyclohexane": nothing relevant.
- **Changes to the example:** None. The page gives ethanol as the solvent where the example has acetic acid. I left the example alone: the only evidence is the text description of a textbook scheme, which doesn't show acetic acid to be wrong.

## Needs a person

- Check the solvent. The OpenStax page's description of the scheme says ethanol; the example says acetic acid. Look at the scheme itself, and ideally at the primary literature on this hydrogenation, and then settle the example's solvent.
- No source read gives the cis/trans ratio, or supports the note's claim that Pd gives more trans product.
- Org. Synth. 1950, 30, 29 is worth reading to see which catalyst and solvent it uses.
