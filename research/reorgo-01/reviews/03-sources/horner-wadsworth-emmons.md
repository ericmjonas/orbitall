# Sources for horner-wadsworth-emmons

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/horner-wadsworth-emmons.yaml`](../../reactions/v3/horner-wadsworth-emmons.yaml). Not checked by a
person.*

## Example 1: benzaldehyde → ethyl (E)-cinnamate

- **Sources added:** None.
- **What the source says:** Nothing.
- **Considered and rejected:** Org. Synth. 1929, 9, 38, "ETHYL CINNAMATE": names the product, but it is older than this reaction, so it must be another route. PMC10783162 (ethyl cinnamates by a microwave reaction with K₂CO₃ in ethanol, per the search summary) could not be read: PMC returned a browser check; its conditions would differ anyway. A patent "General Procedure D" (NaH, THF, 0 °C to rt) was seen only as a search summary and not used. Wikipedia's article on the reaction names no specific aldehyde with NaH and THF.
- **Changes to the example:** None.

## Example 2: cyclohexanone → ethyl 2-cyclohexylideneacetate

- **Sources added:** Org. Synth. 1965, 45, 44, "ETHYL CYCLOHEXYLIDENEACETATE" (10.15227/orgsyn.045.0044). Exact; not read (chosen from its title).
- **What the source says:** Nothing was read from the procedure. Wikipedia's "Horner–Wadsworth–Emmons reaction" cites the same volume and page (Wadsworth, W. S., Jr.; Emmons, W. D. Organic Syntheses, Vol. 45, p. 44 (1965)) at "William S. Wadsworth and William D. Emmons further defined the reaction", which is why the title is taken to be this reaction.
- **Considered and rejected:** A patent that makes this compound with NaH in diethyl ether (33% yield) was seen only as a search summary and not used.
- **Changes to the example:** None.

## Needs a person

Org. Synth. 1965, 45, 44 should be read to confirm the base and solvent of example 2 (the example says NaH in dry THF; this wasn't confirmed). Wikipedia says "The stereoselectivity of the Horner–Wadsworth–Emmons reaction of ketones is poor to modest", which doesn't affect example 2 (no E/Z isomers) but is worth knowing for the rest of the file.

*Limits of this search: the session's web-search budget ran out partway, and pmc.ncbi.nlm.nih.gov began answering with a browser check, so several open-access papers found by search could not be read.*
