# Sources for tbs-deprotection

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/tbs-deprotection.yaml`](../../reactions/v3/tbs-deprotection.yaml). Not checked by a
person.*

## Example 1: (S)-2-[(tert-butyldimethylsilyl)oxy]octane → (S)-octan-2-ol

- **Sources added:** Org. Synth. 2022, 99, 53 (doi 10.15227/orgsyn.099.0053), "A Convenient Method for the Removal of Tetrabutylammonium Salts from Desilylation Reactions". Analogous (substrate not named in the title), not read.
- **What the source says:** Nothing read.
- **Considered and rejected:** The Kishi paper on a workup for TBAF desilylation (PubMed 17286380): PubMed Central returned a browser check, so it was not read or cited. Org. Lett. 2005, 7, 2405 (PMC2515625), read: it uses TBAF to break C–Si bonds in DMF/THF at 75 °C, a different reaction. Wikipedia's silyl ether page, read: it lists only "TBAF, THF or 1:1 TBAF/AcOH, THF" with no substrate.
- **Changes to the example:** None.

## Example 2: benzyl tert-butyldimethylsilyl ether → benzyl alcohol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Synlett 2017, 28 (doi 10.1055/s-0036-1588350; PMC5509224), read: it removes TBDMS from primary benzylic alcohols with KHF₂ at 60 °C ("At 60 °C, TBDMS ethers of primary benzylic, an allylic, and an unactivated alcohol underwent desilylation reasonably efficiently"). A different fluoride reagent, and the benzyl alcohol case is only in a scheme, so it was not cited.
- **Changes to the example:** None.

## Needs a person

- No read source for either example. Reading Org. Synth. 2022, 99, 53 would give checked TBAF/THF conditions (equivalents, temperature, time) that could be put into example 1 or added as a real example.
- The Synlett DOI above was reported by the page read and was not checked against Crossref, because it is not cited in the YAML.
- The session's web search budget ran out partway through this batch, and Crossref rate-limited the Org. Synth. title searches heavily, so fewer searches were made than planned.
