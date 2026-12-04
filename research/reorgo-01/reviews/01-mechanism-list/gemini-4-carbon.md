# Gemini (gemini-4-carbon): Review of the proposed mechanism table

*Gemini (gemini-4-carbon)'s answer to [this question](index.md). Model `gemini-4-carbon`, asked on 2026-12-04 with `prompt.txt` as it is. It took 5 min 54 s to answer (8389 input and 14408 output tokens). Everything below the line is the model's own text, unedited. We haven't checked it unless the question's notes say so.*

---

## 1. Technical Errors and Mechanistic Flaws

Every row of the proposed table has been checked against standard physical-organic and synthetic literature and the course texts (Clayden, McMurry, Grossman). Below, rows that are technically sound as written are noted briefly at the end of each subsection; every row with a wrong or ambiguous product, poor substrate choice, flawed reagent/solvent/workup, or misleading/incomplete mechanism is quoted and corrected. Unless explicitly noted otherwise, confidence in each correction below is high.

### Section 1: Substitution and elimination

* **`SN2 | 1-Bromobutane → 1-iodobutane | NaI, acetone | 25–56 °C | Concerted backside attack; inversion at a stereogenic reaction center`**
  * **What is wrong:** C1 of 1-bromobutane is achiral, so this example does not have a stereogenic reaction center and cannot demonstrate inversion unless isotopically labeled at C1.
  * **Correction:** Change the example to `(R)-2-bromobutane → (S)-2-iodobutane` (or `(S)-2-bromooctane` with `NaCN, DMSO` at `25–50 °C` to avoid racemization by excess `I⁻`, since `I⁻` can repeatedly displace `I` in the Finkelstein reaction and racemize secondary iodides!).

* **`SN1 | tert-Butyl chloride → tert-butanol | H₂O / EtOH | 25 °C | C–Cl ionization → carbocation → H₂O attack`**
  * **What is wrong:** Two issues: (1) Ethanol is just as nucleophilic as water; solvolysis in `H₂O / EtOH` yields a **mixture** of *tert*-butanol and *tert*-butyl ethyl ether, plus minor 2-methylpropene (E1). (2) The mechanistic sequence stops at the oxonium ion (`t-BuOH₂⁺`) and omits the final proton transfer.
  * **Correction:** Use **`H₂O / acetone`** (an inert polar aprotic cosolvent) at `25 °C` if *tert*-butanol is the sole substitution product, and complete the mechanism: `C–Cl ionization (rate-determining) → planar tert-butyl cation → nucleophilic attack by H₂O → deprotonation of oxonium ion`.

* **`E2 | 2-Bromobutane → but-2-ene (major) | NaOEt, EtOH | 78 °C | Concerted β-H abstraction and C–Br cleavage; anti-periplanar preference`**
  * **What is wrong:** Omitting alkene geometry misses the stereoselectivity of E2: `(E)-but-2-ene` is the major product over `(Z)-but-2-ene` (and `but-1-ene`). Also, in open-chain and chair systems, anti-periplanar geometry is a **stereoelectronic requirement** for optimal $\sigma_{\text{C–H}} \to \sigma^*_{\text{C–Br}}$ overlap (*syn*-periplanar E2 occurs only when rigid geometry prevents anti alignment).
  * **Correction:** Product: `(E)-but-2-ene (major) + (Z)-but-2-ene + but-1-ene (minor)`. Steps: `Concerted base abstraction of β-H and C–Br departure via anti-periplanar transition state; favors more stable (E), more substituted (Zaitsev) alkene`.

* **`E1 | Cyclohexanol → cyclohexene | H₃PO₄, neat | 120–160 °C | Protonate OH → H₂O departure → carbocation → deprotonation`**
  * **What is wrong:** Anhydrous ("neat") $\text{H}_3\text{PO}_4$ is a low-melting crystalline solid/viscous liquid rarely used as such; standard laboratory dehydration uses **concentrated (85% aqueous) $\text{H}_3\text{PO}_4$** (or catalytic $\text{H}_2\text{SO}_4$) with reactive distillation of cyclohexene (`bp 83 °C`).
  * **Correction:** Reagents: `85% aq. H₃PO₄ (distill product as formed)`.

### Section 2: Alkene reactions

* **`Radical hydrohalogenation | 1-Hexene → 1-bromohexane | HBr, peroxide initiator, hydrocarbon solvent | 40–60 °C | Radical chain; anti-Markovnikov addition`**
  * **What is wrong:** "Anti-Markovnikov addition" states the outcome rather than the mechanism; it omits *why* regioselectivity reverses relative to ionic $\text{HBr}$ addition.
  * **Correction:** Steps: `RO• + HBr → Br• (initiation); Br• adds to C1 to give the more stable secondary C2 radical → H-atom abstraction from HBr regenerates Br• (propagation)`.

* **`Acid-catalyzed hydration | Cyclohexene → cyclohexanol | Dilute H₂SO₄, H₂O | 25–60 °C | Carbocation formation → H₂O addition`**
  * **What is wrong:** (1) Cyclohexene is immiscible with water alone; an inert water-miscible cosolvent (e.g., THF or dioxane) is needed for a clean homogeneous reaction. (2) Cyclohexene is symmetrical, hiding Markovnikov regioselectivity. (3) The mechanism omits both how the carbocation forms (alkene protonation) and the final oxonium deprotonation.
  * **Correction:** Use an unsymmetrical alkene such as `2-methylpropene → tert-butanol` (or `1-methylcyclohexene → 1-methylcyclohexanol`) with `aq. H₂SO₄, THF`, `25–50 °C`. Steps: `Rate-determining Markovnikov π-protonation → carbocation → H₂O attack → deprotonation`.

* **`Oxymercuration–demercuration | 1-Hexene → hexan-2-ol | Hg(OAc)₂, THF/H₂O; then NaBH₄ | 0–25 °C | Bridged mercurinium intermediate; Markovnikov hydration`**
  * **What is wrong:** The reductive demercuration step requires aqueous base (**`NaBH₄, NaOH`**), and the mechanistic summary omits nucleophilic ring opening and why rearrangements do not occur.
  * **Correction:** Reagents: `1. Hg(OAc)₂, THF/H₂O; 2. NaBH₄, aq. NaOH`. Steps: `Electrophilic addition to bridged mercurinium ion → anti attack by H₂O at more substituted carbon (higher δ⁺, no free carbocation) → deprotonation → radical reductive cleavage of C–Hg bond`.

* **`Hydroboration–oxidation | 1-Hexene → hexan-1-ol | BH₃·THF; then H₂O₂/NaOH | 0–25 °C | Concerted syn hydroboration; anti-Markovnikov product`**
  * **What is wrong:** Completely omits the mechanism of the **oxidation step**, which is a staple of MIT 5.12 and Clayden (nucleophilic attack of $\text{HOO}^-$ on boron followed by stereoretentive 1,2-alkyl migration from B to O). Also, 1-hexene does not test *syn* stereospecificity (`1-methylcyclohexene → trans-2-methylcyclohexanol` tests both regio- and stereoselectivity).
  * **Correction:** Steps: `Concerted 4-center syn addition of B–H (B to less hindered carbon) → HOO⁻ coordination to boron → stereoretentive 1,2-C-to-O shift expelling OH⁻ → borate ester hydrolysis`.

