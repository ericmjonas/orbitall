# Sources for friedel-crafts-acylation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/friedel-crafts-acylation.yaml`](../../reactions/v3/friedel-crafts-acylation.yaml). Not checked by a
person.*

*Quotes marked "as returned by WebFetch" came through WebFetch's small model,
which was asked for verbatim text; alt-text quotes describe the page's figures.
Web search ran out of budget partway through this batch, so later sources were
found by opening known LibreTexts and Wikipedia pages directly.*

## Example 1: benzene → acetophenone

- **Sources added:**
  - [LibreTexts, OpenStax 16.3](https://chem.libretexts.org/Bookshelves/Organic_Chemistry/Organic_Chemistry_(OpenStax)/16%3A_Chemistry_of_Benzene_-_Electrophilic_Aromatic_Substitution/16.03%3A_Alkylation_and_Acylation_of_Aromatic_Rings_-_The_Friedel-Crafts_Reaction): secondary; exact; read.
  - [Wikipedia, Friedel–Crafts reaction](https://en.wikipedia.org/wiki/Friedel%E2%80%93Crafts_reaction): secondary; analogous (desoxybenzoin), for the amount of AlCl₃ and the workup; read.
  - Org. Synth. 1932, 12, 16, DESOXYBENZOIN (10.15227/orgsyn.012.0016): analogous; not read.
- **What the source says:**
  - OpenStax figure alt text, as returned by WebFetch: "Benzene reacts with acetyl chloride in the presence of aluminum trichloride at 80 degrees Celsius" "to form acetophenone (95 percent)." No solvent, equivalents or workup.
  - Wikipedia, acylation section, as returned by WebFetch: the desoxybenzoin procedure "calls for 1.1 equivalents of AlCl3 with respect to the limiting reagent, phenylacetyl chloride"; "a stoichiometric amount or more of the "catalyst" must generally be employed"; "The complex is destroyed upon aqueous workup to give the desired ketone."
- **Considered and rejected:**
  - Wikipedia, Acetophenone: covers only industrial routes (cumene process, ethylbenzene hydroperoxide).
  - Org. Synth. search for "acetophenone": no procedure for the parent ketone.
  - Beilstein J. Org. Chem. 2023, 19, 212 (10.3762/bjoc.19.20), read on PMC: Friedel–Crafts acylation with anhydrides and catalytic FeCl₃·6H₂O in an ionic liquid at 60 °C. Different reagents, so not cited.
- **Changes to the example:** None. The example has no temperature; the read source gives 80 °C, which fits "benzene in excess" but not CH₂Cl₂ (see below).

## Example 2: toluene → 1-(4-methylphenyl)ethan-1-one

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:**
  - Wikipedia, 4-Methylacetophenone: says only "It is prepared by acetylation of toluene", with no reagents.
  - Org. Synth. 1925, 5, 17, p-BROMOACETOPHENONE: the title doesn't show the route, and it is a different arene.
  - Org. Synth. search for "p-methylacetophenone": no matches.
  - PMC3505176 (acetylation of 3,3′-dimethylbiphenyl, with the Perrier addition): seen only in a search summary; not read.
- **Changes to the example:** None.

## Needs a person

- Example 1's solvent reads "CH₂Cl₂, or benzene in excess" with no temperature. The one read source runs at 80 °C, which can't be in CH₂Cl₂ at ambient pressure. A person may want to give the two variants their own temperatures.
- Example 2 (toluene, para selectivity) has no source. A primary paper or lab text with the ortho:para ratio would settle it.
- Read Org. Synth. 1932, 12, 16 (desoxybenzoin) to confirm the 1.1 equivalents that Wikipedia reports.
