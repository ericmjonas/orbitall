# Gemini (gemini-4-carbon): review of dess-martin-oxidation

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/dess-martin-oxidation.yaml`](../../reactions/v1/dess-martin-oxidation.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 7 min 13 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[0].primitives`**
   - **What it says:** `[ligand-exchange]`
   - **What is wrong:** `steps[0].text` explicitly includes deprotonation of the alcohol oxygen by departing acetate (*"an acetate leaves, taking a proton with it as acetic acid"*), and proton loss is required to convert a neutral alcohol plus DMP into the neutral `alkoxyperiodinane` intermediate (`via.name`) and `AcOH`. All three analogous alcohol-esterification steps in the linked entries (`pcc-oxidation`, `swern-oxidation`, and `jones-oxidation`) tag this transformation `[ligand-exchange, proton-transfer]`.
   - **Corrected text:** `primitives: [ligand-exchange, proton-transfer]`
   - **Confidence:** `high`

2. **`steps[1].text`**
   - **What it says:** `"An acetate removes the hydrogen on the carbinol carbon as the O–I bond breaks, with the electrons going to iodine. C=O forms, and iodine(V) is reduced to an iodine(III) acetoxyiodinane."`
   - **What is wrong:** After losing one acetate in Step 1, the `alkoxyperiodinane` intermediate (`Ar(CO₂)I(OAc)₂(OCHR₂)`) still has **two** acetate ligands on five-coordinate neutral iodine(V) (1 lone pair, 5 bonds), whereas the `acetoxyiodinane` product (`Ar(CO₂)I(OAc)`) has only **one** acetate on three-coordinate neutral iodine(III) (2 lone pairs, 3 bonds). Breaking *only* the alcohol `O–I` bond with its electrons moving onto iodine leaves both acetates attached and puts a `−1` formal charge on four-coordinate iodine (`[Ar(CO₂)I(OAc)₂]⁻`), violating stoichiometry and charge balance. A second `I–OAc` bond must also cleave in this step—specifically, in dry `CH₂Cl₂`, one of the iodine-bound acetate ligands abstracts the α-proton intramolecularly through a cyclic transition state as both the alcohol `O–I` bond and the acetate `I–O` bond break (or, in simplified intermolecular textbook depictions, external `AcO⁻` removes the α-proton with simultaneous expulsion of `AcO⁻` from iodine).
   - **Corrected text:** `"One of the acetate ligands on iodine removes the hydrogen on the carbinol carbon through a cyclic transition state as both the alcohol O–I bond and the acetate I–O bond break, leaving a new lone pair on iodine. C=O and a second molecule of acetic acid form, and iodine(V) is reduced to an iodine(III) acetoxyiodinane."`
   - **Confidence:** `high`

3. **`evidence[1]`**
   - **What it says:** `"Adding about one equivalent of water speeds the oxidation up (Meyer and Schreiber), which fits a more reactive, partly hydrolyzed periodinane taking part in the ligand exchange."`
   - **What is wrong:** Initial ligand exchange of the alcohol onto DMP (`steps[0]`) is already rapid, whereas α-C–H elimination (`steps[1]`) is rate-determining. Meyer and Schreiber (*J. Org. Chem.* 1994, *59*, 7549) showed that adding ~1 equiv of water (optimally added *after* mixing the alcohol and DMP so over-hydrolyzed iodine(V) species do not precipitate) replaces a remaining acetate ligand on the `diacetoxy(alkoxy)periodinane` with `OH`, generating an `acetoxy(alkoxy)hydroxyperiodinane` intermediate from which **rate-determining α-C–H elimination (`steps[1]`)** is much faster. Attributing the rate acceleration to *"taking part in the ligand exchange"* misleads students into thinking alcohol ligand exchange (`steps[0]`) is the slow step accelerated by pre-hydrolyzed DMP.
   - **Corrected text:** `"Adding about one equivalent of water speeds the oxidation up (Meyer and Schreiber): replacing a remaining acetate on iodine with OH gives an alkoxy(hydroxy)periodinane intermediate that undergoes much faster rate-determining α-C–H elimination."`
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit this reaction with **minor strain**:
- **What fits well:** `ligand-exchange` explicitly lists `I` among non-carbon centers so hypervalent iodine(V) substitution does not have to be forced into acyl-style `nucleophilic-addition` + `tetrahedral-collapse`, `concerted-elimination` explicitly covers `"E2-like oxidations"`, the productive pathway maps cleanly onto a two-step linear `steps` array via a single `alkoxyperiodinane` `intermediate`, and `area: alcohols` (`S1-W11`) plus the `variant`/`contrast` links to `pcc-oxidation`, `swern-oxidation`, and `jones-oxidation` work cleanly.
- **Where the schema strains:** `outcome` requires `regiochemistry` and `stereochemistry` but has no `chemoselectivity` field, forcing oxidation-state selectivity (*"Primary alcohols stop at the aldehyde"*, which occurs at the same carbinol carbon and is chemoselectivity rather than regiochemistry) into `outcome.regiochemistry` and leaving DMP's hallmark functional-group tolerance (alkenes, alkynes, acetals, epoxides, silyl ethers) without a natural home. In addition, `concerted-elimination` blurs intermolecular anti-E2 eliminations with DMP's intramolecular cyclic elimination coupled to two-electron `I(V) → I(III)` reduction (`reductive-elimination` in `vocabulary.yaml` is restricted to metals and ligand–ligand bond formation).

