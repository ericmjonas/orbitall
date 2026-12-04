# Fable 5.2: decisions on the reviews of epoxide-opening-grignard

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/epoxide-opening-grignard.yaml`](../../reactions/v1/epoxide-opening-grignard.yaml), and what it changed
in [`reactions/v2/epoxide-opening-grignard.yaml`](../../reactions/v2/epoxide-opening-grignard.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra S1 | summary: "an alcohol two carbons away" is ambiguous; reagents not named | accepted | Now says the OH is on the next carbon (R–C–C–OH) and names RMgX and R₂CuLi. | high |
| 2 | Gemini E2, Astra E3 | steps[0]: magnesium only, though example 2 uses a cuprate | accepted | Step and intermediate now cover lithium too. Mentioned that a cuprate delivers carbon through copper, without adding steps. | high |
| 3 | Gemini E2(a) | One RMgX can't both coordinate oxygen and attack from the back | partly accepted | The new wording doesn't imply one molecule does both, but doesn't claim two either. | medium |
| 4 | Gemini E3 | Links from grignard-addition, cuprate-conjugate-addition and grignard-formation don't match | rejected here | Gemini agrees this file's links are right; the fixes are in other files. See Outside this file. | high |
| 5 | Astra E1 | outcome.regiochemistry: "less hindered" is the rule, "less substituted" the usual case | accepted | Correct, and example 2 has two equal carbons. | high |
| 6 | Astra E2 | "Cyclic epoxides give trans products": every epoxide is cyclic | accepted | Now "epoxide fused to another ring", in outcome and evidence. | high |
| 7 | Astra E4 | fails_when[0]: an acidic proton uses up reagent; it isn't a categorical failure | accepted | Reworded with the remedy. | high |
| 8 | Gemini S1 | Add links to epoxide-opening-acidic and epoxidation | accepted | Both are close neighbors. Skipped the Sharpless link. | high |
| 9 | Gemini S2 | Note catalytic CuI with Grignard reagents; add 0 °C for the cuprate | accepted | Copper(I) catalysis is standard practice; no loading given. 0 °C is a usual cuprate condition. | medium |
| 10 | Gemini S3 | fails_when: carbonyl groups react with the Grignard reagent first | accepted | Shortened. | medium |
| 11 | Gemini S4, Astra S6 | evidence: add connectivity and enantiopurity evidence | accepted | Used example 1 for both. Left out the cis/trans-disubstituted epoxide claim. | high |
| 12 | Gemini S5, Astra S4 | safety: ethylene oxide is a carcinogen; ether fire hazard | accepted | Both true and brief. | high |
| 13 | Astra S2 | Show the CIP check for example 1 | rejected | I checked it: (R) → (R) is right (O > CH₂ > CH₃ > H before and after). Not needed in the file. | high |
| 14 | Astra S3 | Explain why example 2's product is racemic | accepted | Cyclohexene oxide is meso; either carbon is attacked equally. Added without the CIP detail. | high |
| 15 | Astra S5, U1 | The MeMgBr/cyclohexene oxide by-product claim is unverified | partly accepted | Generalized to "Grignard reagents … can give by-products". See Needs a person. | medium |

## Needs a person

- examples[1].notes: ring-contracted and halohydrin by-products from Grignard reagents and cyclohexene oxide are in the older literature, as I recall; confirm, or find a cleaner reason for using the cuprate.
- examples[1].temperature: 0 °C is typical for Me₂CuLi in ether, not taken from a specific procedure.
- fails_when[1]: "cuprates leave ketones and esters alone much more often" is a rule of thumb.

## Outside this file

- Gemini E3: grignard-addition links here as `variant` (should be `contrast`); cuprate-conjugate-addition has no link back; grignard-formation links here as `step-of` (should be `next-step`).
- Gemini (schema): there's no primitive for Lewis acid coordination, and cuprate opening could be written as oxidative addition then reductive elimination.
