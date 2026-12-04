# Sources for cyanohydrin-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/cyanohydrin-formation.yaml`](../../reactions/v3/cyanohydrin-formation.yaml). Not checked by a
person.*

## Example 1: benzaldehyde → (±)-mandelonitrile

- **Sources added:** (1) LibreTexts, OpenStax Organic Chemistry, section 19.6 (url). Close, read. (2) Wikipedia, Mandelonitrile (url). Close, read. (3) Org. Synth. 1926, 6, 58 (doi 10.15227/orgsyn.006.0058), MANDELIC ACID. Analogous, not read.
- **What the source says:** LibreTexts, reaction scheme (figure text): "Benzaldehyde and cyanide form a tetrahedral intermediate, which in presence of hydrogen cyanide gives mandelonitrile (88 percent)". Wikipedia, Preparation: "In a one pot reaction, benzaldehyde is reacted with sodium bisulfite to give the corresponding adduct which further reacts with aqueous sodium cyanide to give the racemic product." Neither uses the example's NaCN with slightly less than one equivalent of HCl: the textbook writes HCN with cyanide, and Wikipedia describes the bisulfite route.
- **Considered and rejected:** Org. Synth. 1943, 23, 48, also titled MANDELIC ACID: Crossref gives no authors for either, and I took the 1926 one as the Coll. Vol. 1 procedure that Wikipedia cites, since Coll. Vol. 1 holds the early volumes. An Org. Synth. search for "mandelonitrile" found nothing.
- **Changes to the example:** None.

## Example 2: acetone → acetone cyanohydrin

- **Sources added:** (1) Org. Synth. 1935, 15, 1 (doi 10.15227/orgsyn.015.0001), ACETONE CYANOHYDRIN. Exact by the title rule, not read. (2) Wikipedia, Acetone cyanohydrin (url). Close, read.
- **What the source says:** Wikipedia, Preparation: "In the laboratory, this compound may be prepared by treating sodium cyanide with acetone, followed by acidification", citing the Org. Synth. procedure. So the procedure probably uses sodium cyanide, not the example's KCN, and Wikipedia doesn't name the acid.
- **Considered and rejected:** Org. Synth. 1981, 60, 14, CONVERSION OF KETONES TO CYANOHYDRINS: BENZOPHENONE CYANOHYDRIN: a different ketone, and the title doesn't show the reagent.
- **Changes to the example:** None.

## Needs a person

- Example 1: both read sources make mandelonitrile in other ways (HCN with cyanide; bisulfite adduct with NaCN). The example's NaCN and HCl in water is a reasonable textbook method, but nothing found here confirms it for benzaldehyde. Reading Org. Synth. 1926, 6, 58 would show the real procedure; the example could then be changed to the bisulfite route. Please also check that this DOI, and not 10.15227/orgsyn.023.0048, is the Coll. Vol. 1, p. 336 procedure.
- Example 2: reading Org. Synth. 1935, 15, 1 would settle the cyanide salt and the acid. Wikipedia suggests sodium cyanide, and I expect the acid is not acetic acid, but I did not read it and did not change the example. The example's own note already calls it a paper example.
