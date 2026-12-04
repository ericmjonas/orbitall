# Sources for mannich-reaction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/mannich-reaction.yaml`](../../reactions/v3/mannich-reaction.yaml). Not checked by a
person.*

## Example 1: acetophenone + formaldehyde + dimethylamine hydrochloride → 3-(dimethylamino)-1-phenylpropan-1-one hydrochloride

- **Sources added:** (1) Org. Synth. 1943, 23, 30, "b-DIMETHYLAMINOPROPIOPHENONE HYDROCHLORIDE" (10.15227/orgsyn.023.0030): exact, not read. (2) Toxicol. Int. 2013, 20, 268 (10.4103/0971-6580.121680, open on PMC as PMC3877495): exact, read.
- **What the source says:** Toxicol. Int. paper, experimental section, general procedure: "A mixture of the methylketone (0.20 mol), dimethylamine hydrochloride (0.20 mol), paraformaldehyde (0.25 mol), and concentrated HCl (0.50 mL), in 30 mL of 95% ethanol, was refluxed for 3 h." Product 1b: "β-dimethylaminopropiophenone hydrochloride (1b). White solid, mp = 166°C; yield (%) =53". This matches the example's reagents, solvent and temperature.
- **Considered and rejected:** Sci. World J. 2014 (10.1155/2014/357403, PMC3913509): read; "acetophenone derivative 4a–c (200 mmol), dimethylamine hydrochloride (270 mmol), and paraformaldehyde (90 mmol)" refluxed in absolute ethanol with concentrated HCl for two hours. It agrees, but never says that 4a is acetophenone itself or names the Mannich base, so it was left out. Sci. Rep. 2021 (10.1038/s41598-021-92975-6): the Mannich step is on 4-acetylbenzoic acid in isopropanol.
- **Changes to the example:** None.

## Example 2: cyclohexanone → (±)-2-[(dimethylamino)methyl]cyclohexan-1-one hydrochloride

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Org. Synth. search for "dimethylaminomethyl cyclohexanone" found nothing. Org. Synth. 1979, 59, 153 (a Mannich reaction with a preformed iminium trifluoroacetate on 3-methyl-2-butanone): different reagent and ketone. A web search for this compound's preparation was declined by the search tool, because the compound is an intermediate for a controlled drug; I did not pursue it.
- **Changes to the example:** None.

## Needs a person

- The Toxicol. Int. general procedure says "the methylketone" and names product 1b, but not acetophenone. The product leaves no real doubt, but a person may want to confirm.
- Org. Synth. 23, 30 is the classic procedure for example 1 and worth reading.
- Example 2 has no source.
