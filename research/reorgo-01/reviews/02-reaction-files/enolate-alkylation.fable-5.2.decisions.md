# Fable 5.2: decisions on the reviews of enolate-alkylation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/enolate-alkylation.yaml`](../../reactions/v1/enolate-alkylation.yaml), and what it changed
in [`reactions/v2/enolate-alkylation.yaml`](../../reactions/v2/enolate-alkylation.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Gemini E1, Astra E1 | outcome.stereochemistry: "in a ring" isn't what makes diastereomers; examples[0] is a ring and gives a racemate. | accepted | Rewrote in terms of whether the enolate already has a stereocenter. Avoided "enantiotopic/diastereotopic" to keep it plain. | high |
| 2 | Gemini E2, Astra E3 | examples[1].notes: base doesn't equilibrate the diastereomers under the LDA/MeI conditions. | accepted | The LDA is used up. Now says equilibration is a separate treatment (NaOMe in MeOH), toward diequatorial cis. | high |
| 3 | Astra E2 | Complete deprotonation doesn't by itself fix regiochemistry. | partly accepted | Summary now separates the two ideas, and the text says "mainly" C6 and "essentially completely". Didn't add the inverse-addition procedure. | high |
| 4 | Astra E4 | fails_when[1]: leftover ketone competes; it doesn't "necessarily" do aldol. | accepted | Reworded as a competition, with loss of regiocontrol. | high |
| 5 | Astra E5 | related[2], [3]: use `contrast` for the malonic and acetoacetic ester syntheses. | rejected | `variant` (same reaction, different substrate class) fits their alkylation step, and the notes say what differs. Astra itself was only medium. | medium |
| 6 | Gemini S1, Astra S1 | examples[1].product: cis is meso, trans is racemic. | accepted | Checked: cis-2,6-dimethylcyclohexanone has a mirror plane through C1 and C4, so it's meso (2R,6S). Trans has only a C₂ axis, so it's chiral, and racemic from a racemic substrate. | high |
| 7 | Gemini S2 | steps[1]: say that oxygen reforms C=O as the α carbon attacks. | accepted | Correct arrow pushing. | high |
| 8 | Astra S2 | Add procedure details (dry THF, order of addition, workup). | rejected | Lab detail. The safety line covers dry, inert conditions. | medium |
| 9 | Astra S3 | competes_with: dialkylation needs alkylating agent present; C/O selectivity depends on several factors; silyl electrophiles go to oxygen. | partly accepted | Completed the dialkylation sentence and added that silyl chlorides react at oxygen. Kept the short O-alkylation rule. | medium |
| 10 | Astra S4 | evidence[0], fails_when[0]: qualify the SN2 trend; say why aryl and vinyl fail. | partly accepted | Added the reasons to fails_when[0]. Left the reactivity order as is. | high |
| 11 | Astra S5, U1 | evidence[1]: no specific experiment is identified; matching isn't guaranteed. | partly accepted | Reworded generally: the silyl enol ether shows which α carbon was deprotonated, and alkylation happens "mainly" there. This is the standard (House) method. | medium |
| 12 | Gemini S3 | Add safety for MeI and LDA. | accepted | One line. Left out "suspected carcinogen". | high |
| 13 | Gemini S4 | related: add directed-aldol-lda, thermodynamic-enolate-formation and cuprate-conjugate-addition. | partly accepted | Added the first two as `contrast`. The cuprate link is better made from that file. | medium |
| 14 | Gemini S5 | fails_when: aldehydes; summary: allylic and benzylic halides are especially good. | accepted | Both standard (Clayden). | high |

## Needs a person

- examples[1]: I gave no kinetic cis:trans ratio because I don't know it reliably. Add one only from a source.

## Outside this file

- `cuprate-conjugate-addition.yaml` and `directed-aldol-lda.yaml` already link here (Gemini).
- Schema: `examples` can't show inverse addition (ketone added to LDA), and one `via` per step can't hold both the deprotonation transition state and the enolate (Gemini).