* **`Bromination | Cyclohexene → trans-1,2-dibromocyclohexane`** and **`Bromohydrin formation | Cyclohexene → trans-2-bromocyclohexanol`**
  * **What is wrong:** Both products are chiral and formed as **racemic mixtures** (`(±)`), which must be stated in a course emphasizing stereochemistry. Additionally, cyclohexene cannot illustrate the **Markovnikov regioselectivity** of bromohydrin formation (`H₂O` attacks the more substituted, more $\delta^+$ carbon of an unsymmetrical bromonium ion), and the bromohydrin steps omit final deprotonation.
  * **Correction:** Specify `(±)-trans-1,2-dibromocyclohexane` for bromination. For bromohydrin formation, use `propene` or `styrene → (±)-2-bromo-1-phenylethanol` (`Br₂, H₂O/DMSO` or `NBS, H₂O/DMSO`) and write: `Bridged bromonium ion → backside H₂O attack at more substituted/stabilized carbon → deprotonation`.

* **`Syn dihydroxylation | Cyclohexene → cis-cyclohexane-1,2-diol | OsO₄/NMO, acetone/H₂O | 20–25 °C | Cyclic osmate ester → hydrolysis`**
  * **What is wrong:** Does not mention how the cyclic osmate ester forms or the catalytic role of NMO.
  * **Correction:** Specify `catalytic OsO₄, stoichiometric NMO` and `(meso)-cis-cyclohexane-1,2-diol`. Steps: `Concerted [3+2] syn cycloaddition to cyclic osmate(VI) ester → hydrolysis to cis-diol + NMO reoxidation of Os(VI) to Os(VIII)`.

* **`Anti dihydroxylation | Cyclohexene oxide → trans-cyclohexane-1,2-diol | Aqueous H₂SO₄ | 20–60 °C | Protonated epoxide → backside ring opening`**
  * **What is wrong:** Placed in the "Alkene reactions" table, yet the starting material is already an **epoxide**, not an alkene! Also omits `(±)` and final deprotonation.
  * **Correction:** Either write the two-step alkene sequence (`Cyclohexene → (±)-trans-cyclohexane-1,2-diol | 1. mCPBA, DCM; 2. aq. H₂SO₄` or use peroxyacetic acid `CH₃CO₃H, AcOH/H₂O`) or move epoxide hydrolysis to Section 6. Include `→ deprotonation`.

* **`Ozonolysis | But-2-ene → 2 ethanal | O₃, DCM; then Me₂S | −78 °C, then warming | Ozonide formation → reductive cleavage`**
  * **What is wrong:** Skips the **Criegee mechanism**, which MIT 5.12/5.13 and Clayden explicitly teach.
  * **Correction:** Steps: `[3+2] cycloaddition to primary ozonide (molozonide) → retro-[3+2] cleavage to aldehyde + carbonyl oxide → [3+2] recombination to secondary ozonide → nucleophilic reduction by Me₂S (giving DMSO)`.

* **`Catalytic hydrogenation | Cyclohexene → cyclohexane | H₂, Pd/C, EtOH | 20–25 °C | Surface adsorption and hydrogen transfer`**
  * **What is wrong:** Fails to mention **syn stereospecificity**, and cyclohexene hides it.
  * **Correction:** Use `1,2-dimethylcyclohexene → cis-1,2-dimethylcyclohexane (major)` and specify `Surface π-coordination and stepwise syn delivery of two H atoms from the metal surface`.

*(Electrophilic hydrohalogenation and Epoxidation with mCPBA are sound, though mCPBA epoxidation should specify concerted **syn** "butterfly" transition state.)*

### Section 3: Alkynes and alcohols

* **`Dissolving-metal reduction | Hex-3-yne → trans-hex-3-ene | Na, liquid NH₃ | −33 °C | Electron → proton → electron → proton`**
  * **What is wrong:** Does not identify the intermediates or explain *why* the `(E)` alkene (`(E)-hex-3-ene` is preferred IUPAC) forms selectively.
  * **Correction:** Steps: `SET from Na → radical anion → protonation by NH₃ → vinyl radical (equilibrates to trans) → second SET → trans-vinyl anion (configurationally stable) → protonation by NH₃`.

* **`Alkyne hydration | Hex-1-yne → hexan-2-one | HgSO₄, aqueous H₂SO₄ | 50–80 °C | Enol formation → keto tautomer`**
  * **What is wrong:** Completely omits the role of $\text{Hg}^{2+}$ catalysis, which is why terminal alkynes hydrate at reasonable temperatures without harsh superacids.
  * **Correction:** Steps: `Hg²⁺ π-activation (bridged mercurinium/vinyl cation character) → Markovnikov H₂O attack → deprotonation → protodemercuration of α-mercurio enol → acid-catalyzed enol-to-keto tautomerization`.

* **`Alkyne hydroboration–oxidation | Hex-1-yne → hexanal | 9-BBN, THF; then H₂O₂/NaOH | 0–25 °C | Anti-Markovnikov hydration → enol → aldehyde`**
  * **What is wrong:** Same as alkene hydroboration: describes the overall transformation ("anti-Markovnikov hydration") instead of the mechanism (`syn hydroboration to terminal alkenylborane → HOO⁻ attack & 1,2-alkenyl shift from B to O → base-catalyzed tautomerization of enolate/enol to aldehyde`).

* **`Alcohol substitution | Butan-1-ol → 1-chlorobutane | SOCl₂, pyridine, DCM | 0–25 °C | Chlorosulfite formation → displacement`**
  * **What is wrong:** Omits that in the presence of pyridine, displacement proceeds via **$\text{S}_\text{N}2$ attack by $\text{Cl}^-$ with inversion of configuration** (expelling $\text{SO}_2 + \text{Cl}^-$), which is hidden by achiral butan-1-ol.
  * **Correction:** Use `(S)-octan-2-ol → (R)-2-chlorooctane` and specify `Alkyl chlorosulfite formation (deprotonated by pyridine) → backside SN2 attack by Cl⁻ with inversion, releasing SO₂`.

* **`Strong oxidation | Butan-1-ol → butanoic acid | CrO₃/H₂SO₄, aqueous acetone | 20–40 °C | Oxidation through aldehyde/hydrate intermediates`**
  * **What is wrong:** Jones oxidation (`CrO₃, aq. H₂SO₄, acetone`) is strongly exothermic and is normally run at **`0–20 °C`**; heating $\text{CrO}_3/\text{H}_2\text{SO}_4$ in acetone to `40 °C` promotes oxidative side reactions and aldol condensation of the acetone solvent.
  * **Correction:** Temp.: `0–20 °C`. Steps: `Chromate ester of alcohol → E2-like oxidation to aldehyde → hydration to 1,1-diol (hydrate) → second chromate ester formation and elimination to carboxylic acid`.

*(Acetylide alkylation, Lindlar hydrogenation—prefer `(Z)-hex-3-ene`—PCC oxidation, and Dess–Martin oxidation are sound.)*

### Section 4: Carbonyl addition chemistry

* **`Grignard addition | Benzaldehyde → 1-phenylethanol | CH₃MgBr, dry THF; then H₃O⁺ | 0–25 °C | Organomagnesium addition → alkoxide`**
  * **What is wrong:** Product is racemic `(±)-1-phenylethanol`, and the mechanistic steps stop at the magnesium alkoxide, omitting the acidic workup protonation (`→ protonation on H₃O⁺ workup`).

