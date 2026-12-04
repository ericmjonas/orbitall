# Sources for hofmann-rearrangement

*How Fable 5.2 (a Claude subagent) found sources for the examples in
[`reactions/v3/hofmann-rearrangement.yaml`](../../reactions/v3/hofmann-rearrangement.yaml). Not checked by a
person.*

## Example 1: benzamide → aniline

- **Sources added:** Org. Synth. 1950, 30, 3, 3-AMINOPYRIDINE (10.15227/orgsyn.030.0003). Analogous: nicotinamide. Not read.
- **What the source says:** Nothing read for conditions. Wikipedia's 'Hofmann rearrangement' article cites this procedure for "The conversion of Nicotinamide into 3-Aminopyridine", and says in general "The reaction of bromine with sodium hydroxide forms sodium hypobromite in situ". OpenStax Organic Chemistry on LibreTexts, section 24.6, says only that the rearrangement "occurs when a primary amide, RCONH2, is treated with Br2 and base".
- **Considered and rejected:** Org. Synth. 66, 132 (cyclobutylamine, with PhI(O₂CCF₃)₂) and 78, 234 (methyl carbamate, NBS and DBU): different reagents from Br₂ and NaOH. PMC12455659 (electrochemical Hofmann rearrangement of benzamide to methyl N-phenylcarbamate): different method and product. Wikipedia and the two LibreTexts pages: general statements, with no conditions for benzamide.
- **Changes to the example:** None.

## Example 2: (S)-2-methylbutanamide → (S)-butan-2-amine

- **Sources added:** None.
- **What the source says:** Nothing read. The LibreTexts section doesn't discuss the stereochemistry.
- **Considered and rejected:** Nothing found.
- **Changes to the example:** None.

## Needs a person

- Org. Synth. 3-AMINOPYRIDINE (10.15227/orgsyn.030.0003) is worth reading to confirm the Br₂/NaOH conditions and the heating.
- Example 2 (retention) has no source.
- Limits on this search: PubMed Central answered WebFetch with a browser check, so no primary paper could be read; the session's web-search budget ran out part-way; and Crossref was rate-limited, so only a few Organic Syntheses title searches got through.