## Suggestions

1. **`examples` (missing primary alcohol → aldehyde example)**
   - **Current state:** Both `examples[0]` (`cyclohexanol` → `cyclohexanone`) and `examples[1]` (`(−)-menthol` → `(−)-menthone`) oxidize secondary alcohols to ketones; neither demonstrates stopping a primary alcohol at the aldehyde, even though `summary`, `outcome.regiochemistry`, and `related[2]` emphasize that selectivity, and `cyclohexanol` is an unselective test substrate where expensive DMP would rarely be chosen.
   - **Suggested change:** Add a primary alcohol → aldehyde example—or replace `examples[0]` with one—such as `1-octanol` → `octanal` (`shows: a primary alcohol stopping at the aldehyde`), `geraniol` → `geranial` (`(E)-3,7-dimethylocta-2,6-dien-1-ol` → `(E)-3,7-dimethylocta-2,6-dienal`, also illustrating alkene tolerance without `(E)/(Z)` isomerization), or `(S)-2-methylbutan-1-ol` → `(S)-2-methylbutanal` (demonstrating both aldehyde selectivity and retention of a much more base/acid-labile α-aldehyde stereocenter).
   - **Confidence:** `high`

2. **`evidence` (add direct NMR observation of the intermediate and α-deuterium KIE)**
   - **Current state:** `evidence` lists only tertiary-alcohol unreactivity and water acceleration, omitting the most direct experimental evidence for each of the two steps in `steps`.
   - **Suggested change:** Add (a) direct ¹H NMR observation of the `alkoxyperiodinane` intermediate (`steps[0].via`) formed rapidly upon mixing an alcohol with DMP in `CDCl₃` prior to its conversion to the carbonyl compound and `acetoxyiodinane` (Dess & Martin, *J. Am. Chem. Soc.* 1983, 1991), and (b) a primary deuterium kinetic isotope effect ($k_{\text{H}}/k_{\text{D}} > 1$) for α-deuterated alcohols, supporting α-C–H bond cleavage in the rate-determining elimination step (`steps[1]`).
   - **Confidence:** `high`

3. **`examples[0].temperature` / `examples[1].temperature` (and optional workup note)**
   - **Current state:** Neither example specifies `temperature`, even though room-temperature operation is a primary practical contrast with `swern-oxidation` (`−78 °C`).
   - **Suggested change:** Add `temperature: room temperature` to `examples[0]` and `examples[1]`, and optionally note in `examples[0].notes` that aqueous `NaHCO₃` / `Na₂S₂O₃` workup neutralizes `AcOH` and reduces iodine(V)/iodine(III) species to water-soluble *o*-iodobenzoate.
   - **Confidence:** `medium`

4. **`related` (missing `reverse` link)**
   - **Current state:** `related` includes `pcc-oxidation` (`variant`), `swern-oxidation` (`variant`), and `jones-oxidation` (`contrast`), with no `reverse` link.
   - **Suggested change:** Add `{id: nabh4-reduction, relation: reverse, note: reduces aldehydes and ketones back to primary and secondary alcohols}` (with a reciprocal `reverse` link on `nabh4-reduction`).
   - **Confidence:** `medium`

5. **`competes_with` (vicinal diol cleavage)**
   - **Current state:** `competes_with` notes only acid sensitivity toward released `AcOH`.
   - **Suggested change:** Consider adding that vicinal `1,2-diols` can undergo oxidative C–C bond cleavage with DMP (via a cyclic dialkoxyperiodinane) to give two carbonyl fragments rather than oxidizing cleanly to `1,2-dicarbonyls` or α-hydroxyketones.
   - **Confidence:** `medium`

## Claims I couldn't verify

None.
