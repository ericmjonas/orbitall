# Reorgo

Organic chemistry for OrbitAll: reactions, their mechanisms, and the course
that teaches them.

So far it holds a two-semester syllabus and a reference set of the 149
reactions it teaches, one YAML file each, compiled into pages. Start with the
[docs](docs/index.md). None of the reactions has been checked against a
textbook yet.

The Python package, `reorgo`, only reports its version so far. The scripts
that check and compile the reaction files are in `scripts/`.

This began as the experiment
[`research/reorgo-01`](../research/reorgo-01/README.md), which has the earlier
versions of the reaction files, the AI reviews that shaped them, and how their
sources were found. Each reaction's "Where this came from" section refers to
that history: "the original table" is `research/reorgo-01/orig-mech-gpt.md`.

## Layout

- `pyproject.toml`: the package's metadata and its pytest settings.
- `src/reorgo/`: the Python package.
- `data/`: the reaction files and what describes them.
  - `reactions/`: one file per reaction, named by its id.
  - `reaction.schema.yaml`: the JSON Schema for a reaction file. Every field
    is described there.
  - `vocabulary.yaml`: the allowed weeks, areas, mechanism steps
    ("primitives"), priorities and relations between reactions.
  - `sources-crossref.json`: what Crossref says about each source's DOI, which
    the pages show. `scripts/check_sources.py` writes it.
- `scripts/`: scripts that check the reaction files and make the docs from
  them.
  - `check_reactions.py`: checks the files against the schema and the
    vocabulary.
  - `compile_reactions.py`: checks the files, then writes the listings and
    reaction pages in `docs/`.
  - `check_sources.py`: checks each source's DOI against Crossref, and reports
    how many examples have sources.
  - `orgsyn.py`: searches Crossref's records of Organic Syntheses procedures,
    by title. It never touches orgsyn.org, whose robots.txt bars AI agents.
- `tests/`: tests, run with pytest.
- `docs/`: the syllabus, the listings and the reaction pages. Start with
  [`docs/index.md`](docs/index.md).

## Install and test

Use the main `orbitall` env (see [Setup](../README.md#setup)). In a
[worktree](../README.md#worktrees), use its own env instead. Run these from
this folder (`reorgo/`):

```sh
pip install --no-build-isolation -e .    # once; code changes then apply at once
pytest
```

The install is editable, so Python loads the code from `src/reorgo/`.
`--no-build-isolation` builds it with the env's own setuptools, so pip
doesn't download anything. Without that flag, pip downloads setuptools into a
temporary build environment, with the 14-day cooldown (see
[SECURITY.md](../SECURITY.md)).

The scripts and the tests need PyYAML and jsonschema, which are in the env.
Elsewhere, install them with the `scripts` or `test` extra.

## Change the reactions

Edit the files in `data/reactions/`. Then, from this folder:

```sh
python scripts/compile_reactions.py           # check, then write the pages
python scripts/check_reactions.py data/reactions/sn2.yaml   # check some files
python scripts/check_sources.py               # check new DOIs on Crossref
python scripts/orgsyn.py search "pinacolone"  # find Organic Syntheses procedures
```

Commit the reaction files and the regenerated pages together. The tests fail
if the pages don't match the files.

The checker also makes the checks a schema can't:
- each `id` matches its file name;
- every `related` link has a file;
- no file repeats a key, which YAML would otherwise silently allow;
- every string has balanced brackets. In a one-line YAML list, a comma inside
  parentheses splits an item in two, and each half still passes the schema.

## Docs

This README and every page in `docs/` are built into the project log, under
Reorgo. `log/reorgo` is a symlink to this folder. Build the log with
`fab log_build`. Link between pages with relative paths that end in `.md`.
Links to files outside this folder work on GitHub but not in the log.
