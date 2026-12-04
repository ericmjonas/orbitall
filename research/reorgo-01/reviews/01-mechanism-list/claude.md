# Claude: Review of the proposed mechanism table

*Claude's answer to [this question](index.md). Model `claude-fable-5-2`, written
on 2026-12-04 as a Claude Code subagent, from the same `prompt.txt` as the other
agents. It's from memory and hasn't been checked.*

---

## Overall verdict

The table is mostly sound. I found no row whose product is flatly wrong, and the
reagents and temperatures are nearly all reasonable teaching conditions. Its
weaknesses are of three kinds:

- **One row teaches a wrong regiochemical rule:** the acid-catalyzed opening of
  propylene oxide.
- **Many examples cannot show the feature the row is about.** Symmetric or
  unsubstituted substrates are used for Markovnikov hydration, syn
  hydroboration, syn hydrogenation, conrotatory opening and radical selectivity.
- **Several mechanism descriptions leave out the step that matters.** Examples
  are the oxaphosphetane in the Wittig reaction, the final deprotonation in the
  Claisen condensation and the stable tetrahedral intermediate in the DIBAL-H
  reduction.

The coverage gaps are larger than the errors. The syllabus names Hofmann
elimination products, carbocation rearrangements, sulfides, anhydrides, the
other cycloadditions and photochemical pericyclic reactions, and the table has
no row for any of them.

Confidence labels below: **high** means I would mark it in an exam script
without checking; **medium** means I am fairly sure but would check a source
before printing it; **low** means it is a recollection worth verifying.

## 1. Technical errors

### 1.1 Rows that are wrong or seriously misleading

**Acid-promoted epoxide opening** (high confidence that the row is misleading;
medium on the exact ratio)

> Acid-promoted epoxide opening | Propylene oxide → 2-methoxypropan-1-ol | MeOH, catalytic H₂SO₄ | 20–25 °C | Protonation → attack predominantly at more substituted carbon

- **Problem:** propylene oxide is a primary/secondary epoxide. For these, acid
  opening does not go mainly at the more substituted carbon. It gives a mixture,
  and attack at the less hindered primary carbon is usually still the larger
  share. McMurry, one of the course's own texts, gives 1,2-epoxypropane with HCl
  as about 90% 1-chloro-2-propanol. So the row contradicts the textbook.
- **Why it matters:** the "more substituted carbon" rule is reliable only when
  one carbon is tertiary, benzylic or allylic, where the transition state has
  real cationic character.
- **Correction:** use 2,2-dimethyloxirane (isobutylene oxide) → 
  2-methoxy-2-methylpropan-1-ol, or 1-methylcyclohexene oxide, or styrene oxide.
  Say in the steps column that the opening is still backside (inversion, trans
  product), with a loose, SN1-like SN2 transition state and no free carbocation.
- The same fix applies to the closing sentence "The contrasting epoxide openings
  illustrate how protonation changes regioselectivity", which is true only with
  a suitable substrate.

**Partial ester reduction** (high confidence on the mechanism; medium on the
practical point)

> Partial ester reduction | Methyl benzoate → benzaldehyde | DIBAL-H, toluene; controlled workup | −78 °C | Aluminum hydride addition; low-temperature aldehyde formation

- **Problem:** the aldehyde is not formed at low temperature. The reaction stops
  because the tetrahedral aluminium hemiacetal intermediate is stable at −78 °C
  and does not collapse. The aldehyde appears only on aqueous workup, after the
  remaining hydride has been destroyed. This is the whole reason the reaction
  works, and the row says the opposite.
- **Correction:** "Lewis-acidic Al coordinates C=O → one hydride delivered →
  tetrahedral O–Al hemiacetal stable at −78 °C → collapses to aldehyde on
  workup. One equivalent of DIBAL-H."
- **Practical note:** over-reduction to the alcohol is common, and students
  should hear that this reaction is less reliable than textbooks suggest. An
  aliphatic ester is the more usual example.

**Wittig olefination** (high)

> Wittig olefination | Benzaldehyde → styrene | Ph₃P=CH₂, dry THF | 0–25 °C | Phosphorus ylide addition → alkene + Ph₃P=O

- **Problem 1:** the key intermediate is missing. The steps are [2+2]
  cycloaddition (or addition then ring closure) to a four-membered
  oxaphosphetane, then cycloreversion driven by the strong P=O bond. Without the
  oxaphosphetane the row is not a mechanism.
