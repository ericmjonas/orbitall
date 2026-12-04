# Gemini (gemini-4-carbon): review of alkyne-hydration

*Gemini (gemini-4-carbon)'s review of [`reactions/v1/alkyne-hydration.yaml`](../../reactions/v1/alkyne-hydration.yaml). Reviewed on 2026-12-04 by a Gemini 4 Carbon subagent (checked against `reaction.schema.yaml`, `vocabulary.yaml`, `syllabus.md`, and linked reaction files; no web search). It took 6 min 45 s. Everything below the line is the subagent's own review, unedited. We haven't checked it.*

---

**Verdict:** minor

## Errors

1. **`steps[3]` (`primitives`, `text`, and `via`)**
   - **What it says:** `primitives: [electrophilic-addition, heterolysis]`, `text: "H₃O⁺ protonates the carbon that holds mercury, and Hg²⁺ leaves, giving the enol and freeing the catalyst."`, `via: {kind: intermediate, name: enol}`.
   - **What is wrong:** Protodemercuration of the mercurated enol ($\text{R}-\text{C}(\text{OH})=\text{CH}-\text{Hg}^+$) in aqueous acid is not a single concerted `[electrophilic-addition, heterolysis]` event. It occurs in **two sequential elementary steps** through a discrete resonance-stabilized oxocarbenium ion intermediate (the protonated $\alpha$-mercurioketone, $\text{R}-\text{C}(=\text{OH}^+)-\text{CH}_2-\text{Hg}^+$): first C-protonation of the enol $\text{C}=\text{C}$ bond assisted by the $-\text{OH}$ lone pair, and second heterolytic cleavage of the $\text{C}-\text{Hg}$ bond ($\beta$-electrofuge elimination) to restore the $\text{C}=\text{C}$ bond of the enol and release $\text{Hg}^{2+}$. Presenting both events as one step invites invalid arrow-pushing (simultaneously breaking and re-forming the same $\text{C}=\text{C}$ $\pi$ bond) and violates `vocabulary.yaml`'s rule that steps are single elementary events rather than multistep pathways. In addition, tagging C-protonation of the mercurated enol by $\text{H}_3\text{O}^+$ as `electrophilic-addition` here is internally inconsistent with `steps[4]` (and `keto-enol-tautomerization`), which tags the identical C-protonation of an enol $\text{C}=\text{C}$ bond by $\text{H}_3\text{O}^+$ as `proton-transfer`.
   - **Corrected text:** Split `steps[3]` into two elementary steps:
     ```yaml
     - primitives: [proton-transfer]
       text: The mercurated enol's C=C takes a proton from H₃O⁺ on the carbon holding mercury, giving a protonated α-mercurioketone.
       via: {kind: intermediate, name: protonated α-mercurioketone}
     - primitives: [heterolysis]
       text: Hg²⁺ leaves from carbon, restoring the C=C bond to give the enol and freeing the catalyst.
       via: {kind: intermediate, name: enol}
     ```
   - **Confidence:** `high`

2. **`summary` (and `outcome.regiochemistry`, `evidence[0]`)**
   - **What it says:** `summary` states `"Water adds to a C≡C bond with Hg²⁺ and aqueous acid, Markovnikov. The first product is an enol, which tautomerizes to the ketone. A terminal alkyne gives a methyl ketone."`
   - **What is wrong:** Acetylene ($\text{HC}\equiv\text{CH}$) is a terminal alkyne with a $\text{C}\equiv\text{C}$ bond (and the classic Kucherov substrate), yet its $\text{Hg}^{2+}$-catalyzed hydration produces vinyl alcohol, which tautomerizes to **acetaldehyde**, not a ketone. Only *substituted* terminal alkynes ($\text{RC}\equiv\text{CH}$, $\text{R} \neq \text{H}$) give methyl ketones, and only alkynes other than acetylene give ketones.
   - **Corrected text:** In `summary`: `"Water adds to a C≡C bond with Hg²⁺ and aqueous acid, Markovnikov. The first product is an enol, which tautomerizes to a ketone (or acetaldehyde, from acetylene). Any monosubstituted terminal alkyne gives a methyl ketone. The partner to hydroboration–oxidation, which puts oxygen on the other carbon."` (Likewise specify `"monosubstituted terminal alkyne"` or note `"(acetylene gives acetaldehyde)"` in `outcome.regiochemistry` and `evidence[0]`.)
   - **Confidence:** `high`

## Schema and vocabulary fit

`reaction.schema.yaml` and `vocabulary.yaml` fit the metadata, `area` (`alkynes`), `weeks` (`taught: S1-W11`, `revisited: [S2-W11]`), `outcome`, `examples`, and `related` links cleanly, but `vocabulary.yaml`'s `primitives` show three concrete points of minor strain on this mechanism:

