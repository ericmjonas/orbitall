# Sources for wittig-reaction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/wittig-reaction.yaml`](../../reactions/v3/wittig-reaction.yaml). Not checked by a
person.*

## Example 1: cyclohexanone → methylenecyclohexane

- **Sources added:** Org. Synth. 1960, 40, 66, "METHYLENECYCLOHEXANE" (doi 10.15227/orgsyn.040.0066): exact, not read. LibreTexts (OpenStax) 19.11, "Nucleophilic Addition of Phosphorus Ylides - The Wittig Reaction": exact, read.
- **What the source says:** LibreTexts: the Wittig reaction of cyclohexanone with methylenetriphenylphosphorane (scheme: in THF) "yields only the single alkene product methylenecyclohexane", while "addition of methylmagnesium bromide to cyclohexanone, followed by dehydration with POCl3" "yields a roughly 9 : 1 mixture of two alkenes". Wikipedia's "Methylenecyclohexane" ties the Org. Synth. procedure (Wittig and Schoellkopf) to the Wittig route.
- **Considered and rejected:** Org. Synth. 1959, 39, 40, "METHYLENECYCLOHEXANE AND N,N-DIMETHYLHYDROXYLAMINE HYDROCHLORIDE": the same product by another reaction. Patents in a search summary use this salt with n-BuLi in THF on substituted cyclohexanones; not read.
- **Changes to the example:** None.

## Example 2: benzaldehyde + ethylidene ylide → (Z)-prop-1-en-1-ylbenzene

- **Sources added:** None.
- **What the source says:** Nothing was read that runs this.
- **Considered and rejected:** PMC10924042 (Z/E selectivity in Wittig olefination), PMC3894822 and PMC5870152 came up in a search, but PMC couldn't be opened. Org. Synth. searches for ethylidene Wittig reagents found nothing that fits.
- **Changes to the example:** None.

## Example 3: benzaldehyde + Ph₃P=CHCO₂Et → ethyl (E)-cinnamate

- **Sources added:** None.
- **What the source says:** Nothing was read that runs this.
- **Considered and rejected:** Org. Synth. 1929, 9, 38, "ETHYL CINNAMATE": names the product, but a 1929 procedure can't be a Wittig reaction. Beilstein J. Org. Chem. 2015, 11, 2245 (doi 10.3762/bjoc.11.243), read: uses the same ylide on other aldehydes made enzymatically (the solvent for that step isn't stated), with no benzaldehyde example. PMC6916367 (benzaldehyde with this ylide in 4-MeTHP, per a search summary) couldn't be opened.
- **Changes to the example:** None.

## Needs a person

Org. Synth. 40, 66 is worth reading to confirm the base and solvent in example 1: the example has n-BuLi in THF, and LibreTexts names butyllithium only in general. Example 1's note says dehydration with acid; LibreTexts makes the comparison with POCl₃ and gives about 9 : 1. PMC6916367 looks like a real source for example 3, and PMC10924042 for example 2, once PMC can be read. The session's web-search budget ran out partway through, and pmc.ncbi.nlm.nih.gov started answering with a browser check, so no primary paper could be searched for or read after that.
