# OrbitAll

A place to try out various computational chemistry projects.

- `orbitall/`: the `orbitall` Rust/Python package
  ([details](orbitall/README.md))
- `research/`: experiments, and how to find and read papers
  ([details](research/README.md))
- `docs/`: final output documentation ([details](docs/README.md))
- `log/`: the project's central log, a Quarto website ([details](log/README.md))

Set up [package cooldowns](SECURITY.md) before installing anything.

## Setup

These steps create the env you use to run `fab` in the main checkout. **Don't do
other work in this env.** Use each worktree's own env in `.conda/` (see [Worktrees](#worktrees)).

Create and activate an environment. Rust also needs a C linker; on macOS, run
`xcode-select --install` if you don't have one.

```sh
micromamba create -n orbitall -f environment.yml
micromamba activate orbitall
```

To build the package and run its tests, see the [package README](orbitall/README.md).

## Worktrees

**All work gets its own git worktree, conda env and build**: experiments, code,
docs, the log and even small fixes. This keeps different pieces of work
separate. Use the main checkout only to run the worktree commands below and to
squash-merge finished work. In the project's env, run:

```sh
fab worktree_create:<slug>    # worktree, branch <slug>, env and build
fab worktree_list
fab worktree_remove:<slug>    # keeps the branch; refuses if work would be lost
```

Worktrees go in `~/worktrees/<project>/`, where `<project>` is the main
checkout's folder name. To change this for a project, set `WORKTREE_DIR` in
`fabfile.py`. If worktrees already exist, remove them first.

Use a short slug that describes the work, such as `fix-log-title`. Commit your
work on the worktree's branch. From the worktree's root, run commands in its env
with `micromamba run -p ./.conda <command>`. For experiments, put the files in
`research/<slug>/` inside the worktree. See the
[worktree instructions](.claude/skills/worktree/SKILL.md) for more.

## Log

In your worktree's own env, run:

```sh
fab log_build      # build the site; home page: log/_site/index.html
fab log_preview    # live preview that updates as you edit; Ctrl-C to stop
```

These use that worktree's copy of the log.

Git ignores the built site in `log/_site/`.

To add figures, see the [log README](log/README.md).
