# Security

Always use 14-day cooldown period when installing new packages

Before installing or updating packages, read `SECURITY.md` for setup steps and
each tool's limits.

# Coding style

We do not like functions or variables that start with an `_underscore`; do not use leading underscores in their names.

# Figures

- **LaTeX documents:** make technical and scientific figures by writing
  matplotlib code. Save each script in `docs/texproject/figures/src/` and commit
  it with the PDF it makes. Don't draw figures by hand or use an image
  generator. See the Figures section of `docs/texproject/README.md`.
- **Quarto log:** use plotly.js for figures by default. Every page already loads
  it. See the Figures section of `log/README.md`.
- Never make up data. Label example or simulated data clearly. Look at every
  figure before calling it done.

# Project commands

Common tasks are `fab` commands, defined in `fabfile.py`. At the start of a
session, read `fabfile.py` or run `fab --list` in the project's env to see them.
If there's a `fab` command for what you're doing, use it instead of running the
underlying commands yourself.

# Worktrees

**All work that changes files gets its own worktree, env and build.** That
includes experiments, code, docs, the log and small fixes. Don't edit files in the
main checkout. If you're not in a worktree for this work, create one first.
Commit your work on its branch, and merge it into `main` only when the user asks.
**Always squash-merge** (`git merge --squash`), so each piece of work is one commit
on `main`.

Before creating, using or removing a worktree, read
`.claude/skills/worktree/SKILL.md`. Use the `fab worktree_*` tasks, not
`git worktree` or built-in worktree tools. Run commands in the worktree's own env
(`.conda/`), and always ask before removing a worktree.

# Project layout

- `orbitall/`: the main place for this project's code. It holds the `orbitall`
  Rust/Python package. To build and test it, see `orbitall/README.md`.
- `research/`: experiments where we figure things out. Each one has a slug name,
  and its own folder (`research/<slug>/`). Before finding, requesting or reading
  papers, read the Papers section of `research/README.md`.
- `log/`: the project's central log, a Quarto website. Edit the `.qmd` files, not
  the generated `log/_site/`. Build it with `fab log_build`.
- `docs/`: final output documentation, such as written projects. Experiments and
  working notes don't go here. `docs/texproject/` is the LaTeX project; run
  `latexmk` in that folder to build it.
