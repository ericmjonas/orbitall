# Sources for balz-schiemann-reaction

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/balz-schiemann-reaction.yaml`](../../reactions/v3/balz-schiemann-reaction.yaml). Not checked by a
person.*

## Example 1: 4-methylaniline → 4-fluorotoluene

- **Sources added:** Wikipedia, "Balz–Schiemann reaction": close, read. Org. Synth. 1933, 13, 52, "p-FLUOROBENZOIC ACID" (doi 10.15227/orgsyn.013.0052): analogous, not read. ACS Omega 2021, 6, 21595 (doi 10.1021/acsomega.1c02825, read on PMC as PMC8388107): analogous, read.
- **What the source says:** Wikipedia: "4-Fluorotoluene is made in ~89% yield by Balz–Schiemann reaction on p-toluidine." (cited to Yu et al., Tetrahedron Lett. 2013, a continuous-flow procedure, not read). Also: the salt is prepared "by diazotization using NaNO2 and fluoroboric acid (aq. HBF4)", and "The isolated diazonium tetrafluoroborate is then heated to temperatures up to 200 °C", mixed with sand or slurried in paraffin. ACS Omega, experimental, procedure A: "a sealed tube was charged with aryldiazonium tetrafluoroborate (1, 0.5 mmol) and solvent (2 or 4 mL, PhCl or hexane)" and "The mixture was heated at 60–90 °C until the solid fully disappeared." It says the salts "were synthesized according to the literature".
- **Considered and rejected:** Org. Synth. 1933, 13, 46, "FLUOROBENZENE", and 1938, 18, 20, "4,4'-DIFLUOROBIPHENYL": aryl fluorides, but nothing read ties them to this route, so only the one Wikipedia cites was used. Org. Synth. has no p-fluorotoluene title. LibreTexts (OpenStax) 24.8 doesn't cover fluorides. PMC2953275 (a C–F bond formation review) was not opened.
- **Changes to the example:** None.

## Needs a person

Wikipedia's 89% for this substrate comes from a continuous-flow paper (Yu et al., Tetrahedron Lett. 2013), so no read source runs the classic dry-salt procedure on 4-methylaniline. Wikipedia says the salt is usually heated mixed with sand or slurried in paraffin, and the ACS Omega paper heats it in chlorobenzene or hexane; the example and the file's steps say the dry salt is heated without solvent. That's the classic description, but a person may want to mention the diluent. The WebFetch summary found no 4-methylbenzenediazonium entry in the ACS Omega paper; its substrate table wasn't checked by eye.
