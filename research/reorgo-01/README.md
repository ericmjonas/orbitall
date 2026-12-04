# reorgo-01: an organic chemistry syllabus and its reactions

A two-semester undergraduate organic chemistry syllabus, modeled on MIT's 5.12
and 5.13, and a reference set of the reactions it teaches: one YAML file per
reaction, compiled into pages by week, by area and by mechanism step.

## Status

**Copied to [`reorgo/`](../../reorgo/README.md) on 2026-12-04.** The v3
reaction files, the schema, the vocabulary and the scripts were copied there,
and the syllabus, without its notes on MIT's courses, is in its docs. Further
work on them happens there. Everything here stays as it was, as the record of
this experiment.

Started on 2026-12-04, on Linux.

- **Syllabus:** written.
- **Reaction files:** three versions, and none of them checked against a
  textbook yet: every file says `checked: false`.
  - **v1:** written by Claude from ChatGPT's mechanism table, with corrections
    and additions from three AI reviews of the table.
  - **v2:** v1 revised from reviews of each file.
    - GPT-6.2 Astra reviewed all 149 files, and Gemini 4 Carbon reviewed 97
      before its run stopped on quota limits.
    - Fable 5.2 subagents judged each point in those reviews themselves,
      rather than taking the verdicts, and wrote v2. Astra rated 144 files
      "major", so its verdicts alone meant little.
    - Each file's decision log lists the points accepted and rejected, why,
      and the ones a person still needs to check.
  - **v3, the current version:** v2 with sources for the examples, found by
    Fable 5.2 subagents.
    - 223 of 291 examples have a source; 188 have one that was read and
      compared with the example. Most read sources are LibreTexts and
      Wikipedia pages, which seldom give a solvent or temperature; few are
      primary papers.
    - Organic Syntheses procedures were chosen from their titles, through
      Crossref, and none was read: orgsyn.org's robots.txt bars AI agents.
    - All 127 DOIs are real, checked against Crossref.
    - Three examples changed to match what a source showed, and one real
      example was added.
    - Each reaction's log lists what was read, with short quotes, and what a
      person should check.
    - The search was cut short. The session's web-search budget ran out
      partway, PubMed Central often answered with a browser check, and
      Crossref rate-limited the searches.
- **Not done yet:**
  - Structures as SMILES. Planned for the next pass, once RDKit is installed
    to check them.
  - Spectroscopy, such as mass spectrometry fragmentations, which isn't in the
    reaction files.

## Files

- [`syllabus.md`](syllabus.md): the syllabus, week by week, with assessment and
  textbooks. It's a cleaned-up copy of a proposed syllabus we were given. We
  haven't checked its claims about MIT's courses against MIT's own pages.
- [`orig-mech-gpt.md`](orig-mech-gpt.md): ChatGPT's proposed table of the
  course's reaction mechanisms, as we got it.
- [`reviews/01-mechanism-list/`](reviews/01-mechanism-list/index.md): reviews
  of that table by Fable 5.2, GPT-6.2 Astra and Gemini 4 Carbon, and a summary
  of what they found.
- [`reactions/`](reactions/): one file per reaction, named by its id, in a
  folder per version.
  - [`reactions/v1/`](reactions/v1/): the first draft.
  - [`reactions/v2/`](reactions/v2/): revised from the outside reviews.
  - [`reactions/v3/`](reactions/v3/): the current version, with sources for
    the examples. The scripts read this one.
- [`reviews/02-reaction-files/`](reviews/02-reaction-files/): for each
  reaction, the outside reviews of its v1 file, `<id>.<model>.review.md`, and
  Fable 5.2's decisions on them, `<id>.fable-5.2.decisions.md`.
- [`reviews/03-sources/`](reviews/03-sources/): for each reaction, how its
  examples' sources were found, with short quotes from the ones that were read.
- [`orgsyn.py`](orgsyn.py): searches Crossref's records of Organic Syntheses
  procedures, by title. It never touches orgsyn.org.
- [`check_sources.py`](check_sources.py): checks each example source's DOI
  against Crossref, and reports how many examples have sources.
- [`sources-crossref.json`](sources-crossref.json): what Crossref says about
  each DOI, which the compiled pages show. `check_sources.py` writes it.
- [`review_reactions.py`](review_reactions.py): asks GPT-6.2 Astra and Gemini
  4 Carbon to review each v1 file. Each call costs money.
- [`reaction.schema.yaml`](reaction.schema.yaml): the JSON Schema for a
  reaction file. Every field is described there.
- [`vocabulary.yaml`](vocabulary.yaml): the allowed weeks, areas, mechanism
  steps ("primitives"), priorities and relations between reactions.
- [`check_reactions.py`](check_reactions.py): checks the reaction files
  against the schema and the vocabulary. Use `--folder reactions/v1` to check
  another version.
- [`compile_reactions.py`](compile_reactions.py): checks the reaction files,
  then writes the pages below.
- [`by-week.md`](by-week.md), [`by-area.md`](by-area.md) and
  [`by-mechanism.md`](by-mechanism.md): summaries of every reaction, by
  syllabus week, by area and by mechanism step. Each entry links to the
  reaction's full page.
- [`reaction-pages/`](reaction-pages/): one page per reaction, with
  everything in its file.

## The reaction files

Each file holds one reaction. The schema,
[`reaction.schema.yaml`](reaction.schema.yaml), defines and describes every
field. In outline, each file holds:

- **Identity:** an `id`, which is also the file name, and a `name`.
- **Placement:** an `area`, and the `weeks` when it's taught and revisited.
- **Priority:** `core`, `recommended` or `optional`.
- **Content:**
  - a `summary`;
  - the `outcome`: regio- and stereochemistry;
  - the mechanism `steps`, each tagged with primitives;
  - `examples`;
  - what it `competes_with` and when it `fails_when`;
  - the `evidence` for the mechanism;
  - `safety`, where it matters.
- **Links:** `related`, to other reactions.
- **Provenance:** where the content came from, each change made to it, and
  whether a person has `checked` it.

The schema can't hold the allowed values of `area`, the weeks, the primitives,
`priority`, the relations and the `via` kinds, because they're lists that grow.
They're in [`vocabulary.yaml`](vocabulary.yaml), and the checker adds them to
the schema when it runs. The checker also makes the checks a schema can't:
- each `id` matches its file name;
- every `related` link has a file;
- no file repeats a key, which YAML would otherwise silently allow;
- every string has balanced brackets. In a one-line YAML list, a comma inside
  parentheses splits an item in two, and each half still passes the schema.
  v1's `lindlar-hydrogenation.yaml` has this bug, which v2 fixes; we've left
  v1 as it was.

The decisions behind this structure are in the reviews' summary. In short:
- The syllabus calendar sets the order, and areas and primitives are tags.
- Each reaction has examples chosen to show its point.
- Variants get their own files.

## Compile the pages

Run this from this folder, in the project's env:

```sh
python check_reactions.py             # check every file in reactions/v3/
python check_reactions.py reactions/v3/sn2.yaml   # check some files
python check_reactions.py --folder reactions/v1   # check an older version
python compile_reactions.py           # check, then write the pages
python check_sources.py               # check the sources' DOIs on Crossref
python orgsyn.py search "pinacolone"  # find Organic Syntheses procedures
```

It needs PyYAML and jsonschema:
- **PyYAML:** we installed `pyyaml` 6.0.3 with pip and the 14-day cooldown on
  2026-12-04, in a workcontainer.
- **jsonschema:** `jsonschema` 4.26.0 was already in the env, as another
  package's dependency.

Both are listed in `environment.yml`.
