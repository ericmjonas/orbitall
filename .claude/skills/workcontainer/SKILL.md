---
name: workcontainer
description: Use when the user asks for a workcontainer, or when listing, fetching, merging or removing this project's workcontainers (full clones of the repo, each in its own Docker container). Also read it when working inside one (the WORKCONTAINER environment variable is set).
---

# Workcontainers

A workcontainer is a full clone of the repo, on branch `<slug>`, used inside its
own Docker container. Only create one when the user asks. See Workcontainers in
`README.md` for how they're set up.

Use the `fab` tasks, from the main checkout, in the main env
(`micromamba run -n orbitall fab ...`):

| Task | Command |
|---|---|
| Create, or finish an interrupted setup | `fab workcontainer_create:<slug>` |
| List | `fab workcontainer_list` |
| Copy branch `<slug>` into the main repo | `fab workcontainer_fetch:<slug>` |
| Remove the container and clone | `fab workcontainer_remove:<slug>` |
| Build the image ahead of time (create does it when needed) | `fab workcontainer_image` |
| Save a Claude Code token and copy it into every workcontainer (the user runs this; it's interactive) | `fab workcontainer_claude_token` |
| Write the API keys in `project.toml` into a workcontainer, **only when the user asks** | `fab workcontainer_credentials:<slug>` |

`workcontainer_shell` and `workcontainer_claude` open an interactive terminal,
so they're for the user. To run one command inside, in the `orbitall` env:

```sh
docker exec -w ~/orbitall orbitall-wc-<slug> micromamba run -n orbitall <command>
```

Inside, the clone is at `~/orbitall` and its worktrees in `~/orbitall-worktrees`.
On the host, they're in `~/orbitall-workcontainers/<slug>/`, as
`workcontainer_list` shows. Paths printed inside the container use the inside
paths.

## Create

1. Run `fab workcontainer_list`. If this work already has one, use it.
2. Otherwise choose a short slug, and check that the main repo has no branch with
   that name for other work (`git branch --list <slug>`). If it has one for this
   work, the clone starts from it.
3. Run `fab workcontainer_create:<slug>`. The clone starts from the main repo's
   local `main`; uncommitted changes aren't included. It builds the image first
   if it's missing or outdated, which takes several minutes.
4. Tell the user its path, and that `fab workcontainer_claude:<slug>` starts
   Claude Code inside it.

## Fetch and merge

You can look at the clone directly from outside, with `git -C <clone> ...`.

1. Run `fab workcontainer_fetch:<slug>`. It copies branch `<slug>` into the main
   repo, and refuses if that would lose commits already on the main repo's
   branch. If it refuses, show the user both histories and ask.
2. Review it, tell the user its commits and test results, and merge only if they
   ask. Squash-merge from the main checkout, as in the worktree skill
   (`.claude/skills/worktree/SKILL.md`, "Merge").

Don't do follow-up work on a branch after squash-merging it. For more work, the
user can start a new workcontainer, or fetch `main` into the clone and start a
new branch there.

## Remove

1. Run `fab workcontainer_list`, then check for unmerged work as in the worktree
   skill ("Remove"), using the fetched branch.
2. Tell the user what's there, and ask them to confirm. Removing it deletes the
   clone, any packages installed in the container, and Claude Code's login and
   history inside it.
3. After they confirm, run `fab workcontainer_remove:<slug>`. It refuses if the
   clone has uncommitted changes, stashes, worktrees, ignored files that can't
   be rebuilt, or commits that aren't in the main repo. Show the user what it
   lists. Don't get around a refusal by deleting files or the container yourself.

## Inside a workcontainer

If `WORKCONTAINER` is set, you're inside one; its value is the slug.

- The clone is your main checkout, and the env is `orbitall`. Follow the
  project's instructions as usual. If asked for a worktree, use the worktree
  skill; it works the same here.
- Commit on branch `$WORKCONTAINER`. Don't merge into `main` or try to push.
- To get the main repo's latest commits: `git fetch origin`.
- You can install packages: `micromamba install`, `pip install` and `cargo` use
  the cooldowns in `SECURITY.md`, and `sudo apt install` also works. Tell the
  user what you installed and why, so they can add it to `environment.yml`.
