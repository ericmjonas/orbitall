# Reorgo

- **The reaction files are the source.** `data/reactions/<id>.yaml` holds each
  reaction. The listings in `docs/` and the pages in `docs/reactions/` are
  generated from them: never edit those by hand.
- **Regenerate after every change** to `data/`, with
  `python scripts/compile_reactions.py`, and commit the files and pages
  together. `pytest` fails when the pages are out of date.
- **Fields and allowed values:** `data/reaction.schema.yaml` describes each
  field, and `data/vocabulary.yaml` lists the allowed weeks, areas, mechanism
  steps, priorities and relations. To add a value, add it to the vocabulary.
- **Don't mark a reaction checked** (`provenance.checked: true`) unless a
  person has checked it against a textbook.
- **Record changes** in the reaction's `provenance.changes`, saying what
  changed and why.
- **Sources:** check new DOIs with `python scripts/check_sources.py`. Never
  fetch orgsyn.org; `scripts/orgsyn.py` searches Crossref's records of it
  instead.
