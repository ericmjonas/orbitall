# Security

Always use 14-day cooldown period when installing new packages

Before installing or updating packages, read `SECURITY.md` for setup steps and
each tool's limits.

# Coding style

We do not like functions or variables that start with an `_underscore`; do not use leading underscores in their names.

Format code with `fab format_code` before committing: it uses `ruff format` for
Python and `cargo fmt` for Rust. A pre-commit hook checks this. If it's not on
(`git config core.hooksPath` should print `.githooks`), run `fab hooks_install`.
Don't skip it with `--no-verify` unless the user says to.

# Units

Get units and conversion factors from `orbitall.units`, which holds the
project's one pint unit registry. Don't type physical constants or conversion
factors into code, and don't take them from `ase.units`: ASE's values differ
from pint's. Not all existing code does this yet; new code must. Read
`UNITS.md` before writing code that converts units.

# Molsim columns

When you add, remove or change a column in
`orbitall/pysrc/orbitall/molsim/schema.py`, update its row in the column tables
of `orbitall/docs/molsim.md` in the same change. Nothing checks this for you.

# Portability

We develop on macOS and will also run a lot of this on Linux, so everything must
work on both.

- In shell commands and scripts, use options that work with both the macOS (BSD)
  and Linux (GNU) tools. For example, `sed -i` and `grep -P` differ. If it gets
  complicated, use Python.
- Don't hardcode home folders, Homebrew paths, library extensions (`.dylib`,
  `.so`) or CPU types. File names are case-sensitive on Linux.
- Before adding a dependency, check that it's available for Linux too. If
  something has to be platform-specific, say so and give the other platform's
  version.

# Figures

- **LaTeX documents:** make technical and scientific figures by writing
  matplotlib code. Save each script in `docs/dftiaw2/figures/src/` and commit
  it with the PDF it makes. Don't draw figures by hand or use an image
  generator. See the Figures section of `docs/dftiaw2/README.md`.
- **Quarto log:** use plotly.js for figures by default. Every page already loads
  it. See the Figures section of `log/README.md`.
- Never make up data. Label example or simulated data clearly. Look at every
  figure before calling it done.

# Project commands

Common tasks are `fab` commands, defined in `fabfile.py`. At the start of a
session, read `fabfile.py` or run `fab --list` in the project's env to see them.
If there's a `fab` command for what you're doing, use it instead of running the
underlying commands yourself.

The project's name and its package's name are in `project.toml`. In code, read
them from there (as `fabfile.py` does) instead of writing them in.

# Worktrees

**Work in the main checkout by default. Only use a worktree when the user
specifically asks for one**, even if a general skill or tool recommends it. In the
main checkout, use the main env, `orbitall` (see Setup in `README.md`).

If the user asks for a worktree:

- Read `.claude/skills/worktree/SKILL.md` before creating, using or removing it.
  Use the `fab worktree_*` tasks, not `git worktree` or built-in worktree tools.
- Run commands in the worktree's own env, never the main one. It's called
  `<main>-<slug>`, where `<main>` is the main checkout's folder name;
  `fab worktree_create` prints it.
- Commit your work on its branch, and merge it into `main` only when the user
  asks. **Always squash-merge** (`git merge --squash`), so each piece of work is
  one commit on `main`.
- Always ask before removing a worktree.

# Workcontainers

A workcontainer is a full clone of the repo in its own Docker container (see
Workcontainers in `README.md`). Only create one when the user asks. Read
`.claude/skills/workcontainer/SKILL.md` before creating, merging or removing one,
and use the `fab workcontainer_*` tasks.

If the `WORKCONTAINER` environment variable is set, you're inside one:

- The clone, `~/orbitall`, is your main checkout, and its env is `orbitall`.
  Everything above applies, including worktrees if you're asked for one; they
  go in `~/orbitall-worktrees`.
- Commit your work on branch `$WORKCONTAINER`. Don't merge it into `main`: the
  user brings it into the main repo from outside.
- You can install packages, following `SECURITY.md`. Tell the user what you
  installed, so they can add it to `environment.yml`.
- If the user had API keys put in, they're in `~/credentials.sh`, which your
  shells load. Never print, copy or commit them.
- `fab log_deploy` on your branch makes a Cloudflare preview of the log. Never
  run it on `main`, which replaces the live site.
- You can't push. The main checkout is mounted read-only, so you can fetch
  from it (`git fetch origin`) but not change it.

# Project layout

- `orbitall/`: the main place for this project's code. It holds the `orbitall`
  Rust/Python package. To build and test it, see `orbitall/README.md`.
- `abinitest/`: where we run abinitest, which evaluates methods against
  benchmarks: its methods file and local data. The code is `orbitall.abinitest`
  and the data model is in `orbitall/docs/ABINITEST.md`. When you change a
  column, a path or a kind, update that page in the same change.
- `reorgo/`: organic chemistry. It holds the reaction files (`data/`), the
  scripts that check them and compile them into `docs/`, and the
  pip-installable `reorgo` Python package, with tests in `tests/`. See
  `reorgo/README.md` and `reorgo/AGENTS.md`.
- `research/`: experiments where we figure things out. Each one has a slug name,
  and its own folder (`research/<slug>/`). Before finding, requesting or reading
  papers, read the Papers section of `research/README.md`.
- `log/`: the project's central log, a Quarto website. Edit the `.qmd` files, not
  the generated `log/_site/`. Build it with `fab log_build`.
- `docs/`: final output documentation, such as written projects. Experiments and
  working notes don't go here. `docs/dftiaw2/` is the LaTeX book, with
  one file per chapter in `chapters/`. Build it with `fab book_build`, or one
  chapter with `fab book_chapter:<name>`. Make sure each chapter you change
  builds both ways.
