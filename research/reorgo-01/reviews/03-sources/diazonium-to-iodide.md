# Sources for diazonium-to-iodide

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/diazonium-to-iodide.yaml`](../../reactions/v3/diazonium-to-iodide.yaml). Not checked by a
person.*

## Example 1: 4-bromoaniline → 1-bromo-4-iodobenzene

- **Sources added:** (1) Wikipedia, "1-Bromo-4-iodobenzene". Match: close. Read: yes. (2) OpenStax Organic Chemistry, section 24.8, on LibreTexts. Match: analogous (aniline to iodobenzene, with NaI). Read: yes.
- **What the source says:** Wikipedia, Preparation section: "In one laboratory route to 1-bromo-4-iodobenzene, 4-bromoaniline is treated with concentrated sulfuric acid and sodium nitrite to form the diazonium salt, which is then treated with potassium iodide to form 1-bromo-4-iodobenzene." It cites J. Am. Chem. Soc. 2009, 131, 1780 (doi 10.1021/ja805102d), which was not read. OpenStax 24.8: "Aryl iodides can be prepared by direct reaction with NaI without using a copper(I) salt."
- **Considered and rejected:** Org. Synth. "IODOBENZENE" (1939, 19, 55 and 1929, 9, 46), "p-IODOBENZOIC ACID", "m-IODOBENZOIC ACID", "o-IODOPHENOL" and "p-IODOPHENOL": the titles don't show that the route is a diazonium salt with iodide, so none is cited. Searches for "p-bromoiodobenzene" and "bromoiodobenzene" found nothing. PMC2959700 diazotizes 4-bromoaniline but couples the salt with ferrocene. Two patents with similar iodinations (other anilines) appeared in a search summary and were not read.
- **Changes to the example:** None.

## Needs a person

- The example's temperatures (0–5 °C, then warming) have no read source.
- Wikipedia says concentrated sulfuric acid; the example says aqueous H₂SO₄. I didn't change the example, because Wikipedia is a secondary source and its cited paper was not read. The JACS paper would settle it.
- OpenStax 24.8 says that these replacements "occur through radical rather than polar pathways", which agrees with the file's mechanism.
- Org. Synth. IODOBENZENE (1939, 19, 55) and p-IODOPHENOL (1935, 15, 39) may well be diazonium–iodide procedures. Someone who can read them could add them as analogous sources.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
