# Sources for eas-sulfonation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/eas-sulfonation.yaml`](../../reactions/v3/eas-sulfonation.yaml). Not checked by a
person.*

## Example 1: benzene → benzenesulfonic acid

- **Sources added:** 
  - Wikipedia, "Benzenesulfonic acid". Secondary. Match: close (concentrated, not fuming, sulfuric acid). Read.
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 16.2, "Other Aromatic Substitutions". Secondary. Match: analogous (a statement about aromatic rings in general). Read.
- **What the source says:** 
  - Wikipedia, Preparation: "Benzenesulfonic acid is prepared from the sulfonation of benzene using concentrated sulfuric acid".
  - LibreTexts: "Aromatic rings can be sulfonated by reaction with so-called fuming sulfuric acid"; the electrophile "is either" HSO₃⁺ or neutral SO₃, depending on the conditions.
- **Considered and rejected:** 
  - Org. Synth. title searches ("benzenesulfonic acid", "sodium benzenesulfonate") found no procedure for it.
  - Wikipedia, "Aromatic sulfonation": general only ("heating the aromatic compound with sulfuric acid").
- **Changes to the example:** None.

## Example 2: benzenesulfonic acid → benzene

- **Sources added:** 
  - Wikipedia, "Benzenesulfonic acid". Secondary. Match: close (heated water near 200 °C; no added acid or steam mentioned). Read.
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 16.2. Secondary. Match: analogous (general statement). Read.
- **What the source says:** 
  - Wikipedia, Reactions: "Benzenesulfonic acid and related compounds undergo desulfonation when heated in water near 200 °C." The same article also says "The sulfonation is reversed above 220 °C."
  - LibreTexts: "Sulfonation is favored in strong acid, but desulfonation is favored in hot, dilute aqueous acid."
- **Considered and rejected:** 
  - None.
- **Changes to the example:** None.

## Needs a person

- Wikipedia gives a temperature for the desulfonation of benzenesulfonic acid itself (near 200 °C, or above 220 °C), which is much hotter than "heated, with steam" suggests. The sources don't contradict the example, so it wasn't changed, but a person may want to add the temperature.
- Wikipedia makes benzenesulfonic acid with concentrated sulfuric acid; the example uses fuming sulfuric acid, as OpenStax does. Both are standard.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
