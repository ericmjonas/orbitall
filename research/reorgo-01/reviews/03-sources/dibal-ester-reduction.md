# Sources for dibal-ester-reduction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/dibal-ester-reduction.yaml`](../../reactions/v3/dibal-ester-reduction.yaml). Not checked by a
person.*

## Example 1: methyl dodecanoate → dodecanal

- **Sources added:** None.
- **What the source says:** Nothing.
- **Considered and rejected:** Crossref has no Org. Synth. title with "dodecanal", and none that plainly reduces an ester to an aldehyde with DIBAL-H. The search found no open paper that runs this reduction on a simple fatty ester; a flow-chemistry paper used 3 equiv at −40 °C, which is a different point. Wikipedia's "Diisobutylaluminium hydride" gives no conditions, and says "the reduction of esters to aldehydes is infamous for often producing large quantities of alcohols", which agrees with the file's warning.
- **Changes to the example:** None.

## Example 2: δ-valerolactone → oxan-2-ol

- **Sources added:** Tetrahedron 2017, 73, 1820 (10.1016/j.tet.2017.02.031), read on PMC (PMC5621746). Analogous (a TBS-protected lactone, the paper's compound 15); read.
- **What the source says:** "To a stirred solution of the TBS protected lactone 15 (1 g, 4.34 mmol) in dichloromethane (10 mL) at −78 °C was added DIBAL-H (5.2 mL, 5.2 mmol) under argon atmosphere and stirred at the same temperature for 2 h. After this period, the reaction mixture was quenched by the addition of MeOH (3 mL) and warm to 23 °C. Then, Saturated aqueous solution of sodium potassium tartarate was added" (Experimental section, procedure for compound 20). The crude lactol is acetylated without being isolated.
- **Considered and rejected:** Wikipedia's "Diisobutylaluminium hydride" says only "DIBAL reduces lactones to hemiacetals". PMC4975962 and PMC11957373 (other lactone reductions) were seen only as search summaries.
- **Changes to the example:** None. The source uses about 1.2 equiv, MeOH and Rochelle salt; the example says 1.0 equiv and "aqueous workup", and was left alone because the substrate differs.

## Needs a person

No source for either example's own substrate. The read procedure's quench (MeOH at −78 °C, then Rochelle salt at rt) is the one example 1 describes, but on a lactone. The ring size of the paper's lactone 15 wasn't checked.

*Limits of this search: the session's web-search budget ran out partway, and pmc.ncbi.nlm.nih.gov began answering with a browser check, so several open-access papers found by search could not be read.*