1. **Overlap between `proton-transfer` and `electrophilic-addition` for Brønsted protonation of $\pi$ bonds:** When $\text{H}_3\text{O}^+$ protonates an enol $\text{C}=\text{C}$ bond on carbon, both `proton-transfer` ("A proton moves from one atom to another") and `electrophilic-addition` ("A π system (alkene, alkyne, arene, enol) donates electrons to an electrophile") literally apply. That ambiguity directly caused `steps[3]` to use `electrophilic-addition` for C-protonation of the mercurated enol while `steps[4]` used `proton-transfer` for C-protonation of the unmercurated enol.
2. **No clean primitive for *anti* nucleophilic opening of a bridged unsaturated onium / metal-$\pi$ complex:** `steps[1]` ("Water attacks the more substituted carbon, opposite mercury") uses `cation-capture` (which misses the simultaneous C–Hg bridge cleavage that enforces *anti* stereochemistry), whereas the analogous step in `oxymercuration-demercuration` uses `backside-substitution` (whose gloss, "Concerted SN2 displacement", is awkward at an unsaturated alkyne/vinylic carbon), and `nucleophilic-addition` excludes metal-activated $\text{C}=\text{C}$/$\text{C}\equiv\text{C}$ bonds.
3. **Electrofuge departure under `heterolysis` and catalytic turnover in linear `steps`:** $\beta$-Elimination of $\text{Hg}^{2+}$ from $\text{R}-\text{C}(=\text{OH}^+)-\text{CH}_2-\text{Hg}^+$ fits the first clause of `heterolysis` ("A bond breaks with both electrons going to one fragment"), though the gloss only illustrates nucleofuge departure to form a cation rather than electrofuge loss to restore a $\pi$ bond. Finally, the linear `steps` list cannot structurally separate the $\text{Hg}^{2+}$ catalytic cycle (`steps[0]`–protodemercuration) from the subsequent metal-free acid-catalyzed enol tautomerization (`steps[4]`–`steps[5]`), relying on prose ("freeing the catalyst") instead.

## Suggestions

1. **`outcome.regiochemistry` and `fails_when[0]`**
   - **Current state:** `outcome.regiochemistry` says `"An unsymmetrical internal alkyne gives a mixture of two ketones."` and `fails_when[0]` says `"The internal alkyne is unsymmetrical and only one ketone is wanted."`
   - **Suggested change:** Qualify both to **electronically unbiased (e.g., unsymmetrical dialkyl)** internal alkynes such as `hex-2-yne`. Electronically biased internal alkynes — most notably aryl–alkyl alkynes like `1-phenylprop-1-yne` ($\text{PhC}\equiv\text{CCH}_3 \to \text{PhCOCH}_2\text{CH}_3$) — hydrate regioselectively because benzylic stabilization strongly favors positive charge at one alkyne carbon.
   - **Confidence:** `high`

2. **`steps[2].via.name` and `steps[0].text`**
   - **Current state:** `steps[2].via.name` is `α-mercurio enol` (while `steps[2].text` calls it `a mercury-substituted enol`), and `steps[0].text` says `"giving a bridged cation with positive charge on the more substituted carbon"`.
   - **Suggested change:** Rename `steps[2].via.name` to `mercurated enol` (matching `steps[2].text`). Calling $\text{R}-\text{C}(\text{OH})=\text{CH}-\text{Hg}^+$ an `α-mercurio enol` relies on parent-ketone $\alpha$-carbon numbering ten weeks before carbonyl $\alpha$-nomenclature is introduced (`S2-W11`), and right after `S1-W10` `oxymercuration-demercuration` used `β-hydroxyalkylmercury acetate` (1,2 relative numbering), risking students placing $-\text{OH}$ and $-\text{Hg}$ on the same carbon. In `steps[0].text`, write `"with more positive charge on the more substituted carbon"` (matching `oxymercuration-demercuration`), since positive charge in a bridged mercurinium ion is shared rather than localized entirely on one carbon.
   - **Confidence:** `high`

3. **`examples[0]` and `examples[1]` (`solvent` and `temperature`)**
   - **Current state:** Both examples run nonpolar $\text{C}_6\text{H}_{10}$ alkynes (`hex-1-yne`, `hex-3-yne`) in `solvent: water`, and `examples[1]` omits `temperature` (whereas `examples[0]` specifies `60 °C`).
   - **Suggested change:** Consider using a water-miscible inert cosolvent such as `THF / water` because `hex-1-yne` and `hex-3-yne` are essentially immiscible with pure water (and unlike methanol, THF does not transiently form ketals), and add `temperature: 60 °C` to `examples[1]` for consistency since internal alkynes also require heating under these conditions.
   - **Confidence:** `high`

4. **`competes_with` / `fails_when` (alkenes and acid-labile groups)**
   - **Current state:** `competes_with` is absent and `fails_when` lists only unsymmetrical internal alkynes.
   - **Suggested change:** Add `competes_with` (or an additional `fails_when` entry) noting that alkenes in the same molecule undergo oxymercuration to form acid-stable $\beta$-hydroxyalkylmercury adducts (which trap the catalytic $\text{Hg}^{2+}$ and halt turnover, neatly contrasting why $\text{Hg}^{2+}$ is catalytic for alkynes but stoichiometric for alkenes) or Brønsted-acid hydration, and that acid-sensitive groups (acetals, epoxides, acid-labile silyl/tert-butyl ethers) cleave in warm aqueous $\text{H}_2\text{SO}_4$.
   - **Confidence:** `high`

5. **`evidence` (support for $\text{Hg}^{2+}$ catalysis and organomercury intermediates)**
   - **Current state:** `evidence` supports Markovnikov attack and enol tautomerization, but provides no experimental evidence for the $\text{Hg}^{2+}$-mediated steps (`steps[0]`–`steps[3]`).
   - **Suggested change:** Add an item noting that unactivated alkynes hydrate negligibly in dilute aqueous $\text{H}_2\text{SO}_4$ at $60\ ^\circ\text{C}$ without $\text{Hg}^{2+}$ (ruling out unassisted protonation to a free vinyl cation under mild conditions), and that under less acidic conditions ($\text{Hg(OAc)}_2$ in acetic acid or alcohols) *trans* $\beta$-oxyvinylmercury(II) intermediates can be isolated and shown to protodemercurate to the ketone in aqueous acid.
   - **Confidence:** `high`

## Claims I couldn't verify

None.
