# OrbitAll

A place to try out various computational chemistry projects.

- `orbitall/`: the `orbitall` Rust/Python package
  ([details](orbitall/README.md))
- `abinitest/`: where we evaluate methods against benchmarks
  ([details](abinitest/README.md))
- `research/`: experiments, and how to find and read papers
  ([details](research/README.md))
- `docs/`: final output documentation ([details](docs/README.md))
- `log/`: the project's central log, a Quarto website ([details](log/README.md))

Set up [package cooldowns](SECURITY.md) before installing anything. Units and
conversion factors come from one place; see [UNITS.md](UNITS.md).

## Project names

The project's names are in `project.toml`: `name`, which names the main env and
workcontainers, and `package`, the Rust/Python package's folder and import name.
`fabfile.py` and the Git hooks read them from there. After changing one, run
`fab hooks_install` again, and update the docs, which use the names as they are.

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
Each one gets its own branch, build and conda env. The env is called
`<main>-<slug>`, where `<main>` is the main checkout's folder name: for a checkout
in `~/projects/orbitall/`, it's `orbitall-<slug>`. Naming it after the folder
keeps the envs of two checkouts apart. Agents only use worktrees when asked.

From the main checkout, in the main env, run:

```sh
fab worktree_create:<slug>    # worktree, branch <slug>, env and build
fab worktree_list
fab worktree_remove:<slug>    # deletes the env but keeps the branch; refuses if work would be lost
```

Worktrees go in `<main>-worktrees/`, next to the main checkout. For example, if
it's in `~/projects/orbitall/`, they go in `~/projects/orbitall-worktrees/`. To
change where they go, set `WORKTREE_DIR` in `fabfile.py`. If worktrees already
exist, remove them first.

Use a short slug that describes the work, such as `fix-log-title`. Commit your
work on the worktree's branch, and squash-merge it into `main` when it's done.
From the worktree's root, run commands in its env with
`micromamba run -n <main>-<slug> <command>`; `fab worktree_create` prints the
name. **Never build a worktree's code in the main env**, or Python there will
load that worktree's `orbitall`. See the
[worktree instructions](.claude/skills/worktree/SKILL.md) for more.

## Workcontainers

A workcontainer is like a worktree, but isolated better. Worktrees share one
`.git` folder, so one agent can damage Git for all the others. A workcontainer is
a full clone of the repo, on its own branch, used inside its own Docker
container. An agent in it can't change the main repo, other workcontainers or
your home folder. It can still make its own worktrees, and install packages in
its env.

You need Docker: Docker Desktop, OrbStack or colima on macOS, or Docker Engine on
Linux. The folder next to the main checkout must be shared with Docker, which it
is by default under your home folder. From the main checkout, in the main env,
run:

```sh
fab workcontainer_create:<slug>    # clone on branch <slug>, container, build, tmux window
fab workcontainer_claude:<slug>    # Claude Code inside it, without permission prompts
fab workcontainer_shell:<slug>     # a shell inside it
fab workcontainer_list
fab workcontainer_fetch:<slug>     # copy branch <slug> into the main repo
fab workcontainer_remove:<slug>    # deletes the container and clone; refuses if work would be lost
```

If you run `workcontainer_create` in tmux, it also opens a tmux window called
`<slug>`, with a shell inside the container, without switching to it. The window
closes when you exit that shell or remove the workcontainer.

Each one is a folder in `~/orbitall-workcontainers/` (`WORKCONTAINER_DIR` in
`fabfile.py`), with two folders in it:

| On the host | Inside the container |
|---|---|
| `~/orbitall-workcontainers/<slug>/orbitall/`, the clone | `~/orbitall` |
| `~/orbitall-workcontainers/<slug>/orbitall-worktrees/`, the clone's worktrees | `~/orbitall-worktrees` |
| the main checkout | `/mnt/orbitall-main`, read-only |
| each folder in `project.toml`'s `[workcontainers.read_only]`, such as `~/software` | its path there, such as `/opt/software`, read-only |

Each container's shared memory, `/dev/shm`, is 8 GB rather than Docker's 64 MB,
since parallel programs such as ORCA need more. It's memory, used only as programs
fill it; change it with `shm_size` in `project.toml`. Files that crashed jobs
leave in `/dev/shm` use memory until they're deleted or the container stops.

The container's user is you, with the same name, user ID and home folder path,
so files made inside are yours. The clone's worktrees use relative paths, so Git
finds them both inside and out; this needs Git 2.48 or newer on the host. The
clone's `origin` is the main checkout, so `git fetch origin` inside gets the main
repo's latest commits. The rest of your home folder isn't mounted, so the
container has no SSH keys and can't push.

