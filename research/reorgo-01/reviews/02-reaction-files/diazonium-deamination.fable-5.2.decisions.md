# Fable 5.2: decisions on the reviews of diazonium-deamination

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diazonium-deamination.yaml`](../../reactions/v1/diazonium-deamination.yaml), and what it changed
in [`reactions/v2/diazonium-deamination.yaml`](../../reactions/v2/diazonium-deamination.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | `steps[0]` calls electron transfer from the chain's phosphorus radical "initiation". | accepted | That is propagation, and is already step 4. Initiation now names only a trace donor. | high |
| 2 | Gemini E2, Astra S2 | The steps drop a charge and never say what H₃PO₂ becomes. | accepted | Added the phosphorus cation and its capture by water to give H₃PO₃ (Kornblum's chain), with the overall equation. | high |
| 3 | Gemini E3, Astra S5 | The `eas-ortho-para-activator` link should be `previous-step`. | accepted | The note itself describes an earlier step. | high |
| 4 | Astra E2, Gemini S3 | `fails_when`: alkylamines do form diazonium ions; they just fall apart. | accepted | Correct. Rewrote the entry. | high |
| 5 | Astra E3 | "Can't give the 1,3,5 pattern" is too absolute. | accepted | Now "isn't a route to". | high |
| 6 | Astra E4 | The `sandmeyer-reaction` link should be `contrast`, and Cl comes from copper chloride, not Cl atoms. | partly accepted | Kept `variant`: both replace N₂⁺ through the aryl radical with a different reagent. Fixed the note to say Cl comes from a copper chloride. | medium |
| 7 | Astra S1 | The diazenyl radical needn't be a distinct intermediate. | partly accepted | Kept the two steps, which is how it's drawn, and said N₂ leaves "at once". | medium |
| 8 | Gemini S1 | Add `safety`. | accepted | Dry diazonium salts and gas evolution are the real hazards. | high |
| 9 | Gemini S2 | Add chain evidence: catalysis by one-electron reagents, inhibition by quinones, radical clocks. | partly accepted | Added catalysis by oxidizing agents and inhibition, from Kornblum's 1950 work. Left out the radical clock, which I can't place. | medium |
| 10 | Astra U1 | The labeling experiment in `evidence[0]` can't be confirmed as written. | accepted | A web search found the paper's title, "The Hypophosphorous Acid Deamination of Diazonium Salts in Deuterium Oxide" (J. Am. Chem. Soc. 1950, via a Scilit reference list), and that deuterohypophosphorous acid is used to label arenes. The work was done in D₂O, so I removed "and not from water". | medium |
| 11 | Gemini S4, Astra S3 | 2,4,6-Tribromoaniline doesn't dissolve in water; real procedures use strong acid and acetic acid. | partly accepted | Changed the solvent to "aqueous acid" and added a general note. Didn't add Gemini's specific procedure or pKa, which I can't confirm. | medium |
| 12 | Gemini S5 | Name the radical as phosphorus-centered. | accepted | Avoids reading H₂PO₂· as an oxygen radical. | high |
| 13 | Gemini S6 | Give a reason with "Not applicable." | accepted | The schema asks for one. | high |
| 14 | Gemini S7 | Add biaryl, Sandmeyer and azo coupling side reactions. | rejected | Minor here, and not what a student is examined on. | medium |
| 15 | Gemini S8 | Add links to `diazonium-to-phenol`, `nitroarene-reduction`, `eas-halogen-director`, `diazonium-to-iodide`. | partly accepted | Added the first two. | high |
| 16 | Astra S4 | Explain the renumbering of the product. | rejected | The name is right and the note already makes the point. | high |

## Needs a person

- Row 10: read Alexander and Burge (J. Am. Chem. Soc. 1950, 72, 3100) and say exactly what the labeling experiment showed about P–H against solvent as the hydrogen source.
- Row 9: confirm the wording of Kornblum, Cooper and Taylor (J. Am. Chem. Soc. 1950, 72, 3013): I recall catalysis by traces of oxidizing agents and inhibition by quinones.
- Row 11: choose real conditions for the tribromoaniline example, or a more soluble substrate.

## Outside this file

- Gemini S8: `diazotization`, `sandmeyer-reaction`, `eas-ortho-para-activator` and `eas-bromination` don't link back to this file.
- Gemini (schema fit): the vocabulary has no primitive for a radical losing a small molecule (β-scission). Loss of N₂ from Ar–N=N· is tagged `homolysis` here.
