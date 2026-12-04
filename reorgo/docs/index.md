# Reorgo docs

Each page here is also built into the project log, under Reorgo.

- [Syllabus](syllabus.md): a two-semester undergraduate organic chemistry
  course, week by week.
- The reactions it teaches, one summary each, listed three ways:
  - [by week](by-week.md), in the order the syllabus teaches them;
  - [by area](by-area.md), such as alkenes or enolates;
  - [by mechanism step](by-mechanism.md), such as proton transfer or
    1,2-shift.
- [`reactions/`](reactions/sn2.md): a full page for each of the 149 reactions,
  linked from the listings.

None of the reactions has been checked against a textbook yet: each page says
"Checked by a person: not yet".

The listings and reaction pages are generated from the reaction files in
`data/reactions/` by `scripts/compile_reactions.py`. Edit the files, not the
pages, and then regenerate them (see the [README](../README.md)).