Inside, the env is called `orbitall`, like the main env, and is active in every
shell. Install packages there as usual, following [SECURITY.md](SECURITY.md); the
cooldowns are already set. `sudo apt install` also works. Installed packages last
until the workcontainer is removed, so add the ones you want to keep to
`environment.yml`. The image also has Node.js, npm and Cloudflare's Wrangler
(`wrangler`), pinned in `workcontainer/Dockerfile`. It doesn't include TeX, so
the book doesn't build there.

The image is made from `workcontainer/Dockerfile` and `environment.yml`, with
the env already installed, so new containers start with it ready.
`workcontainer_create` builds the image first if it's missing or older than
either file, which takes several minutes. To build it ahead of time, run
`fab workcontainer_image`. Existing workcontainers keep their old image;
`fab workcontainer_list` shows which ones.

To log Claude Code in inside every workcontainer, make a long-lived token once:

```sh
fab workcontainer_claude_token    # runs `claude setup-token`, then asks you to paste it
```

It saves the token in `~/.config/orbitall/claude-token`, readable only by you,
and copies it into every workcontainer; `workcontainer_create` copies it into new
ones. Run it again to replace the token everywhere. To save a token you already
have, use `fab workcontainer_claude_token:new=no`. Your own login isn't affected.
Without a token, run `/login` inside each workcontainer instead.

Inside a container, the token is in `~/.claude-token`, in the container's home
folder rather than the clone, and every shell there reads it. Keep it secret:
don't put it in chat, code or commits. If `CLAUDE_CODE_OAUTH_TOKEN` is set in
your terminal, `workcontainer_claude` and `workcontainer_shell` pass it in
instead. They also pass the other API keys in `PASSED_ENV` in `fabfile.py`, if
they're set. `workcontainer_create` also copies your `~/.claude/settings.json`
into the container. Your Claude Code memory and history stay on the host.

### Credentials

Workcontainers get no API keys unless you ask. To give one the keys listed in
`project.toml`, run:

```sh
fab workcontainer_credentials:<slug>    # or with no slug, every running workcontainer
fab workcontainer_credentials:<slug>,only=GOOGLE_SERVICE_KEY+OPENAI_KEY    # just these
```

It reads each key from its file on the host, and writes them into the
container's `~/credentials.sh`, readable only by you, which every new shell
there loads. The keys go straight into the container, not through a file or a
command line on the host. Each run replaces what was there, so with `only=`,
the container gets just those keys. Run it again after changing a key. Restart Claude Code
in the container to give it the new keys.

In `project.toml`, each entry under `[credentials]` gives the file holding the
key, where `~` and `$USER` are expanded, and the environment variables to set
from it. A key file can hold just the key, or one shell line that sets it, such
as `export OPENAI_API_KEY="..."`. Other files, such as a Google service
account's JSON key, are copied in whole with `copy = true`, and the variables
are set to their path. Key files must be readable only by you (`chmod 600`).
`ANTHROPIC_KEY` isn't set as `ANTHROPIC_API_KEY`, because Claude Code would then
use it instead of your subscription.

The keys stay in the container until it's removed.

To let a workcontainer deploy the log with `fab log_deploy`, make a Cloudflare
API token: in the Cloudflare dashboard, under My Profile, API Tokens, create one
from the "Edit Cloudflare Workers" template. Save it in
`~/.ssh/cloudflare-api-token` with `chmod 600`, then run
`fab workcontainer_credentials:<slug>,only=CLOUDFLARE_API_TOKEN`. Wrangler uses
it in place of a login. Workcontainers made before Wrangler was added to the
image don't have it.

When the work is done, run `fab workcontainer_fetch:<slug>`, then squash-merge
branch `<slug>` from the main checkout as for a worktree.

## Log

In the project's env, run:

```sh
fab log_build      # build the site; home page: log/_site/index.html
fab log_preview    # live preview that updates as you edit; Ctrl-C to stop
fab log_deploy     # put the built site on Cloudflare: live from main, a preview from a branch
```

`log_deploy` sends `log/_site/` as it is, so run `log_build` first. It needs
Wrangler, logged in to Cloudflare; `wrangler.jsonc` names the Worker.

These use the log in the checkout or worktree you run them from. In a worktree,
use its own env.

Git ignores the built site in `log/_site/`.

To add figures, see the [log README](log/README.md).
