# ChatGPT (gpt-6.2-astra): review of boc-deprotection

*ChatGPT (gpt-6.2-astra)'s review of [`reactions/v1/boc-deprotection.yaml`](../../reactions/v1/boc-deprotection.yaml). Model `gpt-6.2-astra`, asked on 2026-12-04 with the prompt in `review_reactions.py`, no web search. It took 33 s (2168 input and 1139 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it.*

---

**Verdict:** major

## Errors

1. `summary`, `steps[1]`, `evidence[1]` — The file calls the tert-butyl cation “stable,” presents it as a discrete intermediate, and says that ring alkylation shows it is released. The alkyl–oxygen cleavage is correct, and tert-butylated side products are known, but they do not establish a freely diffusing cation. **Correction:** “Protonation favors cleavage of the bond between oxygen and the tert-butyl carbon, giving a carbamic acid. A useful limiting picture is ionization to a tert-butyl cation in an ion pair; tertiary carbocation character is relatively stabilized. Alkylation of electron-rich rings is evidence for an electrophilic tert-butylating species, not proof of a free cation.” Retain `heterolysis` for the ionization picture. **Confidence:** high.
2. `steps[2]` — `proton-transfer` describes formation of isobutylene but not the alternative capture reactions. Nor do all scavengers behave like trifluoroacetate. **Correction:** “In the cation picture, a base removes a methyl proton to form isobutylene (`proton-transfer`), or trifluoroacetate traps the electrophile to form tert-butyl trifluoroacetate (`cation-capture`).” If illustrating scavengers, distinguish hydride donation by triethylsilane from aromatic substitution by anisole (`electrophilic-addition`, then `proton-transfer`). **Confidence:** high.
3. `competes_with[0]` — “Unless a scavenger … is added” implies that alkylation is inevitable without a scavenger and prevented with one. **Correction:** “Susceptible indoles and thioethers can undergo tert-butylation. A suitable scavenger can suppress this side reaction.” **Confidence:** high.
4. `fails_when[0]` — Other acid-sensitive groups are said to be “also cleaved.” Their presence does not prevent Boc removal, and co-cleavage is condition-dependent, particularly for acetals, whose hydrolysis depends on water. **Correction:** “Selective Boc removal may fail if another group must survive the acid treatment. tert-Butyl esters are particularly at risk; acetal and silyl ether survival depends on the group and the conditions.” **Confidence:** high.
5. `related[2]` — `variant` classifies Boc acidolysis as an SN1 substitution. Ionization is a useful analogy, but nucleophilic substitution is not required for deprotection. **Correction:** `relation: contrast`; note: “Compare the ionization of a tertiary alkyl–leaving-group bond. In Boc removal the carbamic acid decarboxylates regardless of whether a nucleophile traps the tert-butyl fragment.” **Confidence:** high.

## Suggestions

1. `examples[0]`, `outcome.stereochemistry` — Both **(S)** labels, both compound names, and retention of the methyl ester are correct. **Addition:** “At Cα the priority order is N > ester carbonyl carbon > benzyl CH₂ > H before and after reaction: the two competing carbons have next-atom lists [O,O,O] and [C,H,H]. No bond at Cα changes. The specified L substrate therefore gives the single **(S)** enantiomer, not a racemate.” **Confidence:** high.
2. `examples[0].reagents`, `examples[0].notes` — TFA in dichloromethane at room temperature and HCl in 1,4-dioxane are standard choices. **Addition:** “Use excess acid. Removal of solvent and excess volatile acid, without basic workup, leaves the ammonium salt; basify if the free amine is wanted.” **Confidence:** high.
3. `steps[3]` — “Loses CO₂” gives the right result but hides the proton transfer that furnishes the neutral amine. **Addition:** “In the net decarboxylation, the carbamic OH proton is transferred to nitrogen, the N–C(carbonyl) bond breaks with its electron pair going to N, and CO₂ forms. Acid then protonates the amine.” The listed primitives are appropriate; no discrete zwitterionic intermediate need be asserted. This branch need not wait for trapping or elimination of the tert-butyl fragment. **Confidence:** high.
4. `evidence[0]` — CO₂ and isobutylene evolution are established, but the two gases have different significance. **Correction:** “Decarboxylation produces CO₂. Isobutylene can also evolve; trapping of the tert-butyl fragment can divert it to nongaseous products.” **Confidence:** high.
5. `related[0–1]` — `reverse` is appropriate for Boc protection at the level of the functional-group transformation, not as a microscopic reversal. `contrast` is appropriate for ordinary acid-catalyzed ester hydrolysis, but its note gives only the exceptional tert-butyl case. **Addition to `related[1].note`:** “Ordinary methyl ester hydrolysis involves water addition at the acyl carbon and acyl–oxygen cleavage. Acidolysis of a tert-butyl ester, like Boc cleavage, can instead break the alkyl–oxygen bond without requiring water as the attacking nucleophile.” **Confidence:** high.

## Claims I couldn't verify

None.
