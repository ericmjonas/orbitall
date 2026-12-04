# Sources for syn-dihydroxylation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/syn-dihydroxylation.yaml`](../../reactions/v3/syn-dihydroxylation.yaml). Not checked by a
person.*

## Example 1: cyclohexene → cis-cyclohexane-1,2-diol

- **Sources added:** (1) Org. Synth. 1978, 58, 43, "CATALYTIC OSMIUM TETROXIDE OXIDATION OF OLEFINS: cis-1,2-CYCLOHEXANEDIOL" (doi 10.15227/orgsyn.058.0043). Match: exact. Read: no, title only. (2) OpenStax Organic Chemistry, section 8.7, on LibreTexts. Match: analogous (1-phenylcyclohexene). Read: yes.
- **What the source says:** OpenStax 8.7, figure description: "1-Phenyl-cyclohexene reacts with catalytic osmium tetroxide in the presence of acetone and water, followed by N-methylmorpholine N-oxide reduction to form cis-1-phenyl-1,2-cyclohexanediol (93 percent yield)".
- **Considered and rejected:** Wikipedia's "Upjohn dihydroxylation" page names no alkene or solvent. Org. Lett. 2010 (PMC2848477) uses OsO₄ and NMO in acetone–water, but goes on to cleave the diol in the same pot. Beilstein J. Org. Chem. 2005, 1, 2 uses "NMO, cat. OsO4, acetone-water" on dihydropyridines, with the procedures only in a supporting file. Neither is cited.
- **Changes to the example:** None.

## Example 2: (Z)-but-2-ene → meso-butane-2,3-diol

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** No source was found. This is a teaching example: (Z)-but-2-ene is a gas, and the reaction is seldom run on it.
- **Changes to the example:** None.

## Needs a person

- The Org. Synth. procedure is worth reading: its title names this exact product with catalytic OsO₄, and it would confirm NMO and the acetone–water solvent.
- The same OpenStax page shows 1,2-dimethylcyclopentene with stoichiometric OsO₄ in pyridine, then aqueous NaHSO₃ (87%). It could be cited if the file wants the stoichiometric variant.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
