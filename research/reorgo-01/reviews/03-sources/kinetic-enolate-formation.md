# Sources for kinetic-enolate-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/kinetic-enolate-formation.yaml`](../../reactions/v3/kinetic-enolate-formation.yaml). Not checked by a
person.*

## Example 1: 2-methylcyclohexanone + LDA, then Me₃SiCl → 6-methyl-1-(trimethylsilyloxy)cyclohex-1-ene

- **Sources added:** Org. Synth. 1972, 52, 39, "THE FORMATION AND ALKYLATION OF SPECIFIC ENOLATE ANIONS FROM AN UNSYMMETRICAL KETONE: 2-BENZYL-2-METHYLCYCLOHEXANONE AND 2-BENZYL-6-METHYLCYCLOHEXANONE" (doi 10.15227/orgsyn.052.0039): analogous, not read. LibreTexts (OpenStax) 22.7, "Alkylation of Enolate Ions": analogous, read.
- **What the source says:** LibreTexts: "alkylation of 2-methylcyclohexanone occurs primarily at C6 (secondary) rather than C2 (tertiary)"; its figure gives LDA in THF, then methyl iodide, with 2,6-dimethylcyclohexanone (56 percent) and 2,2-dimethylcyclohexanone (6 percent). No temperature.
- **Considered and rejected:** Org. Synth. 1999, 76, 239 (2-benzyl-6-methylcyclohexanone via manganese enolates): a different metal. Org. Synth. 1987, 65, 1, "ACETONE TRIMETHYLSILYL ENOL ETHER": a symmetrical ketone, so no regiochemistry. Wikipedia, "Silyl enol ether" and "Enolate": LDA and Me₃SiCl at −78 °C give the less substituted silyl enol ether of "an unsymmetrical ketone", without naming this one. PMC13186284 (kinetic enolates of cycloalkanones) could not be opened, and PMC11034822 was not tried.
- **Changes to the example:** None.

## Needs a person

No read source runs the silylation itself. Org. Synth. 52, 39 is worth reading: its title promises both enolates of 2-methylcyclohexanone, and it may make the silyl enol ethers on the way. Wikipedia's "Thermodynamic and kinetic reaction control" cites House's papers for this ketone (J. Org. Chem. 1965, 30, 1341, and 1968, 33, 935); they weren't read. The session's web-search budget ran out partway through, and pmc.ncbi.nlm.nih.gov started answering with a browser check, so no primary paper could be searched for or read after that.
