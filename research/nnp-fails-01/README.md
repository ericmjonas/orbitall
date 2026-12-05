# nnp-fails-01: where neural network potentials fail

A first survey of the papers and reports that show neural network potentials
(NNPs) failing or working poorly. We asked three AI agents to brainstorm how
NNPs might fail, search the literature for each kind of failure, and write a
report. Then we looked every paper they listed up ourselves and made a
reference list.

We are mostly organic chemists in drug discovery and fields close to biology, so
the survey leans that way: organic and drug-like molecules, biomolecules,
solutions, ions, reactions and organic crystals, in the gas, liquid and solid
phases. Failures that only matter for inorganic materials were left out unless
they show a general mechanism.

**Nobody has read these papers yet.** This is a list of what to read, with
abstracts. Every statement below about what a paper shows comes from an agent
that saw, at most, its abstract and search-result extracts. See
[What we haven't checked](#what-we-havent-checked).

## The agents' reports

Each report starts with the areas the agent considered and what it found for
each.

| Agent | Model | Report | Areas | Papers listed |
|---|---|---|---|---|
| ChatGPT | `gpt-6.2-astra` | [ChatGPT's report](initial-agent-ask/gpt-6.2-astra.md) | 13 | 341 |
| Gemini | `gemini-4-carbon` | [Gemini's report](initial-agent-ask/gemini-4-carbon.md) | 13 | 316 |
| Claude | `claude-fable-5-2` | [Claude's report](initial-agent-ask/claude-fable-5-2.md) | 13 | 162 |

"Papers listed" counts distinct papers after our lookup, so it can differ from
the agent's own count.

Each agent worked in three steps, and every step's answer is kept, unedited, in
the agent's folder under `initial-agent-ask/`:

1. **Brainstorm** (`brainstorm.md`): think of the ways an NNP could fail and
   sort them into 10 to 14 areas. No web search, so that this is what the agent
   expected before it looked.
2. **Search** (`search-<nn>-<slug>.md`): one literature search for each area,
   with web search. Each page ends with a json list of the papers found.
3. **Report** (`<model>.md`): written from the agent's own brainstorm and
   searches.

The agents didn't see each other's answers.

## The reference list

[`reference/papers.md`](reference/papers.md) lists every paper as a link, by
area. The full metadata, with abstracts, is in `reference/papers.yaml`. To add
the papers to Zotero, paste `reference/identifiers.txt` into Zotero's "Add
Item(s) by Identifier". [The reference README](reference/README.md) explains the
fields and how the list is built.

- **525 sources** from 1,110 listings in the agents' search pages.
- **506 are confirmed** in Crossref or arXiv, by DOI, arXiv ID or title. All
  have a DOI. 504 have an abstract.
- **15 are web pages** with no DOI, such as blog posts and benchmark pages. The
  address the agent gave opens.
- **4 are not confirmed at all.** All four are blog or benchmark pages for which
  the agent gave no address, or one that doesn't open. They are marked
  `checked: no`.
- 415 of the 525 are from 2024 to 2026.
- 85 were found by all three agents, 124 by two, and 316 by only one.

The agents' citations were mostly right. In five listings the DOI or arXiv ID
belonged to another paper or didn't exist; we found the paper by its title
instead, and the entry says what was wrong. "Confirmed" means the paper exists
with that title and those authors, not that it says what the agent claims.

## What the agents found

This is our reading of the three reports, not a fourth search. The codes are
`id`s in the reference list. Where the reports disagree, we say so.

**All three agents chose nearly the same areas**, without seeing each other's
work: charge and spin, long-range interactions, non-covalent interactions,
conformers and torsions, reactions, liquids and solvation, biomolecules and
NNP/MM, molecular crystals, optimization and Hessians, MD stability, chemistry
outside the training data, reference data, and benchmarks. Our tags for these
are in `reference/areas.yaml`. ChatGPT added a fourteenth, loss functions and
energy offsets.

What the reports agree on:

1. **A low test error doesn't show that the chemistry is right.** All three call
   this the best-supported result. Models with similar energy and force errors
   differ in MD stability, liquid densities and vibrations (`fu2022forces`,
   `stocker2022how`, `ranasinghe2025basic`, `eastman2026accuracy`).
2. **Charge is the weak point.** Models that don't take a total charge (ANI-2x,
   MACE-OFF23) can't tell an ion from a neutral molecule. Models that do take
   one still make errors on separated charged fragments, protein–ligand
   interaction energies and redox properties (`levine2025opena`,
   `ganti2025benchmarking`, `vanzanten2025benchmarking`).
3. **A converged optimization isn't always a minimum.** One benchmark of 25
   drug-like molecules found that some optimizer and model pairs converge for
   fewer than half, and that several "converged" structures have imaginary
   frequencies (`wagen2025which`). Models that predict forces directly, not as
   the derivative of an energy, are the riskiest (`bigi2024dark`).
4. **Strained and high-energy conformers are underestimated** by ANI-2x and
   MACE-OFF23, which matters for ligand strain (`brew2025wiggle150`,
   `folmsbee2020assessing`). The models trained on OMol25 do much better on the
   same tests. One tool built for ligand strain is reported to be accurate, with
   occasional outliers of 10 to 20 kcal/mol (`wallace2025strain`).
5. **NNP/MM with mechanical embedding gives little or no gain** in hydration or
   binding free energies over a good force field, and results don't always
   repeat (`karwounopoulos2024insights`, `karwounopoulos2025evaluation`,
   `tkaczyk2025repeatability`, `farr2026evaluating`, `morado2023does`).
6. **Liquids are outside most models' training data.** Densities and liquid
   structure can be wrong while the simulation stays stable
   (`picha2025transferable`, `magdau2023machine`, `falkner2026can`).
7. **Reactions need reactive training data.** Without it, barriers are far off
   (`schreiner2022transition1x`). With it, transition-state searches mostly
   succeed, but barriers still need a DFT check (`marks2026reliable`,
   `arantes2025benchmark`).
8. **Polymorph ranking usually needs fine-tuning**, and salts are a known
   failure (`nickerson2025assessment`, `pia2025accurate`,
   `hunnisett2024seventh`).
9. **Nothing warns you.** Errors grow outside the training data
   (`kreiman2026understanding`), and uncertainty estimates don't reliably grow
   with them (`tan2023single`, `kahle2022quality`, `mehdi2026knowing`).
10. **The reference data has its own errors.** Force labels in widely used
    datasets carry numerical errors as large as the models' errors
    (`kuryla2025how`).

Where the reports differ:

- **How much the newest models fix.** Claude's report says the model generation
  decides most of the answer, and that many failures are known only for ANI-2x
  and MACE-OFF23. ChatGPT's report stresses that the newest models pass tests of
  energy differences within one system, and that this doesn't cover comparing
  charge states, separating a ligand from its partner, or finding the right
  minimum.
- **How strong the evidence is.** Gemini's report rates the evidence "strong"
  in nearly every area, and states many specific numbers. Claude's and
  ChatGPT's reports more often call it thin or mixed. Treat Gemini's numbers
  with the most care.
- **Failure modes only one report names.** Gemini's report adds four that it
  found while searching: models that take a total charge forming bonds between
  like-charged ions; polar ligands collapsing onto themselves in the gas phase;
  small basis-set and three-body dispersion errors shifting liquid densities;
  and NNPs needing shorter MD time steps than force fields. Claude's adds a
  report that some models give mirror-image molecules different energies, from
  one preprint.
- **Broken rotational symmetry.** Claude's report calls the evidence disputed:
  one study finds small effects (`langer2024probing`).
- **Long-range terms.** The reports cite many papers showing local models fail
  on designed long-range tests, and note that most come from groups proposing a
  fix (for example `sanocki2026generalization`). One independent benchmark of
  15 pretrained models is reported to find no benefit from explicit Coulomb
  terms (`eastman2026accuracy`).

Two cautions that the reports themselves raise. Most reports of failure come
from papers that propose a fix, and most reports of success come from a model's
developers; independent tests are few. And most negative results are about
models one generation old.

What nobody seems to have tested, according to the reports: charged drug-like
molecules (pKa, proton affinities, zwitterions) with the newest models; errors
as a function of molecule size; sulfonamides, phosphates, boronic acids and
halogen bonds; entropies and free-energy corrections from NNP Hessians;
hydrates, solvates and co-crystals; and independent long simulations of
proteins, nucleic acids and membranes. Each report ends with a longer list.

## What we haven't checked

- **We haven't read any paper.** The summary above rests on the agents' reports.
  Before using a claim, read the paper and note the page.
- **The agents read abstracts, not papers.** Many of their numbers come from
  search-result extracts, which a summarizing model wrote. Claude's search pages
  mark these as "snippet".
- **We didn't check claims against abstracts**, though the abstracts are now in
  `papers.yaml` to do it with.
- **Area tags are coarse.** A paper gets the tag of the area an agent found it
  under, not a tag we chose for it.
- **Duplicates may remain.** A preprint and its published version are merged
  only when one lookup leads to the other. We merged four more by hand.
- **Coverage is uneven.** 316 of the 525 sources were found by one agent only,
  so a fourth search would likely find more.
- **Nothing is in Zotero yet,** and we haven't checked which papers already are.

## How the agents were asked

All prompts are in `initial-agent-ask/prompts/`: `context.txt` (who we are and
what we care about, added to every prompt), then `brainstorm.txt`, `search.txt`
and `report.txt` for the three steps.

ChatGPT and Gemini were asked through the `ask` tools (see "Ask ChatGPT and
Gemini" in `orbitall/README.md`) by `ask_agents.py`. Each call is separate, so
each prompt carries the earlier answers it needs. Web search was on for the
search step only. The header of each page gives the model, the effort, the time
and the token counts.

```sh
python ask_agents.py brainstorm
python ask_agents.py search
python ask_agents.py report
```

Run these from this folder in the project's env, with `OPENAI_API_KEY` and
`GEMINI_API_KEY` set. Each call costs money, and a step won't replace an answer
that's already there unless you add `--again`. In all, ChatGPT's 15 calls took
about 4.9 million input and 345,000 output tokens. Each search took 12 to 35
minutes. Gemini's 15 calls took about 940,000 input and 440,000 output tokens,
by its own count.

Claude was run once, as a subagent in Claude Code, with `prompts/claude.txt`. It
did the same three steps with the same prompts, and wrote its own pages. It took
51 minutes.

Two things went wrong with Gemini:

- One search (area 7) was refused with a "recitation" error. Asking again
  worked.
- The report came back incomplete at effort `high`. We asked again with
  `--effort medium`.

## Next steps

- Choose which papers to read first. Each report has a "Papers to read first"
  section, and the 85 papers that all three agents found are a second shortlist.
- Add those to Zotero, and read them. Follow
  [Papers](../README.md#papers) in the research README.
- Check the claims in the summary above against the papers.
