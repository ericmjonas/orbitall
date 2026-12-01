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

These steps create `orbitall`, the main env. Use it for all work in the main
checkout. [Worktrees](#worktrees) are optional, and each has its own env.

Create and activate the env. Rust also needs a C linker. If you don't have
one, run `xcode-select --install` on macOS. On Linux, install GCC with your package
manager (for example, `sudo apt install build-essential` on Debian or Ubuntu).

```sh
micromamba create -n orbitall -f environment.yml
micromamba activate orbitall
fab hooks_install    # check formatting before each commit
```

Run `fab hooks_install` once in each clone; it covers all its worktrees. The hook
checks staged Python and Rust code, and blocks the commit if it isn't formatted.
To format everything, run `fab format_code`.

To build the package and run its tests, see the [package README](orbitall/README.md).

## Worktrees

Work in the main checkout by default. Worktrees are optional. They help when you
want to keep work separate, such as when several people or agents work at once.
Each one gets its own branch, build and conda env, called `orbitall-<slug>`.
Agents only use one when asked.

From the main checkout, in the main env, run:

```sh
fab worktree_create:<slug>    # worktree, branch <slug>, env and build
fab worktree_list
fab worktree_remove:<slug>    # deletes the env but keeps the branch; refuses if work would be lost
```

Worktrees go in `orbitall-worktrees/`, next to the main checkout. For example, if
it's in `~/projects/orbitall/`, they go in `~/projects/orbitall-worktrees/`. The
name follows the main checkout's folder name. To change where they go, set
`WORKTREE_DIR` in `fabfile.py`. If worktrees already exist, remove them first.

Use a short slug that describes the work, such as `fix-log-title`. Commit your
work on the worktree's branch, and squash-merge it into `main` when it's done.
From the worktree's root, run commands in its env with
`micromamba run -n orbitall-<slug> <command>`. **Never build a worktree's code in the
main env**, or Python there will load that worktree's `orbitall`. See the
[worktree instructions](.claude/skills/worktree/SKILL.md) for more.

## Log

In the project's env, run:

```sh
fab log_build      # build the site; home page: log/_site/index.html
fab log_preview    # live preview that updates as you edit; Ctrl-C to stop
```

These use the log in the checkout or worktree you run them from. In a worktree,
use its own env.

Git ignores the built site in `log/_site/`.

To add figures, see the [log README](log/README.md).
