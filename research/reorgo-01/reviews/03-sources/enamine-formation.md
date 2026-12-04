# Sources for enamine-formation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/enamine-formation.yaml`](../../reactions/v3/enamine-formation.yaml). Not checked by a
person.*

## Example 1: cyclohexanone → 1-(cyclohex-1-en-1-yl)pyrrolidine

- **Sources added:**
  - OpenStax Organic Chemistry on LibreTexts, section 23.11. Close (same substrate and product; no catalyst or solvent shown). Read.
  - US patent 8,889,710 B2, on Google Patents. Analogous (cyclopentanone). Read.
  - Org. Synth. 1961, 41, 65, 1-MORPHOLINO-1-CYCLOHEXENE (10.15227/orgsyn.041.0065). Analogous (morpholine). Not read.
- **What the source says:**
  - OpenStax, section 23.11, figure alt text: "The reaction shows cyclohexanone and pyrrolidine, yielding 1-pyrrolidinocyclohexene (eighty-seven percent) and water."
  - US 8,889,710 B2, section C, 'Synthesis of 1-cyclopentenylpyrrolidine': "Reflux a mixture of cyclopentanone (600 g, 7.14 mol), pyrrolidine (550 g, 4.68 mol) and toluene-4-sulfonic acid (5.0 g) in toluene (3 L) for 4 hours. After removal of solvent under vacuum, purify the residue by distillation carefully to give 1-cyclopent-1-enyl-pyrrolidineas colorless oil (898 g, 6.55 mol, 91.8%)." Google Patents' robots.txt allows `/patent/`.
- **Considered and rejected:**
  - A second patent, found by web search, refluxes cyclohexanone and pyrrolidine in toluene with a Dean–Stark trap and no acid. I couldn't find its text to read (the USPTO PDF is a scan), so it isn't cited.
  - Org. Synth. 1974, 54, 39, 2,2-(TRIMETHYLENEDITHIO)CYCLOHEXANONE: Wikipedia's Enamine article cites it, but the title doesn't show an enamine being made.
- **Changes to the example:** None.

## Example 2: (±)-2-methylcyclohexanone → the less substituted enamine

- **Sources added:** None.
- **What the source says:** None.
- **Considered and rejected:**
  - Org. Synth. search "2-methylcyclohexanone pyrrolidine" failed (Crossref rate limit) and "pyrrolidine enamine cyclohexanone" found nothing on it.
  - Wikipedia, Enamine: doesn't discuss the regiochemistry of unsymmetrical ketones.
- **Changes to the example:** None.

## Needs a person

- Example 2 has no source. Its regiochemistry (the less substituted enamine is the major one) is the standard textbook result, but nothing I could read states it.
- Wikipedia's Enamine article says: "Acid catalysis is not always required, if the pKaH of the reacting amine is sufficiently high (for example, pyrrolidine, which has a pKaH of 11.26)." The examples use catalytic p-TsOH, which the patent also uses, so nothing was changed. A person may want the file to say the acid is optional with pyrrolidine.
- The patent's quote has no Dean–Stark trap. The example's trap is not confirmed by a read source.
- Org. Synth. 41, 65 is worth reading for the conditions (acid, solvent, water removal).
- PMC could not be read: every fetch returned a browser-check page, so no primary paper was read for this reaction.
- The session's web-search budget ran out partway through the batch, so later examples were searched only by fetching known LibreTexts and Wikipedia pages, and through Crossref.