- **Problem 2:** Ph₃P=CH₂ is not a bottle reagent. Give the full sequence:
  Ph₃P + CH₃Br → Ph₃P⁺CH₃ Br⁻ (SN2), then n-BuLi, NaH or KOt-Bu in THF.
- **Suggestion:** an example that makes a 1,2-disubstituted alkene would let the
  table mention Z selectivity for unstabilized ylides and E for stabilized ones.

**Claisen condensation** (high)

> Claisen condensation | 2 Ethyl acetate → ethyl acetoacetate | NaOEt, EtOH; acid workup | 50–78 °C | Ester enolate → acyl substitution → β-keto ester

- **Problem:** the steps omit the one that drives the reaction. Every step up to
  the β-keto ester is unfavorable or roughly thermoneutral. The reaction goes
  because ethoxide deprotonates the product (pKa about 11) essentially
  irreversibly.
- **Consequences to state:** a full equivalent of base is needed, the ester must
  have two α-hydrogens, and the "acid workup" exists to reprotonate the
  product's enolate.
- **Correction:** "Ester enolate → addition to second ester → loss of EtO⁻ →
  deprotonation of the β-keto ester (driving force) → acid workup."
- The Dieckmann row needs the same note. Also say that the alkoxide must match
  the ester to avoid transesterification.

**Allylic bromination** (high)

> Allylic bromination | Cyclohexene → 3-bromocyclohexene | NBS, radical initiator, CCl₄ | ~77 °C | Allylic H abstraction → resonance-stabilized radical → bromination

- **Problem 1:** the row hides the role of NBS. The chain carrier is Br•, not
  the succinimidyl radical. NBS reacts with the HBr by-product to supply Br₂ at
  a very low, steady concentration. That low concentration is why allylic
  substitution beats addition to the C=C. The allyl radical then takes Br from
  Br₂.
- **Problem 2:** cyclohexene's allyl radical is symmetric, so the example
  cannot show allylic transposition. Add a note or a second example such as
  oct-1-ene, which gives a mixture of 3-bromooct-1-ene and 1-bromooct-2-ene.
- **Problem 3:** CCl₄ is the historical solvent but is toxic and largely
  withdrawn. Mark it as historical; trifluoromethylbenzene is one of the usual
  replacements (medium confidence on what is now most common).

**Mechanistic primitives table, nucleophilic substitution row** (high)

> Nucleophilic substitution | Bond formation at electrophile coupled to leaving-group loss | SN2, Williamson, some acyl substitutions

- **Problem 1:** listing "some acyl substitutions" here contradicts the
  addition–elimination row two lines below. It also invites the most common
  student error in carbonyl chemistry, which is drawing a direct SN2
  displacement at an acyl carbon. Remove it.
- **Problem 2:** "coupled to leaving-group loss" excludes SN1. Either add a
  separate primitive for heterolysis (ionization to a carbocation, and its
  reverse, capture of a cation by a nucleophile) or reword the row.
- **Other gaps in this table:** homolysis is missing, the radical row lists
  only propagation, and electrophilic aromatic substitution appears nowhere,
  although it is an addition–elimination on a π system.

### 1.2 Rows where the reagent or example is doubtful

**Alkyne hydroboration–oxidation** (medium)

> Alkyne hydroboration–oxidation | Hex-1-yne → hexanal | 9-BBN, THF; then H₂O₂/NaOH | 0–25 °C

- As I recall, 9-BBN is a poor choice for stopping at the vinylborane with a
  terminal alkyne: it tends to add twice unless the alkyne is in excess.
- The standard reagents are disiamylborane (Sia₂BH) or dicyclohexylborane, and
  those are what the textbooks use. Change the reagent.
- Add "syn addition, boron on the terminal carbon" to the steps.

**Acid-catalyzed hydration** (high that it is a poor example)

> Acid-catalyzed hydration | Cyclohexene → cyclohexanol | Dilute H₂SO₄, H₂O | 25–60 °C | Carbocation formation → H₂O addition

- Cyclohexene is symmetric, so it cannot show Markovnikov selectivity, which is
  the point of weeks 9 and 10.
- A simple secondary alkene hydrates slowly in dilute acid at these
  temperatures, and the equilibrium is not strongly on the alcohol side. The E1
  row runs the same reaction backwards.
