# Sources for electrocyclic-4pi-thermal

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/electrocyclic-4pi-thermal.yaml`](../../reactions/v3/electrocyclic-4pi-thermal.yaml). Not checked by a
person.*

## Example 1: cis-3,4-dimethylcyclobut-1-ene → (2E,4Z)-hexa-2,4-diene

- **Sources added:** LibreTexts (OpenStax) 30.3, "Stereochemistry of Thermal Electrocyclic Reactions": exact, read. Wikipedia, "Electrocyclic reaction": exact, read.
- **What the source says:** LibreTexts: "cis-3,4-Dimethylcyclobutene yields (2E,4Z)-2,4-hexadiene". Wikipedia, classical examples: "The cis isomer exclusively yields cis,trans-hexa-2,4-diene whereas the trans isomer gives the trans,trans diene", cited to Winter, Tetrahedron Lett. 1965, 6, 1207. Neither gives a temperature.
- **Considered and rejected:** Org. Synth. 1986, 64, 50, "CYCLOBUTENE": makes the parent ring, not its opening. No Org. Synth. title names a dimethylcyclobutene.
- **Changes to the example:** None.

## Example 2: trans-3,4-dimethylcyclobut-1-ene → (2E,4E)-hexa-2,4-diene

- **Sources added:** The same two pages: both exact, read.
- **What the source says:** LibreTexts: "trans-3,4-dimethylcyclobutene yields (2E,4E)-2,4-hexadiene by conrotatory opening". Wikipedia: as quoted for example 1.
- **Considered and rejected:** None.
- **Changes to the example:** None.

## Needs a person

Both sources are secondary. The primary paper is Winter, Tetrahedron Lett. 1965, 6, 1207 (doi 10.1016/S0040-4039(01)83997-6, as given by Wikipedia; not read and not checked with orgsyn.py). It would give the temperature, which the file leaves out.
