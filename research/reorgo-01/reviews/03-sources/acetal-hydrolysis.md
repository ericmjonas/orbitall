# Sources for acetal-hydrolysis

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/acetal-hydrolysis.yaml`](../../reactions/v3/acetal-hydrolysis.yaml). Not checked by a
person.*

## Example 1: (1,4-dioxaspiro[4.5]decan-8-yl)methanol → 4-(hydroxymethyl)cyclohexan-1-one

- **Sources added:** Bioorg. Med. Chem. 2012, 20, 183 (doi 10.1016/j.bmc.2011.11.011), a primary paper read on PubMed Central (PMC3748591). Analogous (the ethylene acetal of 4-(4-octylphenyl)cyclohexanone), read.
- **What the source says:** Section 4.1.2.2, compound 3: "Acetic acid (45 mL) and water (15 mL) was added to the resulting oil and the solution heated at 65 °C for 2 h." Scheme 1, step (d): "AcOH/H2O (3:1), 65 °C, 2 h, 76% over 3 steps". The acid is aqueous acetic acid, not the example's dilute HCl in THF, so this supports the reaction and not those conditions.
- **Considered and rejected:** Web searches turned up patents that run this exact deprotection (2 M aqueous HCl in acetone at 25 °C for 13 h, 97%) and close ones with aqueous HCl in THF. I did not open or cite them: they are on a site outside the allowed list, and I saw only search snippets. Org. Synth. searches ("4-hydroxymethylcyclohexanone", "ethylene ketal hydrolysis", "acetal hydrolysis ketone dioxolane") found no procedure whose title shows a hydrolysis.
- **Changes to the example:** None.

## Example 2: (4R,5R)-2,2,4,5-tetramethyl-1,3-dioxolane → (2R,3R)-butane-2,3-diol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** A search for acetonide removal with aqueous HCl in THF gave only patents on nucleosides and sugars, and papers using acetic acid or TFA on unrelated diols. None is close enough to this small acetonide to cite.
- **Changes to the example:** None.

## Needs a person

- The example's solvent (THF and water) is not confirmed for this substrate. A patent snippet (not read, not cited) gave 2 M aqueous HCl in acetone at 25 °C for the same compound; someone could check that and decide whether to change the solvent to acetone.
- Example 2 has no source. It looks like a made-up teaching example.
- The session's web search budget ran out partway through this batch, so fewer searches of PubMed Central and Beilstein were made than planned.