- **Correction:** use 2-methylpropene → tert-butanol or 1-methylcyclohexene →
  1-methylcyclohexanol, and say that the reaction is the microscopic reverse of
  E1 dehydration, controlled by temperature and water concentration.

**Robinson annulation** (medium)

> Robinson annulation | Cyclohexanone + methyl vinyl ketone → fused bicyclic enone (octalone) | NaOEt, EtOH | 25–78 °C

- The mechanism given is right, but plain cyclohexanone with MVK and ethoxide is
  a poor reaction in practice: MVK polymerizes and the ketone is alkylated more
  than once. This is why the Stork enamine route exists.
- The product is not named. It is 4,4a,5,6,7,8-hexahydronaphthalen-2(3H)-one.
- **Correction:** use 2-methylcyclohexane-1,3-dione + MVK → the
  Wieland–Miescher ketone, which is the classic case and works because the
  donor is a stabilized enolate. Or keep the row and add the caveat.

**Amide reduction** (medium)

> Amide reduction | Benzamide → benzylamine | LiAlH₄, dry THF | ~66 °C | Hydride addition, C–O bond removal, further reduction

- "C–O bond removal" is too vague. The point to teach is that the tetrahedral
  intermediate expels oxygen (as an aluminate) and not nitrogen, giving an
  iminium ion, which takes the second hydride. That is why amides give amines
  while esters give alcohols.
- A primary amide is the least clean case, because LiAlH₄ first removes the N–H
  protons. N,N-Dimethylbenzamide → N,N-dimethylbenzylamine shows the iminium
  ion directly.

**Thermodynamic enolate equilibration** (medium)

> Thermodynamic enolate equilibration | 2-Methylcyclohexanone ⇌ more-substituted enolate | NaOEt, EtOH | 60–78 °C

- The idea is right, but ethoxide (conjugate acid pKa about 16) deprotonates a
  ketone (pKa about 19 to 20) only to a small extent. Under these conditions
  the enolate is a minor species, and self-aldol reaction competes.
- Say so, and note that preparatively the thermodynamic enolate is made with a
  slight excess of ketone over a strong base, or trapped as the silyl enol ether
  with Me₃SiCl and Et₃N.
- The preference for the more substituted enolate is moderate, not complete.

**HBr addition to butadiene** (medium)

> at 0 °C, roughly 70% of the product is the 1,2-adduct; at 40 °C, roughly 85% is the 1,4-adduct. That is an unusually clean illustration of kinetic versus thermodynamic product control.

- The numbers match the usual textbook figures (71:29 and 15:85).
- "Unusually clean" overstates it. The 40 °C ratio requires time for the
  products to equilibrate through re-ionization, so temperature alone does not
  set it. The reason for the kinetic preference is also still argued: charge
  distribution in the allyl cation versus collapse of the ion pair near the
  carbon that was just protonated.
- Since the syllabus asks students to separate evidence from illustration, this
  is a good place to say that. Also specify (E)-1-bromobut-2-ene.

### 1.3 Examples that cannot show what the row is about

These rows are correct, but the substrate hides the point (high confidence for
all).

| Row | Problem | Better example |
| --- | --- | --- |
| SN2, 1-bromobutane → 1-iodobutane | The steps say "inversion", but there is no stereocentre. The driving force, precipitation of NaBr from acetone, is also not stated. | Keep it as the Finkelstein example and add (R)-2-bromooctane + NaI or NaN₃ → (S) product. |
| SN1, tert-butyl chloride in H₂O/EtOH | The product is not only tert-butanol: tert-butyl ethyl ether and some 2-methylpropene also form. No stereochemistry is shown. | Use aqueous acetone, or list the mixture. Add a stereochemical example showing racemization. |
| E2, 2-bromobutane | The alkene geometry is not given. Substitution also competes with ethoxide. | State (E)-but-2-ene as major, (Z) and but-1-ene as minor. Add a cyclohexane case (menthyl versus neomenthyl chloride) for the anti-periplanar requirement. |
| Hydroboration–oxidation, 1-hexene | It cannot show syn addition. The oxidation step is missing from the steps. | 1-Methylcyclohexene → trans-2-methylcyclohexanol. Add: HOO⁻ attacks boron → 1,2-alkyl shift from B to O with retention → borate hydrolysis. |
| Catalytic hydrogenation, cyclohexene | It cannot show syn addition. | 1,2-Dimethylcyclohexene → cis-1,2-dimethylcyclohexane. |
| Thermal 4π opening, cyclobutene | Unsubstituted cyclobutene cannot show conrotation. | cis-3,4-Dimethylcyclobutene → (2E,4Z)-hexa-2,4-diene, paired with the trans isomer → (2E,4E). |
| Radical halogenation, cyclohexane | All hydrogens are equivalent, so there is no selectivity to explain. | 2-Methylpropane or 2-methylbutane with Cl₂ and with Br₂, to teach the reactivity–selectivity argument (Hammond postulate). |
| Pinacol rearrangement as the only cation rearrangement | Pinacol is a special case, driven by forming a C=O. | Add ordinary hydride and alkyl shifts; see section 2. |