* **`Acetal formation | Benzaldehyde → benzaldehyde dimethyl acetal | MeOH, catalytic p-TsOH; water removal | 25–65 °C | Hemiacetal → oxocarbenium-like intermediate → acetal`**
  * **What is wrong:** Two errors: (1) You **cannot** remove water from refluxing methanol (`bp 65 °C`) by conventional Dean–Stark azeotropic distillation because methanol boils *below* water and forms no azeotrope with it! Dimethyl acetals are driven to completion with **trimethyl orthoformate (`HC(OMe)₃`)** as an in situ water scavenger or with **3 Å/4 Å molecular sieves** (whereas cyclic acetals from ethylene glycol use `p-TsOH, toluene, 111 °C, Dean–Stark`). (2) The key intermediate is a genuine resonance-stabilized **oxocarbenium ion**, not merely "oxocarbenium-like".
  * **Correction:** Reagents: `MeOH, cat. p-TsOH, HC(OMe)₃ (or 3 Å molecular sieves) | 25–65 °C` (or switch the example to `ethylene glycol, cat. p-TsOH, toluene, Dean–Stark | 111 °C`). Steps: `Carbonyl protonation → MeOH attack & proton transfer to hemiacetal → protonation of OH & H₂O loss → planar oxocarbenium ion → second MeOH attack → deprotonation`.

* **`Imine formation | Benzaldehyde + aniline → N-benzylideneaniline | Catalytic AcOH, EtOH | 25–78 °C | Addition → carbinolamine → dehydration`**
  * **What is wrong:** Omits the classic pH-rate profile (~pH 4–5 optimum) and the **iminium ion** intermediate during dehydration, which is heavily tested in 5.12.
  * **Correction:** Specify `(E)-N-benzylideneaniline` and steps: `Amine attack → proton transfers to neutral carbinolamine → acid-catalyzed OH protonation and H₂O expulsion (rate-determining at pH 4–5) → iminium ion → N-deprotonation`.

* **`Enamine formation | Cyclohexanone → cyclohexenyl pyrrolidine | Pyrrolidine, p-TsOH, toluene | 111 °C | Iminium formation → α-deprotonation`**
  * **What is wrong:** "Cyclohexenyl pyrrolidine" is incorrect/ambiguous nomenclature, and water removal (`Dean–Stark trap`) is required in refluxing toluene to drive equilibrium.
  * **Correction:** Product name: **`1-(cyclohex-1-en-1-yl)pyrrolidine`**. Reagents: `Pyrrolidine, cat. p-TsOH, toluene (Dean–Stark water removal)`.

* **`Wittig olefination | Benzaldehyde → styrene | Ph₃P=CH₂, dry THF | 0–25 °C | Phosphorus ylide addition → alkene + Ph₃P=O`**
  * **What is wrong:** Completely omits the **oxaphosphetane** four-membered ring intermediate and its syn `[2+2]` cycloreversion! Also, unstabilized ylides like `Ph₃P=CH₂` are air/moisture sensitive and generated in situ (`Ph₃P⁺CH₃ Br⁻ + n-BuLi, THF`), and `styrene` hides the `(Z)` vs `(E)` stereoselectivity of unstabilized vs stabilized ylides.
  * **Correction:** Steps: `Asynchronous [2+2] cycloaddition (or nucleophilic addition → betaine closure) to four-membered oxaphosphetane → syn [2+2] cycloreversion driven by strong P=O bond formation`.

*(Hydride addition with $\text{NaBH}_4$ and Cyanohydrin formation—note `KCN, AcOH/H₂O` avoids handling neat HCN gas—are otherwise sound.)*

### Section 5: Aromatic electrophilic substitution

* **`Friedel–Crafts alkylation | Benzene → tert-butylbenzene | tert-BuCl/AlCl₃, excess benzene | 0–25 °C | Carbocation-like electrophile`**
  * **What is wrong:** With `tert-BuCl + AlCl₃`, a discrete **tert-butyl carbocation (`(CH₃)₃C⁺ [AlCl₄]⁻`)** forms (unlike primary alkyl halides, which react via polarized donor–acceptor complexes). Also note that `AlCl₃` is **catalytic** here (`cat. AlCl₃`), in crucial contrast to Friedel–Crafts acylation below.

* **`Friedel–Crafts acylation | Benzene → acetophenone | CH₃COCl/AlCl₃, excess benzene | ~80 °C | Acylium ion`**
  * **What is wrong:** Missing two essential experimental/mechanistic facts: (1) **`AlCl₃` must be stoichiometric (`>1.0 equiv`, typically `1.1–1.2 equiv`)**, NOT catalytic, because the product ketone coordinates tightly to $\text{AlCl}_3$ (`PhC(Me)=O⁺–AlCl₃⁻`), deactivating the catalyst. (2) Consequently, an **aqueous acidic workup (`then H₂O / H₃O⁺`)** is mandatory to liberate free acetophenone! Also, acetyl chloride boils at `51 °C`, so in DCM or DCE it is typically run at `0–40 °C` (or `50–80 °C` under reflux in benzene).
  * **Correction:** Reagents: `1. CH₃COCl, >1 equiv AlCl₃, DCM or excess benzene (25–80 °C); 2. H₃O⁺ / ice-water workup`.

* **`Sulfonation | Benzene → benzenesulfonic acid | SO₃/H₂SO₄ | 40–80 °C | Sulfur trioxide electrophile`**
  * **What is wrong:** Should note that sulfonation is **reversible** (heating in dilute aqueous $\text{H}_2\text{SO}_4$ effects protodesulfonation via microscopic reversibility, making $-\text{SO}_3\text{H}$ a valuable *para*-blocking group).

*(Nitration, Bromination, and Directed EAS on anisole are sound.)*

### Section 6: Mass spectrometry, ethers, and epoxides

* **`Acid-promoted epoxide opening | Propylene oxide → 2-methoxypropan-1-ol | MeOH, catalytic H₂SO₄ | 20–25 °C | Protonation → attack predominantly at more substituted carbon`**
  * **What is wrong:** **Major chemical error.** This is a famous textbook trap (explicitly highlighted in Clayden and Grossman, and documented in Parker & Isaacs, *Chem. Rev.* **1959**, *59*, 737). Acid-catalyzed methanolysis of **propylene oxide** (primary vs. unstabilized *secondary* carbon) does **not** give clean attack at the more substituted carbon—it produces a nearly **1:1 mixture** (~52–57% `2-methoxypropan-1-ol` and ~43–48% `1-methoxypropan-2-ol`) because secondary carbocation stabilization barely outweighs steric hindrance! Acid-catalyzed regioselective attack at the more substituted position holds cleanly only when that carbon is **tertiary, benzylic, or allylic**.
  * **Correction:** Change the substrate to **2,2-dimethyloxirane (isobutylene oxide) → 2-methoxy-2-methylpropan-1-ol** (>95% tertiary attack) or **styrene oxide → 2-methoxy-2-phenylethanol**, and explain: `Reversible O-protonation → borderline SN2/SN1 transition state with substantial δ⁺ at tertiary/benzylic carbon → MeOH attack with inversion → deprotonation`.

*(EI α-cleavage, McLafferty rearrangement, Williamson ether synthesis, Base-promoted epoxide opening, and Thioether synthesis are chemically sound.)*

### Section 7: Conjugation and pericyclic reactions

