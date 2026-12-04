# Sources for e2-trans-diaxial-cyclohexane

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/e2-trans-diaxial-cyclohexane.yaml`](../../reactions/v3/e2-trans-diaxial-cyclohexane.yaml). Not checked by a
person.*

## Example 1: neomenthyl chloride → p-menth-3-ene (major)

- **Sources added:** OpenStax Organic Chemistry, section 11.9, on LibreTexts. Match: exact. Read: yes.
- **What the source says:** OpenStax 11.9: "Neomenthyl chloride undergoes elimination of HCl on reaction with ethoxide ion 200 times faster than menthyl chloride. Furthermore, neomenthyl chloride yields 3-menthene as the major alkene product, whereas menthyl chloride yields 2-menthene." The figure description says the reagent is "sodium ethoxide and ethanol". It gives no temperature and doesn't name the minor alkene.
- **Considered and rejected:** Org. Synth. search "menthene": no matches.
- **Changes to the example:** None.

## Example 2: menthyl chloride → trans-p-menth-2-ene

- **Sources added:** OpenStax Organic Chemistry, section 11.9, on LibreTexts. Match: exact. Read: yes.
- **What the source says:** OpenStax 11.9: "To achieve the necessary geometry for elimination, menthyl chloride must first ring-flip to a higher-energy chair conformation, in which all three substituents are axial. E2 elimination then occurs with loss of the only trans-diaxial hydrogen available, leading to the non-Zaitsev product 2-menthene." It gives no temperature.
- **Considered and rejected:** A second LibreTexts page (Malik, section 6.5) repeats the same comparison; it adds nothing, so it is not cited.
- **Changes to the example:** None.

## Needs a person

- Both sources are one textbook page. The primary work (Hückel's, and Hughes and Ingold's, studies of the menthyl chlorides) was not looked for.
- "Heated", the neomenthyl product ratio and the minor p-menth-2-ene in example 1 have no read source.
- The textbook's figure description says menthyl chloride gives a "fast reaction" after the ring flip, which contradicts its own text (200 times slower). The file is right; the description is wrong.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