### 1.4 Incomplete mechanisms and smaller corrections

- **Ozonolysis.** "Ozonide formation → reductive cleavage" skips the mechanism.
  Give: 1,3-dipolar cycloaddition → primary ozonide (molozonide) →
  cycloreversion to a carbonyl oxide plus a carbonyl → second cycloaddition to
  the ozonide (1,2,4-trioxolane) → reduction by Me₂S. (High.)
- **Radical halogenation.** "Br• initiation" is loose wording. Initiation is
  homolysis of Br₂ by light. Termination steps are missing here and in the
  radical HBr row. For radical HBr addition, say why the regiochemistry
  reverses: Br• adds first and gives the more stable secondary radical. Also say
  that the peroxide effect works only for HBr. (High.)
- **Oxymercuration.** Add that the demercuration step goes through a radical and
  is not stereospecific, and that the reaction avoids rearrangement. (High.)
- **Dissolving-metal reduction.** Name the intermediates: radical anion → vinyl
  radical → vinyl anion. The trans geometry is set at the vinyl radical or
  anion. NH₃ is the proton source. (High.)
- **Alkyne hydration.** Add Markovnikov attack of water on the Hg²⁺-activated
  alkyne. (High.)
- **Alcohol substitution with SOCl₂.** State the stereochemistry: inversion with
  pyridine (chloride attacks from the back), and retention by the SNi path
  without it. Butan-1-ol shows neither. (High.)
- **Dess–Martin row.** "Alkoxyiodinane" should be "alkoxyperiodinane": ligand
  exchange of acetate for the alcohol at iodine(V), then loss of the α-hydrogen.
  (Medium on the naming.)
- **Strong oxidation.** Jones oxidations are normally run at 0–25 °C, not up to
  40 °C. State that the aldehyde hydrate is the species oxidized, which is why
  anhydrous PCC stops at the aldehyde. (High.)
- **Acetal formation.** "Oxocarbenium-like intermediate" should be "oxocarbenium
  ion". (High.)
- **Enamine formation.** The product's name is 1-(cyclohex-1-en-1-yl)pyrrolidine.
  State that water is removed with a Dean–Stark trap. (High.)
- **Cyanohydrin formation.** State how the reagent is made (NaCN or KCN with one
  equivalent of acid), that the addition is reversible, and that HCN is acutely
  toxic. (High.)
- **Friedel–Crafts acylation.** More than one equivalent of AlCl₃ is needed,
  because the ketone product binds it, and an aqueous workup is required. Add
  that there is no rearrangement and no second acylation, unlike alkylation.
  (High.)
- **Friedel–Crafts alkylation.** Add the limits: polyalkylation, rearrangement
  of primary alkyl groups, and failure on deactivated rings. (High.)
- **Sulfonation.** Add that it is reversible, and that the electrophile is SO₃
  or HSO₃⁺. (High.)
- **Aromatic bromination.** The "key intermediate" column should name the
  arenium ion in every row, not only the first. (High.)
- **EI α-cleavage.** The description is acceptable. Add that it is drawn with
  single-electron (fishhook) arrows from the radical cation on oxygen. (High.)
- **6π electrocyclic closure.** Complete the name:
  cis-5,6-dimethylcyclohexa-1,3-diene. (High.)
- **Claisen rearrangement.** Name the intermediate, 6-allylcyclohexa-2,4-dienone,
  and the chair transition state. (High.)
- **Cope rearrangement.** The product is right. Specify (E)-hepta-1,5-diene and
  the chair transition state, and note that the equilibrium lies toward the more
  substituted alkene. (High.)
- **Diels–Alder.** Cyclopentadiene must be freshly made by cracking its dimer.
  State that endo is the kinetic product and that the dienophile's cis geometry
  is kept. (High.)
