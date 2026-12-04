# Sources for radical-halogenation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/radical-halogenation.yaml`](../../reactions/v3/radical-halogenation.yaml). Not checked by a
person.*

## Example 1: 2-methylpropane + Br₂ → 2-bromo-2-methylpropane

- **Sources added:** LibreTexts (Malik) 5.5, Selectivity in halogenation of alkanes: exact, read.
- **What the source says:** "Mono-bromination of 2-methylpropane produces to isomeric products, as shown below." (hν is on the arrow.) The page gives the relative reactivity of primary, secondary and tertiary H to bromine as "1:80:1600" and from it predicts about 100% 2-bromo-2-methylpropane. Its table has a slip: it multiplies the primary reactivity by 9 in one row and not in the final ratio (1600/1601). With nine primary H the prediction is about 99.4%, which still fits the example.
- **Considered and rejected:** Org. Synth. search for "tert-butyl bromide" found nothing relevant. LibreTexts (Roberts and Caserio) 4.6: discusses 2-methylbutane, not 2-methylpropane.
- **Changes to the example:** None.

## Example 2: 2-methylpropane + Cl₂ → 1-chloro-2-methylpropane (major) and 2-chloro-2-methylpropane

- **Sources added:** LibreTexts (Malik) 5.5, the same page: exact, read.
- **What the source says:** "Mono-chlorination of 2-methylpropane produces to isomeric products, as shown below." With a relative reactivity of "1:4.5:5.5" the page predicts about 62% 1-chloro-2-methylpropane and 38% 2-chloro-2-methylpropane. This agrees with the example that the primary chloride is the larger share.
- **Considered and rejected:** Other LibreTexts pages turned up by the search disagree with each other: one gives 2-chloro-2-methylpropane and 1-chloro-2-methylpropane "in a 35 : 65 ratio", and another says chlorination gave "predominantly (65%) 2-chloro-2-methylpropane". I saw these only as search snippets and did not read the pages, so they are not cited.
- **Changes to the example:** None.

## Example 3: (S)-1-chloro-2-methylbutane + Cl₂ → (±)-1,2-dichloro-2-methylbutane

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** Nothing: the web search limit ran out before I searched for this experiment.
- **Changes to the example:** None.

## Needs a person

- The source for examples 1 and 2 is a textbook page with predicted percentages, not measurements, and it does not say gas phase.
- LibreTexts pages disagree on whether the primary or the tertiary chloride is the 65% product from 2-methylpropane. The page I read and the usual per-hydrogen ratio both make the primary chloride the major one, as the example says, but a person should check a measured figure.
- Example 3 is a well-known experiment in the literature on radical chlorination, but I found no source I could read. Web search ran out partway through this batch (the session's shared limit), and pmc.ncbi.nlm.nih.gov began answering WebFetch with a browser-check page, so fewer primary papers were read than planned.
