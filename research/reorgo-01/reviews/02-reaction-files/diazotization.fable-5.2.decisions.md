# Fable 5.2: decisions on the reviews of diazotization

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/diazotization.yaml`](../../reactions/v1/diazotization.yaml), and what it changed
in [`reactions/v2/diazotization.yaml`](../../reactions/v2/diazotization.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1 | steps[0]: two proton transfers tagged as one, and H₂O–N=O⁺ puts the charge on the wrong oxygen | accepted | Now [proton-transfer, proton-transfer], via HO–N=O, giving H₂O⁺–N=O. | high |
| 2 | Gemini E2, Astra S2 | steps[4]: two proton transfers tagged as one, and their order isn't given | accepted | Now two primitives: acid protonates the nitroso oxygen, then water removes N–H. | high |
| 3 | Gemini E3 | examples[0].reagents: the acid goes in before the nitrite | accepted | Standard practice, and the schema asks for addition order. | high |
| 4 | Gemini E4, Astra E3 | competes_with[0]: free aniline attacks the diazonium ion through nitrogen, giving a triazene, not an azo compound | accepted | Diazoaminobenzene is the known product. Kept ring coupling as a possibility for activated arylamines. | high |
| 5 | Gemini E5, Astra E5 | related: diazonium-to-phenol should be next-step, not contrast | accepted | It uses this reaction's product, like the Sandmeyer reaction. The note says it's also a side reaction. | high |
| 6 | Gemini E6, Astra S1 | the formal charge belongs on the ring-bound nitrogen (Ar–N⁺≡N); drop the via on the last step | accepted | Correct Lewis structure. The diazonium ion is the product, so the via is gone and the text names it. Also added Astra's atom mapping to outcome. | high |
| 7 | Astra E1 | summary/steps: free NO⁺ isn't always the nitrosating agent | partly accepted | Kept the NO⁺ mechanism that textbooks draw, and said that N₂O₃ or NOCl can carry NO⁺ in dilute aqueous acid (Hughes, Ingold and Ridd). | high |
| 8 | Astra E2 | evidence[0]: the rate law isn't universal | accepted | Qualified it, and added the second-order dependence on HNO₂ in dilute acid as evidence for N₂O₃. | medium |
| 9 | Astra E4 | fails_when[0]: a carbocation and the full product list aren't obligatory | partly accepted | Now "usually giving a mixture of substitution, elimination and rearranged products". | medium |
| 10 | Astra E6 | safety: "many" N-nitrosamines, not all | accepted | Accurate and costs nothing. | high |
| 11 | Astra S3 | examples/summary: one equivalent of nitrite; "stable for a while" overpromises | partly accepted | "For a while at 0–5 °C … used at once" is already cautious. Only changed "are stable" to "last". | medium |
| 12 | Astra S4 | competes_with[1]: say water supplies the oxygen | accepted | One phrase. | high |
| 13 | Astra S5 | fails_when[1]: say why secondary amines stop at the nitrosamine | accepted | No N–H is left to move to oxygen. | high |
| 14 | Astra S6 | evidence/safety: isolable salts are evidence for the product only, and aren't safe | rejected | The safety section already covers dry salts. | medium |
| 15 | Gemini S1 | related: add the iodide, Balz–Schiemann and deamination reactions | accepted | All three exist and use this reaction's product. | high |
| 16 | Gemini S2 | steps[2], [3], [5]: name the N-nitrosoammonium ion, the base and Ar–N=N–OH₂⁺ | accepted | Added a via to step 3, water as the base, and the formula in step 6's text. | high |
| 17 | Gemini S3 | fails_when: add tertiary amines | accepted | Tertiary arylamines such as N,N-dimethylaniline are C-nitrosated at the para position. | high |

## Needs a person

- Row 8: the new evidence item says the rate is second order in nitrous acid in dilute acid. This is from memory of the Hughes–Ingold–Ridd work, not checked against a source.

## Outside this file

- Gemini: the six downstream diazonium files link here with `uses`, while this file links out with `next-step`. The pair should be made consistent across the set.
- Gemini (vocabulary): `nucleophilic-addition` doesn't cover attack on N≡O⁺, so `cation-capture` is used; nothing fits attack on neutral NOCl or N₂O₃. `outcome` has no chemoselectivity field for the amine classes.