- **Conjugate 1,4-addition.** "Organocuprate addition at β carbon" is a
  simplification. The product before workup is an enolate, which is worth
  saying because it links to the enolate chapter. (High.)
- **Azo coupling.** The nucleophile is phenoxide. The pH must be mildly basic
  (about 9 to 10), because strong base converts the diazonium ion to an
  unreactive diazotate. (Medium on the pH range.)
- **Sandmeyer reaction.** Name the aryl radical intermediate. (High.)
- **SNAr.** Add that addition is rate-determining, which explains why fluoride
  is the best leaving group here, and that the nitro group must be ortho or
  para. (High.)
- **Ester saponification.** Add the final, irreversible proton transfer from the
  acid to the alkoxide, which makes the reaction go to completion. (High.)
- **Fischer esterification.** Add that it is an equilibrium, driven by excess
  alcohol or water removal. (High.)
- **Ester reduction with LiAlH₄.** Ethanol is also a product. (High.)
- **Alcohol protection.** Imidazole acts as a nucleophilic catalyst
  (N-silylimidazolium) as well as the base. For the deprotection, name the
  pentacoordinate silicon intermediate and the Si–F bond strength as the driving
  force. (Medium on how much of this an undergraduate table needs.)
- **Keto–enol tautomerization.** Only the acid-catalyzed path is given. Add the
  base-catalyzed path through the enolate. (High.)
- **β-Keto acid decarboxylation.** The cyclic transition state gives the enol
  first, which then tautomerizes. Ethanol is also a product of the hydrolysis.
  (High.)
- **Williamson ether synthesis.** NaH is stronger than needed for a phenol (pKa
  10); K₂CO₃ in acetone or DMF is the usual choice. The more instructive case is
  an alkoxide with a primary halide, with a note that secondary and tertiary
  halides give E2. (High.)

## 2. Missing reactions and mechanisms

### 2.1 Essential, and named in the syllabus

**Semester 1**

- **Week 3, acids and bases.** The table has no proton-transfer row. A short
  block with pKa-based equilibrium examples would anchor everything after it.
- **Week 7, substitution.** A stereochemical SN2 example; an SN1 example showing
  racemization and solvent effects; leaving-group activation by converting an
  alcohol to a tosylate or mesylate (retention at carbon).
- **Week 8, elimination.** The syllabus lists Hofmann products, and the table
  has none. Add E2 with a bulky base (2-bromo-2-methylbutane with KOt-Bu) and
  the anti-periplanar requirement in cyclohexanes. Add the
  substitution-versus-elimination competition as a decision table.
- **Week 9, alkenes.** Carbocation rearrangement during HX addition
  (3,3-dimethylbut-1-ene + HCl → 2-chloro-2,3-dimethylbutane, methyl shift;
  3-methylbut-1-ene, hydride shift).
- **Week 10, alkenes.** Cyclopropanation by carbenes or carbenoids
  (Simmons–Smith; dichlorocarbene from CHCl₃ and base). Cleavage of 1,2-diols
  with NaIO₄ is a useful partner to dihydroxylation.
- **Week 11, alkynes and alcohols.** Making alkynes by double elimination;
  addition of HX and X₂ to alkynes; alcohol → bromide with PBr₃ and with HBr;
  tosylation; Swern oxidation as the chromium-free standard.
- **Week 12, carbonyl I.** Hydrate formation (the simplest addition, and needed
  for the Jones row); cyclic acetals from ethylene glycol as protecting groups;
  acetal and imine hydrolysis as the reverse mechanisms.
- **Week 13, carbonyl II.** The syllabus lists hydride reductions here, but
  LiAlH₄ appears only in semester 2. Also add: formation of Grignard and
  organolithium reagents; their incompatibility with acidic protons; Grignard
  additions to ketones, esters (twice), CO₂ and epoxides; the NaBH₄ versus
  LiAlH₄ chemoselectivity comparison.
- **Week 14, aromatics.** A meta-directing example (nitration of methyl benzoate
  or nitrobenzene) and a halobenzene example, since "directing effects" is in
  the syllabus and the table shows only one activating group. Reduction of
  ArNO₂ to ArNH₂, which the diazonium rows in semester 2 depend on. Clemmensen
  or Wolff–Kishner reduction, which is the reason acylation is used to make
  primary alkylbenzenes. Oxidation and bromination at the benzylic position.

**Semester 2**

