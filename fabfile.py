"""OrbitAll project tasks. Run `fab --list` to see them.

All work happens in its own worktree, on a branch with the same name. Each gets its own conda env in .conda/, so worktrees never share
installed packages or a build of `orbitall`.
"""

import os
import re
from pathlib import Path
from shlex import quote

from fabric.api import abort, hide, lcd, local, task

# Use the package cooldowns, and drop settings that would share builds or code
# between worktrees. Every command below gets these changes.
os.environ.update(MAMBA_EXCLUDE_NEWER="14d", PIP_UPLOADED_PRIOR_TO="P14D")
for name in ("CARGO_TARGET_DIR", "CARGO_BUILD_TARGET_DIR", "PYTHONPATH", "PYTHONHOME", "VIRTUAL_ENV"):
    os.environ.pop(name, None)

HERE = Path(__file__).resolve().parent

# The main checkout, even when fab runs from another worktree.
with hide("running"), lcd(str(HERE)):
    MAIN = Path(local("git rev-parse --path-format=absolute --git-common-dir", capture=True)).parent

# Where this project's worktrees go. Change this for each project if you like.
# By default, it uses the main checkout's folder name.
WORKTREE_DIR = f"~/worktrees/{MAIN.name}"

BASE_BRANCH = "main"
MICROMAMBA = quote(os.environ.get("MAMBA_EXE") or "micromamba")

# Git-ignored files that worktree_remove may delete, because they can be rebuilt.
REBUILDABLE = re.compile(
    r"\.conda/|orbitall/target/|orbitall/pysrc/orbitall/native\.[^/]+\.(so|pyd)"
    r"|log/(_site|\.quarto)/|docs/texproject/build/"
    r"|(.+/)?(__pycache__|\.pytest_cache)/|(.+/)?\.DS_Store"
)


def worktree_path(slug):
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", slug):
        abort(f"bad slug {slug!r}: use lowercase letters, numbers and single hyphens")
    if slug == BASE_BRANCH:
        abort(f"{BASE_BRANCH} can't be used as a slug")
    return Path(WORKTREE_DIR).expanduser().resolve() / slug


def find_worktrees():
    """Return {path: branch} for every worktree. The branch is None if detached."""
    with hide("running"), lcd(str(MAIN)):
        records = local("git worktree list --porcelain -z", capture=True).split("\0\0")
    found = {}
    for record in records:
        fields = dict(line.partition(" ")[::2] for line in record.split("\0") if line)
        if "worktree" in fields:
            branch = fields.get("branch")
            found[Path(fields["worktree"]).resolve()] = branch and branch.removeprefix("refs/heads/")
    return found


def uncommitted(path):
    with hide("running"), lcd(str(path)):
        status = local("git status --porcelain -z --untracked-files=all", capture=True)
    return [entry for entry in status.split("\0") if entry]


def check_micromamba():
    """Older versions silently ignore the cooldown (see SECURITY.md)."""
    with hide("running"):
        version = local(f"{MICROMAMBA} --version", capture=True)
    if tuple(int(part) for part in re.findall(r"\d+", version)[:2]) < (2, 10):
        abort(f"micromamba {version} ignores the package cooldown; use 2.10.0 or newer")


@task
def worktree_create(slug):
    """Create a worktree with its own conda env, or finish setting one up."""
    check_micromamba()
    path, branch = worktree_path(slug), slug
    worktrees = find_worktrees()
    if path in worktrees:
        if not path.is_dir():
            abort(f"{path} is missing, but Git still lists it; check `git worktree list`")
        if worktrees[path] != branch:
            abort(f"{path} is on {worktrees[path] or 'a detached HEAD'}, not {branch}")
    elif path.exists():
        abort(f"{path} already exists and isn't one of this repo's worktrees")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        with lcd(str(MAIN)):
            if local(f"git branch --list {branch}", capture=True):
                local(f"git worktree add {quote(str(path))} {branch}")
            else:
                local(f"git worktree add --no-track -b {branch} {quote(str(path))} refs/heads/{BASE_BRANCH}")

    finished = path / ".conda/.setup-complete"
    with lcd(str(path)):
        if not finished.exists():
            # This also replaces an env whose setup was interrupted.
            local(f"{MICROMAMBA} create -y -p ./.conda -f environment.yml")
            finished.touch()
        with lcd("orbitall"):
            local(f"{MICROMAMBA} run -p ../.conda maturin develop --locked")
        show = "import orbitall, orbitall.native as n; print(orbitall.__file__, n.__file__, sep=chr(10))"
        loaded = local(f"{MICROMAMBA} run -p ./.conda python -c {quote(show)}", capture=True)
    for name in loaded.splitlines():
        if not Path(name).resolve().is_relative_to(path):
            abort(f"`orbitall` was loaded from outside this worktree: {name}")

    print(f"\nReady: {path} (branch {branch})")
    print("From that folder, run commands with: micromamba run -p ./.conda <command>")


@task
def worktree_list():
    """Show each worktree's branch, uncommitted changes and env."""
    for path, branch in find_worktrees().items():
        if not path.is_dir():
            print(f"{path}\n    missing")
            continue
        env = "env ready" if (path / ".conda/.setup-complete").exists() else "no local env"
        if path == MAIN:
            env = "main checkout"
        print(f"{path}\n    {branch or 'detached HEAD'}, {len(uncommitted(path))} uncommitted, {env}")


@task
def worktree_remove(slug):
    """Remove a worktree and its env, but keep its branch. Refuses to lose work."""
    path, branch = worktree_path(slug), slug
    worktrees = find_worktrees()
    if path == MAIN or path not in worktrees or not path.is_dir():
        abort(f"{path} isn't a worktree that can be removed")
    if worktrees[path] != branch:
        abort(f"{path} is on {worktrees[path] or 'a detached HEAD'}, not {branch}")
    if HERE == path or Path.cwd().resolve().is_relative_to(path):
        abort("run this from the main checkout or another worktree")

    changes = uncommitted(path)
    if changes:
        abort("commit or move this work first:\n  " + "\n  ".join(changes))
    with hide("running"), lcd(str(path)):
        ignored = local("git ls-files --others --ignored --exclude-standard --directory -z", capture=True)
    keep = [name for name in ignored.split("\0") if name and not REBUILDABLE.fullmatch(name)]
    if keep:
        abort("Git ignores these files, so removing the worktree would delete them. "
              "Move what you need and delete the rest:\n  " + "\n  ".join(keep))

    with lcd(str(MAIN)):
        # Without --force, Git also refuses if there are uncommitted changes.
        local(f"git worktree remove {quote(str(path))}")
        ahead = local(f"git rev-list --count refs/heads/{BASE_BRANCH}..refs/heads/{branch}", capture=True)
    print(f"\nRemoved {path}. Kept branch {branch}, which has {ahead} commit(s) not in {BASE_BRANCH}.")


@task
def log_build():
    """Build the Quarto log. Its home page is log/_site/index.html."""
    with lcd(str(HERE)):
        local("quarto render log")


@task
def log_preview():
    """Open a live preview of the Quarto log. Press Ctrl-C to stop."""
    with lcd(str(HERE)):
        local("quarto preview log")
