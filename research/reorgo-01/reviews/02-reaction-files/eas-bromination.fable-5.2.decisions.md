# Fable 5.2: decisions on the reviews of eas-bromination

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/eas-bromination.yaml`](../../reactions/v1/eas-bromination.yaml), and what it changed
in [`reactions/v2/eas-bromination.yaml`](../../reactions/v2/eas-bromination.yaml). Reviews used:
GPT-6.2 Astra, Gemini 4 Carbon. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | "benzene doesn't react with Br₂" is too absolute | partly accepted | Now "doesn't react at a useful rate". Left out "in the dark". | medium |
| 2 | Astra E2 | related: eas-nitration should be contrast, not variant | rejected | Same mechanism with a different electrophile fits "variant" in the vocabulary, and `eas-nitration` describes the pair the same way. Added a note. | medium |
| 3 | Astra E3 | related: the NBS note should say benzylic H and benzylic position | accepted | More exact, and it's a radical reaction. | high |
| 4 | Astra S1 | steps: say where the electrons go | accepted | Added that the attacked carbon keeps its H and that the C–H pair returns to the ring. | high |
| 5 | Astra S2, Gemini S5 | example/competes_with: limit Br₂; say why the reaction stops at one bromine; mention the 1,2-isomer | accepted | Bromobenzene is deactivated but ortho/para directing. Both points are standard. | high |
| 6 | Astra S3 | evidence[1]: superacid work doesn't observe this reaction's own σ complex | rejected | Pedantic. The line doesn't claim that. | medium |
| 7 | Astra S4, Gemini S5 | safety: benzene is a carcinogen; use a hood | accepted | Relevant, since benzene is the solvent. | high |
| 8 | Gemini S1 | steps[0]: say how the Br₂–FeBr₃ complex forms | accepted | Added to step 1's text, since there's no primitive for it. | high |
| 9 | Gemini S2 | evidence: no primary H/D isotope effect; Hammett ρ⁺ | partly accepted | Added the isotope effect, the standard evidence for the slow step. Left out the Hammett value, which is beyond this file. | high |
| 10 | Gemini S3 | fails_when: amines and FeBr₃; tribromination of phenol and aniline; deactivated rings; alkenes | partly accepted | Added tribromination, deactivated rings and alkene addition (under competes_with). Left out amine–FeBr₃ binding, which is a detail. | high |
| 11 | Gemini S4 | related: add grignard-formation, suzuki-coupling, eas-halogen-director, eas-sulfonation, eas-meta-director | partly accepted | Added the first four. Left out eas-meta-director, whose link is weak. | medium |

## Needs a person

None.

## Outside this file

- Gemini: add S2-W14 to `weeks.revisited`. Not changed, as weeks are curriculum decisions.
- Gemini (vocabulary): no primitive for Lewis acid–base complex formation (`nucleophilic-addition` covers empty orbitals on B, Al, Si and P, but not Fe); `outcome` has no chemoselectivity field.
