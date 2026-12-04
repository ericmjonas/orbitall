# Fable 5.2: decisions on the reviews of lialh4-amide-reduction

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/lialh4-amide-reduction.yaml`](../../reactions/v1/lialh4-amide-reduction.yaml), and what it changed
in [`reactions/v2/lialh4-amide-reduction.yaml`](../../reactions/v2/lialh4-amide-reduction.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary, steps: the iminium path and "tertiary amine" fit only tertiary amides. | accepted | Step 1 says the steps are for a tertiary amide; the summary says each amide class gives the matching amine. | high |
| 2 | Astra E2 | examples[1].notes: "removes the N–H protons" implies both go first; "least clean" is too strong. | accepted | Now one N–H proton, with the extra hydride it costs. Dropped "least clean". | high |
| 3 | Astra E3 | competes_with[0]: too little LiAlH₄ doesn't give the aldehyde. | accepted | It leaves unreacted amide. The entry now says aldehyde needs a less reactive hydride donor. | high |
| 4 | Astra E4 | steps[3], reagents: Fieser workup is water, NaOH, then water; "destroys the aluminum salts" is wrong. | accepted | Workup given in full; it destroys leftover hydride and makes filterable aluminum solids. Kept the `proton-transfer` tag. | high |
| 5 | Astra E5 | fails_when[0]: other reducible groups don't make the amide reduction fail. | accepted | Reworded as a chemoselectivity limit. | high |
| 6 | Astra E6 | evidence[1]: the aldehyde result doesn't directly show the LiAlH₄ intermediate. | accepted | Softened to "fits ... not a direct observation". Also changed "at low temperature" to "in the cold". | high |
| 7 | Astra S1 | Say which bond breaks (C–O), and how the ester differs. | accepted | Added to step 2. | high |
| 8 | Astra S2 | Add that both products are achiral and need no descriptors. | rejected | Nothing in the file suggests otherwise. | high |
| 9 | Astra S3 | safety: H₂ also forms in the quench, even for tertiary amides. | accepted | Added one sentence; it also keeps evidence[0] from being misread. | high |
| 10 | Astra S4 | related acid-chloride-aminolysis note: it's the two-step sequence that avoids overalkylation. | accepted | Note reworded. | high |
| 11 | Astra U1 | examples[1].notes: the "imine-like N–Al species" isn't verified. | partly accepted | Kept as the textbook picture (Clayden), reworded as "a C=N species with aluminum on nitrogen". | medium |

## Needs a person

- The intermediate in the primary-amide path (N-metalated imine, or a nitrile in some accounts) is drawn differently in different textbooks. Check against the course text.

## Outside this file

None.