* **`Electrophilic 1,2-addition | Buta-1,3-diene → 3-bromobut-1-ene (major) | HBr; inert organic solvent | 0 °C | Allylic cation → kinetically favored attack`** and **`Electrophilic 1,4-addition | ... | 40 °C | Allylic cation → thermodynamic product`**
  * **What is wrong:** While `0 °C` (~71:29 1,2:1,4, per McMurry) vs `40 °C` (~15:85) is acceptable (note that **`−78 °C`** gives cleaner kinetic control, ~80–90% 1,2), the mechanistic column is circular ("kinetically favored attack", "thermodynamic product") and does not explain *why*!
  * **Correction:** For 1,2-addition (`−78 to 0 °C`, irreversible): `Protonation at C1 gives allylic cation–Br⁻ contact ion pair; fast proximity-controlled collapse at C2 (also bearing larger δ⁺) gives less stable monosubstituted alkene`. For 1,4-addition (`40 °C`, reversible): `Reversible re-ionization of 3-bromobut-1-ene equilibrates mixture toward more stable disubstituted internal alkene (predominantly (E)-1-bromobut-2-ene)`.

* **`Conjugate 1,4-addition | Cyclohex-2-enone → 3-methylcyclohexanone | (CH₃)₂CuLi, Et₂O; aqueous workup | −78 to 0 °C | Organocuprate addition at β carbon`**
  * **What is wrong:** Omits the **enolate intermediate** formed prior to workup (which can be trapped at C2 by alkyl halides in tandem conjugate addition–alkylation!) and the mechanism of cuprate addition (`Cu(I) → Cu(III)` oxidative addition/reductive elimination at the soft β-carbon → enolate → α-protonation upon `NH₄Cl/H₂O` workup).

* **`Thermal 4π electrocyclic opening | Cyclobutene → buta-1,3-diene | Thermal, gas phase; no solvent | 150–200 °C | Concerted conrotatory ring opening`**
  * **What is wrong:** Unsubstituted `cyclobutene` lacks stereochemical markers at C3 and C4, so conrotatory and disrotatory pathways give the exact same achiral molecule (`buta-1,3-diene`)!
  * **Correction:** Use **`cis-3,4-dimethylcyclobutene → (2E,4Z)-hexa-2,4-diene`** (at `150–175 °C`) or `trans-3,4-dimethylcyclobutene → (2E,4E)-hexa-2,4-diene` so the Woodward–Hoffmann conrotatory stereospecificity is observable.

* **`Thermal 6π electrocyclic closure | (2E,4Z,6E)-octa-2,4,6-triene → cis-dimethylcyclohexadiene | Heat, inert hydrocarbon | ~150 °C | Concerted disrotatory ring closure`**
  * **What is wrong:** Incomplete product name (missing locants).
  * **Correction:** Product: **`cis-5,6-dimethylcyclohexa-1,3-diene`**.

* **`Cope [3,3] rearrangement | 3-Methylhexa-1,5-diene → hepta-1,5-diene | Thermal, no solvent | ~300 °C | Six-electron C–C bond reorganization`**
  * **What is wrong:** Omits `(E)` alkene geometry and the **chair-like transition state** (with the methyl group equatorial) that controls stereoselectivity.
  * **Correction:** Product: **`(E)-hepta-1,5-diene` (major)**. Steps: `Concerted [3,3]-sigmatropic shift via chair-like 6-electron transition state (methyl substituent equatorial)`.

*(1,2-Addition to enone, Diels–Alder—note `endo` preference arises from secondary orbital interactions and diene must adopt `s-cis` conformation—and Claisen `[3,3]` rearrangement—specify `cyclohexadienone intermediate → tautomerization`—are otherwise sound.)*

### Section 8: Amine chemistry and aromatic nitrogen chemistry

* **`Azo coupling | Benzenediazonium + phenol → p-hydroxyazobenzene | NaOH, H₂O | 0–5 °C | Electrophilic aromatic substitution by diazonium ion`**
  * **What is wrong:** Strongly alkaline `NaOH` (`pH > 12`) converts `PhN₂⁺` into unreactive diazohydroxide/diazotate (`Ph–N=N–O⁻`), shutting down coupling! Weakly alkaline buffering (**`pH 9–10`**, e.g., `aq. Na₂CO₃` or dilute buffered `NaOH`) is essential so phenol is deprotonated to strongly activating phenoxide (`pKa 10`) while `PhN₂⁺` remains intact. Also specify `(E)-4-(phenyldiazenyl)phenol` (`(E)-p-hydroxyazobenzene`).

*(Amine alkylation—add final proton transfer to excess `CH₃NH₂`—Reductive amination, Diazotization, Sandmeyer, and $\text{S}_\text{N}\text{Ar}$ are sound.)*

### Section 9: Carboxylic acids and derivatives

* **`Ester saponification | Ethyl acetate → sodium acetate | NaOH, aqueous EtOH | 25–78 °C | Hydroxide addition → ethoxide loss → carboxylate`**
  * **What is wrong:** **Mechanistic error.** Expulsion of ethoxide (`EtO⁻`) from the tetrahedral intermediate produces **acetic acid (`CH₃CO₂H`)**, NOT the carboxylate ion directly! The reaction is driven irreversibly to completion by the *subsequent* acid–base proton transfer (`CH₃CO₂H + EtO⁻ → CH₃CO₂⁻ + EtOH`, $\Delta\text{p}K_\text{a} \approx 11$). Furthermore, if the isolated target is the neutral carboxylic acid rather than sodium acetate in solution, an acidic workup (`then H₃O⁺`) is required.
  * **Correction:** Steps: `Nucleophilic OH⁻ addition → tetrahedral intermediate → EtO⁻ expulsion giving carboxylic acid → irreversible proton transfer to EtO⁻/OH⁻ giving carboxylate (+ H₃O⁺ workup if isolating free acid)`.

* **`Acidic amide hydrolysis | Acetamide → acetic acid | Aqueous HCl | ~100 °C | Protonated amide → H₂O attack → C–N cleavage`**
  * **What is wrong:** Omits the stoichiometric byproduct **`+ NH₄Cl`** and why acidic amide hydrolysis is irreversible: expulsion of $\text{NH}_3$ is followed by irreversible protonation to non-nucleophilic $\text{NH}_4^+$ (`O-protonation of amide → H₂O attack → proton transfer to N → NH₃ expulsion → irreversible protonation to NH₄⁺ + carbonyl deprotonation`).

* **`Nitrile hydrolysis | Benzonitrile → benzoic acid | NaOH, aqueous EtOH; then H₃O⁺ | 80–100 °C | Addition to C≡N → amide intermediate → carboxylate`**
  * **What is wrong:** Omits the final protonation of benzoate during the `H₃O⁺` workup (`→ carboxylate → protonation on H₃O⁺ workup to benzoic acid`).

* **`Partial ester reduction | Methyl benzoate → benzaldehyde | DIBAL-H, toluene; controlled workup | −78 °C | Aluminum hydride addition; low-temperature aldehyde formation`**
  * **What is wrong:** **Major mechanistic error.** Benzaldehyde is **not** formed at `−78 °C` prior to workup! If free benzaldehyde formed in situ while unreacted DIBAL-H were still present, it would immediately be reduced to benzyl alcohol because aldehydes are *more* electrophilic than esters. DIBAL-H stops at one addition specifically because the **neutral/chelated tetrahedral aluminate intermediate (`PhCH(OMe)(OAl(i-Bu)₂)`) does not collapse at `−78 °C`**; it breaks down to benzaldehyde *only* upon quenching (`MeOH` / `H₂O` / aq. Rochelle salt workup).
  * **Correction:** Steps: `Lewis-acidic coordination of DIBAL-H to carbonyl O → hydride transfer → tetrahedral hemiacetal aluminate intermediate (stable at −78 °C, preventing second addition) → collapse to aldehyde upon hydrolytic workup`.

