# Sources for reductive-amination

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/reductive-amination.yaml`](../../reactions/v3/reductive-amination.yaml). Not checked by a
person.*

## Example 1: cyclohexanone and CH₃NH₂ → N-methylcyclohexanamine

- **Sources added:** Org. Synth. 1972, 52, 124, "REDUCTIVE AMINATION WITH SODIUM CYANOBOROHYDRIDE: N,N-DIMETHYLCYCLOHEXYLAMINE" (doi 10.15227/orgsyn.052.0124). Match: analogous (a tertiary amine product, and NaBH₃CN). Read: no, title only.
- **What the source says:** Nothing was read for this example.
- **Considered and rejected:** OpenStax 24.6 on LibreTexts was read: it says "either NaBH4 or the related NaBH(OAc)3 is commonly used", but its worked examples use NaBH₄ or H₂/Ni on other substrates, with no solvent, so it is not cited. An ACS Omega computational paper (PMC9434773) says "the preferred solvent is DCE" and "acetic acid is the common choice for the catalyst", but models acetaldehyde and reports no experiment, so it is not cited. Wikipedia's "Sodium triacetoxyborohydride" page names no ketone or amine. Org. Synth. search "N-methylcyclohexylamine": no matches.
- **Changes to the example:** None.

## Example 2: butan-2-one and benzylamine → (±)-N-benzylbutan-2-amine

- **Sources added:** None.
- **What the source says:** Nothing was read.
- **Considered and rejected:** One web search found only patent general procedures (not read). Org. Synth. 2021, 98, 227 (a hydrosilatrane reductive amination) uses a different reducing agent and its title names no product.
- **Changes to the example:** None.

## Needs a person

- No source was read for this reaction, so it misses the goal of one read source.
- The right primary source is Abdel-Magid et al., J. Org. Chem. 1996, 61, 3849 (doi 10.1021/jo960057x, "Reductive Amination of Aldehydes and Ketones with Sodium Triacetoxyborohydride"), which Wikipedia cites. It isn't open access and I didn't read it, so I didn't cite it. Someone with access should check whether it runs cyclohexanone with a primary amine in DCE with AcOH, and add it.
- The two read secondary sources agree with DCE and acetic acid in general terms.
- The session's web-search budget ran out partway through this batch, so fewer searches were run than planned.
