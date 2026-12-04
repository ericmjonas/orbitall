# Sources for anti-dihydroxylation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/anti-dihydroxylation.yaml`](../../reactions/v3/anti-dihydroxylation.yaml). Not checked by a
person.*

## Example 1: cyclohexene → (±)-trans-cyclohexane-1,2-diol

- **Sources added:** (a) Org. Synth. 1948, 28, 35 (doi 10.15227/orgsyn.028.0035), title "trans-1,2-CYCLOHEXANEDIOL". Marked analogous, not read: the title names the product but not the reagents. (b) LibreTexts, OpenStax Organic Chemistry 8.7, Oxidation of Alkenes: Epoxidation and Hydroxylation. Analogous (cycloheptene), read.
- **What the source says:** LibreTexts: "epoxidation of cycloheptene with meta-chloroperoxybenzoic acid in dichloromethane" (figure description) and "a trans-1,2-diol results when an epoxycycloalkane is opened by aqueous acid". It gives no temperature or acid concentration.
- **Considered and rejected:** Org. Synth. 1978, 58, 43 (cis-1,2-cyclohexanediol with OsO₄): the syn reaction, the wrong one. PMC papers on catalytic cyclohexene dihydroxylation: different reagents.
- **Changes to the example:** None.

## Example 2: (Z)-but-2-ene → (±)-butane-2,3-diol

- **Sources added:** None.
- **What the source says:** Nothing read.
- **Considered and rejected:** No search turned up a run on but-2-ene. This is a teaching example.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 1948, 28, 35 is worth reading: if it makes the diol from cyclohexene with a peroxyacid, it could confirm either the example or the one-pot variant in the example's note, and its match could be raised.
- The web search budget for the session ran out partway through, and Crossref was rate-limiting, so fewer searches were run than planned.
