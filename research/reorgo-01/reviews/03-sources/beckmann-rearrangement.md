# Sources for beckmann-rearrangement

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/beckmann-rearrangement.yaml`](../../reactions/v3/beckmann-rearrangement.yaml). Not checked by a
person.*

## Example 1: (E)-acetophenone oxime → acetanilide

- **Sources added:** None.
- **What the source says:** No source was read for this example.
- **Considered and rejected:** Wikipedia, Beckmann rearrangement: it lists phosphorus pentachloride among the reagents and has a figure on acetophenone oxime, but for a computed acid-catalyzed mechanism, not PCl₅ in ether. Org. Synth. title searches for "acetophenone oxime" and "Beckmann rearrangement" found no procedure for it (the hits were other rearrangements, and BENZOPHENONE OXIME, which only makes an oxime). The session's web-search limit ran out partway through this batch, so later searching was only Crossref title searches and fetches of pages already found.
- **Changes to the example:** None.

## Example 2: cyclohexanone oxime → caprolactam

- **Sources added:** Wikipedia, Caprolactam: close, read. Wikipedia, Beckmann rearrangement: close, read.
- **What the source says:** Caprolactam, on production: "Treatment of this oxime with acid induces the Beckmann rearrangement to give caprolactam (3)"; "The immediate product of the acid-induced rearrangement is the bisulfate salt of caprolactam."; "This salt is neutralized with ammonia to release the free lactam and cogenerate ammonium sulfate". Beckmann rearrangement: "The archetypal Beckmann rearrangement is the conversion of cyclohexanone to caprolactam via the oxime." and "Sulfuric acid is the most commonly used acid for commercial caprolactam production". Neither page mentions oleum or a temperature.
- **Considered and rejected:** Org. Synth. 2002, 79, 165 (ε-caprolactam by photo-induced ring expansion of an azide): a different reaction. Org. Synth. 1988, 66, 185 (2-propyl-1-azacycloheptane from cyclohexanone oxime): its product is an amine, not the lactam, and the title doesn't name the reaction. Patent snippets from a web search gave 60–130 °C for the oleum process, but patents weren't read.
- **Changes to the example:** None.

## Needs a person

- Example 1 has no source. The conditions (PCl₅ in Et₂O, then water) are the classic ones, but nothing read confirms them for acetophenone oxime.
- Example 2: "oleum" and "heat" are not confirmed by a read source. Search snippets of patents suggest about 70–100 °C with cooling, since the reaction is exothermic; a person could check whether "heat" is the right word.
- Org. Synth. 1988, 66, 185 may be worth reading as a Beckmann-type ring expansion of cyclohexanone oxime.
