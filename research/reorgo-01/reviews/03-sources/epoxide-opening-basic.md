# Sources for epoxide-opening-basic

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/epoxide-opening-basic.yaml`](../../reactions/v3/epoxide-opening-basic.yaml). Not checked by a
person.*

## Example 1: (R)-2-methyloxirane → (R)-1-methoxypropan-2-ol

- **Sources added:** OpenStax Organic Chemistry, section 18.6, on LibreTexts. Match: analogous (ethoxide in ethanol, and no configuration given). Read: yes.
- **What the source says:** OpenStax 18.6: "1,2-epoxypropane reacts with ethoxide ion exclusively at the less highly substituted, primary carbon"; figure description: "1,2-epoxypropane reacts with ethanol and ethoxide ion to form 1-ethoxy-2-propanol (83 percent yield)."
- **Considered and rejected:** A patent on making 1-methoxy-2-propanol (US 6,846,961) appeared in a search summary, which said that NaOH-catalyzed addition of methanol to propylene oxide gives about 90% of the 1-methoxy isomer and 5% of 2-methoxy-1-propanol. It was not read, so it is not cited. Org. Synth. search "epoxide methoxide": no fitting title.
- **Changes to the example:** None.

## Example 2: cyclohexene oxide → (±)-trans-2-methoxycyclohexan-1-ol

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** Org. Synth. searches for "trans-2-methoxycyclohexanol" and "cyclohexene oxide" gave no fitting title ("trans-1,2-CYCLOHEXANEDIOL" is a different reaction). Wikipedia's "Cyclohexene oxide" page covers only polymerization. A LibreTexts page (Sonoma State, 18.6) discusses basic methanolysis in general, with the structures only in images.
- **Changes to the example:** None.

## Example 3: (R)-2-methyloxirane → (R)-3-hydroxybutanenitrile

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** Org. Synth. search "hydroxybutyronitrile": no matches. A patent that opens 1,2-epoxy-2-methylpropane with NaCN in water appeared in a search summary; it was not read.
- **Changes to the example:** None.

## Needs a person

- Examples 2 and 3 have no source.
- If the unread patent summary is right, base-catalyzed methanolysis of propylene oxide gives about 5% of the other regioisomer. The file's example 1 names only (R)-1-methoxypropan-2-ol, and the OpenStax page says "exclusively" for ethoxide. Someone may want to check whether the regiochemistry text should say "mainly".
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
