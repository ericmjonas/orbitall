# Sources for keto-enol-tautomerization

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/keto-enol-tautomerization.yaml`](../../reactions/v3/keto-enol-tautomerization.yaml). Not checked by a
person.*

## Example 1: acetone ⇌ prop-1-en-2-ol

- **Sources added:** 
  - Wikipedia, "Enol". Secondary. Match: close (it gives the equilibrium constant, not the catalyst or solvent). Read.
- **What the source says:** 
  - Table of enolization constants: for CH₃C(O)CH₃ ⇌ CH₃C(OH)=CH₂, K = [enol]/[keto] = "5.12×10⁻⁷".
- **Considered and rejected:** 
  - LibreTexts, *Organic Chemistry (OpenStax)*, section 22.1, "Keto–Enol Tautomerism": its body text says cyclohexanone has "only about 0.0001% of its enol tautomer", while a figure caption gives 0.0000001% for cyclohexanone and acetone. The two disagree, so it isn't cited.
- **Changes to the example:** None.

## Example 2: (R)-2-methylcyclohexanone → (±)-2-methylcyclohexanone

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** 
  - Wikipedia, "Enol": says only that "enolization racemizes that stereocenter", with no substrate or conditions.
  - The OpenStax section on α-substitution: the URL tried returned 404.
- **Changes to the example:** None.

## Example 3: cyclohexanone → 2,2,6,6-tetradeuteriocyclohexanone

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** 
  - A patent that exchanges the α-hydrogens of 4,4-dimethylcyclohexanone with K₂CO₃ in D₂O/THF at 80 °C (from a search summary): not read, and not on an allowed site.
  - PMC8840159 (Pd/C–Al–D₂O exchange): a different method.
  - Org. Synth. title search for "cyclohexanone-2,2,6,6-d4" found nothing.
- **Changes to the example:** None.

## Needs a person

- Examples 2 and 3 have no source.
- Wikipedia's constant (about 5×10⁻⁷, or 0.00005% enol) and the OpenStax caption (0.0000001%) differ by a few hundred times. The example says only "many orders of magnitude", which both support.
- Crossref limited requests heavily during this run, and the session's web-search budget ran out partway, so some examples got fewer searches than planned.
