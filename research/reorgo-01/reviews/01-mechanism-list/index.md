# 1. Review of the proposed mechanism table

## Question

Asked on 2026-12-04: review ChatGPT's proposed reaction mechanism table,
[`orig-mech-gpt.md`](../../orig-mech-gpt.md), for its organization, the
reactions it's missing and its technical errors.

The agents don't see this repo, so `prompt.txt` holds the request followed by
the full text of [`syllabus.md`](../../syllabus.md) and `orig-mech-gpt.md`, as
they were at commit `1be047a`.

## Answers

| Who | Model | Asked | Answer |
|---|---|---|---|
| Claude | `claude-fable-5-2`, a Claude Code subagent | 2026-12-04 | [Claude's review](claude.md) |
| ChatGPT | `gpt-6.2-astra` | 2026-12-04 | [ChatGPT's review (Astra)](gpt-6.2-astra.md) |
| Gemini | `gemini-4-carbon` | 2026-12-04 | [Gemini's review (Carbon)](gemini-4-carbon.md) |

ChatGPT and Gemini were asked with
[`ask_agents.py`](../../../dftiaw2-01/ask_agents.py), with each model's default
settings and no web search. To ask again, run this from this folder in the
project's env (it replaces the answers):

```sh
python ../../../dftiaw2-01/ask_agents.py . --again \
  --chatgpt-model gpt-6.2-astra --gemini-model gemini-4-carbon
```

Claude was asked by giving a subagent the same `prompt.txt`, with no other
context.

## Summary of the reviews

Written on 2026-12-04 from the three reviews. We haven't yet checked any of
these claims against a textbook. Where a review gives a number (a product
ratio, a selectivity) or a citation, we haven't checked that either.

All three reviews say about the same thing: most products in the table are
right. The problems are one wrong rule, mechanisms that leave out the step
that makes the reaction work, and examples that can't show what their row is
about. The table also misses a lot that the syllabus names.

### Errors all three reviews flag

- **Acid-catalyzed opening of propylene oxide.** The table says methanol
  attacks mainly at the more substituted carbon. For a primary/secondary
  epoxide, that isn't reliable: Gemini says it gives close to a 1:1 mixture.
  The rule holds for tertiary or benzylic carbons. All three suggest
  2,2-dimethyloxirane or styrene oxide instead.
- **DIBAL-H reduction of an ester.** The aldehyde doesn't form at −78 °C. A
  tetrahedral aluminum intermediate survives until workup, which is why the
  reaction stops at the aldehyde.
- **Claisen and Dieckmann condensations.** The steps leave out the
  deprotonation of the β-keto ester product, which drives the reaction and is
  why a full equivalent of base is needed.
- **Thermodynamic enolate with NaOEt in EtOH.** This gives only a trace of
  enolate at equilibrium, not a preparative enolate.
- **Examples that can't show their point:**
  - SN2 at the achiral C1 of 1-bromobutane, which can't show inversion.
  - Hydroboration of 1-hexene and hydrogenation of cyclohexene, which can't
    show syn addition.
  - Hydration of cyclohexene, which can't show Markovnikov selectivity.
  - Ring opening of unsubstituted cyclobutene, which can't show conrotation.
  - Radical bromination of cyclohexane, which can't show selectivity.
- **SN1 of tert-butyl chloride in H₂O/EtOH.** This gives a mixture: the
  ethyl ether and some alkene form as well as tert-butanol.
- **Mechanisms that leave out the key step:**
  - Wittig: no oxaphosphetane.
  - NBS: no low, steady concentration of Br₂.
  - Ozonolysis: no Criegee mechanism.
  - Hydroboration: the oxidation step is missing.
  - Saponification: no final proton transfer.
  - Friedel–Crafts acylation: AlCl₃ must be stoichiometric, then aqueous
    workup.

### Errors two of the reviews flag

- **Robinson annulation.** Fable and Gemini: cyclohexanone with MVK and NaOEt
  works poorly. Use 2-methylcyclohexane-1,3-dione. Astra accepts the row as an
  idealized example.
- **Williamson ether synthesis.** Fable and Astra: NaH in DMF is a needlessly
  strong base for a phenol, and the mixture is a known thermal hazard. Use
  K₂CO₃ in acetone.
- **Azo coupling.** Astra and Gemini: in strong NaOH the diazonium ion becomes
  a diazotate and stops reacting. Use mildly basic pH, about 9–10.
- **Jones oxidation.** Fable and Gemini: run it at 0–25 °C, not up to 40 °C.
- **The primitives table.** Fable and Astra: it mixes elementary steps with
  multistep pathways, and it lists acyl substitution under SN2-type
  substitution.

### Placement

- **Radical HBr addition** is taught in S1-W10, before radicals in S2-W13.
- **Anti dihydroxylation from the epoxide** belongs with epoxides in S2-W4.
- **SNAr** belongs with aromatic substitution.
- **1,2- and 1,4-addition to enones** belongs with carbonyls and Michael
  reactions.
- **Within weeks, the order is wrong in places:**
  - S1-W12's reversible additions should come before S1-W13's hydride and
    Grignard additions.
  - Electrocyclic reactions (S2-W6) should come before Diels–Alder (S2-W7).
  - Acyl derivatives should follow the order of reactivity.

### Missing, according to at least two reviews

Grouped by where they would go.

- **Substitution and elimination:**
  - Bulky-base (Hofmann) E2.
  - Trans-diaxial E2 on a cyclohexane.
  - Tosylates and mesylates.
  - PBr₃.
- **Carbocations:**
  - Ordinary carbocation 1,2-hydride and alkyl shifts.
- **Carbonyls and organometallics:**
  - Acetal hydrolysis.
  - Grignard formation, Grignard with esters, and Grignard with CO₂.
- **Aromatic chemistry:**
  - Meta-directors and deactivating ortho/para-directors.
  - Benzyne.
- **Ethers, epoxides and sulfides:**
  - Ether cleavage by HX.
  - Sulfide oxidation.
- **Pericyclic reactions:**
  - Photochemical electrocyclic reactions.
  - [2+2] cycloadditions.
  - [1,5]-H shifts.
- **Amines and acyl derivatives:**
  - Gabriel synthesis, or azide then reduction.
  - Nitro reduction.
  - Acid chlorides made from acids.
  - Anhydrides.
- **Enolates:**
  - Malonic and acetoacetic ester syntheses.
- **Radicals:**
  - A full chain with selectivity.

Beyond the syllabus:

- **All three suggest one Pd cross-coupling (Suzuki).** Astra calls it
  strongly recommended, Gemini essential and Fable optional.
- **Fable and Gemini also recommend** Baeyer–Villiger, Horner–Wadsworth–Emmons,
  Mitsunobu, and the Curtius and Beckmann rearrangements.
- **Gemini alone asks for** Swern oxidation, Felkin–Anh, Wolff–Kishner,
  Zimmerman–Traxler, carbenes and Bu₃SnH radical cyclization.