- **Week 1, mass spectrometry.** If fragmentations are included, add α-cleavage
  of alcohols and amines, loss of water from alcohols, and benzylic cleavage to
  the tropylium ion (m/z 91).
- **Week 4, ethers, epoxides and sulfides.** Ether cleavage with HBr or HI.
  Epoxide opening by Grignard reagents and by hydride. Epoxide formation from a
  halohydrin with base (an intramolecular Williamson reaction). For sulfides,
  which the syllabus names: oxidation to sulfoxide and sulfone, alkylation to
  sulfonium salts, and thiol–disulfide interconversion.
- **Week 6, pericyclic I.** Photochemical electrocyclic reactions. Without a
  photochemical case the orbital-symmetry rules cannot be tested, because only
  the thermal half is shown.
- **Week 7, pericyclic II.** The syllabus says "other cycloadditions", and the
  table has only one Diels–Alder. Add: photochemical [2+2] against the forbidden
  thermal [2+2]; Diels–Alder examples showing stereospecificity in the
  dienophile and regiochemistry with unsymmetrical partners; the retro
  Diels–Alder; [1,5]-hydrogen shifts.
- **Week 8, amines.** Gabriel synthesis and the azide route (SN2 then reduction)
  as the answer to over-alkylation; nitrile and nitro reduction to amines;
  Hofmann elimination of quaternary ammonium salts; the other diazonium
  replacements (CuBr, CuCN, KI, H₂O with heat, H₃PO₂, and the fluoride route via
  the tetrafluoroborate salt).
- **Weeks 9 and 10, acyl chemistry.** Acid → acid chloride with SOCl₂ or oxalyl
  chloride; anhydride formation and reactions; transesterification;
  base-promoted amide hydrolysis; amide formation with a coupling agent such as
  DCC; nitrile reduction and Grignard addition to nitriles; a nitrogen
  protecting group (Boc or Cbz) and a benzyl ether, since "protecting groups" is
  in the syllabus and only one silyl ether is shown. The reactivity order of the
  acyl derivatives deserves its own short table.
- **Weeks 11 and 12, enolates.** Malonic ester and acetoacetic ester syntheses
  (the decarboxylation row is otherwise without context); haloform reaction and
  base-promoted polyhalogenation, as the contrast to the acid-catalyzed
  monobromination; directed (crossed) aldol with a preformed lithium enolate;
  crossed Claisen; intramolecular aldol on its own.
- **Week 13, reactive intermediates.** Hydride and alkyl shifts in SN1 and E1,
  including a ring expansion. Radical stability and bond-dissociation-energy
  arguments, with chlorination versus bromination. Reduction of alkyl halides
  with Bu₃SnH and AIBN as the standard chain reaction, ideally with a 5-exo
  radical cyclization.
- **Week 14, synthesis.** No reaction rows are needed, but a table of functional
  group interconversions and one of chemoselectivity would serve this week.

### 2.2 Important, but not named in the syllabus

Recommended for a course at this level:

- Benzyne (elimination–addition), as the contrast to SNAr.
- Baeyer–Villiger oxidation, a good migration mechanism that ties to epoxidation
  by peracids.
- Mannich reaction, which links imine and enol chemistry.
- Hofmann and Curtius rearrangements, and the Beckmann rearrangement, as
  migrations to electron-poor nitrogen.
- Hell–Volhard–Zelinsky bromination.
- Horner–Wadsworth–Emmons reaction, as the E-selective partner of the Wittig.
- Mitsunobu reaction, for inversion at an alcohol.
- Sharpless asymmetric epoxidation or another enantioselective reaction, since
  week 6 of semester 1 covers stereoselectivity.

Optional:

- Birch reduction.
- 1,3-Dipolar cycloadditions beyond ozonolysis, the ene reaction and the
  oxy-Cope rearrangement.
- Radical polymerization and autoxidation.
- Knoevenagel condensation, and thioacetal formation with Raney nickel
  desulfurization.
- One palladium cross-coupling (Suzuki). The syllabus does not mention it, but
  chemistry majors will meet it at once in research. I would give it a single
  lecture and one row.

## 3. Organization

### 3.1 How well the table matches the syllabus

