# Fable 5.2: decisions on the reviews of alkene-bromination

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/alkene-bromination.yaml`](../../reactions/v1/alkene-bromination.yaml), and what it changed
in [`reactions/v2/alkene-bromination.yaml`](../../reactions/v2/alkene-bromination.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | outcome.stereochemistry: "cyclic alkenes give the racemic trans dibromide" is too general. | partly accepted | Anti addition gives trans; racemic only follows for an achiral alkene. Reworded briefly instead of using Astra's long text. | high |
| 2 | Astra E2 | competes_with[1]: styrene itself can't show syn addition, since one carbon becomes CH₂Br. | accepted | Correct. Changed the example to (E)-1-phenylpropene and softened to "can form in part". | high |
| 3 | Astra E3, Gemini S4 | related NBS note: low Br₂ concentration alone doesn't cause allylic substitution. | accepted | Radical conditions are needed too. Note now names NBS with light or an initiator. | high |
| 4 | Astra E4, Gemini E1 | related alkyne-double-elimination should be next-step, not contrast. | accepted | The dibromide is that reaction's starting material. | high |
| 5 | Gemini S1, Astra S3 | steps[0]: say the Br lone pair forms the bridge as bromide leaves. | accepted | The third arrow students must draw; also rules out free Br⁺. | high |
| 6 | Gemini S2 | evidence: add trapping by other nucleophiles (chloride, methanol, water). | accepted | Standard textbook evidence for a two-step addition. Left out nitrate and the name "Francis". | high |
| 7 | Gemini S3 | Add fails_when (electron-poor alkenes, arenes, I₂, F₂) and qualify "Cl₂ reacts the same way". | partly accepted | Added electron-poor alkenes and I₂/F₂. Arenes went into the new eas-bromination link. Summary now says Cl₂ "adds in the same way to give a vicinal dichloride", without detail on weaker bridging. | high |
| 8 | Gemini S5 | Add contrast links to alkene-hydrohalogenation and eas-bromination. | accepted | Both are real teaching contrasts and both files exist. | high |
| 9 | Astra S1 | Add R/S descriptors for the products. | accepted | Checked: trans-1,2-dibromocyclohexane is (1R,2R)/(1S,2S); meso-2,3-dibromobutane is (2R,3S); the racemate is (2R,3R)/(2S,3S). Added to notes. | high |
| 10 | Astra S2 | summary: name the non-nucleophilic solvent; restrict the Cl₂ sentence. | accepted | Short and correct. | high |
| 11 | Astra S4 | competes_with[0]: add proton loss and the regiochemistry of solvent attack. | accepted | Added one sentence; detail belongs to halohydrin-formation. | high |
| 12 | Astra S5 | evidence: say the NMR and salt studies are not observations of the butene intermediate. | rejected | Pedantic; the file doesn't claim that. | high |
| 13 | Fable | (my own check) v1's meso and racemic assignments for the but-2-enes and (±)-trans for cyclohexene. | no change | Worked through anti addition; all correct. | high |

## Needs a person

None.

## Outside this file

- Gemini (schema fit): the `electrophilic-addition` description in `vocabulary.yaml` could mention bridged halonium and mercurinium ions.
- Gemini (schema fit): `outcome` has no chemoselectivity slot.
