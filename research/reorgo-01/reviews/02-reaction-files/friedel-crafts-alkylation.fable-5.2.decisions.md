# Fable 5.2: decisions on the reviews of friedel-crafts-alkylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/friedel-crafts-alkylation.yaml`](../../reactions/v1/friedel-crafts-alkylation.yaml), and what it changed
in [`reactions/v2/friedel-crafts-alkylation.yaml`](../../reactions/v2/friedel-crafts-alkylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E4, Gemini E1 | summary, fails_when[0]: halobenzenes are deactivated but still react | accepted | Now "strongly deactivated", with halobenzenes named as reacting. Left CF₃ out of the list to keep it short. | high |
| 2 | Astra E1, Gemini E2 | steps[0]: not every halide ionizes; "a tertiary halide gives a tert-butyl cation" | accepted | Rewrote: complex first; secondary and tertiary halides ionize; a primary halide reacts directly or shifts as AlCl₄⁻ leaves. Kept the primitives. | high |
| 3 | Astra E2 | steps[1]: "this is the slow step" is too categorical | accepted | Now "usually the slow step". | medium |
| 4 | Astra E3, Gemini E3 | outcome.stereochemistry: the stereocenter isn't "lost"; the product is racemic | accepted | sec-Butylbenzene from 2-chlorobutane is still chiral. Reworded, with "or nearly so" for ion pairing. | high |
| 5 | Astra E5, Astra U1 | evidence[0] and examples[1]: "mainly rearranged" isn't general, and the major/minor order isn't certain | accepted | I recall that the 1-chloropropane ratio changes with temperature, with propylbenzene the main product when cold. Removed the ranking from the example and the evidence. | medium |
| 6 | Astra E6 | evidence[1]: the same product doesn't prove the same carbocation | partly accepted | Changed "because" to "which fits a common carbocation-like electrophile". Kept the general statement. | high |
| 7 | Astra S1, Gemini S1 | outcome.regiochemistry: add selectivity on the ring | accepted | Added the ortho/para rule and the para bias of bulky groups. | high |
| 8 | Gemini S2 | steps[2].primitives: add heterolysis for the Al–Cl bond | rejected | It would differ from the other Friedel–Crafts and halogenation files, and the proton transfer is the event that matters. | medium |
| 9 | Gemini S3 | examples[1]: mark AlCl₃ catalytic; add temperatures | partly accepted | Added "(catalytic)". Didn't add a temperature I can't source; the notes now say the ratio depends on it. | medium |
| 10 | Gemini S4 | evidence: add racemization of chiral halides and kH/kD ≈ 1 | rejected | I'm not sure of the specific experiments for alkylation. The racemization is in the outcome as a prediction. | medium |
| 11 | Gemini S5 | related and safety: add eas-ortho-para-activator and benzylic-oxidation; HCl is evolved | partly accepted | Added eas-ortho-para-activator (as a contrast, not next-step) and the HCl line. Left out benzylic-oxidation. | medium |
| 12 | Astra S2 | Add dry conditions and workup advice | rejected | Lab procedure, not needed here. | high |
| 13 | Astra S3 | examples[1].notes: "reduce the ketone" could mean reduction to the alcohol | accepted | Now says C=O to CH₂, for example by Wolff–Kishner. | high |
| 14 | Astra S4 | related: the Wolff–Kishner note should say it follows acylation | accepted | Reworded the note. | high |

## Needs a person

- Row 5: check the product ratio for benzene, 1-chloropropane and AlCl₃ against a source. My memory is of about 60:40 propylbenzene to isopropylbenzene near −6 °C and the reverse near 35 °C (Ipatieff, Pines and Schmerling, 1940, as quoted in textbooks). v1 called isopropylbenzene "major" without a temperature.

## Outside this file

- Gemini: `carbocation-1-2-shift` has no `step-of` link back to this file.
- Gemini: if `heterolysis` is added to the AlCl₄⁻ deprotonation step, it should be added in `friedel-crafts-acylation` and the halogenation files at the same time.
- Gemini: `steps` can't show the three electrophile paths (free cation, direct attack on the complex, shift with loss of AlCl₄⁻) separately.
