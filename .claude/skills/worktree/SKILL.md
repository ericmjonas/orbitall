---
name: worktree
description: Use only when the user specifically asks for a worktree, when working in an existing worktree, when listing, merging or removing this project's worktrees or their conda environments, or when Python imports `orbitall` from the wrong checkout. Don't use it to start ordinary work, which happens in the main checkout.
---

# Worktrees

Worktrees are optional. Only create one when the user specifically asks.
Otherwise, work in the main checkout, in the main `orbitall` env.

Each worktree has its own build and its own conda env, called `<main>-<slug>`.
`<main>` is the main checkout's folder name, so for a checkout in `orbitall-dev/`
the env is `orbitall-dev-<slug>`. `fab worktree_create` prints the name.
The `fab` tasks create and delete that env. If worktrees shared an env, Python
would import `orbitall` from whichever one built it last. For the same reason,
never build a worktree's code in the main env.

For work that's in a worktree, don't edit files in the main checkout. Only run the
`fab worktree_*` tasks and do requested merges there.

Use the `fab` tasks for every worktree, not `git worktree add`,
`git worktree remove` or built-in worktree tools. Don't create or delete their
envs yourself. Worktrees go in `<main>-worktrees/`, next to the main checkout
(`WORKTREE_DIR` in `fabfile.py`).

| Task | Command |
|---|---|
| Create, or finish an interrupted setup | `fab worktree_create:<slug>` |
| List | `fab worktree_list` |
| Remove it and its env, but keep the branch | `fab worktree_remove:<slug>` |

`fab` comes with the project's env. From the main checkout, use
`micromamba run -n orbitall fab ...`. If that env doesn't exist, ask.
From a worktree, use `micromamba run -n <main>-<slug> fab ...`.

## Create and work

1. Once the user has asked for a worktree, run `fab worktree_list`. If this work
   already has a worktree, use it.
2. Otherwise, choose a short slug that describes the work, such as
   `fix-log-title`, and check whether that branch exists with
   `git branch --list <slug>`. If it's for different work, choose another slug.
   Then run `fab worktree_create:<slug>`. It uses the branch `<slug>`, or creates
   it from local `main`. Uncommitted changes in the main checkout aren't
   included. The first setup can take several minutes.
3. Work only in the path it prints, and commit on its branch. Put experiment
   files in `research/<slug>/`.
4. Run everything in the worktree's env. From the worktree's root:

   ```sh
   micromamba run -n <main>-<slug> fab log_build
   ```

   After each Rust change, rebuild before running Python:

   ```sh
   cd orbitall
   micromamba run -n <main>-<slug> maturin develop --locked
   micromamba run -n <main>-<slug> pytest
   micromamba run -n <main>-<slug> cargo test --locked
   ```

   When measuring speed, build with `maturin develop --release --locked`.

   `--locked` stops if `Cargo.lock` needs updating. If you meant to change
   dependencies in `Cargo.toml`, run this from `orbitall/` so Cargo uses the
   cooldown:

   ```sh
   micromamba run -n <main>-<slug> cargo check --features python
   git diff Cargo.lock
   ```

   Review the changes to `Cargo.lock`, then go back to using `--locked`.

If `CARGO_TARGET_DIR`, `CARGO_BUILD_TARGET_DIR` or `PYTHONPATH` is set in your
shell, unset it. The `fab` tasks ignore these, but your own commands don't.

If setup fails, fix the cause and run `fab worktree_create:<slug>` again. If it
says the env already exists and wasn't made for this worktree, don't delete that
env. Ask the user, or choose another slug.

If `environment.yml` changes later, install the new packages with
`micromamba install -n <main>-<slug> <package>`, following `SECURITY.md`.

## Merge

When the work is done, tell the user its branch, commits and test results. Merge
it into `main` only if they ask, and always squash-merge, so each piece of work is
one commit on `main`. Before merging, check that the main checkout is on `main`,
and that it and the worktree have no uncommitted changes. Then, from the main
checkout, run:

```sh
git merge --squash <slug>    # stages the changes but doesn't commit them
git commit                   # describe the whole change, not each step
```

Don't do follow-up work on the same branch. Git doesn't record a squash merge, so
merging that branch again can cause conflicts.

Don't push unless the user asks. Keep the worktree until they confirm that you can
remove it.

## Remove

1. Run `fab worktree_list`, then check for unmerged work:

   ```sh
   git log --oneline main..<slug>
   git merge-tree --write-tree main <slug>    # the files a merge would give
   git rev-parse 'main^{tree}'                # the files on main now
   ```

   After a squash merge, `git log` still lists the branch's commits, and so does
   the count from `fab worktree_remove`. If the last two commands print the same
   ID, all the work is on `main`. If they differ or there are conflicts, there
   may be unmerged work, or `main` may have changed since the merge. Compare the
   branch with its squash commit to find out.

2. Tell the user its path, branch, uncommitted changes and unmerged work. Ask
   if anyone is using it, since you can't reliably check that yourself, and ask
   them to confirm that you can remove it. Being told that the work is
   finished isn't confirmation.
3. After they confirm, run `fab worktree_remove:<slug>` from outside that
   worktree.

If it refuses, show the user the files it lists and ask what to keep. Files that
Git ignores, such as data and results, exist only in that worktree. Don't get
around a refusal with `--force`, `rm` or `git clean`. The branch is kept; delete
it only if the user asks.