* **`Amide reduction | Benzamide → benzylamine | LiAlH₄, dry THF | ~66 °C | Hydride addition, C–O bond removal, further reduction`**
  * **What is wrong:** Completely omits the **mandatory aqueous/basic workup** (e.g., `2. H₂O, aq. NaOH` Fieser workup) from the Reagents column! Also vague on mechanism: primary amides are first deprotonated at N by $\text{LiAlH}_4$, undergo hydride addition, expel an aluminate oxide (`–OAlH₂⁻`)—NOT `-OH⁻`—to give an **iminium / nitrile-like intermediate**, which accepts a second hydride to give an aluminum amide that is protonated on workup.

* **`Alcohol protection | Benzyl alcohol → benzyl TBDMS ether | TBDMSCl, imidazole, DMF | 0–25 °C | Alcohol oxygen attacks silicon`** and **`Alcohol deprotection | ... | Fluoride attacks silicon; Si–O cleavage`**
  * **What is wrong:** Oversimplified mechanisms for a majors course: (1) Imidazole is a **nucleophilic catalyst** (reacting with `TBDMSCl` to generate reactive *N*-TBDMS-imidazolium chloride), and substitution at silicon proceeds via a **pentacoordinate trigonal-bipyramidal silicon intermediate** (`SN2(Si)`), not a simple carbon-like $\text{S}_\text{N}2$. (2) In TBAF deprotection, `PhCH₂O⁻` is expelled (driven by the ~580 kJ/mol `Si–F` bond) and requires protonation by trace water (`TBAF·3H₂O`) or aqueous workup to yield neutral benzyl alcohol.

*(Fischer esterification—note excess EtOH or water removal drives equilibrium—Acyl chloride alcoholysis, Acyl chloride aminolysis, and $\text{LiAlH}_4$ ester reduction are sound.)*

### Section 10: Enols, enolates, and carbon–carbon bond formation

* **`Thermodynamic enolate equilibration | 2-Methylcyclohexanone ⇌ more-substituted enolate | NaOEt, EtOH | 60–78 °C | Reversible deprotonation; equilibrating enolate distribution`**
  * **What is wrong:** Misleading in two ways: (1) Because $\text{p}K_\text{a}(\text{ketone}) \approx 20$ vs. $\text{p}K_\text{a}(\text{EtOH}) \approx 16$, equilibrium favors the **starting ketone by ~10,000 : 1** over the enolate (`NaOEt/EtOH` generates only ~0.01% equilibrium concentration of enolates—sufficient for H/D exchange or Michael addition, but useless for stoichiometric $\text{S}_\text{N}2$ alkylation with `MeI`, which would simply react with `NaOEt`!). (2) Heating to `60–78 °C` invites self-aldol side reactions; reversible equilibration occurs readily at `25 °C`. If teaching stoichiometric generation of a trappable thermodynamic enolate (as in Clayden and 5.13), use **`LDA (0.9 equiv, excess ketone as proton shuttle), THF, 0–25 °C`**, **`KH, THF, 25 °C`**, or thermodynamic silyl enol ether formation (**`TMSCl, Et₃N, DMF, 80–120 °C`**).
  * **Correction:** Either specify trace catalytic equilibration (`NaOEt, EtOH, 25 °C: Ketone ⇌ trace equilibrating enolates, K_eq ≈ 10⁻⁴; more-substituted enolate favored over less-substituted enolate`) or use `TMSCl, Et₃N, DMF, 100 °C → 1-methyl-2-(trimethylsilyloxy)cyclohexene` (or `0.9 equiv LDA, THF, 25 °C`) for stoichiometric thermodynamic enolate generation.

* **`Claisen condensation | 2 Ethyl acetate → ethyl acetoacetate | NaOEt, EtOH; acid workup | 50–78 °C | Ester enolate → acyl substitution → β-keto ester`** and **`Dieckmann cyclization | Diethyl adipate → ethyl 2-oxocyclopentanecarboxylate | NaOEt, EtOH; acid workup | 25–78 °C | Intramolecular Claisen; five-membered ring formation`**
  * **What is wrong:** **Critical mechanistic omission** in both rows! Every step up to the neutral β-keto ester is **thermodynamically uphill**. Both reactions succeed *only* because **stoichiometric `NaOEt` (`≥1 equiv`) irreversibly deprotonates the β-keto ester (`pKa ≈ 11`)** to its resonance-stabilized enolate! That enolate persists until the separate **`H₃O⁺` workup** reprotonates it to give the neutral β-keto ester (which also explains why esters with only one α-proton fail under `NaOEt` conditions).
  * **Correction:** Reagents: `1. ≥1 equiv NaOEt, EtOH (reflux); 2. aq. H₃O⁺ workup`. Steps: `Reversible enolate formation → nucleophilic acyl substitution on second ester → irreversible deprotonation of β-keto ester by EtO⁻ (thermodynamic driving force) → protonation on H₃O⁺ workup`.

* **`Robinson annulation | Cyclohexanone + methyl vinyl ketone → fused bicyclic enone (octalone) | NaOEt, EtOH | 25–78 °C | Michael addition → intramolecular aldol → E1cB dehydration`**
  * **What is wrong:** Two issues: (1) Practically, reacting an *unactivated* ketone like cyclohexanone directly with MVK and `NaOEt` gives low yields due to base-induced polymerization of MVK (that is precisely why the **Stork enamine** sequence in the very next row was invented, or why classical Robinson annulations use a 1,3-diketone/β-keto ester such as `2-methylcyclohexane-1,3-dione + MVK` → Wieland–Miescher ketone!). (2) "Octalone" is vague (`4,4a,5,6,7,8-hexahydronaphthalen-2(3H)-one`, or `Δ¹⁽⁹⁾-2-octalone`), and the steps omit the **proton-transfer equilibration** required after Michael addition to generate the terminal methyl enolate that closes the 6-membered ring.
  * **Correction:** Use `2-methylcyclohexane-1,3-dione + MVK | cat. KOH or proline, MeOH/H₂O` (or note the limitation on cyclohexanone), give the systematic/trivial name `Δ¹⁽⁹⁾-2-octalone`, and insert `→ proton-transfer enolate equilibration → intramolecular 6-endo-trig aldol → E1cB dehydration`.

* **`β-Keto acid decarboxylation | Ethyl acetoacetate → acetone + CO₂ | Aqueous NaOH; then H₃O⁺ and heat | ~80–100 °C | Ester hydrolysis → β-keto acid → cyclic proton-transfer decarboxylation`**
  * **What is wrong:** Omits that the concerted 6-membered pericyclic decarboxylation initially produces the **enol** (`prop-1-en-2-ol + CO₂`), which then **tautomerizes** to acetone. Also, decarboxylating unalkylated ethyl acetoacetate just to make acetone has no synthetic purpose; using an alkylated acetoacetate (e.g., `ethyl 2-benzyl-3-oxobutanoate → 4-phenylbutan-2-one + CO₂`, the acetoacetic ester synthesis) is far more instructive.

