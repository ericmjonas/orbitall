# Fable 5.2: decisions on the reviews of thermodynamic-enolate-formation

*How Fable 5.2 (a Claude subagent) judged each point in the outside reviews of
[`reactions/v1/thermodynamic-enolate-formation.yaml`](../../reactions/v1/thermodynamic-enolate-formation.yaml), and what it changed
in [`reactions/v2/thermodynamic-enolate-formation.yaml`](../../reactions/v2/thermodynamic-enolate-formation.yaml). Reviews used:
GPT-6.2 Astra. Not checked by a person.*

## Decisions

| # | Reviewer | Point | Decision | Why | Confidence |
|---|---|---|---|---|---|
| 1 | Astra E1 | summary and regiochemistry: "more substituted" isn't the definition of thermodynamic control, and the size of the preference isn't universal. | partly accepted | Now "the more stable one ... usually the more substituted". Kept "only moderately", which is right for simple ketones such as this one and is a useful warning. | high |
| 2 | Astra E2 | summary: "the enolate must still be trapped" confuses using an enolate with isolating a derivative. | accepted | Reworded. Added the standard way to get a usable equilibrated enolate (strong base, slight excess of ketone); that addition is mine. | medium |
| 3 | Astra E3 | steps[2] and examples[0].notes: the silylation isn't simply capture of the enolates of steps 1–2; weak base doesn't prove equilibration. | partly accepted | Step 3 is now a separate procedure in which the silyl enol ethers form reversibly, and the note says the ratio is that of the silyl enol ethers. Didn't adopt Astra's O-silylation-then-deprotonation sequence as the mechanism; I'm not sure of it. | medium |
| 4 | Astra E4, Astra U1 | evidence[0]: "the reverse of the ratio" and the D₂O quench aren't established results. | accepted | A D₂O quench of a trace of enolate can't report the enolate ratio. Evidence now states only that the major silyl enol ether switches between the two sets of conditions. | high |
| 5 | Astra E5 | related[1]: tautomerization gives a neutral enol, so `variant` is wrong. | accepted | Changed to `contrast`, with the note adjusted. | medium |
| 6 | Astra E6 | related[2].note: "goes through the more substituted enol" is too categorical. | partly accepted | This is the standard textbook statement; added "usually". | high |
| 7 | Astra S1 | Stereochemistry of the two products. | accepted | Checked: the major ether has no stereocenter; the minor keeps the methyl-bearing carbon (C6) and is racemic from racemic ketone. Added one sentence. Neither ring alkene needs E/Z. | high |
| 8 | Astra S2 | steps[0–1]: spell out that reprotonation is on carbon and gives ketone. | accepted | Added "on carbon ... giving the ketone again". | high |
| 9 | Astra S3 | examples[0]: dry conditions, stoichiometric reagents, how to regenerate the enolate. | rejected | Lab procedure beyond what the example needs. | medium |
| 10 | Astra S4 | examples[1].notes: H/D exchange needs a deuterium source. | accepted | Added "(in EtOD)". | high |
| 11 | Astra S5 | related[0].note: irreversibility alone doesn't say which proton goes faster. | accepted | Note now says "fast, irreversible deprotonation by a bulky base". | high |

## Needs a person

- Step 3: the detailed mechanism of the hot Me₃SiCl/Et₃N/DMF silylation (enol or enolate silylated, and how the silyl enol ethers equilibrate) is left general. Check against House's work or Clayden if more detail is wanted.
- Summary: "a strong base with a slight excess of ketone" as the way to an equilibrated enolate is my addition; confirm it matches the course text.

## Outside this file

None.