| Table section | Syllabus weeks | Comment |
| --- | --- | --- |
| 1. Substitution and elimination | S1 weeks 7–8 | Matches. |
| 2. Alkene reactions | S1 weeks 9–10 | Matches. Radical HBr addition appears here, a semester before radicals are taught. |
| 3. Alkynes and alcohols | S1 week 11 | Matches. |
| 4. Carbonyl addition | S1 weeks 12–13 | Matches, but week 13's hydride chemistry is thin. |
| 5. Aromatic substitution | S1 week 14 | Matches. Column header changes to "Key intermediate". |
| 6. Mass spectrometry, ethers, epoxides | S2 weeks 1 and 4 | Two unrelated topics merged. Sulfides nearly absent. |
| 7. Conjugation and pericyclic | S2 weeks 5–7 | Three weeks in one table. Allylic bromination, which belongs to week 5, is in section 11. |
| 8. Amines | S2 week 8 | SNAr is placed here, though it is aromatic chemistry. |
| 9. Carboxylic acid derivatives | S2 weeks 9–10 | Matches, including protecting groups. |
| 10. Enols and enolates | S2 weeks 11–12 | Matches. E1cB is a separate row that repeats the second half of the aldol condensation. |
| 11. Rearrangements and radicals | S2 week 13 | Three rows for a whole week. |

Nothing covers semester 1 weeks 1–6 or semester 2 weeks 2, 3 and 14. That is
reasonable for a mechanism table, except for proton transfer (week 3).

### 3.2 Problems with the structure

- **It is organized by functional group, with the mechanistic view added as an
  afterthought.** The syllabus says the course should "stress mechanistic
  reasoning over memorizing reactions". The table's main body is a reagent
  catalog, and the primitives table at the end is not linked to any row.
- **The columns do not record what students are examined on.** There is no
  column for stereochemical or regiochemical outcome, for the competing pathway,
  for scope and limits, or for the evidence behind the mechanism.
- **Duplicates are not cross-referenced.** Anti dihydroxylation is the same
  reaction as acid epoxide opening. Hydration is the reverse of E1 dehydration.
  E1cB is half of the aldol condensation. Dieckmann is an intramolecular
  Claisen. Each pair should point to the other.
- **Temperature has a column of its own, but it rarely teaches anything.** It
  matters for LDA at −78 °C, DIBAL-H, diazonium salts, HBr with butadiene and
  the pericyclic reactions. Elsewhere it suggests precision the table disclaims.
- **Names are used where structures are needed.** Stereochemistry and
  regiochemistry are hard to check from names such as "fused bicyclic enone".

### 3.3 A better structure

1. **Keep one row per reaction, in syllabus order, and add a week column**
   (for example "S1-W10"). Split section 6 into mass spectrometry and
   ethers/epoxides/sulfides. Split section 7 into conjugated systems,
   electrocyclic reactions, and cycloadditions with sigmatropic shifts.
2. **Replace the temperature column with a conditions column** that holds
   reagent, solvent and temperature together, and use the space for these new
   columns:
   - **Outcome:** regiochemistry and stereochemistry, stated explicitly (syn or
     anti, inversion or retention, Markovnikov or not, endo or exo).
   - **Elementary steps:** written as a sequence of the primitives from the last
     table, so that every row is tagged with them.
   - **Intermediates:** named, and marked as intermediate or transition state.
   - **Competes with / fails when:** for example SN2 against E2, 1,2 against
     1,4, over-alkylation, rearrangement.
   - **Evidence:** one line on how the mechanism is known, such as kinetics,
     stereochemistry, isotope labelling, a trapped intermediate or a Hammett
     study. The syllabus asks for exactly this distinction.
3. **Move the primitives table to the front and expand it.** Add heterolysis,
   homolysis, the arenium addition–elimination pattern, and 1,2-shifts to oxygen
   and nitrogen as well as carbon. Then add an index from each primitive to the
   rows that use it.
4. **Choose every example so that it shows the row's point.** Use an
   unsymmetrical substrate for regiochemistry and a substituted ring or defined
   alkene for stereochemistry. Where one example cannot do both, give two.
5. **Add three comparison tables,** which are what students use for revision:
   SN1/SN2/E1/E2 by substrate and conditions; hydride and organometallic
   reagents against each carbonyl class; and the acyl reactivity order with
   which interconversions are allowed.
6. **Add structures.** Reaction schemes or at least SMILES for substrate and
   product would remove the ambiguity in the names and make the table checkable
   by machine.
7. **Keep the safety and "not a procedure" caveat,** and mark the rows where it
   matters most: HCN, OsO₄, dry diazonium salts, ozonides, CCl₄, chromium(VI)
   and mercury salts.
