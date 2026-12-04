# Sources for robinson-annulation

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/robinson-annulation.yaml`](../../reactions/v3/robinson-annulation.yaml). Not checked by a
person.*

## Example 1: 2-methylcyclohexane-1,3-dione + MVK → Wieland–Miescher ketone

- **Sources added:** Int. J. Mol. Sci. 2019, 20, 6147 (doi 10.3390/ijms20246147), a primary paper read on PubMed Central (PMC6941009). Analogous (ethyl vinyl ketone, giving the 5-methyl Wieland–Miescher ketone), read.
- **What the source says:** Section 3.1, synthesis of (±)-1: "A solution of 3 (0.536 g, 4.25 mmol), 2 (0.540 mL, 5.46 mmol), Et3N (0.760 mL, 5.46 mmol)," "and 5.00 mL of anhydrous THF was stirred under reflux for 2 h." Then "pyrrolidine (0.285 mL, 3.45 mmol) and 25.0 mL of toluene were added under stirring", with reflux for 54 h; 30% yield. Here 3 is the dione and 2 is ethyl vinyl ketone.
- **Considered and rejected:** Wikipedia's Wieland–Miescher ketone page, read: it names the two starting materials and the proline version ("at ambient temperature in anhydrous dimethylformamide") but gives no conditions for the racemic route, so it was not cited. An Org. Synth. title search for "Wieland-Miescher ketone" matched nothing relevant; Crossref's ranking is loose, and a procedure may exist under a systematic name.
- **Changes to the example:** None. The source uses Et₃N in THF and then pyrrolidine in toluene on a related substrate; that is not grounds to change KOH in MeOH and benzene here.

## Example 2: cyclohexanone + MVK → Δ¹⁽⁹⁾-2-octalone

- **Sources added:** Org. Synth. 1965, 45, 80 (doi 10.15227/orgsyn.045.0080), "Δ1(9)-OCTALONE-2". The title names this example's product but not the route, so it is marked analogous by the brief's rule; not read.
- **What the source says:** Nothing read.
- **Considered and rejected:** Wikipedia's Robinson annulation page, read: it says of the 1935 work that "the interaction between cyclohexanone and α,β-unsaturated ketone afforded the desired cyclohexenone", and shows 2-methylcyclohexanone with MVK and sodium ethoxide only as a mechanism caption. No conditions, so not cited. Org. Synth. 1977, 57, 69 is an alkylation of an octalone.
- **Changes to the example:** None.

## Needs a person

- Someone should read Org. Synth. 1965, 45, 80. If it makes the octalone through the pyrrolidine enamine of cyclohexanone, it supports the example's note (the Stork route) and not its NaOEt reagents; the example could then be rewritten around the real procedure.
- Example 1's own conditions (KOH in MeOH, then pyrrolidine in benzene) are not confirmed by anything read. An Organic Syntheses procedure for the Wieland–Miescher ketone probably exists under a systematic name; I did not find it by title.
- The session's web search budget ran out partway through this batch, and Crossref rate-limited the Org. Synth. title searches heavily, so fewer searches were made than planned.