*(Keto–enol tautomerization—add base-catalyzed pathway for contrast—Kinetic enolate formation, Enolate alkylation, α-Halogenation—add final deprotonation—Aldol addition, Aldol condensation—specify `(E)-4-phenylbut-3-en-2-one`—E1cB elimination, Michael addition—add enolate protonation—and Stork enamine are sound.)*

### Section 11: Carbocation rearrangements and radical reactions

* **`Pinacol rearrangement | Pinacol → pinacolone | H₂SO₄, aqueous medium | 50–80 °C | OH protonation → H₂O loss → 1,2-methyl shift with carbonyl formation`**
  * **What is wrong:** Omits the final **deprotonation** of the protonated ketone (`oxocarbenium ion → pinacolone + H⁺`).

* **`Radical halogenation | Cyclohexane → bromocyclohexane | Br₂, hν, excess cyclohexane as solvent | 20–40 °C | Br• initiation → H abstraction → Br transfer`**
  * **What is wrong:** (1) Cyclohexane has 12 identical hydrogens, hiding the hallmark **regioselectivity of radical bromination** (tertiary > secondary > primary by ~1600 : 82 : 1 via an endothermic, late transition state—Hammond's postulate!). (2) Does not indicate that H-abstraction and Br-atom transfer form a **self-sustaining chain propagation cycle**.
  * **Correction:** Change example to `2-methylbutane` or `isobutane → 2-bromo-2-methylpropane (>99%)` and write: `Initiation: Br₂ + hν → 2 Br•; Propagation cycle: endothermic H-abstraction giving tertiary radical → Br-atom transfer from Br₂ regenerating Br•; Termination: radical–radical coupling`.

* **`Allylic bromination | Cyclohexene → 3-bromocyclohexene | NBS, radical initiator, CCl₄ | ~77 °C | Allylic H abstraction → resonance-stabilized radical → bromination`**
  * **What is wrong:** (1) **Mechanistic omission:** NBS itself is *not* the direct brominating agent in the main propagation step! Trace `HBr` reacts ionically with NBS to generate a **very low steady-state concentration of `Br₂`**, which suppresses competing ionic `Br₂` addition across the alkene while `Br₂` traps the allylic radical (regenerating `Br•`, which abstracts the next allylic H to regenerate `HBr`). (2) **Solvent:** While `CCl₄` (`bp 77 °C`) is historically classic, it is ozone-depleting, hepatotoxic, and phased out under the Montreal Protocol; modern teaching tables should list **`PhCF₃` (trifluorotoluene) or `CH₃CN`/`PhH`** alongside historical `CCl₄`.

---

## 2. Missing Reactions and Mechanisms

A rigorous majors sequence modeled on MIT 5.12/5.13 using Clayden and Grossman covers substantially more mechanistic breadth than the 69 rows above. Below are the key omissions, divided between topics **already promised by the syllabus** and important reactions **beyond the explicit syllabus wording**.

### A. Missing from topics explicitly in the syllabus

**Essential:**
1. **Conformational control in E2 & Hofmann vs. Zaitsev E2 (Sem 1, Weeks 6 & 8):** The syllabus explicitly lists *"Hofmann products, antiperiplanar geometry"* and *"conformational control"*, yet the table has **no bulky-base E2 row** (e.g., `2-bromo-2-methylbutane + KOt-Bu / t-BuOH → 2-methylbut-1-ene`) and **no cyclohexane trans-diaxial E2 comparison** (e.g., fast vs. slow elimination of *cis*- vs. *trans*-1-bromo-4-*tert*-butylcyclohexane or neomenthyl vs. menthyl chloride).
2. **Sulfonate ester formation & $\text{PBr}_3$ substitution of alcohols (Sem 1, Weeks 7 & 11):** Alcohol activation via **`TsCl` or `MsCl`, pyridine** (retention at C, enabling clean $\text{S}_\text{N}2$ inversion) and **`PBr₃`** (`ROH → RBr` with inversion) are missing; only `SOCl₂` is included.
3. **Basic Wagner–Meerwein 1,2-hydride and 1,2-alkyl shifts (Sem 1, Weeks 7 & 9; Sem 2, Week 13):** Simple carbocation rearrangements during $\text{S}_\text{N}1/\text{E}1$ and alkene hydrohalogenation/hydration (e.g., `3,3-dimethylbut-1-ene + HCl → 2-chloro-2,3-dimethylbutane`) are absent; only the specialized Pinacol rearrangement appears.
4. **Swern oxidation (Sem 1, Week 11):** `(COCl)₂, DMSO, DCM, −78 °C; then Et₃N`. Mechanistically far richer and synthetically more important in 5.12/5.13/Clayden than PCC (electrophilic activation of DMSO → alkoxysulfonium ion → sulfur ylide → intramolecular 5-membered *syn* elimination releasing `Me₂S`).
5. **Diastereoselective carbonyl addition: Felkin–Anh (and chelation-control) models (Sem 1, Weeks 6 & 13):** Nucleophilic addition to α-chiral aldehydes/ketones is the primary vehicle for teaching acyclic *stereoselectivity* (Sem 1, Week 6) in Clayden and 5.12/5.13.
6. **Acetal hydrolysis & carbonyl deoxygenations (Sem 1, Weeks 12–14):** Reverse of acetalization (`H₃O⁺, H₂O`—essential when using acetals as protecting groups in Sem 2!) plus **Wolff–Kishner** (`H₂NNH₂, KOH, ~180 °C`) and/or **Clemmensen** (`Zn(Hg), conc. HCl`) ketone deoxygenation, which are indispensable with Friedel–Crafts acylation to synthesize primary alkylbenzenes without rearrangement.
7. **Arene side-chain & nitro reductions (Sem 1, Week 14; Sem 2, Week 8):** **Nitroarene reduction** (`H₂, Pd/C` or `Sn/HCl`, `Fe/HCl`: `ArNO₂ → ArNH₂`, linking EAS nitration to Sem 2 diazonium chemistry!) and **benzylic oxidation** (`KMnO₄, H₂O, heat → ArCO₂H`).
8. **Acidic ether cleavage, organometallic epoxide opening, and sulfur oxidation/alkylation (Sem 2, Week 4):** Week 4 explicitly specifies *"Ethers, epoxides and sulfides: Ring opening, regioselectivity, sulfur nucleophiles"*. Missing: `R–O–R' + HBr/HI` ether cleavage, **`RMgBr` / `RLi` / `LiAlH₄` nucleophilic opening of epoxides** (crucial two-carbon homologation in synthesis!), **sulfonium salt formation** (`R₂S + MeI → R₂S⁺Me`), and **oxidation of sulfides to sulfoxides (`NaIO₄` or 1 equiv `mCPBA`) and sulfones (2 equiv `mCPBA`)**.
9. **Photochemical pericyclic reactions, `[2+2]` & 1,3-dipolar `[3+2]` cycloadditions, and `[1,5]`-H shifts (Sem 2, Weeks 6–7):** Every pericyclic row in Section 7 is **thermal**! Teaching orbital symmetry and *"Diels–Alder and other cycloadditions, sigmatropic rearrangements"* requires:
   * **Photochemical electrocyclic reactions** (`4π` disrotatory closure; `6π` conrotatory closure) to contrast HOMO vs. excited-state SOMO/LUMO symmetry;
   * **Photochemical `[2+2]` alkene cycloaddition** (and/or thermal ketene `[2+2]` cycloaddition);
   * **1,3-Dipolar `[3+2]` cycloadditions** (e.g., azide–alkyne Huisgen/CuAAC cycloaddition, plus explicitly cross-referencing ozonolysis and `OsO₄`);
   * **Suprafacial `[1,5]`-hydride shifts** (contrasted with symmetry-forbidden suprafacial `[1,3]`-H shifts, e.g., in cyclopentadienes).
10. **Selective primary amine syntheses, additional diazonium substitutions, and Hofmann/Curtius chemistry (Sem 2, Week 8):**
    * **Azide $\text{S}_\text{N}2$ + reduction** (`NaN₃`, then `H₂/Pd` or `PPh₃/H₂O` Staudinger) or **Gabriel phthalimide synthesis** (standard synthetic answers to amine overalkylation);
    * Diazonium conversions to **phenols** (`H₂O, heat` via aryl cation), **aryl iodides** (`KI`, no Cu needed), **aryl nitriles** (`CuCN`), **aryl fluorides** (`HBF₄`, heat — Balz–Schiemann), and **deamination** (`H₃PO₂` — vital for using `-NH₂` as a temporary directing group!);
    * **Curtius rearrangement** (`RCOCl → RCON₃ → R–N=C=O → RNH₂` via concerted 1,2-shift with retention; also fits Week 13 nitrene/rearrangement chemistry) and **Hofmann elimination** (`excess MeI; Ag₂O, H₂O, heat` → *anti* E2 giving Hofmann alkene).
11. **Carboxylic acid activation, coupling reagents, organometallics with acyl derivatives, nitriles, and protecting groups (Sem 2, Weeks 9–10 & 14):**
    * **Acid chloride synthesis** (`RCO₂H + SOCl₂` or `(COCl)₂, cat. DMF` via Vilsmeier iminium intermediate);
    * **Carbodiimide (`DCC` / `EDC`, `cat. DMAP`) amide/ester coupling** and **anhydride chemistry**;
    * **Organometallic reactions of esters, Weinreb amides, and nitriles:** Esters + 2 equiv `RMgBr` → $3^\circ$ alcohols; **Weinreb amides** (`RCON(OMe)Me + RMgBr/RLi → tetrahedral Mg/Li chelate → ketone` upon workup, a signature 5.12/5.13 reaction); and **nitriles + `RMgBr` → ketones** / **nitriles + `DIBAL-H` → aldehydes** / **nitriles + `LiAlH₄` → $1^\circ$ amines** (Week 10 explicitly lists *nitriles* and *reductions*);
    * **Carbonyl & amine protecting groups** (acetals/ketals for aldehydes/ketones/diols; **Boc** protection with `Boc₂O` and deprotection with `TFA, DCM` via *tert*-butyl cation/isobutylene + decarboxylation).
12. **Malonic/acetoacetic ester syntheses & diastereoselective aldol (Zimmerman–Traxler) (Sem 2, Weeks 11–12):**
    * Full **malonic ester** and **acetoacetic ester alkylation–hydrolysis–decarboxylation** sequences;
    * **Zimmerman–Traxler chair transition state** for lithium/boron enolate aldols (`Bu₂BOTf, i-Pr₂NEt`: `(Z)`-enolate → *syn* aldol; `(E)`-enolate → *anti* aldol), central to Clayden and MIT 5.13.
13. **Carbenes, benzyne, and radical cyclizations/dehalogenations (Sem 1, Week 10; Sem 2, Week 13):** Week 13 covers *"Reactive intermediates: Carbocation rearrangements, radicals, radical chain reactions"*. Essential additions:
    * **`Bu₃SnH, AIBN` radical chain dehalogenation** and **`5-exo-trig` radical cyclization** (hex-5-enyl radical clock / Baldwin's rules—heavily taught in 5.13 and Clayden);
    * **Carbenes & carbenoids** (`CHCl₃ + KOt-Bu → :CCl₂` `[1+2]` alkene addition; **Simmons–Smith** `CH₂I₂, Zn(Cu)` stereospecific *syn* cyclopropanation);
    * **Benzyne (aryne) elimination–addition** (`halobenzene + NaNH₂ / liq. NH₃` → cine substitution).

**Optional (within syllabus topics):**
* **Haloform reaction** (`Br₂/I₂, NaOH` on methyl ketones → carboxylate + `CHX₃`), **Mannich reaction** (enol/enolate + formaldehyde/amine → β-aminoketone), **Cope elimination** of amine *N*-oxides (thermal intramolecular *syn* elimination), **Lemieux–Johnson cleavage** (`cat. OsO₄, NaIO₄`), **Corey–Chaykovsky epoxidation/cyclopropanation** (sulfonium/sulfoxonium ylides, Sem 2 Week 4), and **cheletropic extrusion of $\text{SO}_2$** from sulfolenes (Sem 2 Week 7).

### B. Important reactions for chemistry majors not explicitly named in the syllabus

* **Essential for modern chemistry majors:**
  1. **Pd-catalyzed cross-coupling (Suzuki–Miyaura, plus Sonogashira/Heck/Buchwald–Hartwig overview):** Even though transition-metal catalysis is absent from the older 2005/2006 MIT OCW headers, modern MIT 5.12/5.13 and Clayden (Ch. 40) treat Pd cross-coupling (`Pd(0)` oxidative addition → transmetallation → reductive elimination) as indispensable for $\text{C}(\text{sp}^2)\text{–C}(\text{sp}^2)$ synthesis.
  2. **Baeyer–Villiger oxidation** (`ketone + mCPBA → ester/lactone`; Criegee intermediate + concerted 1,2-migration with stereochemical retention and migratory aptitude `H > 3° > 2° ≈ Ph > 1° > Me`). Fits seamlessly into Carbonyls, Carboxylic Derivatives, or Week 13 Rearrangements.
  3. **Birch reduction** (`arene + Na/Li, liq. NH₃, EtOH`: `1,4-cyclohexadiene`, contrasting regioselectivity of EDG vs. EWG substituents). Fits Aromaticity or Radicals/SET.
  4. **Horner–Wadsworth–Emmons (HWE) olefination** (`phosphonate ester + NaH + aldehyde → (E)-α,β-unsaturated ester`, water-soluble phosphate byproduct; superior complement to Wittig).

* **Optional / Enrichment:**
  * **Alkene metathesis** (Grubbs Ru alkylidene catalysts; Chauvin `[2+2]` metallacyclobutane mechanism — great synthesis tool in Week 14);
  * **Beckmann rearrangement** (oxime + acid/`TsCl` → amide, *anti* migration) and **Favorskii rearrangement** (α-haloketone + alkoxide → cyclopropanone → ester);
  * **Mitsunobu reaction** (`ROH + NuH + PPh₃ + DEAD/DIAD` — stereospecific $\text{S}_\text{N}2$ inversion of alcohols);
  * **Sharpless asymmetric epoxidation / dihydroxylation** (illustrative asymmetric catalysis capstone).

---

## 3. Organization and Alignment with the Syllabus

### Where the current organization falls short

1. **Broken week-by-week correspondence:**
   * **Semester 1, Section 2 (Weeks 9–10):** Includes **Radical hydrohalogenation (`HBr, peroxides`)** nine weeks before radicals and radical chains are formally taught in **Semester 2, Week 13**, and includes **Anti dihydroxylation starting from cyclohexene oxide**, which belongs in **Semester 2, Week 4 (Epoxides)**.
   * **Semester 1, Section 4 (Weeks 12–13):** Reverses the syllabus order! Week 13 reactions (`NaBH₄` and Grignard additions) are placed *above* Week 12 reactions (cyanohydrins, acetals, imines, enamines), with Wittig (Week 13) stranded at the bottom.
   * **Semester 2, Section 6 (Weeks 1 & 4):** Lumps **70 eV gas-phase EI mass-spectrometric fragmentations (Week 1)** into the exact same table as **solution-phase Williamson ether syntheses and epoxide openings (Week 4)**. Gas-phase radical-cation unimolecular decompositions have no "reagents", "solvents", or reaction temperatures ("Source-dependent"), making the shared columns awkward and pedagogically confusing.
   * **Semester 2, Section 7 (Weeks 5–7 & 12):** Mixes **organometallic 1,2- vs. 1,4-additions to enones** (polar carbonyl/conjugate addition chemistry, related to Carbonyls and Week 12 Michael chemistry) with **pericyclic reactions**, and places **Diels–Alder cycloadditions (Week 7)** *before* **electrocyclic ring openings/closures (Week 6)**—backwards relative to the syllabus, which rightly uses electrocyclic reactions in Week 6 to introduce FMO/Woodward–Hoffmann symmetry before cycloadditions and sigmatropic shifts in Week 7.
   * **Semester 2, Section 8 (Week 8):** Appends **$\text{S}_\text{N}\text{Ar}$ (`1-fluoro-4-nitrobenzene + NaOMe`)** to the Amine table solely because a nitro group is present as an electron-withdrawing spectator. $\text{S}_\text{N}\text{Ar}$ belongs either alongside Aromatic Chemistry (contrasting EAS vs. $\text{S}_\text{N}\text{Ar}$ vs. benzyne) or with Addition–Elimination mechanisms.
   * **Semester 2, Section 9 (Weeks 9–10):** Mixes acid-catalyzed and basic acyl substitutions randomly rather than ordering derivatives down the **thermodynamic reactivity ladder** (`acyl chloride → anhydride → ester → carboxylic acid → amide / nitrile → carboxylate`), which is the central organizing principle of Week 9 ("Acyl substitution, order of reactivity").

2. **Disconnected "Mechanistic primitives" summary:**
   * The *"How I would organize the mechanism knowledge"* table at the very end is conceptually excellent—it mirrors Grossman and Clayden's philosophy stated in the syllabus—but it is completely **uncoupled** from the 11 reaction tables above it. Students cannot look at a reaction row and see which elementary primitives compose it.

3. **Missing stereochemical/regiochemical column:**
   * Because stereospecificity, stereoselectivity, and regioselectivity are crammed inconsistently into either the "Example reaction" or "Key mechanistic steps" column, crucial selectivity rules (*syn* vs. *anti*, inversion vs. racemization, *endo*, $(E)/(Z)$, Markovnikov) are omitted in nearly a third of the rows.

### Recommended structure

For a majors course modeled on MIT 5.12/5.13, organize the reference document in three coordinated layers:

1. **Put the Mechanistic Primitives Taxonomy *first* (with short codes):**
   Open the guide with the elementary mechanistic steps (`PT` = proton transfer, `SN2` = concerted substitution, `DN/AN` = carbocation dissociation/capture, `AdE` = electrophilic addition, `AdN` = nucleophilic addition to $\pi$, `Acyl-AE` = tetrahedral acyl addition–elimination, `E2`/`E1cB`, `1,2-Shift`, `Peri` = pericyclic reorganization, `Rad`/`SET` = radical/single-electron transfer). Every row in the main tables can then list its primitive sequence explicitly (e.g., Fischer esterification: `PT → AdN → PT → E(H₂O) → PT`).
2. **Align the Main Reaction Tables strictly with the Syllabus Modules—with a dedicated *Selectivity & Stereochemistry* column:**
   * **Add a 6th column (`Regio- & Stereoselectivity`)** to every reaction table (`Inversion`, `Racemization + rearrangement`, `Anti addition (racemic/meso)`, `Syn [3+2]`, `Conrotatory`, `Zimmerman–Traxler syn`, etc.) so selectivity is never omitted.
   * **Separate Mass Spectrometry (Sem 2, Week 1)** into its own dedicated spectroscopy mini-table with tailored columns: `Fragmentation Type | Precursor Radical Cation | Products (m/z + Neutral Loss) | Arrow Type (1e⁻ vs 2e⁻) | Structural Trigger` (covering homolytic $\alpha$-cleavage, inductive cleavage, retro-Diels–Alder fragmentation of cyclohexenes, and McLafferty rearrangement).
   * **Fix chronological sequencing:**
     * *Sem 1:* (1) $\text{S}_\text{N}2/\text{S}_\text{N}1/\text{E}2/\text{E}1$ + Alcohol activation & Chair/Hofmann control (Wks 6–8) → (2) Polar & Concerted Alkene Additions/Oxidations (Wks 9–10; keep `HBr/ROOR` as a forward-linked preview to Sem 2 Wk 13) → (3) Alkynes & Alcohol Oxidations (Wk 11) → (4) Reversible Hetereo-Additions to Aldehydes/Ketones: Hydrates, Acetals, Imines, Enamines, Cyanohydrins (Wk 12) → (5) Irreversible Hydride, Organometallic & Ylide Additions + Felkin–Anh & Deoxygenations (Wk 13) → (6) Aromaticity, EAS, $\text{S}_\text{N}\text{Ar}$ & Benzylic/Nitro Reactions (Wk 14).
     * *Sem 2:* (7) MS Fragmentations (Wk 1) → (8) Ethers, Epoxides & Sulfides (Wk 4) → (9) Allylic/Conjugated Systems (Wk 5) → (10) Pericyclic I: Thermal vs. Photochemical Electrocyclics (Wk 6) → (11) Pericyclic II: `[4+2]`, `[2+2]`, `[3+2]` Cycloadditions & `[3,3]`/`[1,5]` Sigmatropic Shifts (Wk 7) → (12) Amines, Diazoniums & Curtius/Hofmann (Wk 8) → (13) Carboxylic Acid Derivatives ordered down the Reactivity Ladder + Hydride/Organometallic Additions & Protecting Groups (Wks 9–10) → (14) Enols & Enolates I: Tautomerization, Kinetic/Thermodynamic Control, $\alpha$-Halogenation & Alkylation (Wk 11) → (15) Enolates II: Aldol (incl. Zimmerman–Traxler), Claisen/Dieckmann, Conjugate Addition (Cuprates, Michael, Stork) & Robinson Annulation (Wk 12) → (16) Reactive Intermediates: Carbocation Rearrangements, Carbenes, Benzyne, Radicals (`Br₂`, NBS, `HBr/ROOR`, `Bu₃SnH` `5-exo-trig`) & Pd Cross-Coupling (Wk 13).
3. **Close with a Synthesis & Chemoselectivity Quick-Reference (for Sem 2, Week 14):**
   Include two compact capstone tables for Week 14 ("Synthesis and mechanism together"): (a) a **Chemoselectivity Matrix** comparing reducing agents (`NaBH₄`, `LiBH₄`, `DIBAL-H`, `BH₃·THF`, `LiAlH₄`, `H₂/Pd`) and oxidizing agents (`Swern/DMP/PCC`, `Jones`, `mCPBA`, `OsO₄`, `O₃`) across functional groups, and (b) a **C–C Bond Disconnection Index** grouping reactions by target pattern (`1,1-`, `1,2-`, `1,3-`, `1,4-`, and `1,5-difunctionalized` relationships).
